#!/usr/bin/env python3
"""Remap driver short joint names (joint_1..7) to URDF names for robot_state_publisher."""

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState

# Matches urdf/AR5-5_07L-W4C1C1.urdf
_SHORT_TO_URDF = {f'joint_{i}': f'AR5-5_07L-W4C1C1_joint_{i}' for i in range(1, 8)}


class Ar5JointStateRemap(Node):
    def __init__(self) -> None:
        super().__init__('ar5_joint_state_remap_left')
        self.declare_parameter('input_topic', '/joint_states')
        self.declare_parameter('output_topic', '/joint_states_remapped')
        in_topic = self.get_parameter('input_topic').get_parameter_value().string_value
        out_topic = self.get_parameter('output_topic').get_parameter_value().string_value
        self._pub = self.create_publisher(JointState, out_topic, 10)
        self.create_subscription(JointState, in_topic, self._cb, 10)
        self.get_logger().info(
            'Remap %s -> %s (joint_1..7 -> AR5-5_07L-W4C1C1_joint_*)' % (in_topic, out_topic)
        )

    def _cb(self, msg: JointState) -> None:
        out = JointState()
        out.header = msg.header
        out.name = [_SHORT_TO_URDF.get(n, n) for n in msg.name]
        out.position = list(msg.position)
        out.velocity = list(msg.velocity)
        out.effort = list(msg.effort)
        self._pub.publish(out)


def main() -> None:
    rclpy.init()
    node = Ar5JointStateRemap()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
