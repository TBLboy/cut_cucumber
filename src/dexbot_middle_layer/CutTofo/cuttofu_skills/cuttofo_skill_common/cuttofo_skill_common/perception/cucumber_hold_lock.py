"""Lightweight cucumber lock from objects_with_pose (center + length → hold point)."""

from __future__ import annotations

import copy
import threading
import time
from typing import Callable, List, Optional, Tuple

import numpy as np
import rclpy
from dexbot_interfaces_mid.msg import ObjectState, ObjectStateArray
from rclpy.executors import SingleThreadedExecutor
from rclpy.node import Node

from cuttofo_skill_common.perception.relay_context import init_relay_context
from cuttofo_skill_common.perception.topics import OBJECTS_WITH_POSE_TOPIC


def split_keywords(raw: str) -> List[str]:
    return [s.strip().lower() for s in str(raw or "").split(",") if s.strip()]


def compute_hold_point_right_base(
    obj: ObjectState,
    *,
    hold_along_axis_fraction: float,
    press_down_m: float,
) -> Optional[np.ndarray]:
    """Base-frame hold point: OBB center + offset along principal axis from 3D length."""
    px = float(obj.pose.position.x)
    py = float(obj.pose.position.y)
    pz = float(obj.pose.position.z)
    if not all(np.isfinite(v) for v in (px, py, pz)):
        return None
    if abs(px) + abs(py) + abs(pz) < 1e-5:
        return None

    center = np.array([px, py, pz], dtype=np.float64)
    axis = np.array(
        [
            float(obj.principal_axis.x),
            float(obj.principal_axis.y),
            float(obj.principal_axis.z),
        ],
        dtype=np.float64,
    )
    norm = float(np.linalg.norm(axis))
    if norm < 1e-6:
        axis = np.array([1.0, 0.0, 0.0], dtype=np.float64)
    else:
        axis = axis / norm
    if axis[0] < 0.0:
        axis = -axis

    gf = list(obj.geometric_features)
    if len(gf) >= 8:
        extents = np.array([float(gf[5]), float(gf[6]), float(gf[7])], dtype=np.float64)
        length_m = float(np.max(extents))
    else:
        length_m = 0.12

    length_m = max(length_m, 0.02)
    along = float(hold_along_axis_fraction) * (length_m * 0.5)
    point = center + axis * along
    if float(press_down_m) != 0.0:
        point[1] = float(point[1]) - float(press_down_m)
    return point


class _ObjectsTopicRelay:
    """Subscribe on a dedicated spin thread (action execute blocks the main executor)."""

    def __init__(self, topic: str, callback: Callable[[ObjectStateArray], None], logger) -> None:
        self._topic = topic
        self._callback = callback
        self._logger = logger
        self._stop = threading.Event()
        self._ready = threading.Event()
        self._thread = threading.Thread(
            target=self._run,
            name="cucumber_hold_objects_relay",
            daemon=True,
        )
        self._thread.start()
        if not self._ready.wait(timeout=5.0):
            logger.warning(
                f"objects_with_pose relay slow to start on {topic!r} "
                "(vision may be down or wrong ROS_DOMAIN_ID)"
            )

    def _run(self) -> None:
        ctx = rclpy.Context()
        node = None
        executor = None
        try:
            relay_name = f"cucumber_hold_objects_relay_{threading.get_ident()}"
            init_relay_context(ctx, relay_name)
            node = rclpy.create_node(relay_name, context=ctx)
            node.create_subscription(
                ObjectStateArray, self._topic, self._on_msg, 10
            )
            executor = SingleThreadedExecutor(context=ctx)
            executor.add_node(node)
            self._ready.set()
            while rclpy.ok(context=ctx) and not self._stop.is_set():
                executor.spin_once(timeout_sec=0.05)
        except Exception as exc:
            self._logger.error(f"objects_with_pose relay failed: {exc}")
        finally:
            if executor is not None:
                try:
                    executor.shutdown()
                except Exception:
                    pass
            if node is not None:
                try:
                    node.destroy_node()
                except Exception:
                    pass
            try:
                if rclpy.ok(context=ctx):
                    rclpy.shutdown(context=ctx)
            except Exception:
                pass

    def _on_msg(self, msg: ObjectStateArray) -> None:
        self._callback(msg)

    def shutdown(self) -> None:
        self._stop.set()
        self._thread.join(timeout=2.0)


