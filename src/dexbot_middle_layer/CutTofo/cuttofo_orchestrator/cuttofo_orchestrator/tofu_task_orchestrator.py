from __future__ import annotations

import signal
import sys

import rclpy
from rclpy.executors import SingleThreadedExecutor
from rclpy.node import Node

from cuttofo_orchestrator.workflow_config import (
    resolve_workflow_entry,
    workflow_defaults,
    workflow_steps,
)
from cuttofo_orchestrator.workflow_runner import TofuWorkflowRunner
from std_srvs.srv import Trigger

g_exit_requested = False


def _handle_signal(sig, frame):
    global g_exit_requested
    g_exit_requested = True
    raise KeyboardInterrupt


class TofuTaskOrchestrator(Node):
    """Thin orchestrator: tick-driven workflow over skill Action/Service clients."""

    def __init__(self):
        super().__init__("tofu_task_orchestrator")
        defaults = workflow_defaults()
        self.declare_parameter("mode", "tofu_workflow")
        self.declare_parameter("wait_server_timeout_sec", defaults["wait_server_timeout_sec"])
        self.declare_parameter("send_goal_timeout_sec", defaults["send_goal_timeout_sec"])
        self.declare_parameter("preflight_timeout_sec", defaults.get("preflight_timeout_sec", 120.0))
        self.declare_parameter("result_timeout_sec", defaults["result_timeout_sec"])
        self.declare_parameter("vision_timeout_s", defaults["vision_timeout_s"])
        self.declare_parameter("feedback", defaults["feedback"])
        self.declare_parameter(
            "handle_approach_action_name", defaults["handle_approach_action_name"]
        )
        self.declare_parameter(
            "handle_approach_lock_timeout_s", defaults["handle_approach_lock_timeout_s"]
        )
        self.declare_parameter("prepare_action_name", defaults["prepare_action_name"])
        self.declare_parameter("cut_round_action_name", defaults["cut_round_action_name"])
        self.declare_parameter(
            "second_cross_cut_action_name", defaults["second_cross_cut_action_name"]
        )
        self.declare_parameter("vertical_cut_action_name", defaults["vertical_cut_action_name"])
        self.declare_parameter(
            "cut_round_resume_service_name", defaults["cut_round_resume_service_name"]
        )
        self.declare_parameter(
            "cucumber_hold_action_name", defaults["cucumber_hold_action_name"]
        )
        self.declare_parameter("pick_place_action_name", defaults["pick_place_action_name"])
        self.declare_parameter("sauce_pour_action_name", defaults["sauce_pour_action_name"])
        self.declare_parameter("tofu_perception_node_name", defaults["tofu_perception_node_name"])
        self.declare_parameter(
            "tofu_perception_auto_start", defaults["tofu_perception_auto_start"]
        )
        self.declare_parameter(
            "tofu_perception_startup_timeout_sec",
            defaults["tofu_perception_startup_timeout_sec"],
        )
        self.declare_parameter(
            "tofu_perception_launch_package", defaults["tofu_perception_launch_package"]
        )
        self.declare_parameter(
            "tofu_perception_launch_file", defaults["tofu_perception_launch_file"]
        )
        self.declare_parameter(
            "tofu_perception_launch_args", defaults["tofu_perception_launch_args"]
        )
        self.declare_parameter("pose_estimator_node_name", defaults["pose_estimator_node_name"])
        self.declare_parameter("workflow_entry", defaults["workflow_entry"])

        self._steps = workflow_steps()
        self._operator_wait = defaults["operator_wait"]
        self._operator_continue_requested = False
        self._workflow_entry = resolve_workflow_entry(
            str(self.get_parameter("workflow_entry").value)
        )
        self.create_service(
            Trigger,
            "/cuttofo_operator/continue",
            self._handle_operator_continue,
        )

    def _wait_server_timeout(self) -> float:
        return float(self.get_parameter("wait_server_timeout_sec").value)

    def _send_goal_timeout(self) -> float:
        return float(self.get_parameter("send_goal_timeout_sec").value)

    def _result_timeout(self) -> float:
        return float(self.get_parameter("result_timeout_sec").value)

    def _feedback_enabled(self) -> bool:
        return bool(self.get_parameter("feedback").value)

    def _handle_operator_continue(
        self, _request: Trigger.Request, response: Trigger.Response
    ) -> Trigger.Response:
        self._operator_continue_requested = True
        response.success = True
        response.message = "continue accepted"
        return response

    def run(self, executor: SingleThreadedExecutor) -> int:
        mode = str(self.get_parameter("mode").value)
        if mode != "tofu_workflow":
            self.get_logger().error(f"Unsupported mode='{mode}', only tofu_workflow")
            return 2
        return TofuWorkflowRunner(self, executor).run()


def main(args=None) -> None:
    signal.signal(signal.SIGINT, _handle_signal)
    signal.signal(signal.SIGTERM, _handle_signal)
    rclpy.init(args=args, signal_handler_options=rclpy.SignalHandlerOptions.NO)
    node = TofuTaskOrchestrator()
    executor = SingleThreadedExecutor()
    executor.add_node(node)
    exit_code = node.run(executor)
    executor.remove_node(node)
    node.destroy_node()
    if rclpy.ok():
        rclpy.shutdown()
    sys.exit(exit_code)


if __name__ == "__main__":
    main()
