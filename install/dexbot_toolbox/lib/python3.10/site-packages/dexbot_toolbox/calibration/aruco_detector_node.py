#!/usr/bin/env python3
"""
ArUco 标记检测节点
==================

订阅相机图像，检测 ArUco 标记并发布其位姿。

Topics:
    Subscribed:
        image_topic 参数指定 (sensor_msgs/Image): 输入彩色图像，默认 /camera/color/image_raw
    Published:
        /aruco/pose (geometry_msgs/PoseStamped): 检测到的 ArUco 标记位姿（相对相机光学坐标系）
        /aruco/debug_image (sensor_msgs/Image): 带标记的调试图像
        （可选）TF: 父坐标系为相机 frame_id，子坐标系为 aruco_frame_id

Parameters:
    marker_length (float): ArUco 标记边长（米），默认 0.038
    dictionary (int): ArUco 字典 ID，默认 cv2.aruco.DICT_4X4_50
    camera_info_topic (str): 相机内参话题，默认 /camera/color/camera_info
    image_topic (str): 彩色图像话题
    pose_frame_id (str): 若为空则使用图像消息 header.frame_id（推荐接 RealSense）
    publish_tf (bool): 是否发布 aruco 板相对相机的 TF
    aruco_frame_id (str): TF 子坐标系名称，默认 aruco_board

Author: Bryntt
Date: 2026-02
"""

import sys
import rclpy
from rclpy.node import Node
from rclpy.qos import HistoryPolicy, QoSProfile, ReliabilityPolicy
from sensor_msgs.msg import Image, CameraInfo
from geometry_msgs.msg import PoseStamped, TransformStamped
from cv_bridge import CvBridge
from tf2_ros import TransformBroadcaster
import numpy as np
import cv2
import cv2.aruco as aruco


