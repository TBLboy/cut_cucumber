#!/usr/bin/env python3
"""
Camera Node - Gemini 335L Camera Interface
==========================================

ROS2 node wrapping Gemini335LCamera for RGB-D data acquisition.

Publishes:
    /camera/color/image_raw (sensor_msgs/Image): RGB color images
    /camera/depth/image_raw (sensor_msgs/Image): Depth images (uint16)
    /camera/color/camera_info (sensor_msgs/CameraInfo): Camera intrinsics

Parameters:
    width (int): Image width, default 1280
    height (int): Image height, default 720
    fps (int): Frame rate, default 30
    publish_rate (float): Publishing rate in Hz, default 30.0

Author: Dexbot Team
Date: 2026-02
"""

import sys
import numpy as np
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image, CameraInfo
from std_msgs.msg import Header
from cv_bridge import CvBridge

# Import Gemini335LCamera from local utils
from .vision_utils.gemini335l_camera import Gemini335LCamera


class CameraNode(Node):
    """
    ROS2 node for Gemini 335L camera data acquisition.

    Wraps the existing Gemini335LCamera class and publishes RGB-D data
    as ROS2 topics at the configured frame rate.
    """

    def __init__(self):
        super().__init__("camera_node")

        # Declare parameters
        self.declare_parameter("camera_type", "gemini335l")
        self.declare_parameter("width", 1280)
        self.declare_parameter("height", 720)
        self.declare_parameter("fps", 30)
        self.declare_parameter("publish_rate", 30.0)
        self.declare_parameter("allow_synthetic_fallback", True)
        self.declare_parameter("fx", 611.4276123)
        self.declare_parameter("fy", 611.64050293)
        self.declare_parameter("cx", 643.17028809)
        self.declare_parameter("cy", 359.8208313)

        # Get parameters
        camera_type = str(self.get_parameter("camera_type").value).strip().lower()
        if camera_type not in ("gemini335l", "gemini", ""):
            self.get_logger().warn(
                f"camera_type={camera_type!r}：本 camera_node 只实现 Orbbec Gemini335L 管线，"
                "该参数不会切换到其它相机。未安装 pyorbbecsdk 时将仍为合成图。"
                "若使用 RealSense，请单独运行 realsense2_camera，并在标定 launch 中设 enable_camera:=false。"
            )

        width = self.get_parameter("width").value
        height = self.get_parameter("height").value
        fps = self.get_parameter("fps").value
        publish_rate = self.get_parameter("publish_rate").value
        allow_synthetic_fallback = bool(
            self.get_parameter("allow_synthetic_fallback").value
        )
        fx = self.get_parameter("fx").value
        fy = self.get_parameter("fy").value
        cx = self.get_parameter("cx").value
        cy = self.get_parameter("cy").value

        self.get_logger().info(f"Initializing camera: {width}x{height} @ {fps}fps")

        # Initialize camera
        try:
            self.camera = Gemini335LCamera(width=width, height=height, fps=fps,
                                           fx=fx, fy=fy, cx=cx, cy=cy)
            self.camera.start()
            using_real_camera = bool(getattr(self.camera, "_use_real_camera", True))
            if using_real_camera:
                self.get_logger().info("Camera backend: real device (Orbbec)")
            else:
                self.get_logger().warn(
                    "Camera backend: synthetic fallback。当前不是实机画面，视觉识别结果不可信。"
                )
                if not allow_synthetic_fallback:
                    raise RuntimeError(
                        "Real camera unavailable and synthetic fallback is disabled"
                    )
        except Exception as e:
            self.get_logger().error(f"Failed to initialize camera: {e}")
            raise

        # Initialize CV bridge
        self.bridge = CvBridge()

        # Create publishers
        self.color_pub = self.create_publisher(Image, "/camera/color/image_raw", 10)
        self.depth_pub = self.create_publisher(Image, "/camera/depth/image_raw", 10)
        self.camera_info_pub = self.create_publisher(
            CameraInfo, "/camera/color/camera_info", 10
        )

        # Cache camera info
        self._camera_info_msg = self._create_camera_info_msg()

        # Create timer for publishing
        timer_period = 1.0 / publish_rate
        self.timer = self.create_timer(timer_period, self.timer_callback)

        self.frame_count = 0
        self.get_logger().info("Camera node initialized successfully")

    def _create_camera_info_msg(self):
        """Create CameraInfo message from camera intrinsics."""
        intrinsics = self.camera.get_color_intrinsics()
        if intrinsics is None:
            self.get_logger().warn("Camera intrinsics not available")
            return None

        msg = CameraInfo()
        msg.width = intrinsics["width"]
        msg.height = intrinsics["height"]

        # Camera matrix K
        msg.k = [
            intrinsics["fx"],
            0.0,
            intrinsics["cx"],
            0.0,
            intrinsics["fy"],
            intrinsics["cy"],
            0.0,
            0.0,
            1.0,
        ]

        # Distortion coefficients
        distortion = self.camera.get_distortion_coeffs()
        if distortion is not None:
            msg.d = distortion.tolist()
            msg.distortion_model = "plumb_bob"

        # Rectification matrix (identity for monocular)
        msg.r = [1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0]

        # Projection matrix P
        msg.p = [
            intrinsics["fx"],
            0.0,
            intrinsics["cx"],
            0.0,
            0.0,
            intrinsics["fy"],
            intrinsics["cy"],
            0.0,
            0.0,
            0.0,
            1.0,
            0.0,
        ]

        return msg

    def timer_callback(self):
        """Timer callback to capture and publish frames."""
        try:
            # Get frames from camera
            color_image, depth_data, depth_scale = self.camera.get_frames()

            if color_image is None or depth_data is None:
                self.get_logger().warn("Failed to get frames from camera")
                return

            # Create timestamp
            timestamp = self.get_clock().now().to_msg()

            # Publish color image (BGR -> RGB conversion)
            # 切片反转产生非连续数组，cv_bridge 可能输出错误图像，需确保连续
            color_rgb = np.ascontiguousarray(color_image[:, :, ::-1])
            color_msg = self.bridge.cv2_to_imgmsg(color_rgb, encoding="rgb8")
            color_msg.header.stamp = timestamp
            color_msg.header.frame_id = "camera_color_optical_frame"
            self.color_pub.publish(color_msg)

            # Publish depth image (uint16)
            depth_msg = self.bridge.cv2_to_imgmsg(depth_data, encoding="16UC1")
            depth_msg.header.stamp = timestamp
            # 深度图已对齐到彩色相机，frame_id 应与彩色一致
            depth_msg.header.frame_id = "camera_color_optical_frame"
            self.depth_pub.publish(depth_msg)

            # Publish camera info
            if self._camera_info_msg is not None:
                self._camera_info_msg.header.stamp = timestamp
                self._camera_info_msg.header.frame_id = "camera_color_optical_frame"
                self.camera_info_pub.publish(self._camera_info_msg)

            self.frame_count += 1
            if self.frame_count % 900 == 0:
                self.get_logger().info(f"Published {self.frame_count} frames")

        except Exception as e:
            self.get_logger().error(f"Error in timer callback: {e}")

    def destroy_node(self):
        """Clean up camera resources."""
        self.get_logger().info("Shutting down camera node")
        if hasattr(self, "camera"):
            self.camera.stop()
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    node = None
    try:
        node = CameraNode()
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
