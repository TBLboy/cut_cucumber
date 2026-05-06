#!/usr/bin/env python3
"""
Pose Estimator Node - 6D Object Pose Estimation
================================================

ROS2 node wrapping vision_utils pose estimation functions.

Subscribes:
    /detected_objects (dexbot_interfaces_mid/ObjectStateArray): Objects with masks
    /camera/depth/image_raw (sensor_msgs/Image): Depth images
    /camera/color/camera_info (sensor_msgs/CameraInfo): Camera intrinsics

Publishes:
    /objects_with_pose (dexbot_interfaces_mid/ObjectStateArray): Objects with 6D poses

Parameters:
    calibration_file (str): Path to calibration YAML file
    depth_scale (float): Depth scale factor (raw * scale = mm), default 1.0

Author: Dexbot Team
Date: 2026-02
"""

import sys
import os
import numpy as np
import yaml
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image, CameraInfo
from geometry_msgs.msg import Pose, Point, Quaternion
from cv_bridge import CvBridge
from scipy.spatial.transform import Rotation as R
import message_filters
from ament_index_python.packages import get_package_share_directory

# Import dexbot interfaces
from dexbot_interfaces_mid.msg import ObjectState, ObjectStateArray

# Import vision utilities from local utils
from .vision.pipeline.vision_utils import get_pose_from_mask


