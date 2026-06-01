"""Optional handle lock from /objects_with_pose + depth (phase-1 skill)."""

from __future__ import annotations

import os
import threading
import time
from typing import Callable, List, Optional, Tuple

import cv2
import numpy as np
import yaml
from cv_bridge import CvBridge
from dexbot_interfaces_mid.msg import ObjectState, ObjectStateArray
from rclpy.node import Node
from sensor_msgs.msg import CameraInfo, Image


def split_keywords(v: str) -> List[str]:
    return [s.strip().lower() for s in str(v).split(",") if s.strip()]


def default_calibration_path() -> str:
    from cuttofo_skill_common.config.paths import default_hand_eye_calibration_file

    return default_hand_eye_calibration_file()


def load_t_base_cam(filepath: str) -> np.ndarray:
    if not os.path.exists(filepath):
        raise RuntimeError(f"calibration file missing: {filepath}")
    with open(filepath, "r", encoding="utf-8") as handle:
        data = yaml.safe_load(handle)
    if not isinstance(data, dict):
        raise RuntimeError("calibration YAML must be a mapping")
    tbc = data.get("T_base_cam")
    t = None
    if isinstance(tbc, dict) and "matrix" in tbc:
        t = np.array(tbc["matrix"], dtype=float)
    elif tbc is not None:
        t = np.array(tbc, dtype=float)
    elif isinstance(data.get("calibration_result"), dict):
        cr = data["calibration_result"]
        if isinstance(cr.get("T_base_cam"), list):
            t = np.array(cr["T_base_cam"], dtype=float)
        elif "rotation_matrix" in cr and "translation_vector" in cr:
            rot = np.array(cr["rotation_matrix"], dtype=float)
            tv = np.array(cr["translation_vector"], dtype=float).reshape(3)
            if rot.shape == (3, 3):
                t = np.eye(4, dtype=float)
                t[:3, :3] = rot
                t[:3, 3] = tv
    if t is None or t.shape != (4, 4):
        raise RuntimeError("calibration YAML missing T_base_cam 4x4")
    return t


