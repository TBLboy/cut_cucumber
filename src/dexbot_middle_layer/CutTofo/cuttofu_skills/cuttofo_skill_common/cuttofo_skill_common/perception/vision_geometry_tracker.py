"""Sliding-window tofu geometry from dedicated or generic objects_with_pose topics."""

from __future__ import annotations

import threading
import time
from collections import deque
from typing import Callable, Optional

import numpy as np
import rclpy
from dexbot_interfaces_mid.msg import ObjectStateArray
from geometry_msgs.msg import Point, Vector3
from rclpy.executors import SingleThreadedExecutor
from rclpy.node import Node
from cuttofo_skill_common.config.loader import (
    get_arm_config,
    mirror_corners,
    mirror_pos,
    mirror_quat,
)
from cuttofo_skill_common.geometry.tofu_geometry import (
    compute_edge_dir,
    compute_tcp_target_from_corners,
    extract_top_corners,
    reconstruct_corners,
)
from cuttofo_skill_common.perception.prepare_vision_state import PrepareVisionState
from cuttofo_skill_common.perception.relay_context import init_relay_context
from cuttofo_skill_common.perception.topics import (
    OBJECTS_WITH_POSE_TOPIC,
    SHARED_CUCUMBER_GEOMETRY_TOPIC,
    TOFU_OBJECTS_WITH_POSE_TOPIC,
)


def _length_m_from_geometric_features(gf: list, *, default: float = 0.12) -> float:
    if len(gf) >= 8:
        length_m = float(max(float(gf[5]), float(gf[6]), float(gf[7])))
    else:
        length_m = float(default)
    return max(0.02, length_m)


def _principal_axis_from_object(obj) -> np.ndarray:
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
    return axis


def _extract_top_corners_from_features(
    gf: list[float], pos_geom: np.ndarray, quat_geom: np.ndarray, extents: np.ndarray
) -> np.ndarray:
    if len(gf) >= 22:
        return np.array(gf[10:22], dtype=float).reshape(4, 3)
    if len(gf) >= 20:
        return np.array(gf[8:20], dtype=float).reshape(4, 3)
    corners_8 = reconstruct_corners(pos_geom, quat_geom, extents)
    return extract_top_corners(corners_8)


def _extract_tcp_target_from_features(gf: list[float]) -> np.ndarray | None:
    if len(gf) >= 25:
        return np.array(gf[22:25], dtype=float)
    return None


def _extract_edge_dir_from_features(gf: list[float]) -> np.ndarray | None:
    if len(gf) >= 28:
        return np.array(gf[25:28], dtype=float)
    return None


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
            name="vision_geometry_objects_relay",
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
            relay_name = f"vision_geometry_relay_{threading.get_ident()}"
            init_relay_context(ctx, relay_name)
            node = rclpy.create_node(relay_name, context=ctx)
            node.create_subscription(ObjectStateArray, self._topic, self._on_msg, 10)
            executor = SingleThreadedExecutor(context=ctx)
            executor.add_node(node)
            self._ready.set()
            while rclpy.ok(context=ctx) and not self._stop.is_set():
                executor.spin_once(timeout_sec=0.05)
        except Exception as exc:
            self._logger.error(f"vision geometry relay failed: {exc}")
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


