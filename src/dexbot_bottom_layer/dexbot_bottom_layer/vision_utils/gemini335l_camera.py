"""
Gemini 335L Camera Driver — pyorbbecsdk 实现
=============================================

通过 pyorbbecsdk 接入 Orbbec Gemini 335L RGB-D 相机。
若 pyorbbecsdk 不可用，自动 fallback 到合成数据模式以便离线开发。

接口：
- __init__(width, height, fps): 初始化相机
- start(): 开始采集
- stop(): 停止采集
- get_frames(): 获取 BGR 彩色图 + uint16 深度图 + depth_scale
- get_intrinsics(): 获取相机内参
- get_color_intrinsics(): get_intrinsics 的别名
- get_distortion_coeffs(): 获取畸变系数

Author: Dexrob Team
Date: 2026-02
"""

import numpy as np
import logging

logger = logging.getLogger(__name__)

# 尝试导入 pyorbbecsdk，不可用时 fallback 到合成数据
_HAS_ORBBECSDK = False
try:
    from pyorbbecsdk import (
        Pipeline,
        Config,
        OBSensorType,
        OBFormat,
        OBAlignMode,
    )
    _HAS_ORBBECSDK = True
except ImportError:
    logger.warning(
        '[Gemini335LCamera] pyorbbecsdk 未安装，将使用合成数据模式。'
        '如需接入真实相机，请安装 pyorbbecsdk。'
        '访问官网https://github.com/orbbec/pyorbbecsdk'
    )