class PoseEstimatorNode(Node):
    """
    ROS2 node for 6D object pose estimation.

    Wraps the existing get_pose_from_mask function to compute object poses
    from segmentation masks and depth data.
    """

    def __init__(self):
        super().__init__("pose_estimator_node")

        # Declare parameters
        default_calibration_file = self._get_default_calibration_file()
        self.declare_parameter("calibration_file", default_calibration_file)
        self.declare_parameter("depth_scale", 1.0)
        self.declare_parameter("include_mask_in_output", False)
        self.declare_parameter("sync_queue_size", 60)
        self.declare_parameter("sync_slop_sec", 0.5)
        self.declare_parameter("depth_topic", "/camera/depth/image_raw")
        self.declare_parameter("camera_info_topic", "/camera/color/camera_info")

        # Get parameters
        calibration_file = self.get_parameter("calibration_file").value
        self.depth_scale = self.get_parameter("depth_scale").value
        self.include_mask_in_output = bool(
            self.get_parameter("include_mask_in_output").value
        )
        self.sync_queue_size = max(
            1, int(self.get_parameter("sync_queue_size").value)
        )
        self.sync_slop_sec = max(
            0.01, float(self.get_parameter("sync_slop_sec").value)
        )
        depth_topic = str(self.get_parameter("depth_topic").value)
        camera_info_topic = str(self.get_parameter("camera_info_topic").value)

        # Load calibration data
        self.T_base_cam = self._load_calibration(calibration_file)
        if self.T_base_cam is None:
            self.get_logger().error("Failed to load calibration data")
            raise RuntimeError("Calibration data required")

        self.get_logger().info("Loaded camera-to-base transformation")

        # Initialize CV bridge
        self.bridge = CvBridge()

        # Storage
        self.latest_camera_info = None
        self.K = None

        # Create subscribers
        # 深度图和检测结果用时间同步，camera_info 变化不频繁保持独立订阅
        self.objects_sub = message_filters.Subscriber(
            self, ObjectStateArray, "/detected_objects")
        self.depth_sub = message_filters.Subscriber(
            self, Image, depth_topic)

        self.sync = message_filters.ApproximateTimeSynchronizer(
            [self.objects_sub, self.depth_sub],
            queue_size=self.sync_queue_size,
            slop=self.sync_slop_sec,
        )
        self.sync.registerCallback(self.synced_callback)

        self.camera_info_sub = self.create_subscription(
            CameraInfo, camera_info_topic, self.camera_info_callback, 10
        )

        # Create publisher
        self.pose_pub = self.create_publisher(
            ObjectStateArray, "/objects_with_pose", 10
        )

        self.pose_count = 0
        self.get_logger().info(
            f"Pose sync config: queue_size={self.sync_queue_size}, "
            f"slop={self.sync_slop_sec:.3f}s, "
            f"depth={depth_topic}, camera_info={camera_info_topic}"
        )
        self.get_logger().info("Pose estimator node initialized successfully")

    def _get_default_calibration_file(self):
        """Resolve a portable default calibration file path."""
        try:
            lbot_share = get_package_share_directory("dexbot_bottom_layer")
            candidate = os.path.join(
                lbot_share, "config", "calibration_result.yaml"
            )
            if os.path.exists(candidate):
                return candidate
        except Exception:
            pass

        # Legacy fallback path kept for backward compatibility.
        return "/home/kim/projects/dexbot_ros2_ws/src/config/calibration_result.yaml"

    def _load_calibration(self, filepath):
        """
        Load camera-to-base transformation from calibration file.

        Args:
            filepath (str): Path to calibration YAML file

        Returns:
            np.ndarray: 4x4 transformation matrix T_base_cam, or None if failed
        """
        try:
            with open(filepath, "r") as f:
                calib_data = yaml.safe_load(f)

            # Extract rotation and translation
            rot_matrix = np.array(calib_data["calibration_result"]["rotation_matrix"])
            trans_vector = np.array(
                calib_data["calibration_result"]["translation_vector"]
            )

            # Construct 4x4 transformation matrix
            T_base_cam = np.eye(4)
            T_base_cam[:3, :3] = rot_matrix
            T_base_cam[:3, 3] = trans_vector

            self.get_logger().info(f"Loaded calibration from {filepath}")
            return T_base_cam

        except Exception as e:
            self.get_logger().error(f"Failed to load calibration: {e}")
            return None

    def camera_info_callback(self, msg):
        """Store latest camera intrinsics."""
        self.latest_camera_info = msg

        # Extract intrinsic matrix K
        self.K = np.array(
            [
                [msg.k[0], msg.k[1], msg.k[2]],
                [msg.k[3], msg.k[4], msg.k[5]],
                [msg.k[6], msg.k[7], msg.k[8]],
            ]
        )

    def synced_callback(self, objects_msg, depth_msg):
        """
        Process detected objects with time-synchronized depth image.

        Args:
            objects_msg (ObjectStateArray): Detected objects with masks
            depth_msg (Image): Synchronized depth image
        """
        # Convert depth image
        try:
            depth_image = self.bridge.imgmsg_to_cv2(depth_msg, desired_encoding="16UC1")
        except Exception as e:
            self.get_logger().error(f"Failed to convert depth image: {e}")
            return

        if self.K is None:
            self.get_logger().warning("No camera intrinsics available")
            return

        # Create output message
        output_msg = ObjectStateArray()
        output_msg.header = objects_msg.header
        # 输出位姿是 base 坐标系，header 需与数据语义一致
        output_msg.header.frame_id = "Body_Base_link"

        # Process each object
        for obj in objects_msg.objects:
            # Convert mask message to numpy array
            try:
                mask = self.bridge.imgmsg_to_cv2(obj.mask_image, desired_encoding="mono8")
                mask_binary = (mask > 127).astype(np.uint8)
            except Exception as e:
                self.get_logger().error(f"Failed to convert mask: {e}")
                continue

            # Estimate pose from mask
            try:
                pose_base, bbox_3d, extents_3d, angle_rad = get_pose_from_mask(
                    mask_binary,
                    depth_image,
                    self.K,
                    self.T_base_cam,
                    depth_scale=self.depth_scale,
                )

                if pose_base is None:
                    self.get_logger().warning(
                        f"Failed to estimate pose for object {obj.id}"
                    )
                    continue

                # Create new ObjectState with pose
                obj_with_pose = ObjectState()
                obj_with_pose.header = output_msg.header
                obj_with_pose.id = obj.id
                obj_with_pose.class_id = obj.class_id
                obj_with_pose.confidence = obj.confidence
                if self.include_mask_in_output:
                    obj_with_pose.mask_image = obj.mask_image
                obj_with_pose.geometric_features = list(obj.geometric_features)

                # Fill in pose (in base frame)
                obj_with_pose.pose.position.x = pose_base[0, 3]
                obj_with_pose.pose.position.y = pose_base[1, 3]
                obj_with_pose.pose.position.z = pose_base[2, 3]

                # Convert rotation matrix to quaternion
                rot = R.from_matrix(pose_base[:3, :3])
                quat = rot.as_quat()  # [x, y, z, w]
                obj_with_pose.pose.orientation.x = quat[0]
                obj_with_pose.pose.orientation.y = quat[1]
                obj_with_pose.pose.orientation.z = quat[2]
                obj_with_pose.pose.orientation.w = quat[3]

                # Store physical dimensions in geometric_features
                # 追加 3D 尺寸到已有的 geometric_features
                # 前 5 个是 [x, y, width, height, mask_area_px]
                obj_with_pose.geometric_features.extend([
                    float(extents_3d[0]),
                    float(extents_3d[1]),
                    float(extents_3d[2]),
                ])

                # 主轴方向（PCA 第一主成分）
                principal = pose_base[:3, 0]  # 第一列 = 主轴
                obj_with_pose.principal_axis.x = float(principal[0])
                obj_with_pose.principal_axis.y = float(principal[1])
                obj_with_pose.principal_axis.z = float(principal[2])

                output_msg.objects.append(obj_with_pose)

                self.pose_count += 1
                self.get_logger().info(
                    f"Estimated pose for object {obj.id}: "
                    f"pos=[{pose_base[0, 3]:.3f}, {pose_base[1, 3]:.3f}, {pose_base[2, 3]:.3f}], "
                    f"size=[{extents_3d[0]:.3f}, {extents_3d[1]:.3f}, {extents_3d[2]:.3f}]m"
                )

            except Exception as e:
                self.get_logger().error(f"Error estimating pose: {e}")
                continue

        # Publish results
        if len(output_msg.objects) > 0:
            self.pose_pub.publish(output_msg)
            self.get_logger().info(
                f"Published {len(output_msg.objects)} objects with poses "
                f"(total: {self.pose_count})"
            )


def main(args=None):
    rclpy.init(args=args)
    node = None
    try:
        node = PoseEstimatorNode()
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    except Exception as e:
        print(f"Error: {e}")
    finally:
        if node is not None:
            node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
