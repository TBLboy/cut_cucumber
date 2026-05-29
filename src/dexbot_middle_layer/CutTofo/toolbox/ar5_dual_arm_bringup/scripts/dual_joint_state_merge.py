#!/usr/bin/env python3
"""Merge two JointState topics (e.g. right + left arm drivers) into one for combined URDF."""

from __future__ import annotations

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState

_R_MAP = {f'joint_{i}': f'AR5-5_07R-W4C1C1_joint_{i}' for i in range(1, 8)}
_L_MAP = {f'joint_{i}': f'AR5-5_07L-W4C1C1_joint_{i}' for i in range(1, 8)}


def _append_joints(
    msg: JointState,
    mapping: dict[str, str],
    out_names: list[str],
    out_pos: list[float],
    out_vel: list[float],
    out_eff: list[float],
) -> None:
    for i, n in enumerate(msg.name):
        out_names.append(mapping.get(n, n))
        out_pos.append(float(msg.position[i]) if i < len(msg.position) else 0.0)
        out_vel.append(float(msg.velocity[i]) if i < len(msg.velocity) else 0.0)
        out_eff.append(float(msg.effort[i]) if i < len(msg.effort) else 0.0)


class DualJointStateMerge(Node):
    def __init__(self) -> None:
        super().__init__('dual_joint_state_merge')
        self.declare_parameter('right_input_topic', '/arm_r/joint_states')
        self.declare_parameter('left_input_topic', '/arm_l/joint_states')
        self.declare_parameter('output_topic', '/joint_states_remapped')
        r_in = self.get_parameter('right_input_topic').get_parameter_value().string_value
        l_in = self.get_parameter('left_input_topic').get_parameter_value().string_value
        out_topic = self.get_parameter('output_topic').get_parameter_value().string_value
        self._pub = self.create_publisher(JointState, out_topic, 10)
        self._right_last: JointState | None = None
        self._left_last: JointState | None = None
        self.create_subscription(JointState, r_in, self._on_right, 10)
        self.create_subscription(JointState, l_in, self._on_left, 10)
        self.get_logger().info('Merge right=%s left=%s -> %s' % (r_in, l_in, out_topic))

    def _publish_merge(self) -> None:
        if self._right_last is None and self._left_last is None:
            return
        out = JointState()
        stamp_src = self._right_last or self._left_last
        assert stamp_src is not None
        out.header = stamp_src.header
        names: list[str] = []
        pos: list[float] = []
        vel: list[float] = []
        eff: list[float] = []
        if self._right_last is not None:
            _append_joints(self._right_last, _R_MAP, names, pos, vel, eff)
        if self._left_last is not None:
            _append_joints(self._left_last, _L_MAP, names, pos, vel, eff)
        out.name = names
        out.position = pos
        out.velocity = vel
        out.effort = eff
        self._pub.publish(out)

    def _on_right(self, msg: JointState) -> None:
        self._right_last = msg
        self._publish_merge()

    def _on_left(self, msg: JointState) -> None:
        self._left_last = msg
        self._publish_merge()


def main() -> None:
    rclpy.init()
    node = DualJointStateMerge()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