class VisionGeometryTracker:
    """On-demand tracker: call ``begin_wait()`` then ``wait_valid()`` during prepare action."""

    def __init__(
        self,
        node: Node,
        *,
        class_filter: str = "tofu",
        objects_topic: str = TOFU_OBJECTS_WITH_POSE_TOPIC,
        fallback_objects_topic: str | None = OBJECTS_WITH_POSE_TOPIC,
        offset_a: float = 0.03,
        vertical_offset: float = 0.03,
        offset_x: float = 0.0,
        buffer_size: int = 30,
        jump_threshold: float = 0.05,
        min_buffer_frames: int = 5,
        arm_side: str | None = None,
    ) -> None:
        self._node = node
        self._objects_topic = objects_topic
        self._fallback_objects_topic = (
            str(fallback_objects_topic).strip() if fallback_objects_topic else ""
        )
        self._class_filter = str(class_filter).strip()
        self._offset_a = float(offset_a)
        self._vertical_offset = float(vertical_offset)
        self._offset_x = float(offset_x)
        self._buffer_size = max(3, int(buffer_size))
        self._jump_threshold = float(jump_threshold)
        self._min_buffer_frames = max(1, int(min_buffer_frames))
        arm_cfg = get_arm_config(arm_side)
        self._arm_side = arm_cfg["side"]
        self._buffer: deque[np.ndarray] = deque(maxlen=self._buffer_size)
        self._consecutive_discards = 0
        self._lock = threading.Lock()
        self._diag_lock = threading.Lock()
        self._waiting = False
        self._latest: Optional[PrepareVisionState] = None
        self._event = threading.Event()
        self._msgs_total = 0
        self._msgs_nonempty = 0
        self._msgs_matched = 0
        self._msgs_short_features = 0
        self._last_class_ids: list[str] = []
        self._relay = _ObjectsTopicRelay(
            objects_topic, self._on_objects, node.get_logger()
        )
        self._fallback_relay = None
        if self._fallback_objects_topic and self._fallback_objects_topic != self._objects_topic:
            self._fallback_relay = _ObjectsTopicRelay(
                self._fallback_objects_topic,
                self._on_objects,
                node.get_logger(),
            )
        self._shared_lock = threading.Lock()
        self._shared_latest: Optional[PrepareVisionState] = None
        self._shared_ts: float = 0.0
        self._shared_relay = _ObjectsTopicRelay(
            SHARED_CUCUMBER_GEOMETRY_TOPIC,
            self._on_shared_objects,
            node.get_logger(),
        )
        fallback_desc = self._fallback_objects_topic or "none"
        node.get_logger().info(
            f"VisionGeometryTracker: topic={objects_topic!r} fallback={fallback_desc!r} "
            f"class={self._class_filter!r} arm={self._arm_side} buffer={self._buffer_size} "
            f"min_frames={self._min_buffer_frames} (dedicated relay thread)"
        )

    def shutdown(self) -> None:
        if self._relay is not None:
            self._relay.shutdown()
            self._relay = None
        if self._fallback_relay is not None:
            self._fallback_relay.shutdown()
            self._fallback_relay = None
        if self._shared_relay is not None:
            self._shared_relay.shutdown()
            self._shared_relay = None

    def _try_shared_geometry(self, max_age_s: float) -> Optional[PrepareVisionState]:
        with self._shared_lock:
            state = self._shared_latest
            age = time.monotonic() - self._shared_ts
            if state is None or not state.is_valid:
                return None
            if age > max(0.1, float(max_age_s)):
                return None
        self._node.get_logger().info(
            f"Using shared hold geometry (age={age:.1f}s) tcp=({state.tcp_target.x:.4f}, "
            f"{state.tcp_target.y:.4f}, {state.tcp_target.z:.4f})"
        )
        return state

    def _on_shared_objects(self, msg: ObjectStateArray) -> None:
        if not msg.objects:
            return
        target = msg.objects[0]
        state = self._build_prepare_state_from_object(target)
        if state is None:
            return
        with self._shared_lock:
            self._shared_latest = state
            self._shared_ts = time.monotonic()

    def _build_prepare_state_from_object(self, target) -> Optional[PrepareVisionState]:
        pos = np.array(
            [
                target.pose.position.x,
                target.pose.position.y,
                target.pose.position.z,
            ],
            dtype=float,
        )
        quat = np.array(
            [
                target.pose.orientation.x,
                target.pose.orientation.y,
                target.pose.orientation.z,
                target.pose.orientation.w,
            ],
            dtype=float,
        )
        gf = list(target.geometric_features)
        if len(gf) < 8:
            return None
        extents = (
            np.array([gf[7], gf[8], gf[9]], dtype=float)
            if len(gf) >= 10
            else np.array([gf[5], gf[6], gf[7]], dtype=float)
        )

        is_left = self._arm_side == "left"
        if is_left:
            pos_geom = mirror_pos(pos)
            quat_geom = mirror_quat(quat)
        else:
            pos_geom = pos
            quat_geom = quat

        top_corners = _extract_top_corners_from_features(gf, pos_geom, quat_geom, extents)
        if is_left:
            top_corners = mirror_corners(top_corners)
        top_corners = extract_top_corners(top_corners)
        avg_corners = top_corners

        tcp_target = _extract_tcp_target_from_features(gf)
        edge_dir = _extract_edge_dir_from_features(gf)
        if tcp_target is None:
            tcp_target = compute_tcp_target_from_corners(
                avg_corners,
                offset_a=self._offset_a,
                vertical_offset=self._vertical_offset,
                offset_x=self._offset_x,
            )
        if edge_dir is None:
            edge_dir = compute_edge_dir(avg_corners)

        if is_left:
            tcp_target = mirror_pos(tcp_target)
            edge_dir = mirror_pos(edge_dir)
            if len(gf) < 22:
                avg_corners = mirror_corners(avg_corners)

        state = PrepareVisionState()
        state.top_corners = [self._make_point(c) for c in avg_corners]
        state.edge_dir = self._make_vector3(edge_dir)
        state.tcp_target = self._make_point(tcp_target)
        state.principal_axis = self._make_vector3(_principal_axis_from_object(target))
        state.length_m = float(_length_m_from_geometric_features(gf))
        state.is_valid = True
        return state

    def configure(
        self,
        *,
        class_filter: str | None = None,
        offset_a: float | None = None,
        vertical_offset: float | None = None,
        offset_x: float | None = None,
        min_buffer_frames: int | None = None,
    ) -> None:
        if class_filter is not None:
            self._class_filter = str(class_filter).strip()
        if offset_a is not None:
            self._offset_a = float(offset_a)
        if vertical_offset is not None:
            self._vertical_offset = float(vertical_offset)
        if offset_x is not None:
            self._offset_x = float(offset_x)
        if min_buffer_frames is not None:
            self._min_buffer_frames = max(1, int(min_buffer_frames))

    def diagnostics_summary(self) -> str:
        with self._diag_lock:
            ids = ",".join(self._last_class_ids[:5]) or "none"
            return (
                f"class_filter={self._class_filter!r} msgs={self._msgs_total} "
                f"nonempty={self._msgs_nonempty} matched={self._msgs_matched} "
                f"short_features={self._msgs_short_features} "
                f"buffer={len(self._buffer)}/{self._min_buffer_frames} "
                f"recent_class_id=[{ids}]"
            )

    def begin_wait(self) -> None:
        with self._lock:
            self._buffer.clear()
            self._consecutive_discards = 0
            self._latest = None
            self._waiting = True
        with self._diag_lock:
            self._msgs_total = 0
            self._msgs_nonempty = 0
            self._msgs_matched = 0
            self._msgs_short_features = 0
            self._last_class_ids = []
        self._event.clear()

    def wait_valid(
        self,
        timeout_s: float,
        *,
        cancel_check: Callable[[], bool] | None = None,
        prefer_shared_hold_geometry: bool = False,
        shared_max_age_s: float = 120.0,
    ) -> Optional[PrepareVisionState]:
        if prefer_shared_hold_geometry:
            shared = self._try_shared_geometry(shared_max_age_s)
            if shared is not None:
                return shared

        self.begin_wait()
        try:
            pub_count = self._node.count_publishers(self._objects_topic)
        except Exception:
            pub_count = -1
        self._node.get_logger().info(
            f"Waiting for vision geometry on {self._objects_topic} ({timeout_s:.1f}s), "
            f"class={self._class_filter!r}, publishers={pub_count} …"
        )
        deadline = time.monotonic() + max(0.1, float(timeout_s))
        while time.monotonic() < deadline:
            if cancel_check is not None and cancel_check():
                with self._lock:
                    self._waiting = False
                return None
            with self._lock:
                if self._latest is not None and self._latest.is_valid:
                    state = self._latest
                    self._waiting = False
                    self._node.get_logger().info(
                        f"Vision geometry ready tcp=({state.tcp_target.x:.4f}, "
                        f"{state.tcp_target.y:.4f}, {state.tcp_target.z:.4f})"
                    )
                    return state
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                break
            self._event.wait(timeout=min(remaining, 0.05))
        with self._lock:
            self._waiting = False
        self._node.get_logger().warn(
            f"Vision geometry timeout: {self.diagnostics_summary()}"
        )
        if pub_count == 0:
            self._node.get_logger().warn(
                f"No publisher on {self._objects_topic!r}; start cuttofu_vision and "
                "ensure ROS_DOMAIN_ID matches this node."
            )
        return None

    def _on_objects(self, msg: ObjectStateArray) -> None:
        with self._diag_lock:
            self._msgs_total += 1
            first = self._msgs_total == 1
            if msg.objects:
                self._msgs_nonempty += 1
                self._last_class_ids = [str(o.class_id) for o in msg.objects[:8]]

        if first:
            n = len(msg.objects)
            self._node.get_logger().info(
                f"First objects_with_pose message ({n} object(s))"
            )

        with self._lock:
            if not self._waiting:
                return

        target = None
        for obj in msg.objects:
            if obj.class_id == self._class_filter:
                target = obj
                break
        if target is None:
            return
        with self._diag_lock:
            self._msgs_matched += 1

        pos = np.array(
            [
                target.pose.position.x,
                target.pose.position.y,
                target.pose.position.z,
            ],
            dtype=float,
        )
        quat = np.array(
            [
                target.pose.orientation.x,
                target.pose.orientation.y,
                target.pose.orientation.z,
                target.pose.orientation.w,
            ],
            dtype=float,
        )
        gf = list(target.geometric_features)
        if len(gf) < 8:
            with self._diag_lock:
                self._msgs_short_features += 1
            return

        state = self._build_prepare_state_from_object(target)
        if state is None:
            with self._diag_lock:
                self._msgs_short_features += 1
            return
        top_corners = np.array(
            [[p.x, p.y, p.z] for p in state.top_corners],
            dtype=float,
        )

        with self._lock:
            if not self._waiting:
                return

        if len(self._buffer) > 0:
            avg_center = np.mean(np.mean(self._buffer, axis=0), axis=0)
            new_center = np.mean(top_corners, axis=0)
            jump_dist = float(np.linalg.norm(new_center - avg_center))
            if jump_dist > self._jump_threshold:
                self._consecutive_discards += 1
                if self._consecutive_discards >= self._buffer_size:
                    self._buffer.clear()
                    self._consecutive_discards = 0
                else:
                    return
            else:
                self._consecutive_discards = 0

        self._buffer.append(top_corners.copy())
        if len(self._buffer) < self._min_buffer_frames:
            return

        avg_corners = np.mean(self._buffer, axis=0)
        state.top_corners = [self._make_point(c) for c in avg_corners]
        state.is_valid = True

        with self._lock:
            if self._waiting:
                self._latest = state
        self._event.set()

    @staticmethod
    def _make_point(arr) -> Point:
        p = Point()
        p.x = float(arr[0])
        p.y = float(arr[1])
        p.z = float(arr[2])
        return p

    @staticmethod
    def _make_vector3(arr) -> Vector3:
        v = Vector3()
        v.x = float(arr[0])
        v.y = float(arr[1])
        v.z = float(arr[2])
        return v
