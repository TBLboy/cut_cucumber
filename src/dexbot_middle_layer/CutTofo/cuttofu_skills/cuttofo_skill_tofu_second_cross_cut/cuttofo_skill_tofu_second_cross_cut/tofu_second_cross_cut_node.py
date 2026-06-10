from __future__ import annotations

import signal
import traceback

import rclpy
from rclpy.action import ActionServer, CancelResponse, GoalResponse
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node

from cuttofo_skill_interfaces.action import ExecuteTofuCutRound
from cuttofo_skill_tofu_second_cross_cut.tofu_second_cross_cut_config import workflow_defaults
from cuttofo_skill_tofu_second_cross_cut.tofu_second_cross_cut_workflow import (
    execute_second_cross_cut,
    workflow_summary,
)

g_exit_requested = False


def _handle_signal(sig, frame):
    global g_exit_requested
    g_exit_requested = True
    raise KeyboardInterrupt


class TofuSecondCrossCutNode(Node):
    def __init__(self):
        super().__init__("tofu_second_cross_cut_node")
        self._action_cb_group = ReentrantCallbackGroup()
        defaults = workflow_defaults()
        self.declare_parameter("rt_settle_delay_s", defaults["rt_settle_delay_s"])
        self.declare_parameter("service_timeout_s", defaults["service_timeout_s"])
        self._server = ActionServer(
            self,
            ExecuteTofuCutRound,
            "/tofu_second_cross_cut/execute",
            execute_callback=self._execute,
            goal_callback=lambda _: GoalResponse.ACCEPT,
            cancel_callback=lambda _: CancelResponse.ACCEPT,
            callback_group=self._action_cb_group,
        )
        self.get_logger().info(f"TofuSecondCrossCutNode ready: {workflow_summary()}")

    def _execute(self, goal_handle):
        feedback = ExecuteTofuCutRound.Feedback()
        try:

            def feedback_cb(stage, progress, waypoint_index, waypoint_count, waiting_for_resume=False, round_index=2):
                feedback.current_stage = stage
                feedback.progress = float(progress)
                feedback.waypoint_index = int(waypoint_index)
                feedback.waypoint_count = int(waypoint_count)
                feedback.waiting_for_resume = bool(waiting_for_resume)
                feedback.round_index = int(round_index)
                goal_handle.publish_feedback(feedback)

            def _stop_event() -> bool:
                return g_exit_requested or not rclpy.ok() or bool(goal_handle.is_cancel_requested)

            result = execute_second_cross_cut(
                goal_handle.request,
                self,
                feedback_cb,
                stop_event=_stop_event,
            )
        except Exception as exc:
            self.get_logger().error(f"Second cross cut internal error: {exc}\n{traceback.format_exc()}")
            result = ExecuteTofuCutRound.Result()
            result.success = False
            result.message = f"Internal error: {exc}"
            result.error_code = 3352
            goal_handle.abort()
            return result

        if result.success:
            goal_handle.succeed()
        else:
            goal_handle.abort()
        return result


def main(args=None):
    signal.signal(signal.SIGINT, _handle_signal)
    signal.signal(signal.SIGTERM, _handle_signal)
    rclpy.init(args=args, signal_handler_options=rclpy.SignalHandlerOptions.NO)
    node = TofuSecondCrossCutNode()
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
