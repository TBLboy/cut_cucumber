"""Merge real arm joint states + LinkerHand O6 joint states for RViz.

Subscribes to arm joint states and optional real hand joint states, remaps arm
joint names to URDF names, expands 6 O6 driven joints to full URDF joints with
mimics, and publishes the combined JointState to /joint_states_full.
"""

from __future__ import annotations

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState

_R_ARM_MAP = {f"joint_{i}": f"AR5-5_07R-W4C1C1_joint_{i}" for i in range(1, 8)}
_L_ARM_MAP = {f"joint_{i}": f"AR5-5_07L-W4C1C1_joint_{i}" for i in range(1, 8)}

_RH_DRIVEN_JOINTS = [
    "rh_thumb_cmc_yaw",
    "rh_thumb_cmc_pitch",
    "rh_index_mcp_pitch",
    "rh_middle_mcp_pitch",
    "rh_ring_mcp_pitch",
    "rh_pinky_mcp_pitch",
]
_RH_MIMIC_JOINTS = [
    ("rh_thumb_ip", "rh_thumb_cmc_pitch", 1.86),
    ("rh_index_dip", "rh_index_mcp_pitch", 0.89),
    ("rh_middle_dip", "rh_middle_mcp_pitch", 0.89),
    ("rh_ring_dip", "rh_ring_mcp_pitch", 0.89),
    ("rh_pinky_dip", "rh_pinky_mcp_pitch", 0.89),
]
_RH_ALL_JOINTS = _RH_DRIVEN_JOINTS + [m[0] for m in _RH_MIMIC_JOINTS]

_LH_DRIVEN_JOINTS = [
    "lh_thumb_cmc_yaw",
    "lh_thumb_cmc_pitch",
    "lh_index_mcp_pitch",
    "lh_middle_mcp_pitch",
    "lh_ring_mcp_pitch",
    "lh_pinky_mcp_pitch",
]
_LH_MIMIC_JOINTS = [
    ("lh_thumb_ip", "lh_thumb_cmc_pitch", 2.29),
    ("lh_index_dip", "lh_index_mcp_pitch", 0.89),
    ("lh_middle_dip", "lh_middle_mcp_pitch", 0.89),
    ("lh_ring_dip", "lh_ring_mcp_pitch", 0.89),
    ("lh_pinky_dip", "lh_pinky_mcp_pitch", 0.89),
]
_LH_ALL_JOINTS = _LH_DRIVEN_JOINTS + [m[0] for m in _LH_MIMIC_JOINTS]