class HandlePerceptionLock:
    """Accumulate handle detections until stable, then return center in base frame."""

    def __init__(
        self,
        node: Node,
        *,
        handle_objects_topic: str,
        depth_topic: str,
        camera_info_topic: str,
        handle_class_keywords: str,
        handle_min_confidence: float,
        depth_scale: float,
        calibration_file: str,
        lock_min_samples: int,
        lock_max_std_m: float,
        multi_frame_lock: bool,
    ) -> None:
        self._node = node
        self._keywords = split_keywords(handle_class_keywords)
        self._min_conf = float(handle_min_confidence)
        self._depth_scale = float(depth_scale)
        lock_cfg = max(3, int(lock_min_samples))
        self._lock_min_n = lock_cfg if multi_frame_lock else 1
        self._lock_max_std = max(1e-4, float(lock_max_std_m))
        self._T_base_cam = load_t_base_cam(calibration_file)
        self._bridge = CvBridge()
        self._K: Optional[np.ndarray] = None
        self._depth: Optional[np.ndarray] = None
        self._samples: List[np.ndarray] = []
        self._event = threading.Event()
        self._locked: Optional[Tuple[float, float, float]] = None
        self._lock = threading.Lock()

        node.create_subscription(
            ObjectStateArray, handle_objects_topic, self._objects_cb, 10
        )
        node.create_subscription(Image, depth_topic, self._depth_cb, 10)
        node.create_subscription(CameraInfo, camera_info_topic, self._camera_info_cb, 10)
        node.get_logger().info(
            f"HandlePerceptionLock: topic={handle_objects_topic!r}, "
            f"lock_n={self._lock_min_n}, std_max={self._lock_max_std}"
        )

    def reset(self) -> None:
        with self._lock:
            self._samples.clear()
            self._locked = None
            self._event.clear()

    def wait_locked(
        self,
        timeout_sec: float,
        *,
        cancel_check: Callable[[], bool] | None = None,
    ) -> Optional[Tuple[float, float, float]]:
        self.reset()
        t0 = time.monotonic()
        while time.monotonic() - t0 < max(0.1, float(timeout_sec)):
            if cancel_check is not None and cancel_check():
                return None
            with self._lock:
                if self._locked is not None:
                    return self._locked
            if self._event.wait(timeout=0.05):
                with self._lock:
                    if self._locked is not None:
                        return self._locked
        return None

    def _camera_info_cb(self, msg: CameraInfo) -> None:
        self._K = np.array(msg.k, dtype=float).reshape(3, 3)

    def _depth_cb(self, msg: Image) -> None:
        try:
            self._depth = self._bridge.imgmsg_to_cv2(msg)
        except Exception as exc:
            self._node.get_logger().warn(f"depth decode failed: {exc}")

    def _objects_cb(self, msg: ObjectStateArray) -> None:
        if not msg.objects:
            return
        handle_obj = self._pick_object(msg.objects)
        if handle_obj is None:
            return
        p_h = self._estimate_handle_center(handle_obj)
        if p_h is None:
            return
        with self._lock:
            if self._locked is not None:
                return
            self._samples.append(p_h.copy())
            if len(self._samples) > self._lock_min_n + 8:
                self._samples = self._samples[-(self._lock_min_n + 8) :]
            if len(self._samples) < self._lock_min_n:
                return
            arr = np.stack(self._samples[-self._lock_min_n :], axis=0)
            if float(np.std(arr, axis=0).max()) > self._lock_max_std:
                self._samples.clear()
                return
            xh, yh, zh = (
                float(np.mean(arr[:, 0])),
                float(np.mean(arr[:, 1])),
                float(np.mean(arr[:, 2])),
            )
            self._samples.clear()
            self._locked = (xh, yh, zh)
            self._event.set()

    def _pick_object(self, objects: List[ObjectState]) -> Optional[ObjectState]:
        best = None
        best_score = -1.0
        for obj in objects:
            if float(obj.confidence) < self._min_conf:
                continue
            label = (obj.class_id or "").lower()
            if self._keywords and not any(k in label for k in self._keywords):
                continue
            score = float(obj.confidence)
            if score > best_score:
                best_score = score
                best = obj
        return best

    @staticmethod
    def _pose_position_base(obj: ObjectState) -> Optional[np.ndarray]:
        px = float(obj.pose.position.x)
        py = float(obj.pose.position.y)
        pz = float(obj.pose.position.z)
        if abs(px) + abs(py) + abs(pz) < 1e-5:
            return None
        return np.array([px, py, pz], dtype=np.float64)

    def _decode_mask(self, obj: ObjectState) -> Optional[np.ndarray]:
        try:
            if int(obj.mask_image.width) < 8 or int(obj.mask_image.height) < 8:
                return None
            if len(obj.mask_image.data) < 64:
                return None
            mask = self._bridge.imgmsg_to_cv2(obj.mask_image, desired_encoding="mono8")
        except Exception:
            return None
        if mask is None:
            return None
        if mask.dtype != np.uint8:
            mask = mask.astype(np.uint8)
        return mask

    def _local_depth_median(
        self, depth: np.ndarray, mask: np.ndarray, u: int, v: int, win: int = 7
    ) -> Optional[float]:
        h, w = mask.shape[:2]
        x0, x1 = max(0, u - win), min(w, u + win + 1)
        y0, y1 = max(0, v - win), min(h, v + win + 1)
        depth_roi = depth[y0:y1, x0:x1].astype(np.float32)
        mask_roi = mask[y0:y1, x0:x1] > 0
        values = depth_roi[mask_roi] * self._depth_scale / 1000.0
        values = values[(values > 0.05) & (values < 3.0)]
        if values.size < 3:
            return None
        return float(np.median(values))

    def _pixels_to_base(
        self, xs: np.ndarray, ys: np.ndarray, depths_m: np.ndarray
    ) -> Optional[np.ndarray]:
        if self._K is None:
            return None
        fx, fy = self._K[0, 0], self._K[1, 1]
        cx, cy = self._K[0, 2], self._K[1, 2]
        x_cam = (xs.astype(np.float64) - cx) * depths_m / fx
        y_cam = (ys.astype(np.float64) - cy) * depths_m / fy
        pts_cam = np.stack([x_cam, y_cam, depths_m, np.ones_like(depths_m)], axis=1)
        return (self._T_base_cam @ pts_cam.T).T[:, :3]

    def _estimate_handle_center(self, obj: ObjectState) -> Optional[np.ndarray]:
        pp = self._pose_position_base(obj)
        mask = self._decode_mask(obj)
        if mask is None:
            return pp
        ys, xs = np.where(mask > 0)
        if len(xs) < 20:
            return pp
        if self._depth is None:
            return pp
        dh, dw = int(self._depth.shape[0]), int(self._depth.shape[1])
        if dh != mask.shape[0] or dw != mask.shape[1]:
            dmap = cv2.resize(self._depth, (mask.shape[1], mask.shape[0]), interpolation=cv2.INTER_NEAREST)
        else:
            dmap = self._depth
        u, v = int(np.mean(xs)), int(np.mean(ys))
        depth_m = self._local_depth_median(dmap, mask, u, v)
        if depth_m is None:
            return pp
        pt = self._pixels_to_base(np.array([u]), np.array([v]), np.array([depth_m]))
        return None if pt is None else pt[0]