class Gemini335LCamera:
    """
    Orbbec Gemini 335L RGB-D 相机驱动。

    优先使用 pyorbbecsdk 采集真实数据；若 SDK 不可用则 fallback 到合成数据模式。
    """

    def __init__(self, width=1280, height=720, fps=30,
                 fx=611.4276123, fy=611.64050293,
                 cx=643.17028809, cy=359.8208313):
        self.width = width
        self.height = height
        self.fps = fps
        self.is_running = False

        # SDK 对象，start() 时初始化
        self._pipeline = None
        self._config = None
        self._use_real_camera = _HAS_ORBBECSDK

        # 缓存内参 / 畸变，start() 后从 SDK 读取
        self._intrinsics = None
        self._distortion = None

        # fallback 用的内参（默认为 Gemini 335L 实测值）
        self._mock_fx = fx
        self._mock_fy = fy
        self._mock_cx = cx
        self._mock_cy = cy

        if not self._use_real_camera:
            logger.warning(
                '[Gemini335LCamera] 合成数据模式：返回测试图案，非真实相机数据。'
            )

    # ------------------------------------------------------------------
    # 生命周期
    # ------------------------------------------------------------------

    def start(self):
        """开始采集。"""
        if self._use_real_camera:
            self._start_real()
        else:
            logger.info(
                f'[Gemini335LCamera][合成] 启动相机: {self.width}x{self.height} @ {self.fps}fps'
            )
            self.is_running = True

    def stop(self):
        """停止采集。"""
        if self._use_real_camera and self._pipeline is not None:
            try:
                self._pipeline.stop()
                logger.info('[Gemini335LCamera] 相机已停止')
            except Exception as e:
                logger.error(f'[Gemini335LCamera] 停止相机时出错: {e}')
            finally:
                self._pipeline = None
        else:
            logger.info('[Gemini335LCamera][合成] 相机已停止')
        self.is_running = False

    # ------------------------------------------------------------------
    # 帧获取
    # ------------------------------------------------------------------

    def get_frames(self):
        """
        获取当前帧。

        Returns:
            tuple: (color_image, depth_image, depth_scale)
                - color_image: np.ndarray BGR (H, W, 3) uint8
                - depth_image: np.ndarray (H, W) uint16，单位 mm
                - depth_scale: float（1.0 表示单位为 mm）
            获取失败时返回 (None, None, 1.0)。
        """
        if not self.is_running:
            logger.warning('[Gemini335LCamera] 相机未启动，无法获取帧')
            return None, None, 1.0

        if self._use_real_camera:
            return self._get_frames_real()
        else:
            return self._get_frames_synthetic()

    # ------------------------------------------------------------------
    # 内参 / 畸变
    # ------------------------------------------------------------------

    def get_intrinsics(self):
        """
        获取相机内参。

        Returns:
            dict: 包含 fx, fy, cx, cy, width, height
        """
        if self._intrinsics is not None:
            return self._intrinsics

        # 未缓存时返回 mock 值（SDK 模式下 start() 会填充缓存）
        return {
            'fx': self._mock_fx,
            'fy': self._mock_fy,
            'cx': self._mock_cx,
            'cy': self._mock_cy,
            'width': self.width,
            'height': self.height,
        }

    def get_color_intrinsics(self):
        """get_intrinsics 的别名。"""
        return self.get_intrinsics()

    def get_distortion_coeffs(self):
        """
        获取畸变系数。

        Returns:
            np.ndarray: [k1, k2, p1, p2, k3]
        """
        if self._distortion is not None:
            return self._distortion
        return np.zeros(5, dtype=np.float64)

    # ------------------------------------------------------------------
    # 真实相机实现
    # ------------------------------------------------------------------

    def _start_real(self):
        """通过 pyorbbecsdk 初始化并启动相机。"""
        try:
            self._pipeline = Pipeline()
            self._config = Config()

            # 配置彩色流（MJPG 格式，兼容性最好，后续解码为 BGR）
            color_profiles = self._pipeline.get_stream_profile_list(OBSensorType.COLOR_SENSOR)
            try:
                color_profile = color_profiles.get_video_stream_profile(
                    self.width, self.height, OBFormat.MJPG, self.fps
                )
            except Exception:
                color_profile = color_profiles.get_default_video_stream_profile()
                logger.info('[Gemini335LCamera] 彩色流使用默认 profile')
            self._config.enable_stream(color_profile)

            # 配置深度流（Y16 = uint16 原始深度）
            depth_profiles = self._pipeline.get_stream_profile_list(OBSensorType.DEPTH_SENSOR)
            try:
                depth_profile = depth_profiles.get_video_stream_profile(
                    self.width, self.height, OBFormat.Y16, self.fps
                )
            except Exception:
                depth_profile = depth_profiles.get_default_video_stream_profile()
                logger.info('[Gemini335LCamera] 深度流使用默认 profile')
            self._config.enable_stream(depth_profile)

            # 禁用帧同步：color sensor 预热较慢，同步模式下会丢失 color 帧
            self._pipeline.disable_frame_sync()
            self._pipeline.start(self._config)

            # 预热：等待 color 和 depth 都出流（color 需要约 10 帧预热）
            logger.info('[Gemini335LCamera] 等待 color sensor 预热...')
            for i in range(30):
                frames = self._pipeline.wait_for_frames(1000)
                if frames is None:
                    continue
                if frames.get_color_frame() is not None and frames.get_depth_frame() is not None:
                    logger.info(f'[Gemini335LCamera] 预热完成（第 {i+1} 帧）')
                    break
            else:
                logger.warning('[Gemini335LCamera] 预热超时，color 可能不可用')

            self.is_running = True

            # 缓存内参和畸变
            self._cache_camera_params()

            logger.info(
                f'[Gemini335LCamera] 真实相机已启动: {self.width}x{self.height} @ {self.fps}fps'
            )

        except Exception as e:
            logger.error(f'[Gemini335LCamera] 启动真实相机失败: {e}')
            logger.warning('[Gemini335LCamera] 降级到合成数据模式')
            self._use_real_camera = False
            self._pipeline = None
            self._config = None
            self._intrinsics = None
            self._distortion = None
            self.is_running = True

    def _cache_camera_params(self):
        """从 SDK 读取并缓存内参和畸变系数。"""
        try:
            camera_param = self._pipeline.get_camera_param()

            rgb_intr = camera_param.rgb_intrinsic
            self._intrinsics = {
                'fx': float(rgb_intr.fx),
                'fy': float(rgb_intr.fy),
                'cx': float(rgb_intr.cx),
                'cy': float(rgb_intr.cy),
                'width': self.width,
                'height': self.height,
            }

            rgb_dist = camera_param.rgb_distortion
            self._distortion = np.array(
                [rgb_dist.k1, rgb_dist.k2, rgb_dist.p1, rgb_dist.p2, rgb_dist.k3],
                dtype=np.float64,
            )

            logger.info(
                f'[Gemini335LCamera] 内参: fx={self._intrinsics["fx"]:.1f}, '
                f'fy={self._intrinsics["fy"]:.1f}, '
                f'cx={self._intrinsics["cx"]:.1f}, cy={self._intrinsics["cy"]:.1f}'
            )
        except Exception as e:
            logger.error(f'[Gemini335LCamera] 读取相机参数失败: {e}')

    def _get_frames_real(self):
        """从真实相机获取帧。"""
        import cv2
        try:
            frameset = self._pipeline.wait_for_frames(100)
            if frameset is None:
                return None, None, 1.0

            # 彩色帧
            color_frame = frameset.get_color_frame()
            if color_frame is None:
                return None, None, 1.0

            # 深度帧
            depth_frame = frameset.get_depth_frame()
            if depth_frame is None:
                return None, None, 1.0

            # 彩色：MJPG 需要解码
            color_data = np.asarray(color_frame.get_data())
            fmt = color_frame.get_format()
            if fmt == OBFormat.MJPG:
                color_bgr = cv2.imdecode(color_data, cv2.IMREAD_COLOR)
                if color_bgr is None:
                    return None, None, 1.0
            elif fmt == OBFormat.RGB:
                color_bgr = color_data.reshape(
                    color_frame.get_height(), color_frame.get_width(), 3
                )[:, :, ::-1].copy()
            elif fmt == OBFormat.BGR:
                color_bgr = color_data.reshape(
                    color_frame.get_height(), color_frame.get_width(), 3
                ).copy()
            else:
                # 其他格式尝试直接 reshape
                color_bgr = color_data.reshape(
                    color_frame.get_height(), color_frame.get_width(), 3
                ).copy()

            # 深度：uint8 flat → uint16 reshape
            depth_raw = np.asarray(depth_frame.get_data())
            depth_data = depth_raw.view(np.uint16).reshape(
                depth_frame.get_height(), depth_frame.get_width()
            )

            depth_scale = 1.0  # Gemini 335L 深度单位为 mm

            return color_bgr, depth_data, depth_scale

        except Exception as e:
            logger.error(f'[Gemini335LCamera] 获取帧失败: {e}')
            return None, None, 1.0

    # ------------------------------------------------------------------
    # 合成数据 fallback
    # ------------------------------------------------------------------

    def _get_frames_synthetic(self):
        """生成合成测试数据（离线开发用）。"""
        # 彩色：渐变图案 (BGR)
        color_image = np.zeros((self.height, self.width, 3), dtype=np.uint8)
        color_image[:, :, 0] = np.linspace(0, 255, self.width, dtype=np.uint8)       # B 通道水平渐变
        color_image[:, :, 1] = np.linspace(0, 255, self.height, dtype=np.uint8).reshape(-1, 1)  # G 通道垂直渐变
        color_image[:, :, 2] = 128  # R 通道固定

        # 深度：500mm 基底 + 随机噪声
        depth_base = np.ones((self.height, self.width), dtype=np.int32) * 500
        depth_noise = np.random.randint(-10, 10, (self.height, self.width), dtype=np.int32)
        depth_image = (depth_base + depth_noise).astype(np.uint16)

        return color_image, depth_image, 1.0

    # ------------------------------------------------------------------
    # 析构
    # ------------------------------------------------------------------

    def __del__(self):
        """释放资源。"""
        if self.is_running:
            self.stop()
