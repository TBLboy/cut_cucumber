"""Standalone ROS2 node: merge real arm joint states + virtual hand joints.

Subscribes to /arm_r/joint_states and /arm_l/joint_states (real robot),
remaps short joint names to URDF full names, injects virtual (or real)
LinkerHand O6 right hand joint values, and publishes the combined
JointState to /joint_states_full.

robot_state_publisher should be remapped to read /joint_states_full
to display the full model (arms + hand) in RViz.

Usage:
    ros2 run cuttofo_skill_scene_visualization viz_hand_joint_bridge

    # Future: switch to real hand
    ros2 run cuttofo_skill_scene_visualization viz_hand_joint_bridge --ros-args -p use_real_hand:=true
"""

from __future__ import annotations

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState

from cuttofo_skill_scene_visualization.scene_visualization_config import defaults

# ---------------------------------------------------------------------------
# Joint name mappings: driver short names → URDF full names
# ---------------------------------------------------------------------------
_R_ARM_MAP = {f'joint_{i}': f'AR5-5_07R-W4C1C1_joint_{i}' for i in range(1, 8)}
_L_ARM_MAP = {f'joint_{i}': f'AR5-5_07L-W4C1C1_joint_{i}' for i in range(1, 8)}

# ---------------------------------------------------------------------------
# LinkerHand O6 Right — 11 revolute joints in URDF
# 6 active joints + 5 mimic (DIP) joints
# Mimic joints: DIP = parent_MCP * multiplier
# ---------------------------------------------------------------------------
_HAND_ACTIVE_JOINTS = [
    'rh_thumb_cmc_yaw',      # thumb yaw
    'rh_thumb_cmc_pitch',    # thumb pitch
    'rh_thumb_ip',           # thumb IP (mimic of thumb_cmc_pitch × 1.86)
    'rh_index_mcp_pitch',    # index MCP
    'rh_middle_mcp_pitch',   # middle MCP
    'rh_ring_mcp_pitch',     # ring MCP
    'rh_pinky_mcp_pitch',    # pinky MCP
]

_HAND_MIMIC_JOINTS = [
    # (mimic_joint_name, parent_joint_name, multiplier)
    ('rh_index_dip', 'rh_index_mcp_pitch', 0.89),
    ('rh_middle_dip', 'rh_middle_mcp_pitch', 0.89),
    ('rh_ring_dip', 'rh_ring_mcp_pitch', 0.89),
    ('rh_pinky_dip', 'rh_pinky_mcp_pitch', 0.89),
]

# All hand joint names (active + mimic) for publishing
_HAND_ALL_JOINTS = _HAND_ACTIVE_JOINTS + [m[0] for m in _HAND_MIMIC_JOINTS]


class VizHandJointBridge(Node):
    """Merge arm joint states with virtual/real hand joints for RViz display."""

    def __init__(self) -> None:
        super().__init__('viz_hand_joint_bridge')

        cfg = defaults()
        self.declare_parameter('use_real_hand', bool(cfg.get('use_real_hand', False)))
        self.declare_parameter('right_input_topic', cfg.get('right_input_topic', '/arm_r/joint_states'))
        self.declare_parameter('left_input_topic', cfg.get('left_input_topic', '/arm_l/joint_states'))
        self.declare_parameter('hand_input_topic', cfg.get('hand_input_topic', '/hand/joint_states'))
        self.declare_parameter('output_topic', cfg.get('output_topic', '/joint_states_full'))
        self.declare_parameter('publish_rate', 50.0)

        self._use_real_hand = self.get_parameter('use_real_hand').value
        r_topic = self.get_parameter('right_input_topic').value
        l_topic = self.get_parameter('left_input_topic').value
        hand_topic = self.get_parameter('hand_input_topic').value
        out_topic = self.get_parameter('output_topic').value

        # State storage
        self._right_last: JointState | None = None
        self._left_last: JointState | None = None
        self._hand_positions: dict[str, float] = {j: 0.0 for j in _HAND_ACTIVE_JOINTS}

        # Publisher
        self._pub = self.create_publisher(JointState, out_topic, 10)

        # Subscribers — arm joints (default RELIABLE QoS, matching xcore_controller）
        self.create_subscription(JointState, r_topic, self._on_right, 10)
        self.create_subscription(JointState, l_topic, self._on_left, 10)

        # Subscriber — real hand joints (future)
        if self._use_real_hand:
            self.create_subscription(JointState, hand_topic, self._on_hand, 10)
            self.get_logger().info(f'Real hand mode: subscribing to {hand_topic}')
        else:
            self.get_logger().info('Virtual hand mode: all hand joints at 0.0 (open)')

        self.get_logger().info(
            f'VizHandJointBridge started: '
            f'right={r_topic} left={l_topic} -> {out_topic}'
        )

    # ------------------------------------------------------------------
    # Callbacks
    # ------------------------------------------------------------------

    def _on_right(self, msg: JointState) -> None:
        self._right_last = msg
        self._publish_combined()

    def _on_left(self, msg: JointState) -> None:
        self._left_last = msg
        self._publish_combined()

    def _on_hand(self, msg: JointState) -> None:
        """Update hand joint positions from real hand topic."""
        for i, name in enumerate(msg.name):
            if name in self._hand_positions and i < len(msg.position):
                self._hand_positions[name] = float(msg.position[i])

    # ------------------------------------------------------------------
    # Publishing
    # ------------------------------------------------------------------

    def _publish_combined(self) -> None:
        """Publish merged arm + hand joint state."""
        if self._right_last is None and self._left_last is None:
            return

        out = JointState()
        out.header.stamp = self.get_clock().now().to_msg()

        names: list[str] = []
        positions: list[float] = []
        velocities: list[float] = []
        efforts: list[float] = []

        # Add right arm joints
        if self._right_last is not None:
            self._append_arm(self._right_last, _R_ARM_MAP, names, positions, velocities, efforts)

        # Add left arm joints
        if self._left_last is not None:
            self._append_arm(self._left_last, _L_ARM_MAP, names, positions, velocities, efforts)

        # Add hand joints (active)
        for joint_name in _HAND_ACTIVE_JOINTS:
            names.append(joint_name)
            positions.append(self._hand_positions[joint_name])
            velocities.append(0.0)
            efforts.append(0.0)

        # Add hand mimic joints (computed from parent)
        for mimic_name, parent_name, multiplier in _HAND_MIMIC_JOINTS:
            names.append(mimic_name)
            positions.append(self._hand_positions.get(parent_name, 0.0) * multiplier)
            velocities.append(0.0)
            efforts.append(0.0)

        out.name = names
        out.position = positions
        out.velocity = velocities
        out.effort = efforts
        self._pub.publish(out)

    @staticmethod
    def _append_arm(
        msg: JointState,
        mapping: dict[str, str],
        names: list[str],
        positions: list[float],
        velocities: list[float],
        efforts: list[float],
    ) -> None:
        """Remap arm joint names and append to output lists."""
        for i, short_name in enumerate(msg.name):
            urdf_name = mapping.get(short_name, short_name)
            names.append(urdf_name)
            positions.append(float(msg.position[i]) if i < len(msg.position) else 0.0)
            velocities.append(float(msg.velocity[i]) if i < len(msg.velocity) else 0.0)
            efforts.append(float(msg.effort[i]) if i < len(msg.effort) else 0.0)


def main() -> None:
    rclpy.init()
    node = VizHandJointBridge()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        try:
            rclpy.shutdown()
        except Exception:
            pass


if __name__ == '__main__':
    main()
