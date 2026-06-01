#!/usr/bin/env python3
"""
Camera Viewer Node - 实时相机画面显示
======================================

独立可视化节点，订阅相机原始图像和检测结果，用 OpenCV 窗口实时显示。

自适应叠加逻辑：
- 有 SAM3 检测结果时显示带 mask/bbox 的画面（DETECTION 模式）
- 有 ArUco 调试图时显示带标记的画面（CALIBRATION 模式）
- 都没有时显示原始 RGB 画面（RAW 模式）
- 有 6D pose 数据时叠加 OBB 边界框 + 主轴箭头 + 尺寸文字

Subscribes:
    /camera/color/image_raw (sensor_msgs/Image): 原始 RGB 图像
    /aruco/debug_image (sensor_msgs/Image): ArUco 标定调试图
    /sam3/segmentation_result (sensor_msgs/Image): SAM3 检测可视化
    /objects_with_pose (dexbot_interfaces_mid/ObjectStateArray): 6D pose 数据

    Parameters:
        window_name (str): 窗口标题，默认 'Dexbot Camera'
        display_rate (float): 显示刷新率 Hz，默认 12.0
        window_width (int): 窗口显示宽度（等比缩放），默认 960
        stale_threshold (float): 检测/标定图像保留时长秒数，默认 3.0
        calibration_file (str): 手眼标定文件路径，用于 3D→2D 投影

Author: Dexbot Team
Date: 2026-04
"""

import time
import threading
import cv2
import numpy as np
import yaml
import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
from scipy.spatial.transform import Rotation as R

from dexbot_interfaces_mid.msg import ObjectStateArray


def _extract_T_base_cam(calib_data):
    """Extract T_base_cam from supported hand-eye YAML formats."""
    tbc = calib_data.get('T_base_cam')
    if isinstance(tbc, dict) and 'matrix' in tbc:
        return np.asarray(tbc['matrix'], dtype=float).reshape(4, 4)
    if isinstance(tbc, list):
        return np.asarray(tbc, dtype=float).reshape(4, 4)

    cr = calib_data.get('calibration_result')
    if isinstance(cr, dict):
        if isinstance(cr.get('T_base_cam'), list):
            return np.asarray(cr['T_base_cam'], dtype=float).reshape(4, 4)
        if 'rotation_matrix' in cr and 'translation_vector' in cr:
            T = np.eye(4, dtype=float)
            T[:3, :3] = np.asarray(cr['rotation_matrix'], dtype=float)
            T[:3, 3] = np.asarray(cr['translation_vector'], dtype=float).reshape(3)
            return T

    raise KeyError('YAML 中未找到可识别的 T_base_cam 标定数据')


