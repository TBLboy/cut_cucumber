from __future__ import annotations

import rclpy
from rclpy.node import Node

from cuttofo_skill_tofu_second_cross_cut.tofu_second_cross_cut_config import workflow_defaults
from cuttofo_skill_tofu_second_cross_cut.tofu_second_cross_cut_workflow import workflow_summary


class TofuSecondCrossCutNode(Node):
    def __init__(self):
        super().__init__("tofu_second_cross_cut_node")
        defaults = workflow_defaults()
        self.declare_parameter("rt_settle_delay_s", defaults["rt_settle_delay_s"])
        self.declare_parameter("service_timeout_s", defaults["service_timeout_s"])
        self.get_logger().info(f"TofuSecondCrossCut scaffold ready: {workflow_summary()}")


def main(args=None):
    rclpy.init(args=args)
    node = TofuSecondCrossCutNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
