from __future__ import annotations

import traceback

import rclpy
from rclpy.action import ActionServer, CancelResponse, GoalResponse
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node

from cuttofo_skill_interfaces.action import ExecuteTofuVerticalCut
from cuttofo_skill_tofu_vertical_cut.tofu_vertical_cut_config import workflow_defaults
from cuttofo_skill_tofu_vertical_cut.tofu_vertical_cut_workflow import execute_vertical_cut


class TofuVerticalCutNode(Node):
    def __init__(self):
        super().__init__("tofu_vertical_cut_node")
        self._action_cb_group = ReentrantCallbackGroup()
        defaults = workflow_defaults()
        self.declare_parameter("rt_settle_delay_s", defaults["rt_settle_delay_s"])
        self.declare_parameter("service_timeout_s", defaults["service_timeout_s"])
        self._server = ActionServer(
            self,
            ExecuteTofuVerticalCut,
            "/tofu_vertical_cut/execute",
            execute_callback=self._execute,
            goal_callback=lambda _: GoalResponse.ACCEPT,
            cancel_callback=lambda _: CancelResponse.ACCEPT,
            callback_group=self._action_cb_group,
        )
        self.get_logger().info("TofuVerticalCutNode ready")

    def _execute(self, goal_handle):
        feedback = ExecuteTofuVerticalCut.Feedback()
        try:

            def feedback_cb(stage, progress, waypoint_index, waypoint_count):
                feedback.current_stage = stage
                feedback.progress = float(progress)
                feedback.waypoint_index = int(waypoint_index)
                feedback.waypoint_count = int(waypoint_count)
                goal_handle.publish_feedback(feedback)

            result = execute_vertical_cut(goal_handle.request, self, feedback_cb)
        except Exception as exc:
            self.get_logger().error(f"Vertical cut internal error: {exc}\n{traceback.format_exc()}")
            result = ExecuteTofuVerticalCut.Result()
            result.success = False
            result.message = f"Internal error: {exc}"
            result.error_code = 3282
            goal_handle.abort()
            return result

        if result.success:
            goal_handle.succeed()
        else:
            goal_handle.abort()
        return result


def main(args=None):
    rclpy.init(args=args)
    node = TofuVerticalCutNode()
    executor = MultiThreadedExecutor()
    executor.add_node(node)
    try:
        executor.spin()
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        executor.shutdown()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