class CameraViewerNode(Node):
    """实时相机画面显示节点"""

    def __init__(self):
        super().__init__('camera_viewer_node')

        # 参数
        self.declare_parameter('window_name', 'Dexbot Camera')
        self.declare_parameter('display_rate', 12.0)
        self.declare_parameter('window_width', 960)
        self.declare_parameter('stale_threshold', 3.0)
        self.declare_parameter('raw_image_topic', '/camera/color/image_raw')
        # 非空时覆盖 raw_image_topic（与旧版 launch 兼容）
        self.declare_parameter('image_topic', '')
        self.declare_parameter('aruco_debug_topic', '/aruco/debug_image')
        self.declare_parameter('sam3_result_topic', '/sam3/segmentation_result')
        self.declare_parameter('calibration_file', '')
        self.declare_parameter('pose_topic', '/objects_with_pose')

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
        image_topic = str(self.get_parameter('raw_image_topic').value)
        legacy = str(self.get_parameter('image_topic').value).strip()
        if legacy:
            image_topic = legacy
        if not image_topic:
            image_topic = '/camera/color/image_raw'
        aruco_topic = str(self.get_parameter('aruco_debug_topic').value)
        sam3_topic = str(self.get_parameter('sam3_result_topic').value)
        calibration_file = str(self.get_parameter('calibration_file').value)
        pose_topic = str(self.get_parameter('pose_topic').value)

        # CV Bridge
        self.bridge = CvBridge()

        # 加载标定数据（用于 3D→2D 投影）
        self.T_cam_base = None
        if calibration_file:
            self.T_cam_base = self._load_calibration(calibration_file)
            if self.T_cam_base is not None:
                self.get_logger().info(f'已加载标定文件: {calibration_file}')
            else:
                self.get_logger().warning(f'加载标定文件失败: {calibration_file}')

        # 图像缓存（带时间戳）
        self._lock = threading.Lock()
        self._raw_image = None
        self._raw_time = 0.0
        self._aruco_image = None
        self._aruco_time = 0.0
        self._sam3_image = None
        self._sam3_time = 0.0
        
        # 6D pose 缓存
        self._pose_objects = None
        self._pose_time = 0.0
        
        # 相机内参（从 camera_info 获取）
        self._K = None
        self._camera_info_sub = None

        # FPS 计算
        self._frame_count = 0
        self._fps_start = time.monotonic()
        self._fps = 0.0

        # 原始彩色图：与 RealSense 等相机驱动常用 SENSOR_DATA QoS 对齐
        self.create_subscription(
            Image, image_topic, self._raw_callback, qos_profile_sensor_data)
        self.create_subscription(
            Image, aruco_topic, self._aruco_callback, 10)
        self.create_subscription(
            Image, sam3_topic, self._sam3_callback, 10)
        self.create_subscription(
            ObjectStateArray, pose_topic, self._pose_callback, 10)
        
        # 订阅相机内参（用于投影）
        from sensor_msgs.msg import CameraInfo
        camera_info_topic = image_topic.rsplit('/', 1)[0] + '/camera_info'
        self._camera_info_sub = self.create_subscription(
            CameraInfo, camera_info_topic, self._camera_info_callback, 10)

        # 显示定时器
        timer_period = 1.0 / display_rate
        self.timer = self.create_timer(timer_period, self._display_callback)

        self.get_logger().info(
            f'相机可视化节点已启动 (窗口: {self.window_name}, '
            f'刷新率: {display_rate} Hz, 保留时长: {self._stale_threshold:.1f}s, '
            f'image={image_topic}, pose={pose_topic})'
        )

    def _load_calibration(self, filepath):
        """加载手眼标定数据，返回 T_cam_base (相机到基座的逆变换)"""
        try:
            with open(filepath, 'r') as f:
                calib_data = yaml.safe_load(f)

            T_base_cam = _extract_T_base_cam(calib_data or {})
            T_cam_base = np.linalg.inv(T_base_cam)
            return T_cam_base
        except Exception as e:
            self.get_logger().error(f'加载标定文件失败: {e}')
            return None
    
    def _camera_info_callback(self, msg):
        """存储相机内参"""
        if self._K is None:
            self._K = np.array([
                [msg.k[0], msg.k[1], msg.k[2]],
                [msg.k[3], msg.k[4], msg.k[5]],
                [msg.k[6], msg.k[7], msg.k[8]]
            ])
            self.get_logger().info(f'已获取相机内参: fx={msg.k[0]:.1f}, fy={msg.k[4]:.1f}')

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
    
    def _pose_callback(self, msg):
        """存储 6D pose 数据"""
        with self._lock:
            self._pose_objects = msg.objects
            self._pose_time = time.monotonic()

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

        # 叠加 6D pose 可视化
        with self._lock:
            pose_objects = self._pose_objects
            pose_time = self._pose_time
        
        if (pose_objects is not None 
                and now - pose_time < self._stale_threshold
                and self.T_cam_base is not None
                and self._K is not None):
            display = self._draw_pose_overlay(display, pose_objects)

        # 显示
        cv2.imshow(self.window_name, display)
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            self.get_logger().info('用户按 q 退出')
            raise SystemExit
    
    def _draw_pose_overlay(self, img, objects):
        """在图像上叠加 6D pose 可视化（OBB 边界框 + 主轴箭头 + 尺寸文字）"""
        for obj in objects:
            try:
                # 提取 pose 数据
                pos = np.array([
                    obj.pose.position.x,
                    obj.pose.position.y,
                    obj.pose.position.z
                ])
                quat = np.array([
                    obj.pose.orientation.x,
                    obj.pose.orientation.y,
                    obj.pose.orientation.z,
                    obj.pose.orientation.w
                ])
                
                # 提取物体尺寸 (geometric_features[5:8] = [extX, extY, extZ])
                if len(obj.geometric_features) >= 8:
                    extents = np.array(obj.geometric_features[5:8])
                else:
                    extents = np.array([0.1, 0.1, 0.1])
                
                # 四元数 → 旋转矩阵 (base frame)
                rot = R.from_quat(quat)
                R_obj = rot.as_matrix()
                
                # 计算 OBB 8 个角点（在物体坐标系下，然后变换到 base frame）
                half_ext = extents / 2.0
                corners_local = np.array([
                    [-half_ext[0], -half_ext[1], -half_ext[2]],
                    [ half_ext[0], -half_ext[1], -half_ext[2]],
                    [ half_ext[0],  half_ext[1], -half_ext[2]],
                    [-half_ext[0],  half_ext[1], -half_ext[2]],
                    [-half_ext[0], -half_ext[1],  half_ext[2]],
                    [ half_ext[0], -half_ext[1],  half_ext[2]],
                    [ half_ext[0],  half_ext[1],  half_ext[2]],
                    [-half_ext[0],  half_ext[1],  half_ext[2]],
                ])
                corners_base = (R_obj @ corners_local.T).T + pos
                
                # 投影到图像平面
                corners_img = self._project_points(corners_base)
                if corners_img is None:
                    continue
                
                # 绘制 OBB 边界框（12 条边）
                edges = [
                    (0,1), (1,2), (2,3), (3,0),  # 底面
                    (4,5), (5,6), (6,7), (7,4),  # 顶面
                    (0,4), (1,5), (2,6), (3,7)   # 侧边
                ]
                color = (0, 255, 255)  # 黄色
                for i, j in edges:
                    pt1 = tuple(corners_img[i].astype(int))
                    pt2 = tuple(corners_img[j].astype(int))
                    cv2.line(img, pt1, pt2, color, 2, cv2.LINE_AA)
                
                # 绘制主轴箭头（从中心沿主轴方向）
                center_base = pos
                principal = np.array([
                    obj.principal_axis.x,
                    obj.principal_axis.y,
                    obj.principal_axis.z
                ])
                arrow_end_base = center_base + principal * extents[0] * 0.6
                
                center_img = self._project_points(center_base.reshape(1, 3))
                arrow_end_img = self._project_points(arrow_end_base.reshape(1, 3))
                
                if center_img is not None and arrow_end_img is not None:
                    pt_center = tuple(center_img[0].astype(int))
                    pt_arrow = tuple(arrow_end_img[0].astype(int))
                    cv2.arrowedLine(img, pt_center, pt_arrow, (0, 0, 255), 2, tipLength=0.3)
                
                # 绘制尺寸文字
                if center_img is not None:
                    text = f'{obj.class_id}: {extents[0]*100:.1f}x{extents[1]*100:.1f}x{extents[2]*100:.1f}cm'
                    pt_text = (int(center_img[0, 0]) + 10, int(center_img[0, 1]) - 10)
                    cv2.putText(img, text, pt_text, cv2.FONT_HERSHEY_SIMPLEX, 
                               0.5, (255, 255, 255), 1, cv2.LINE_AA)
                
            except Exception as e:
                self.get_logger().debug(f'绘制 pose 叠加失败: {e}')
                continue
        
        return img
    
    def _project_points(self, points_base):
        """将 base frame 的 3D 点投影到图像平面"""
        if self.T_cam_base is None or self._K is None:
            return None
        
        n_points = points_base.shape[0]
        points_cam = np.zeros((n_points, 3))
        
        for i in range(n_points):
            # base → camera
            p_base_h = np.append(points_base[i], 1.0)
            p_cam_h = self.T_cam_base @ p_base_h
            points_cam[i] = p_cam_h[:3]
        
        # 检查深度有效性
        valid = points_cam[:, 2] > 0.1
        if not np.all(valid):
            return None
        
        # 相机投影
        fx, fy = self._K[0, 0], self._K[1, 1]
        cx, cy = self._K[0, 2], self._K[1, 2]
        
        points_img = np.zeros((n_points, 2))
        points_img[:, 0] = fx * points_cam[:, 0] / points_cam[:, 2] + cx
        points_img[:, 1] = fy * points_cam[:, 1] / points_cam[:, 2] + cy
        
        return points_img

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