class ArucoDetectorNode(Node):
    """ArUco 标记检测节点"""

    def __init__(self):
        super().__init__("aruco_detector_node")

        # 参数
        self.declare_parameter("marker_length", 0.038)
        self.declare_parameter("dictionary", cv2.aruco.DICT_4X4_50)
        self.declare_parameter("camera_info_topic", "/camera/color/camera_info")
        self.declare_parameter("image_topic", "/camera/color/image_raw")
        self.declare_parameter("pose_frame_id", "")
        self.declare_parameter("publish_debug_image", True)
        self.declare_parameter("publish_tf", False)
        self.declare_parameter("aruco_frame_id", "aruco_board")

        self.marker_length = self.get_parameter("marker_length").value
        dict_id = self.get_parameter("dictionary").value
        camera_info_topic = self.get_parameter("camera_info_topic").value
        image_topic = self.get_parameter("image_topic").value
        self._pose_frame_override = self.get_parameter("pose_frame_id").value
        self.publish_debug = self.get_parameter("publish_debug_image").value
        self.publish_tf = self.get_parameter("publish_tf").value
        self.aruco_frame_id = self.get_parameter("aruco_frame_id").value

        # ArUco 检测器（兼容 OpenCV 4.5 和 4.7+）
        self.aruco_dict = aruco.getPredefinedDictionary(dict_id)
        if hasattr(aruco, 'DetectorParameters'):
            # OpenCV >= 4.7
            aruco_params = aruco.DetectorParameters()
            aruco_params.cornerRefinementMethod = cv2.aruco.CORNER_REFINE_SUBPIX
            self.detector = aruco.ArucoDetector(self.aruco_dict, aruco_params)
            self._use_new_api = True
        else:
            # OpenCV 4.5.x
            self.aruco_params = aruco.DetectorParameters_create()
            self._use_new_api = False

        # 3D 标记角点（物体坐标系），以aruco图像中心点为原点，四个点的坐标
        self.obj_points = np.array(
            [
                [-self.marker_length / 2, self.marker_length / 2, 0],
                [self.marker_length / 2, self.marker_length / 2, 0],
                [self.marker_length / 2, -self.marker_length / 2, 0],
                [-self.marker_length / 2, -self.marker_length / 2, 0],
            ],
            dtype=np.float32,
        )

        # 相机内参
        self.camera_matrix = None
        self.dist_coeffs = None
        self.camera_info_received = False

        # CV Bridge
        self.bridge = CvBridge()

        # 订阅器
        image_qos = QoSProfile(
            history=HistoryPolicy.KEEP_LAST,
            depth=5,
            reliability=ReliabilityPolicy.BEST_EFFORT,
        )
        self.camera_info_sub = self.create_subscription(
            CameraInfo, camera_info_topic, self.camera_info_callback, 10
        )

        self.image_sub = self.create_subscription(
            Image, image_topic, self.image_callback, image_qos
        )

        # ArUco码的位姿发布器
        self.pose_pub = self.create_publisher(PoseStamped, "/aruco/pose", 10)
        if self.publish_tf:
            self._tf_broadcaster = TransformBroadcaster(self)

        if self.publish_debug:
            self.debug_image_pub = self.create_publisher(
                Image, "/aruco/debug_image", 10
            )

        self.get_logger().info("ArUco 检测节点已启动")
        self.get_logger().info(f"标记边长: {self.marker_length} m")

    def camera_info_callback(self, msg):
        """接收相机内参"""
        if not self.camera_info_received:
            self.camera_matrix = np.array(msg.k).reshape(3, 3)
            self.dist_coeffs = np.array(msg.d)
            self.camera_info_received = True
            self.get_logger().info("相机内参已接收")

    def image_callback(self, msg):
        """处理图像并检测 ArUco 标记"""
        try:
            # 转换为 OpenCV 格式
            cv_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding="bgr8")
            debug_img = cv_image.copy() if self.publish_debug else None

            if not self.camera_info_received:
                if debug_img is not None:
                    cv2.putText(
                        debug_img,
                        "WAITING CAMERA INFO",
                        (20, 40),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.8,
                        (0, 165, 255),
                        2,
                    )
                    self._publish_debug_image(debug_img, msg.header)
                return

            gray = cv2.cvtColor(cv_image, cv2.COLOR_BGR2GRAY)

            # 检测标记
            if self._use_new_api:
                corners, ids, _ = self.detector.detectMarkers(gray)
            else:
                corners, ids, _ = aruco.detectMarkers(
                    gray, self.aruco_dict, parameters=self.aruco_params
                )

            if ids is not None and len(ids) > 0:
                # 处理第一个检测到的标记
                # SOLVEPNP_IPPE_SQUARE: 专为平面方形标记优化，旋转精度更高
                ret, rvec, tvec = cv2.solvePnP(
                    self.obj_points, corners[0], self.camera_matrix, self.dist_coeffs,
                    flags=cv2.SOLVEPNP_IPPE_SQUARE,
                )

                if ret:
                    # 发布位姿
                    pose_msg = PoseStamped()
                    pose_msg.header = msg.header
                    if self._pose_frame_override:
                        pose_msg.header.frame_id = self._pose_frame_override
                    elif msg.header.frame_id:
                        pose_msg.header.frame_id = msg.header.frame_id
                    else:
                        pose_msg.header.frame_id = "camera_color_optical_frame"

                    # 位置
                    pose_msg.pose.position.x = float(tvec[0])
                    pose_msg.pose.position.y = float(tvec[1])
                    pose_msg.pose.position.z = float(tvec[2])

                    # 旋转（转换为四元数）
                    from scipy.spatial.transform import Rotation as R

                    rot_mat, _ = cv2.Rodrigues(rvec)
                    quat = R.from_matrix(rot_mat).as_quat()  # [x, y, z, w]
                    pose_msg.pose.orientation.x = float(quat[0])
                    pose_msg.pose.orientation.y = float(quat[1])
                    pose_msg.pose.orientation.z = float(quat[2])
                    pose_msg.pose.orientation.w = float(quat[3])

                    self.pose_pub.publish(pose_msg)

                    if self.publish_tf:
                        ts = TransformStamped()
                        ts.header = pose_msg.header
                        ts.child_frame_id = self.aruco_frame_id
                        ts.transform.translation.x = pose_msg.pose.position.x
                        ts.transform.translation.y = pose_msg.pose.position.y
                        ts.transform.translation.z = pose_msg.pose.position.z
                        ts.transform.rotation = pose_msg.pose.orientation
                        self._tf_broadcaster.sendTransform(ts)

                    if debug_img is not None:
                        cv2.drawFrameAxes(
                            debug_img,
                            self.camera_matrix,
                            self.dist_coeffs,
                            rvec,
                            tvec,
                            0.03,
                        )
                        cv2.aruco.drawDetectedMarkers(debug_img, corners, ids)
                elif debug_img is not None:
                    cv2.aruco.drawDetectedMarkers(debug_img, corners, ids)
                    cv2.putText(
                        debug_img,
                        "SOLVEPNP FAILED",
                        (20, 40),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.8,
                        (0, 0, 255),
                        2,
                    )
            elif debug_img is not None:
                cv2.putText(
                    debug_img,
                    "NO ARUCO DETECTED",
                    (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 0, 255),
                    2,
                )

            if debug_img is not None:
                self._publish_debug_image(debug_img, msg.header)

        except Exception as e:
            self.get_logger().error(f"图像处理错误: {str(e)}")

    def _publish_debug_image(self, debug_img, header):
        debug_msg = self.bridge.cv2_to_imgmsg(debug_img, encoding="bgr8")
        debug_msg.header = header
        self.debug_image_pub.publish(debug_msg)


def main(args=None):
    rclpy.init(args=args)
    node = None
    try:
        node = ArucoDetectorNode()
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        if node is not None:
            node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
