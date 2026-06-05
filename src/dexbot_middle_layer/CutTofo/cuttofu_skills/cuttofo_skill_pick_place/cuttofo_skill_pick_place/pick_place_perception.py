"""Plate perception: detect white dinner plate via /objects_with_pose."""

from __future__ import annotations

import threading
import time
from typing import Callable, List, Optional, Tuple

import numpy as np
import rclpy
from dexbot_interfaces_mid.msg import ObjectState, ObjectStateArray
from rclpy.executors import SingleThreadedExecutor
from rclpy.node import Node

from cuttofo_skill_common.perception.relay_context import init_relay_context


def _split_keywords(v: str) -> List[str]:
    return [s.strip().lower() for s in str(v).split(",") if s.strip()]


class _PlatePerceptionRelay:
    """Dedicated spin thread subscribing to objects_with_pose."""

    def __init__(
        self,
        *,
        objects_topic: str,
        on_objects: Callable[[ObjectStateArray], None],
        logger,
    ) -> None:
        self._objects_topic = objects_topic
        self._on_objects = on_objects
        self._logger = logger
        self._stop = threading.Event()
        self._ready = threading.Event()
        self._thread = threading.Thread(
            target=self._run,
            name="pick_place_perception_relay",
            daemon=True,
        )
        self._thread.start()
        if not self._ready.wait(timeout=5.0):
            logger.warning(
                f"Plate perception relay slow to start on {objects_topic!r}"
            )

    def _run(self) -> None:
        ctx = rclpy.Context()
        node = None
        executor = None
        try:
            relay_name = f"pick_place_perception_relay_{threading.get_ident()}"
            init_relay_context(ctx, relay_name)
            node = rclpy.create_node(relay_name, context=ctx)
            node.create_subscription(
                ObjectStateArray, self._objects_topic, self._on_objects, 10
            )
            executor = SingleThreadedExecutor(context=ctx)
            executor.add_node(node)
            self._ready.set()
            while rclpy.ok(context=ctx) and not self._stop.is_set():
                executor.spin_once(timeout_sec=0.05)
        except Exception as exc:
            self._logger.error(f"Plate perception relay failed: {exc}")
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

    def shutdown(self) -> None:
        self._stop.set()
        self._thread.join(timeout=2.0)


class PlatePerceptionLock:
    """Accumulate plate detections until stable, return centre in base frame."""

    def __init__(
        self,
        node: Node,
        *,
        objects_topic: str,
        class_keywords: str,
        min_confidence: float,
        lock_min_samples: int = 3,
        lock_max_std_m: float = 0.01,
    ) -> None:
        self._node = node
        self._objects_topic = objects_topic
        self._keywords = _split_keywords(class_keywords)
        self._min_conf = float(min_confidence)
        self._lock_min_n = max(1, int(lock_min_samples))
        self._lock_max_std = max(1e-4, float(lock_max_std_m))

        self._samples: List[np.ndarray] = []
        self._event = threading.Event()
        self._locked: Optional[Tuple[float, float, float]] = None
        self._lock = threading.Lock()

        self._diag_lock = threading.Lock()
        self._msgs_total = 0
        self._msgs_nonempty = 0
        self._msgs_matched = 0
        self._msgs_invalid_pose = 0
        self._last_class_ids: List[str] = []

        self._relay: _PlatePerceptionRelay | None = _PlatePerceptionRelay(
            objects_topic=objects_topic,
            on_objects=self._objects_cb,
            logger=node.get_logger(),
        )
        node.get_logger().info(
            f"PlatePerceptionLock: topic={objects_topic!r} "
            f"keywords={self._keywords} lock_n={self._lock_min_n}"
        )

    def shutdown(self) -> None:
        if self._relay is not None:
            self._relay.shutdown()
            self._relay = None

    def diagnostics_summary(self) -> str:
        with self._lock:
            sample_n = len(self._samples)
        with self._diag_lock:
            ids = ",".join(self._last_class_ids[:5]) or "none"
            return (
                f"msgs={self._msgs_total} nonempty={self._msgs_nonempty} "
                f"matched={self._msgs_matched} invalid_pose={self._msgs_invalid_pose} "
                f"samples={sample_n}/{self._lock_min_n} "
                f"recent_class_id=[{ids}]"
            )

    def reset(self) -> None:
        with self._lock:
            self._samples.clear()
            self._locked = None
        with self._diag_lock:
            self._msgs_total = 0
            self._msgs_nonempty = 0
            self._msgs_matched = 0
            self._msgs_invalid_pose = 0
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
            f"Waiting for plate lock on {self._objects_topic} ({timeout_sec:.1f}s), "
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
                        f"Plate locked at ({xyz[0]:.4f}, {xyz[1]:.4f}, {xyz[2]:.4f})"
                    )
                    return xyz
            self._event.wait(timeout=0.05)
        self._node.get_logger().warn(
            f"Plate lock timeout: {self.diagnostics_summary()}"
        )
        return None

    def _objects_cb(self, msg: ObjectStateArray) -> None:
        with self._diag_lock:
            self._msgs_total += 1
            first = self._msgs_total == 1
            if msg.objects:
                self._msgs_nonempty += 1
                self._last_class_ids = [str(o.class_id) for o in msg.objects[:8]]

        if first:
            n = len(msg.objects)
            self._node.get_logger().info(
                f"First objects_with_pose message ({n} object(s)) for plate lock"
            )

        if not msg.objects:
            return

        plate_obj = self._pick_object(msg.objects)
        if plate_obj is None:
            return

        with self._diag_lock:
            self._msgs_matched += 1

        p = self._pose_position(plate_obj)
        if p is None:
            with self._diag_lock:
                self._msgs_invalid_pose += 1
            return

        with self._lock:
            if self._locked is not None:
                return
            self._samples.append(p.copy())
            if len(self._samples) > self._lock_min_n + 8:
                self._samples = self._samples[-(self._lock_min_n + 8):]
            if len(self._samples) < self._lock_min_n:
                return
            arr = np.stack(self._samples[-self._lock_min_n:], axis=0)
            if float(np.std(arr, axis=0).max()) > self._lock_max_std:
                self._samples.clear()
                return
            x, y, z = (
                float(np.mean(arr[:, 0])),
                float(np.mean(arr[:, 1])),
                float(np.mean(arr[:, 2])),
            )
            self._samples.clear()
            self._locked = (x, y, z)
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
    def _pose_position(obj: ObjectState) -> Optional[np.ndarray]:
        px = float(obj.pose.position.x)
        py = float(obj.pose.position.y)
        pz = float(obj.pose.position.z)
        if abs(px) + abs(py) + abs(pz) < 1e-5:
            return None
        return np.array([px, py, pz], dtype=np.float64)