class CucumberHoldLock:
    """Stable multi-frame lock; returns hold point in right-arm base frame."""

    def __init__(
        self,
        node: Node,
        *,
        objects_topic: str = OBJECTS_WITH_POSE_TOPIC,
        class_keywords: str = "cucumber",
        min_confidence: float = 0.25,
        lock_min_samples: int = 6,
        lock_max_std_m: float = 0.01,
        hold_along_axis_fraction: float = 0.0,
        press_down_m: float = 0.0,
        callback_group=None,  # noqa: ARG002 — kept for API compat; relay uses own thread
    ) -> None:
        self._node = node
        self._objects_topic = objects_topic
        self._keywords = split_keywords(class_keywords)
        self._min_conf = float(min_confidence)
        self._lock_min_n = max(1, int(lock_min_samples))
        self._lock_max_std = max(1e-4, float(lock_max_std_m))
        self._hold_fraction = float(hold_along_axis_fraction)
        self._press_down_m = float(press_down_m)
        self._samples: List[np.ndarray] = []
        self._locked: Optional[Tuple[float, float, float]] = None
        self._locked_object: Optional[ObjectState] = None
        self._event = threading.Event()
        self._lock = threading.Lock()
        self._diag_lock = threading.Lock()
        self._msgs_total = 0
        self._msgs_nonempty = 0
        self._msgs_matched = 0
        self._msgs_invalid_pose = 0
        self._std_rejects = 0
        self._last_class_ids: List[str] = []
        self._relay = _ObjectsTopicRelay(
            objects_topic, self._objects_cb, node.get_logger()
        )
        node.get_logger().info(
            f"CucumberHoldLock: topic={objects_topic!r} lock_n={self._lock_min_n} "
            f"std_max={self._lock_max_std:.4f} axis_frac={self._hold_fraction} "
            "(dedicated relay thread)"
        )

    def shutdown(self) -> None:
        if self._relay is not None:
            self._relay.shutdown()
            self._relay = None

    def configure(
        self,
        *,
        hold_along_axis_fraction: float | None = None,
        press_down_m: float | None = None,
    ) -> None:
        if hold_along_axis_fraction is not None:
            self._hold_fraction = float(hold_along_axis_fraction)
        if press_down_m is not None:
            self._press_down_m = float(press_down_m)

    def diagnostics_summary(self) -> str:
        with self._diag_lock:
            ids = ",".join(self._last_class_ids[:5]) or "none"
            return (
                f"msgs={self._msgs_total} nonempty={self._msgs_nonempty} "
                f"matched={self._msgs_matched} invalid_pose={self._msgs_invalid_pose} "
                f"std_rejects={self._std_rejects} recent_class_id=[{ids}]"
            )

    def locked_object(self) -> Optional[ObjectState]:
        with self._lock:
            return copy.deepcopy(self._locked_object) if self._locked_object is not None else None

    def reset(self) -> None:
        with self._lock:
            self._samples.clear()
            self._locked = None
            self._locked_object = None
        with self._diag_lock:
            self._msgs_total = 0
            self._msgs_nonempty = 0
            self._msgs_matched = 0
            self._msgs_invalid_pose = 0
            self._std_rejects = 0
            self._last_class_ids = []
        self._event.clear()

    def wait_locked(
        self,
        timeout_sec: float,
        *,
        cancel_check: Callable[[], bool] | None = None,
    ) -> Optional[Tuple[float, float, float]]:
        self.reset()
        try:
            pub_count = self._node.count_publishers(self._objects_topic)
        except Exception:
            pub_count = -1
        self._node.get_logger().info(
            f"Waiting for cucumber lock on {self._objects_topic} ({timeout_sec:.1f}s), "
            f"publishers={pub_count} …"
        )
        t0 = time.monotonic()
        while time.monotonic() - t0 < max(0.1, float(timeout_sec)):
            if cancel_check is not None and cancel_check():
                return None
            with self._lock:
                if self._locked is not None:
                    xyz = self._locked
                    self._node.get_logger().info(
                        f"Cucumber locked at ({xyz[0]:.4f}, {xyz[1]:.4f}, {xyz[2]:.4f})"
                    )
                    return xyz
            if self._event.wait(timeout=0.05):
                with self._lock:
                    if self._locked is not None:
                        xyz = self._locked
                        self._node.get_logger().info(
                            f"Cucumber locked at ({xyz[0]:.4f}, {xyz[1]:.4f}, {xyz[2]:.4f})"
                        )
                        return xyz
        self._node.get_logger().warn(
            f"Cucumber lock timeout: {self.diagnostics_summary()}"
        )
        if pub_count == 0:
            self._node.get_logger().warn(
                f"No publisher on {self._objects_topic!r}; start cuttofu_vision and "
                "ensure ROS_DOMAIN_ID matches this node."
            )
        return None

    def _objects_cb(self, msg: ObjectStateArray) -> None:
        with self._diag_lock:
            self._msgs_total += 1
            first = self._msgs_total == 1
            if msg.objects:
                self._msgs_nonempty += 1
                self._last_class_ids = [
                    str(o.class_id) for o in msg.objects[:8]
                ]

        if first:
            n = len(msg.objects)
            self._node.get_logger().info(
                f"First objects_with_pose message ({n} object(s))"
            )

        if not msg.objects:
            return
        obj = self._pick_object(msg.objects)
        if obj is None:
            return
        with self._diag_lock:
            self._msgs_matched += 1

        pt = compute_hold_point_right_base(
            obj,
            hold_along_axis_fraction=self._hold_fraction,
            press_down_m=self._press_down_m,
        )
        if pt is None:
            with self._diag_lock:
                self._msgs_invalid_pose += 1
            return

        with self._lock:
            if self._locked is not None:
                return
            self._samples.append(pt.copy())
            if len(self._samples) > self._lock_min_n + 8:
                self._samples = self._samples[-(self._lock_min_n + 8) :]
            if len(self._samples) < self._lock_min_n:
                return
            arr = np.stack(self._samples[-self._lock_min_n :], axis=0)
            if float(np.std(arr, axis=0).max()) > self._lock_max_std:
                self._samples.clear()
                with self._diag_lock:
                    self._std_rejects += 1
                return
            locked = (
                float(np.mean(arr[:, 0])),
                float(np.mean(arr[:, 1])),
                float(np.mean(arr[:, 2])),
            )
            self._samples.clear()
            self._locked = locked
            self._locked_object = copy.deepcopy(obj)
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
