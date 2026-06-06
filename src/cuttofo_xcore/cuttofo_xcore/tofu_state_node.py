"""Tofu state node: subscribes to /objects_with_pose, computes tofu geometry,
publishes /tofu_state at fixed rate.

Noise suppression: sliding window buffer averages top_corners over N frames
before computing edge_dir and tcp_target. This suppresses depth noise and
SAM3 segmentation boundary jitter.
"""
from __future__ import annotations

import time
from collections import deque

import numpy as np
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy, HistoryPolicy

from cuttofo_lbot_interfaces.msg import TofuState
from dexbot_interfaces_mid.msg import ObjectStateArray

from cuttofo_xcore.tofu_geometry import (
    reconstruct_corners,
    extract_top_corners,
    compute_edge_dir,
    compute_tcp_target_from_corners,
)
from cuttofo_xcore.config_loader import (
    get_arm_config,
    mirror_pos,
    mirror_quat,
    mirror_corners,
)


class TofuStateNode(Node):
    def __init__(self):
        super().__init__("tofu_state_node")

        # ── 参数声明 ──────────────────────────────────────
        self.declare_parameter("class_filter", "tofu")
        self.declare_parameter("objects_topic", "/objects_with_pose")
        self.declare_parameter("tofu_state_topic", "/tofu_state")
        self.declare_parameter("offset_a", 0.03)
        self.declare_parameter("vertical_offset", 0.03)
        self.declare_parameter("publish_rate", 10.0)
        self.declare_parameter("valid_timeout", 2.0)
        # 滑动窗口参数
        self.declare_parameter("buffer_size", 30)
        self.declare_parameter("jump_threshold", 0.05)
        self.declare_parameter("min_buffer_frames", 5)
        self.declare_parameter("debug_tofu_geometry", True)

        self._class_filter = self.get_parameter("class_filter").value
        self._objects_topic = self.get_parameter("objects_topic").value
        self._tofu_state_topic = self.get_parameter("tofu_state_topic").value
        self._offset_a = self.get_parameter("offset_a").value
        self._vertical_offset = self.get_parameter("vertical_offset").value
        self._valid_timeout = self.get_parameter("valid_timeout").value
        self._buffer_size = self.get_parameter("buffer_size").value
        self._jump_threshold = self.get_parameter("jump_threshold").value
        self._min_buffer_frames = self.get_parameter("min_buffer_frames").value
        self._debug_tofu_geometry = bool(
            self.get_parameter("debug_tofu_geometry").value
        )

        arm_cfg = get_arm_config()
        self._arm_side = arm_cfg["side"]
        self.get_logger().info(
            f"TofuStateNode: arm={self._arm_side}, objects_topic={self._objects_topic}, "
            f"tofu_state_topic={self._tofu_state_topic}, buffer_size={self._buffer_size}, "
            f"jump_threshold={self._jump_threshold:.3f}, min_frames={self._min_buffer_frames}"
        )

        # ── 滑动窗口 buffer ───────────────────────────────
        # 存储每帧的 top_corners (4×3 ndarray, base 坐标系)
        self._buffer: deque[np.ndarray] = deque(maxlen=self._buffer_size)
        self._consecutive_discards: int = 0  # 连续丢弃计数

        # ── ROS 通信 ─────────────────────────────────────
        qos = QoSProfile(
            depth=10,
            reliability=ReliabilityPolicy.BEST_EFFORT,
            history=HistoryPolicy.KEEP_LAST,
        )

        self._sub = self.create_subscription(
            ObjectStateArray, self._objects_topic, self._on_objects, qos
        )
        self._pub = self.create_publisher(TofuState, self._tofu_state_topic, 10)

        rate = self.get_parameter("publish_rate").value
        self._timer = self.create_timer(1.0 / rate, self._publish_timer)

        # ── 状态 ─────────────────────────────────────────
        self._latest: TofuState | None = None
        self._last_update_time: float = 0.0
        self._last_frame_id: str = "world"
        self._last_confidence: float = 0.0
        self._last_object_id: int = 0
        self._last_pose = None
        self._stable_frames: int = 0
        self._last_health_state: int = TofuState.HEALTH_LOST
        self._last_source_status: str = "waiting_for_detection"
        self._last_lost_reason: str = "waiting_for_first_detection"
        self._debug_geometry_logs_emitted: int = 0

    def _on_objects(self, msg: ObjectStateArray):
        # ── 1. 过滤目标 ──────────────────────────────────
        target = None
        for obj in msg.objects:
            if obj.class_id == self._class_filter:
                target = obj
                break
        if target is None:
            return

        # ── 2. 提取 pos, quat, extents ──────────────────
        pos = np.array([
            target.pose.position.x,
            target.pose.position.y,
            target.pose.position.z,
        ])
        quat = np.array([
            target.pose.orientation.x,
            target.pose.orientation.y,
            target.pose.orientation.z,
            target.pose.orientation.w,
        ])
        gf = target.geometric_features
        if len(gf) < 8:
            self.get_logger().warn("ObjectState has < 8 geometric_features, skipping")
            return
        extents = np.array([gf[5], gf[6], gf[7]], dtype=float)

        # ── 3. 左臂镜像（几何计算前） ────────────────────
        is_left = self._arm_side == "left"
        if is_left:
            pos_geom = mirror_pos(pos)
            quat_geom = mirror_quat(quat)
        else:
            pos_geom = pos
            quat_geom = quat

        # ── 4. 获取顶面角点 ─────────────────────────────
        # 优先使用 pose_estimator 从 base 点云直接计算的 A/B/C/D。
        # fallback 才使用 pose + quaternion + extents 重建 OBB 角点。
        if len(gf) >= 20:
            top_corners = np.array(gf[8:20], dtype=float).reshape(4, 3)
            if is_left:
                top_corners = mirror_corners(top_corners)
        else:
            corners_8 = reconstruct_corners(pos_geom, quat_geom, extents)
            top_corners = extract_top_corners(corners_8)  # 4×3

        # Canonical business order after all source/mirror handling:
        # A/B = max base-Z top edge (right edge), C/D = opposite edge.
        top_corners = extract_top_corners(top_corners)

        # ── 5. 跳变检测 ─────────────────────────────────
        # 策略：与新帧 top_corners 中心 vs buffer 平均中心比较。
        # 使用 buffer 平均更稳定（vs 与上一帧比较，减少帧间噪声误判）。
        # 如果连续丢弃超过 buffer_size 次，认为是真实移动（如豆腐旋转），
        # 此时清空 buffer 并接受新数据。
        if len(self._buffer) > 0:
            avg_center = np.mean(np.mean(self._buffer, axis=0), axis=0)
            new_center = np.mean(top_corners, axis=0)
            jump_dist = float(np.linalg.norm(new_center - avg_center))
            if jump_dist > self._jump_threshold:
                self._consecutive_discards += 1
                if self._consecutive_discards >= self._buffer_size:
                    # 连续丢弃太多次 → 真实移动，清空 buffer 重新积累
                    self.get_logger().info(
                        f"Sustained position change detected ({self._consecutive_discards} "
                        f"consecutive discards), resetting buffer"
                    )
                    self._buffer.clear()
                    self._consecutive_discards = 0
                else:
                    # 单帧跳变 → 丢弃该帧，保留 buffer
                    self.get_logger().debug(
                        f"Frame discarded: jump={jump_dist:.3f}m > threshold={self._jump_threshold:.3f}m "
                        f"(discard #{self._consecutive_discards})"
                    )
                    return
            else:
                # 正常帧，重置连续丢弃计数
                self._consecutive_discards = 0

        # ── 6. 推入 buffer ───────────────────────────────
        self._buffer.append(top_corners.copy())

        # ── 7. 检查 buffer 是否足够 ─────────────────────
        if len(self._buffer) < self._min_buffer_frames:
            self.get_logger().debug(
                f"Buffer accumulating: {len(self._buffer)}/{self._min_buffer_frames} frames"
            )
            return  # 不输出，等待积累

        # ── 8. 多帧平均 ─────────────────────────────────
        avg_corners = np.mean(self._buffer, axis=0)  # 4×3

        # ── 9. 几何计算（基于平均后的角点） ──────────────
        edge_dir = compute_edge_dir(avg_corners)
        tcp_target = compute_tcp_target_from_corners(
            avg_corners, self._offset_a, self._vertical_offset
        )

        if self._debug_tofu_geometry and self._debug_geometry_logs_emitted < 8:
            corners_str = "; ".join(
                f"{label}=({pt[0]:.4f},{pt[1]:.4f},{pt[2]:.4f})"
                for label, pt in zip(("A", "B", "C", "D"), avg_corners)
            )
            self.get_logger().info(
                "[debug tofu_state] "
                f"arm={self._arm_side} edge_dir=({edge_dir[0]:.4f},{edge_dir[1]:.4f},{edge_dir[2]:.4f}) "
                f"tcp=({tcp_target[0]:.4f},{tcp_target[1]:.4f},{tcp_target[2]:.4f}) "
                f"corners={corners_str}"
            )
            self._debug_geometry_logs_emitted += 1

        # ── 10. 左臂镜像（输出前） ──────────────────────
        if is_left:
            tcp_target = mirror_pos(tcp_target)
            edge_dir = mirror_pos(edge_dir)
            if len(gf) < 20:
                avg_corners = mirror_corners(avg_corners)

        # top_y 从镜像后的角点计算，确保坐标系一致
        top_y = float(np.mean(avg_corners[:, 1]))

        # ── 11. 构建 TofuState 消息 ─────────────────────
        state = TofuState()
        state.header.stamp = msg.header.stamp
        state.header.frame_id = "world"
        self._last_frame_id = "world"
        state.pose = target.pose
        state.extents = [float(e) for e in extents]
        state.confidence = target.confidence
        state.top_corners = [self._make_point(c) for c in avg_corners]
        state.edge_dir = self._make_vector3(edge_dir)
        state.tcp_target = self._make_point(tcp_target)
        state.top_y = float(top_y)
        state.is_valid = True
        state.object_id = target.id

        self._latest = state
        self._last_update_time = time.time()
        self._stable_frames = min(self._stable_frames + 1, self._buffer_size)
        self._last_health_state = TofuState.HEALTH_TRACKING
        self._last_source_status = "tracking"
        self._last_lost_reason = ""

    @staticmethod
    def _make_point(arr):
        from geometry_msgs.msg import Point
        p = Point()
        p.x = float(arr[0])
        p.y = float(arr[1])
        p.z = float(arr[2])
        return p

    @staticmethod
    def _make_vector3(arr):
        from geometry_msgs.msg import Vector3
        v = Vector3()
        v.x = float(arr[0])
        v.y = float(arr[1])
        v.z = float(arr[2])
        return v

    def _publish_timer(self):
        msg = TofuState()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = self._last_frame_id
        msg.health_state = TofuState.HEALTH_LOST
        msg.last_update_age = 0.0
        msg.stable_frames = 0
        msg.source_status = self._last_source_status
        msg.lost_reason = self._last_lost_reason
        msg.is_valid = False

        if self._latest is not None:
            elapsed = time.time() - self._last_update_time
            msg.last_update_age = float(elapsed)
            if elapsed < self._valid_timeout:
                msg = self._latest
                msg.header.stamp = self.get_clock().now().to_msg()
                msg.health_state = TofuState.HEALTH_TRACKING
                msg.last_update_age = float(elapsed)
                msg.stable_frames = int(self._stable_frames)
                msg.source_status = "tracking"
                msg.lost_reason = ""
                msg.is_valid = True
                self._last_health_state = TofuState.HEALTH_TRACKING
                self._last_source_status = "tracking"
                self._last_lost_reason = ""
            elif elapsed < self._valid_timeout * 2.0:
                msg = self._latest
                msg.header.stamp = self.get_clock().now().to_msg()
                msg.health_state = TofuState.HEALTH_STALE
                msg.last_update_age = float(elapsed)
                msg.stable_frames = int(self._stable_frames)
                msg.source_status = "stale"
                msg.lost_reason = "timeout"
                msg.is_valid = False
                self._last_health_state = TofuState.HEALTH_STALE
                self._last_source_status = "stale"
                self._last_lost_reason = "timeout"
            else:
                msg.health_state = TofuState.HEALTH_LOST
                msg.source_status = "lost"
                msg.lost_reason = "timeout"
                msg.is_valid = False
                self._stable_frames = 0
                self._last_health_state = TofuState.HEALTH_LOST
                self._last_source_status = "lost"
                self._last_lost_reason = "timeout"
                self.get_logger().warn(
                    f"Tofu detection timeout ({elapsed:.1f}s)"
                )
        else:
            msg.health_state = TofuState.HEALTH_LOST
            msg.source_status = "lost"
            msg.lost_reason = "waiting_for_first_detection"
            msg.is_valid = False

        self._pub.publish(msg)


def main(args=None):
    import rclpy
    rclpy.init(args=args)
    node = TofuStateNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
