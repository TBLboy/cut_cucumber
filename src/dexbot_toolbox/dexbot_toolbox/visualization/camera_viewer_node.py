#!/usr/bin/env python3
"""
Camera Viewer Node - 实时相机画面显示
=====================================

独立可视化节点，订阅相机原始图像和检测结果，用 OpenCV 窗口实时显示。

自适应叠加逻辑：
- 有 SAM3 检测结果时显示带 mask/bbox 的画面（DETECTION 模式）
- 有 ArUco 调试图时显示带标记的画面（CALIBRATION 模式）
- 都没有时显示原始 RGB 画面（RAW 模式）

Subscribes:
    /camera/color/image_raw (sensor_msgs/Image): 原始 RGB 图像
    /aruco/debug_image (sensor_msgs/Image): ArUco 标定调试图
    /sam3/segmentation_result (sensor_msgs/Image): SAM3 检测可视化

    Parameters:
        window_name (str): 窗口标题，默认 'Dexbot Camera'
        display_rate (float): 显示刷新率 Hz，默认 12.0
        window_width (int): 窗口显示宽度（等比缩放），默认 960
        stale_threshold (float): 检测/标定图像保留时长秒数，默认 3.0

Author: Dexbot Team
Date: 2026-04
"""

import time
import threading
import cv2
import numpy as np
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge


class CameraViewerNode(Node):
    """实时相机画面显示节点"""

    def __init__(self):
        super().__init__('camera_viewer_node')

        # 参数
        self.declare_parameter('window_name', 'Dexbot Camera')
        self.declare_parameter('display_rate', 12.0)
        self.declare_parameter('window_width', 960)
        self.declare_parameter('stale_threshold', 3.0)
        self.declare_parameter('image_topic', '/camera/color/image_raw')
        self.declare_parameter('aruco_debug_topic', '/aruco/debug_image')
        self.declare_parameter('sam3_result_topic', '/sam3/segmentation_result')

        self.window_name = self.get_parameter('window_name').value
        # 清理上次异常退出遗留的 HighGUI 窗口，避免与本次 imshow 叠成「双窗」
        try:
            cv2.destroyAllWindows()
        except Exception:
            pass
        display_rate = max(1.0, float(self.get_parameter('display_rate').value))
        self.window_width = self.get_parameter('window_width').value
        self._stale_threshold = max(
            0.2, float(self.get_parameter('stale_threshold').value)
        )
        image_topic = str(self.get_parameter('image_topic').value)
        aruco_topic = str(self.get_parameter('aruco_debug_topic').value)
        sam3_topic = str(self.get_parameter('sam3_result_topic').value)

        # CV Bridge
        self.bridge = CvBridge()

        # 图像缓存（带时间戳）
        self._lock = threading.Lock()
        self._raw_image = None
        self._raw_time = 0.0
        self._aruco_image = None
        self._aruco_time = 0.0
        self._sam3_image = None
        self._sam3_time = 0.0

        # FPS 计算
        self._frame_count = 0
        self._fps_start = time.monotonic()
        self._fps = 0.0

        # 订阅
        self.create_subscription(
            Image, image_topic, self._raw_callback, 10)
        self.create_subscription(
            Image, aruco_topic, self._aruco_callback, 10)
        self.create_subscription(
            Image, sam3_topic, self._sam3_callback, 10)

        # 显示定时器
        timer_period = 1.0 / display_rate
        self.timer = self.create_timer(timer_period, self._display_callback)

        self.get_logger().info(
            f'相机可视化节点已启动 (窗口: {self.window_name}, '
            f'刷新率: {display_rate} Hz, 保留时长: {self._stale_threshold:.1f}s, '
            f'image={image_topic}, aruco={aruco_topic})'
        )

    def _raw_callback(self, msg):
        try:
            img = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
            with self._lock:
                self._raw_image = img
                self._raw_time = time.monotonic()
        except Exception as e:
            self.get_logger().error(f'转换原始图像失败: {e}')

    def _aruco_callback(self, msg):
        try:
            img = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
            with self._lock:
                self._aruco_image = img
                self._aruco_time = time.monotonic()
        except Exception as e:
            self.get_logger().error(f'转换 ArUco 图像失败: {e}')

    def _sam3_callback(self, msg):
        try:
            img = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
            with self._lock:
                self._sam3_image = img
                self._sam3_time = time.monotonic()
        except Exception as e:
            self.get_logger().error(f'转换 SAM3 图像失败: {e}')

    def _display_callback(self):
        """定时刷新显示窗口"""
        now = time.monotonic()

        with self._lock:
            # 优先级：SAM3 > ArUco > Raw
            if (self._sam3_image is not None
                    and now - self._sam3_time < self._stale_threshold):
                display = self._sam3_image.copy()
                mode = 'DETECTION'
            elif (self._aruco_image is not None
                  and now - self._aruco_time < self._stale_threshold):
                display = self._aruco_image.copy()
                mode = 'CALIBRATION'
            elif self._raw_image is not None:
                display = self._raw_image.copy()
                mode = 'RAW'
            else:
                return  # 没有任何图像，跳过

        # 缩放到目标宽度
        h, w = display.shape[:2]
        if w != self.window_width:
            scale = self.window_width / w
            new_h = int(h * scale)
            display = cv2.resize(display, (self.window_width, new_h))

        # 计算 FPS
        self._frame_count += 1
        elapsed = now - self._fps_start
        if elapsed >= 1.0:
            self._fps = self._frame_count / elapsed
            self._frame_count = 0
            self._fps_start = now

        # 绘制状态信息（左上角）
        label = f'{mode} | {self._fps:.0f} FPS'
        # 背景条
        (tw, th), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 1)
        cv2.rectangle(display, (8, 8), (16 + tw, 16 + th + 8), (0, 0, 0), -1)
        # 文字颜色按模式区分
        colors = {'RAW': (200, 200, 200), 'CALIBRATION': (0, 200, 255),
                  'DETECTION': (0, 255, 0)}
        cv2.putText(display, label, (12, 12 + th),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, colors[mode], 1,
                    cv2.LINE_AA)

        # 显示
        cv2.imshow(self.window_name, display)
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            self.get_logger().info('用户按 q 退出')
            raise SystemExit

    def destroy_node(self):
        cv2.destroyAllWindows()
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    node = None
    try:
        node = CameraViewerNode()
        rclpy.spin(node)
    except (KeyboardInterrupt, SystemExit):
        pass
    finally:
        if node is not None:
            node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
