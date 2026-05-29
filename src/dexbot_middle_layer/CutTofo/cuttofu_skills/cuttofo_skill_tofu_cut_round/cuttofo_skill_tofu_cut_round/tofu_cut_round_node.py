from __future__ import annotations

import signal
import threading
import traceback

import rclpy
from rclpy.action import ActionServer, CancelResponse, GoalResponse
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node

from cuttofo_skill_interfaces.action import ExecuteTofuCutRound
from cuttofo_skill_interfaces.srv import ResumeTofuCutRound
from cuttofo_skill_tofu_cut_round.tofu_cut_round_config import workflow_defaults
from cuttofo_skill_tofu_cut_round.tofu_cut_round_workflow import execute_cut_round

g_exit_requested = False


def _handle_signal(sig, frame):
    global g_exit_requested
    g_exit_requested = True
    raise KeyboardInterrupt


class TofuCutRoundNode(Node):
    def __init__(self):
        super().__init__("tofu_cut_round_node")
        self._action_cb_group = ReentrantCallbackGroup()
        self._service_cb_group = ReentrantCallbackGroup()
        defaults = workflow_defaults()
        self.declare_parameter("rt_settle_delay_s", defaults["rt_settle_delay_s"])
        self.declare_parameter("service_timeout_s", defaults["service_timeout_s"])
        self._resume_event = threading.Event()
        self.create_service(
            ResumeTofuCutRound,
            "/tofu_cut_round/resume",
            self._on_resume,
            callback_group=self._service_cb_group,
        )
        self._server = ActionServer(
            self,
            ExecuteTofuCutRound,
            "/tofu_cut_round/execute",
            execute_callback=self._execute,
            goal_callback=lambda _: GoalResponse.ACCEPT,
            cancel_callback=lambda _: CancelResponse.ACCEPT,
            callback_group=self._action_cb_group,
        )
        self.get_logger().info("TofuCutRoundNode ready")

    def _on_resume(self, request, response):
        self._resume_event.set()
        response.accepted = True
        response.message = f"resume round_index={request.round_index}"
        return response

    def _resume_ready(self) -> bool:
        if self._resume_event.is_set():
            self._resume_event.clear()
            return True
        return False

    def _execute(self, goal_handle):
        feedback = ExecuteTofuCutRound.Feedback()
        try:

            def feedback_cb(
                stage,
                progress,
                waypoint_index,
                waypoint_count,
                waiting_for_resume=False,
                round_index=0,
            ):
                feedback.current_stage = stage
                feedback.progress = float(progress)
                feedback.waypoint_index = int(waypoint_index)
                feedback.waypoint_count = int(waypoint_count)
                feedback.waiting_for_resume = bool(waiting_for_resume)
                feedback.round_index = int(round_index)
                goal_handle.publish_feedback(feedback)

            def _stop_event() -> bool:
                return (
                    g_exit_requested
                    or not rclpy.ok()
                    or bool(goal_handle.is_cancel_requested)
                )

            result = execute_cut_round(
                goal_handle.request,
                self,
                feedback_cb,
                resume_event=self._resume_ready,
                stop_event=_stop_event,
            )
        except Exception as exc:
            self.get_logger().error(f"Cut round internal error: {exc}\n{traceback.format_exc()}")
            result = ExecuteTofuCutRound.Result()
            result.success = False
            result.message = f"Internal error: {exc}"
            result.error_code = 3152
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
    node = TofuCutRoundNode()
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