class VizHandJointBridge(Node):
    """Merge arm joint states with virtual/real O6 hand joints for RViz."""

    def __init__(self) -> None:
        super().__init__("viz_hand_joint_bridge")

        self.declare_parameter("use_real_hand", False)
        self.declare_parameter("right_input_topic", "/arm_r/joint_states")
        self.declare_parameter("left_input_topic", "/arm_l/joint_states")
        self.declare_parameter("hand_input_topic", "/hand/joint_states")
        self.declare_parameter("right_hand_input_topic", "/arm_r/hand/joint_states")
        self.declare_parameter("left_hand_input_topic", "/arm_l/hand/joint_states")
        self.declare_parameter("output_topic", "/joint_states_full")
        self.declare_parameter("publish_rate", 50.0)

        self._use_real_hand = bool(self.get_parameter("use_real_hand").value)
        r_topic = str(self.get_parameter("right_input_topic").value)
        l_topic = str(self.get_parameter("left_input_topic").value)
        hand_topic = str(self.get_parameter("hand_input_topic").value)
        rh_topic = str(self.get_parameter("right_hand_input_topic").value)
        lh_topic = str(self.get_parameter("left_hand_input_topic").value)
        out_topic = str(self.get_parameter("output_topic").value)
        rate = float(self.get_parameter("publish_rate").value)

        self._right_last: JointState | None = None
        self._left_last: JointState | None = None
        self._rh_positions: dict[str, float] = {j: 0.0 for j in _RH_ALL_JOINTS}
        self._lh_positions: dict[str, float] = {j: 0.0 for j in _LH_ALL_JOINTS}

        self._right_sub = self.create_subscription(
            JointState, r_topic, self._right_callback, 10
        )
        self._left_sub = self.create_subscription(
            JointState, l_topic, self._left_callback, 10
        )
        self._hand_sub = self.create_subscription(
            JointState, hand_topic, self._gui_hand_callback, 10
        )
        if self._use_real_hand:
            self._right_hand_sub = self.create_subscription(
                JointState, rh_topic, self._right_hand_callback, 10
            )
            self._left_hand_sub = self.create_subscription(
                JointState, lh_topic, self._left_hand_callback, 10
            )

        self._pub = self.create_publisher(JointState, out_topic, 10)
        self._timer = self.create_timer(1.0 / max(1.0, rate), self._publish)

        self.get_logger().info(
            f"VizHandJointBridge started: real_hand={self._use_real_hand}, "
            f"right_hand={rh_topic}, left_hand={lh_topic}, gui_hand={hand_topic}, "
            f"output={out_topic}"
        )

    def _right_callback(self, msg: JointState) -> None:
        self._right_last = msg

    def _left_callback(self, msg: JointState) -> None:
        self._left_last = msg

    @staticmethod
    def _merge_positions(
        msg: JointState,
        target: dict[str, float],
        driven_names: list[str],
        mimic_specs: list[tuple[str, str, float]],
    ) -> None:
        valid_names = set(driven_names) | {m[0] for m in mimic_specs}
        for name, pos in zip(msg.name, msg.position):
            if name in valid_names:
                target[name] = float(pos)
        for mimic_name, src_name, mult in mimic_specs:
            if mimic_name not in msg.name:
                target[mimic_name] = target.get(src_name, 0.0) * mult

    def _gui_hand_callback(self, msg: JointState) -> None:
        self._merge_positions(msg, self._rh_positions, _RH_DRIVEN_JOINTS, _RH_MIMIC_JOINTS)
        self._merge_positions(msg, self._lh_positions, _LH_DRIVEN_JOINTS, _LH_MIMIC_JOINTS)
        self._publish()

    def _right_hand_callback(self, msg: JointState) -> None:
        self._merge_positions(msg, self._rh_positions, _RH_DRIVEN_JOINTS, _RH_MIMIC_JOINTS)
        self._publish()

    def _left_hand_callback(self, msg: JointState) -> None:
        self._merge_positions(msg, self._lh_positions, _LH_DRIVEN_JOINTS, _LH_MIMIC_JOINTS)
        self._publish()

    @staticmethod
    def _append_arm(
        source: JointState | None,
        mapping: dict[str, str],
        names: list[str],
        positions: list[float],
    ) -> None:
        if source is None:
            return
        for joint_name, pos in zip(source.name, source.position):
            full_name = mapping.get(joint_name, joint_name if joint_name in mapping.values() else "")
            if full_name:
                names.append(full_name)
                positions.append(float(pos))

    @staticmethod
    def _append_hand(
        joint_names: list[str],
        cache: dict[str, float],
        names: list[str],
        positions: list[float],
    ) -> None:
        for joint_name in joint_names:
            names.append(joint_name)
            positions.append(float(cache.get(joint_name, 0.0)))

    def _publish(self) -> None:
        names: list[str] = []
        positions: list[float] = []

        self._append_arm(self._right_last, _R_ARM_MAP, names, positions)
        self._append_arm(self._left_last, _L_ARM_MAP, names, positions)
        self._append_hand(_RH_ALL_JOINTS, self._rh_positions, names, positions)
        self._append_hand(_LH_ALL_JOINTS, self._lh_positions, names, positions)

        msg = JointState()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.name = names
        msg.position = positions
        self._pub.publish(msg)


def main() -> None:
    rclpy.init()
    node = VizHandJointBridge()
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
