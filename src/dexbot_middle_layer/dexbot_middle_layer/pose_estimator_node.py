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
from rclpy.qos import (
    DurabilityPolicy,
    HistoryPolicy,
    QoSProfile,
    ReliabilityPolicy,
    qos_profile_sensor_data,
)
from sensor_msgs.msg import Image, CameraInfo
from geometry_msgs.msg import Pose, Point, Quaternion
from cv_bridge import CvBridge
from scipy.spatial.transform import Rotation as R
import message_filters
from ament_index_python.packages import get_package_share_directory
from rcl_interfaces.msg import ParameterDescriptor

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
        self.declare_parameter("pose_smoothing_alpha", 0.4)
        self.declare_parameter("corner_mode", "aabb")
        self.declare_parameter("y_filter_percentile", 80.0)
        self.declare_parameter("x_percentile_low", 1.0)
        self.declare_parameter("x_percentile_high", 99.0)
        self.declare_parameter("z_percentile_low", 1.0)
        self.declare_parameter("z_percentile_high", 99.0)
        self.declare_parameter("top_y_percentile", 90.0)
        self.declare_parameter("depth_qos_reliable", True)
        self.declare_parameter(
            "depth_sync_mode",
            "latest",
            ParameterDescriptor(
                description=(
                    "approximate: message_filters 时间同步; "
                    "latest: 每条 detection 配最新深度（适合 SAM 推理延迟 ~0.8s）"
                )
            ),
        )
        self.declare_parameter("sync_diag_log_sec", 10.0)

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
        self.smoothing_alpha = max(0.01, min(1.0, 
            float(self.get_parameter("pose_smoothing_alpha").value)))
        self.corner_mode = str(self.get_parameter("corner_mode").value)
        self.y_filter_percentile = float(self.get_parameter("y_filter_percentile").value)
        self.x_percentile_low = float(self.get_parameter("x_percentile_low").value)
        self.x_percentile_high = float(self.get_parameter("x_percentile_high").value)
        self.z_percentile_low = float(self.get_parameter("z_percentile_low").value)
        self.z_percentile_high = float(self.get_parameter("z_percentile_high").value)
        self.top_y_percentile = float(self.get_parameter("top_y_percentile").value)
        self._depth_qos_reliable = bool(
            self.get_parameter("depth_qos_reliable").value
        )
        self._depth_sync_mode = str(
            self.get_parameter("depth_sync_mode").value
        ).strip().lower()
        self._sync_diag_log_sec = max(
            0.0, float(self.get_parameter("sync_diag_log_sec").value)
        )
        self._latest_depth_msg = None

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
        
        # Pose smoothing cache
        self._smoothed_poses = {}  # {obj_id: {'position': np.array, 'quat': np.array, 'extents': np.array}}

        depth_qos, depth_qos_label = self._make_depth_qos()

        if self._depth_sync_mode == "latest":
            self.objects_sub = self.create_subscription(
                ObjectStateArray,
                "/detected_objects",
                self._objects_with_latest_depth_callback,
                10,
            )
            self.depth_sub = self.create_subscription(
                Image, depth_topic, self._depth_cache_callback, depth_qos
            )
            sync_label = "latest_depth"
        else:
            # 深度图和检测结果用时间同步，camera_info 变化不频繁保持独立订阅
            self.objects_sub = message_filters.Subscriber(
                self, ObjectStateArray, "/detected_objects"
            )
            self.depth_sub = message_filters.Subscriber(
                self,
                Image,
                depth_topic,
                depth_qos,
            )
            self.sync = message_filters.ApproximateTimeSynchronizer(
                [self.objects_sub, self.depth_sub],
                queue_size=self.sync_queue_size,
                slop=self.sync_slop_sec,
            )
            self.sync.registerCallback(self.synced_callback)
            sync_label = f"approximate(slop={self.sync_slop_sec:.3f}s)"

        self.camera_info_sub = self.create_subscription(
            CameraInfo, camera_info_topic, self.camera_info_callback, 10
        )

        # Create publisher
        self.pose_pub = self.create_publisher(
            ObjectStateArray, "/objects_with_pose", 10
        )

        self.pose_count = 0
        self._synced_frames = 0
        self._logged_image_geometry = False
        if self._sync_diag_log_sec > 0.0:
            self.create_timer(self._sync_diag_log_sec, self._sync_diag_tick)
        self.get_logger().info(
            f"Pose sync config: mode={sync_label}, "
            f"depth={depth_topic}, camera_info={camera_info_topic}, "
            f"depth_qos={depth_qos_label}, corner_mode={self.corner_mode}"
        )
        self.get_logger().info("Pose estimator node initialized successfully")

    def _make_depth_qos(self):
        # RealSense aligned_depth 多为 RELIABLE + TRANSIENT_LOCAL
        if self._depth_qos_reliable:
            depth_qos = QoSProfile(
                history=HistoryPolicy.KEEP_LAST,
                depth=10,
                reliability=ReliabilityPolicy.RELIABLE,
                durability=DurabilityPolicy.TRANSIENT_LOCAL,
            )
            depth_qos_label = "RELIABLE+TRANSIENT_LOCAL"
        else:
            depth_qos = qos_profile_sensor_data
            depth_qos_label = "BEST_EFFORT"
        return depth_qos, depth_qos_label

    def _depth_cache_callback(self, msg: Image) -> None:
        if self._latest_depth_msg is None:
            self.get_logger().info(
                f"Depth cache ready: {msg.width}x{msg.height} encoding={msg.encoding}"
            )
        self._latest_depth_msg = msg

    def _objects_with_latest_depth_callback(self, objects_msg: ObjectStateArray) -> None:
        if self._latest_depth_msg is None:
            self.get_logger().warning(
                "收到 detected_objects 但尚无深度图，请检查 depth_topic 与 depth_qos_reliable",
                throttle_duration_sec=5.0,
            )
            return
        self.synced_callback(objects_msg, self._latest_depth_msg)

    def _sync_diag_tick(self) -> None:
        if self._synced_frames > 0:
            return
        k_ok = self.K is not None
        depth_ok = self._latest_depth_msg is not None
        qos = "RELIABLE" if self._depth_qos_reliable else "BEST_EFFORT"
        self.get_logger().warn(
            "仍未向 /objects_with_pose 发布任何位姿："
            f"camera_info={'OK' if k_ok else '缺失'}；"
            f"depth_cache={'OK' if depth_ok else '无深度'}；"
            f"sync_mode={self._depth_sync_mode}；depth_qos={qos}。"
            "若 SAM 有 Detection 但无深度：检查 "
            "`ros2 topic hz /camera/camera/aligned_depth_to_color/image_raw`，"
            "并将 vision 中 depth_qos_reliable 设为 false（launch: depth_qos_reliable:=false）。"
        )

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

        Supports two YAML formats:
          1. Legacy format (calibration_result.rotation_matrix + translation_vector)
          2. Direct 4x4 matrix format (T_base_cam as top-level 4x4 list)

        Args:
            filepath (str): Path to calibration YAML file

        Returns:
            np.ndarray: 4x4 transformation matrix T_base_cam, or None if failed
        """
        try:
            with open(filepath, "r") as f:
                calib_data = yaml.safe_load(f)

            T_base_cam = None

            # Format 1: Direct 4x4 matrix at top level.
            if "T_base_cam" in calib_data:
                tbc = calib_data["T_base_cam"]
                if isinstance(tbc, dict) and "matrix" in tbc:
                    mat = np.array(tbc["matrix"])
                    if mat.shape == (4, 4):
                        T_base_cam = mat
                elif isinstance(tbc, list):
                    mat = np.array(tbc)
                    if mat.shape == (4, 4):
                        T_base_cam = mat

            # Format 2: Legacy nested format (calibration_result.rotation_matrix + translation_vector)
            if T_base_cam is None and "calibration_result" in calib_data:
                cr = calib_data["calibration_result"]
                if "rotation_matrix" in cr and "translation_vector" in cr:
                    rot_matrix = np.array(cr["rotation_matrix"])
                    trans_vector = np.array(cr["translation_vector"])
                    T_base_cam = np.eye(4)
                    T_base_cam[:3, :3] = rot_matrix
                    T_base_cam[:3, 3] = trans_vector
                elif "T_base_cam" in cr and isinstance(cr["T_base_cam"], list):
                    mat = np.array(cr["T_base_cam"])
                    if mat.shape == (4, 4):
                        T_base_cam = mat

            if T_base_cam is not None:
                self.get_logger().info(f"Loaded calibration from {filepath}")
                return T_base_cam

            self.get_logger().error(
                f"Calibration file {filepath} has unrecognized format"
            )
            return None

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

    def _smooth_pose(self, obj_id, position, quat, extents):
        """Apply EMA smoothing to pose (position + quaternion + extents)."""
        alpha = self.smoothing_alpha
        
        if obj_id not in self._smoothed_poses:
            # First detection, no smoothing
            self._smoothed_poses[obj_id] = {
                'position': position.copy(),
                'quat': quat.copy(),
                'extents': extents.copy()
            }
            return position, quat, extents
        
        # EMA for position and extents
        old = self._smoothed_poses[obj_id]
        smoothed_pos = alpha * position + (1 - alpha) * old['position']
        smoothed_ext = alpha * extents + (1 - alpha) * old['extents']
        
        # Spherical linear interpolation (slerp) for quaternion
        smoothed_quat = self._slerp_quat(old['quat'], quat, alpha)
        
        # Update cache
        self._smoothed_poses[obj_id] = {
            'position': smoothed_pos.copy(),
            'quat': smoothed_quat.copy(),
            'extents': smoothed_ext.copy()
        }
        
        return smoothed_pos, smoothed_quat, smoothed_ext
    
    def _slerp_quat(self, q1, q2, t):
        """Spherical linear interpolation between two quaternions."""
        # Normalize quaternions
        q1 = q1 / np.linalg.norm(q1)
        q2 = q2 / np.linalg.norm(q2)
        
        # Compute dot product
        dot = np.dot(q1, q2)
        
        # If negative dot, negate one quaternion to take shorter path
        if dot < 0:
            q2 = -q2
            dot = -dot
        
        # If quaternions are very close, use linear interpolation
        if dot > 0.9995:
            result = q1 + t * (q2 - q1)
            return result / np.linalg.norm(result)
        
        # Slerp formula
        theta_0 = np.arccos(np.clip(dot, -1.0, 1.0))
        theta = theta_0 * t
        
        sin_theta = np.sin(theta)
        sin_theta_0 = np.sin(theta_0)
        
        s1 = np.cos(theta) - dot * sin_theta / sin_theta_0
        s2 = sin_theta / sin_theta_0
        
        result = s1 * q1 + s2 * q2
        return result / np.linalg.norm(result)

    def synced_callback(self, objects_msg, depth_msg):
        """
        Process detected objects with time-synchronized depth image.

        Args:
            objects_msg (ObjectStateArray): Detected objects with masks
            depth_msg (Image): Synchronized depth image
        """
        self._synced_frames += 1
        if self._synced_frames == 1:
            self.get_logger().info(
                "首次收到 detected_objects 与深度图时间同步，开始估计位姿"
            )
        # Convert depth image
        try:
            depth_image = self.bridge.imgmsg_to_cv2(depth_msg, desired_encoding="16UC1")
        except Exception as e:
            self.get_logger().error(f"Failed to convert depth image: {e}")
            return

        if self.K is None:
            self.get_logger().warning("No camera intrinsics available")
            return

        if not self._logged_image_geometry:
            self.get_logger().info(
                f"Pose image geometry: depth={depth_image.shape[1]}x{depth_image.shape[0]}, "
                f"K=[fx={self.K[0, 0]:.1f}, fy={self.K[1, 1]:.1f}, "
                f"cx={self.K[0, 2]:.1f}, cy={self.K[1, 2]:.1f}]"
            )
            self._logged_image_geometry = True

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
                pose_base, top_corners_base, extents_3d, angle_rad = get_pose_from_mask(
                    mask_binary,
                    depth_image,
                    self.K,
                    self.T_base_cam,
                    depth_scale=self.depth_scale,
                    corner_mode=self.corner_mode,
                    y_filter_percentile=self.y_filter_percentile,
                    x_percentile_low=self.x_percentile_low,
                    x_percentile_high=self.x_percentile_high,
                    z_percentile_low=self.z_percentile_low,
                    z_percentile_high=self.z_percentile_high,
                    top_y_percentile=self.top_y_percentile,
                )

                if pose_base is None:
                    self.get_logger().warning(
                        f"Failed to estimate pose for object {obj.id}"
                    )
                    continue

                # Extract raw pose
                raw_position = np.array([pose_base[0, 3], pose_base[1, 3], pose_base[2, 3]])
                rot = R.from_matrix(pose_base[:3, :3])
                raw_quat = rot.as_quat()  # [x, y, z, w]
                raw_extents = np.array(extents_3d)
                
                # Apply EMA smoothing
                smoothed_pos, smoothed_quat, smoothed_ext = self._smooth_pose(
                    obj.id, raw_position, raw_quat, raw_extents
                )

                # Create new ObjectState with pose
                obj_with_pose = ObjectState()
                obj_with_pose.header = output_msg.header
                obj_with_pose.id = obj.id
                obj_with_pose.class_id = obj.class_id
                obj_with_pose.confidence = obj.confidence
                if self.include_mask_in_output:
                    obj_with_pose.mask_image = obj.mask_image
                obj_with_pose.geometric_features = list(obj.geometric_features)

                # Fill in smoothed pose (in base frame)
                obj_with_pose.pose.position.x = float(smoothed_pos[0])
                obj_with_pose.pose.position.y = float(smoothed_pos[1])
                obj_with_pose.pose.position.z = float(smoothed_pos[2])
                obj_with_pose.pose.orientation.x = float(smoothed_quat[0])
                obj_with_pose.pose.orientation.y = float(smoothed_quat[1])
                obj_with_pose.pose.orientation.z = float(smoothed_quat[2])
                obj_with_pose.pose.orientation.w = float(smoothed_quat[3])

                # Store physical dimensions in geometric_features
                # 追加 3D 尺寸到已有的 geometric_features
                # 前 5 个是 [x, y, width, height, mask_area_px]
                obj_with_pose.geometric_features.extend([
                    float(smoothed_ext[0]),
                    float(smoothed_ext[1]),
                    float(smoothed_ext[2]),
                ])

                # indices 8:20: top surface A/B/C/D computed directly from base-frame point cloud
                if top_corners_base is not None and np.asarray(top_corners_base).shape == (4, 3):
                    obj_with_pose.geometric_features.extend(
                        [float(v) for v in np.asarray(top_corners_base, dtype=float).reshape(-1)]
                    )

                # 主轴方向（从平滑后的四元数计算）
                rot_smoothed = R.from_quat(smoothed_quat)
                R_smoothed = rot_smoothed.as_matrix()
                principal = R_smoothed[:, 0]  # 第一列 = 主轴
                obj_with_pose.principal_axis.x = float(principal[0])
                obj_with_pose.principal_axis.y = float(principal[1])
                obj_with_pose.principal_axis.z = float(principal[2])

                output_msg.objects.append(obj_with_pose)

                self.pose_count += 1
                self.get_logger().debug(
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
            if self.pose_count <= 3:
                o = output_msg.objects[0]
                self.get_logger().info(
                    f"Published pose #{self.pose_count} class={o.class_id!r} "
                    f"base_pos=[{o.pose.position.x:.3f}, "
                    f"{o.pose.position.y:.3f}, {o.pose.position.z:.3f}] m"
                )
            else:
                self.get_logger().debug(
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
