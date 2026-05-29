import numpy as np
import time
from scipy.spatial.transform import Rotation
from cv_bridge import CvBridge
from geometry_msgs.msg import PoseStamped
from rclpy.node import Node
from sensor_msgs.msg import Image


class ArucoMonitor:
    def __init__(
        self,
        node: Node,
        pose_topic: str = "/aruco/pose",
        debug_topic: str = "/aruco/debug_image",
        stability_window: int = 10,
        stability_threshold: float = 0.002,
        stability_rot_threshold_deg: float = 0.5,
    ):
        self._bridge = CvBridge()
        self._latest_pose: PoseStamped | None = None
        self._latest_debug: np.ndarray | None = None
        self._latest_pose_time = 0.0
        self._latest_debug_time = 0.0
        self._pose_window: list[np.ndarray] = []
        self._T_window: list[np.ndarray] = []
        self._stability_window = stability_window
        self._stability_threshold = stability_threshold
        self._stability_rot_threshold_deg = stability_rot_threshold_deg

        self._sub_pose = node.create_subscription(
            PoseStamped, pose_topic, self._on_pose, 10
        )
        self._sub_debug = node.create_subscription(
            Image, debug_topic, self._on_debug, 10
        )

    def _on_pose(self, msg: PoseStamped):
        self._latest_pose = msg
        self._latest_pose_time = time.monotonic()
        pos = np.array([
            msg.pose.position.x,
            msg.pose.position.y,
            msg.pose.position.z,
        ])
        self._pose_window.append(pos)
        if len(self._pose_window) > self._stability_window:
            self._pose_window.pop(0)

        # 同时存储完整 4x4 变换矩阵用于多帧平均
        T = np.eye(4)
        T[:3, 3] = pos
        q = [msg.pose.orientation.x, msg.pose.orientation.y,
             msg.pose.orientation.z, msg.pose.orientation.w]
        T[:3, :3] = Rotation.from_quat(q).as_matrix()
        self._T_window.append(T)
        if len(self._T_window) > self._stability_window:
            self._T_window.pop(0)

    def _on_debug(self, msg: Image):
        self._latest_debug = self._bridge.imgmsg_to_cv2(msg, "bgr8")
        self._latest_debug_time = time.monotonic()

    def get_latest_pose(self, max_age_sec: float | None = 1.0) -> PoseStamped | None:
        if max_age_sec is not None and self.pose_age_sec > max_age_sec:
            return None
        return self._latest_pose

    def get_latest_debug_image(self) -> np.ndarray | None:
        return self._latest_debug

    @property
    def pose_age_sec(self) -> float:
        if self._latest_pose is None:
            return float("inf")
        return time.monotonic() - self._latest_pose_time

    @property
    def debug_age_sec(self) -> float:
        if self._latest_debug is None:
            return float("inf")
        return time.monotonic() - self._latest_debug_time

    @property
    def is_stable(self) -> bool:
        """位置+旋转双重稳定性检查"""
        if self.pose_age_sec > 1.0:
            return False
        window_T = list(self._T_window)
        if len(window_T) < self._stability_window:
            return False

        # 位置稳定性: peak-to-peak < threshold
        positions = np.array([T[:3, 3] for T in window_T])
        trans_spread = float(np.max(np.ptp(positions, axis=0)))
        if trans_spread >= self._stability_threshold:
            return False

        # 旋转稳定性: 所有帧相对第一帧的角度差 < threshold
        R_ref = window_T[0][:3, :3]
        for T in window_T[1:]:
            R_err = T[:3, :3] @ R_ref.T
            cos_angle = (np.trace(R_err) - 1.0) / 2.0
            cos_angle = float(np.clip(cos_angle, -1.0, 1.0))
            angle_deg = float(np.degrees(np.arccos(cos_angle)))
            if angle_deg >= self._stability_rot_threshold_deg:
                return False

        return True

    def get_averaged_pose(self, min_frames: int = 5) -> np.ndarray | None:
        """
        获取多帧平均的 ArUco 位姿（4x4 矩阵）。

        仅在稳定时返回有效值，否则返回 None。
        对位置取均值，对旋转取四元数平均。

        Returns:
            4x4 ndarray (T_cam_marker) 或 None
        """
        if not self.is_stable:
            return None
        window_T = list(self._T_window)
        if len(window_T) < min_frames:
            return None

        # 取最近 min_frames 帧
        recent = window_T[-min_frames:]

        # 位置平均
        positions = np.array([T[:3, 3] for T in recent])
        avg_pos = positions.mean(axis=0)

        # 旋转平均（四元数平均法）
        quats = np.array([Rotation.from_matrix(T[:3, :3]).as_quat() for T in recent])
        # 确保四元数符号一致（避免 q 和 -q 平均为零）
        for i in range(1, len(quats)):
            if np.dot(quats[i], quats[0]) < 0:
                quats[i] = -quats[i]
        avg_quat = quats.mean(axis=0)
        avg_quat /= np.linalg.norm(avg_quat)
        avg_R = Rotation.from_quat(avg_quat).as_matrix()

        T_avg = np.eye(4)
        T_avg[:3, :3] = avg_R
        T_avg[:3, 3] = avg_pos
        return T_avg
