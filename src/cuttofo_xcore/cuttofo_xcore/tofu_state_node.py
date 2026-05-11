from __future__ import annotations

import time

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

        self.declare_parameter("class_filter", "tofu")
        self.declare_parameter("offset_a", 0.03)
        self.declare_parameter("vertical_offset", 0.03)
        self.declare_parameter("publish_rate", 10.0)
        self.declare_parameter("smoothing_alpha", 0.4)
        self.declare_parameter("valid_timeout", 2.0)

        self._class_filter = self.get_parameter("class_filter").value
        self._offset_a = self.get_parameter("offset_a").value
        self._vertical_offset = self.get_parameter("vertical_offset").value
        self._alpha = self.get_parameter("smoothing_alpha").value
        self._valid_timeout = self.get_parameter("valid_timeout").value

        arm_cfg = get_arm_config()
        self._arm_side = arm_cfg["side"]
        self.get_logger().info("Arm side: %s", self._arm_side)

        qos = QoSProfile(
            depth=10,
            reliability=ReliabilityPolicy.BEST_EFFORT,
            history=HistoryPolicy.KEEP_LAST,
        )

        self._sub = self.create_subscription(
            ObjectStateArray, "/objects_with_pose", self._on_objects, qos
        )
        self._pub = self.create_publisher(TofuState, "/tofu_state", 10)

        rate = self.get_parameter("publish_rate").value
        self._timer = self.create_timer(1.0 / rate, self._publish_timer)

        self._latest: TofuState | None = None
        self._last_update_time: float = 0.0
        self._smoothed: dict | None = None

    def _on_objects(self, msg: ObjectStateArray):
        target = None
        for obj in msg.objects:
            if obj.class_id == self._class_filter:
                target = obj
                break
        if target is None:
            return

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

        is_left = self._arm_side == "left"

        if is_left:
            pos_geom = mirror_pos(pos)
            quat_geom = mirror_quat(quat)
        else:
            pos_geom = pos
            quat_geom = quat

        corners_8 = reconstruct_corners(pos_geom, quat_geom, extents)
        top_corners = extract_top_corners(corners_8)
        edge_dir = compute_edge_dir(top_corners)
        tcp_target = compute_tcp_target_from_corners(
            top_corners, self._offset_a, self._vertical_offset
        )
        top_y = float(np.mean(top_corners[:, 1]))

        if is_left:
            tcp_target = mirror_pos(tcp_target)
            edge_dir = mirror_pos(edge_dir)
            top_corners = mirror_corners(top_corners)
            pos = mirror_pos(pos)

        if self._smoothed is not None and self._alpha < 1.0:
            a = self._alpha
            smoothed_pos = a * pos + (1 - a) * self._smoothed["pos"]
            smoothed_extents = a * extents + (1 - a) * self._smoothed["extents"]
            smoothed_tcp = a * tcp_target + (1 - a) * self._smoothed["tcp_target"]
            target.pose.position.x = float(smoothed_pos[0])
            target.pose.position.y = float(smoothed_pos[1])
            target.pose.position.z = float(smoothed_pos[2])
        else:
            smoothed_pos = pos
            smoothed_extents = extents
            smoothed_tcp = tcp_target

        self._smoothed = {
            "pos": smoothed_pos,
            "extents": smoothed_extents,
            "tcp_target": smoothed_tcp,
        }

        state = TofuState()
        state.header = msg.header
        state.pose = target.pose
        state.extents = [float(e) for e in smoothed_extents]
        state.confidence = target.confidence
        state.top_corners = [
            self._make_point(c) for c in top_corners
        ]
        state.edge_dir = self._make_vector3(edge_dir)
        state.tcp_target = self._make_point(smoothed_tcp)
        state.top_y = float(top_y)
        state.is_valid = True
        state.object_id = target.id

        self._latest = state
        self._last_update_time = time.time()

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
        msg.header.frame_id = "base_link"
        msg.is_valid = False

        if self._latest is not None:
            elapsed = time.time() - self._last_update_time
            if elapsed < self._valid_timeout:
                msg = self._latest
                msg.header.stamp = self.get_clock().now().to_msg()
            else:
                msg.is_valid = False
                self.get_logger().warn(
                    "Tofu detection timeout (%.1fs)", elapsed
                )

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
        rclpy.shutdown()


if __name__ == "__main__":
    main()
