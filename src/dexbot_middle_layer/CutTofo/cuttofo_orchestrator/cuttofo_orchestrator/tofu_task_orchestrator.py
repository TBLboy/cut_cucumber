from __future__ import annotations

import signal
import sys
import traceback
from typing import Any

import rclpy
from rclpy.action import ActionClient
from rclpy.executors import SingleThreadedExecutor
from rclpy.node import Node

g_exit_requested = False


def _handle_signal(sig, frame):
    global g_exit_requested
    g_exit_requested = True
    raise KeyboardInterrupt

from cuttofo_orchestrator.operator_wait import wait_for_operator
from cuttofo_orchestrator.workflow_config import workflow_defaults, workflow_steps
from cuttofo_skill_interfaces.action import (
    ExecuteCucumberHold,
    ExecuteHandleApproach,
    ExecuteTofuCutRound,
    ExecuteTofuPrepare,
    ExecuteTofuVerticalCut,
)
from cuttofo_skill_interfaces.srv import ResumeTofuCutRound
from cuttofo_skill_tofu_cut_round.tofu_cut_round_workflow import profile_round_index


class TofuTaskOrchestrator(Node):
    """Thin orchestrator: sequences tofu skills via Action/Service clients, then exits."""

    def __init__(self):
        super().__init__("tofu_task_orchestrator")
        defaults = workflow_defaults()
        self.declare_parameter("mode", "tofu_workflow")
        self.declare_parameter("wait_server_timeout_sec", defaults["wait_server_timeout_sec"])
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
        self.declare_parameter("vertical_cut_action_name", defaults["vertical_cut_action_name"])
        self.declare_parameter("cut_round_resume_service_name", defaults["cut_round_resume_service_name"])
        self.declare_parameter(
            "cucumber_hold_action_name", defaults["cucumber_hold_action_name"]
        )
        self.declare_parameter(
            "tofu_state_node_name", defaults["tofu_state_node_name"]
        )

        self._steps = workflow_steps()
        self._operator_wait = defaults["operator_wait"]
        self._resume_sent = False

    def run(self, executor: SingleThreadedExecutor) -> int:
        mode = str(self.get_parameter("mode").value)
        if mode != "tofu_workflow":
            self.get_logger().error(f"Unsupported mode='{mode}', only tofu_workflow")
            return 2

        self.get_logger().info(f"Starting tofu_workflow ({len(self._steps)} steps)")
        try:
            for step in self._steps:
                if g_exit_requested or not rclpy.ok():
                    self.get_logger().warn("Workflow interrupted by exit request")
                    return 1
                kind = str(step.get("skill", ""))
                profile = str(step.get("profile", ""))
                self.get_logger().info(f"Workflow step: {kind} profile={profile}")
                if not self._wait_before_step(executor, kind, profile, step):
                    self.get_logger().error(
                        f"Operator confirmation cancelled before {kind}:{profile}"
                    )
                    return 1
                if not self._apply_step_parameters(executor, step):
                    self.get_logger().error(
                        f"Failed to apply step parameters for {kind}:{profile}"
                    )
                    return 1
                settle_s = float(step.get("settle_before_sec", 0.0) or 0.0)
                if settle_s > 0.0:
                    self.get_logger().info(
                        f"Settling {settle_s:.1f}s before {kind}:{profile} …"
                    )
                    import time

                    deadline = time.time() + settle_s
                    while time.time() < deadline:
                        if g_exit_requested or not rclpy.ok():
                            return 1
                        executor.spin_once(timeout_sec=0.05)
                if not self._run_step(executor, kind, profile, step):
                    self.get_logger().error(f"Workflow failed at {kind}:{profile}")
                    return 1
            self.get_logger().info("tofu_workflow completed successfully")
            return 0
        except Exception as exc:
            self.get_logger().error(f"Workflow exception: {exc}\n{traceback.format_exc()}")
            return 1

    def _wait_server_timeout(self) -> float:
        return float(self.get_parameter("wait_server_timeout_sec").value)

    def _result_timeout(self) -> float:
        return float(self.get_parameter("result_timeout_sec").value)

    def _feedback_enabled(self) -> bool:
        return bool(self.get_parameter("feedback").value)

    def _spin_wait_future(self, executor: SingleThreadedExecutor, future, timeout_sec: float, label: str) -> bool:
        import time

        deadline = time.time() + timeout_sec
        while time.time() < deadline:
            if g_exit_requested or not rclpy.ok():
                self.get_logger().warn(f"{label} interrupted by exit request")
                return False
            if future.done():
                return True
            executor.spin_once(timeout_sec=0.05)
        self.get_logger().error(f"{label} timeout ({timeout_sec:.1f}s)")
        return False

    def _wait_before_step(
        self, executor: SingleThreadedExecutor, kind: str, profile: str, step: dict
    ) -> bool:
        """Optional operator checkpoint before a step (wait_before in YAML)."""
        if not bool(step.get("wait_before", False)):
            return True
        wait_key = str(step.get("wait_profile", profile) or profile)
        wait_cfg = dict(self._operator_wait.get(wait_key, {}))
        wait_cfg.setdefault("wait_for_enter", True)
        if step.get("wait_message"):
            wait_cfg["message"] = str(step["wait_message"])
        elif "message" not in wait_cfg:
            wait_cfg["message"] = (
                f"[orchestrator] Next: {kind}:{profile} — adjust tofu, then press Enter... "
            )
        if step.get("wait_continue_file"):
            wait_cfg["wait_continue_file"] = str(step["wait_continue_file"])
        ok, msg = wait_for_operator(self, wait_key, wait_cfg)
        if not ok:
            self.get_logger().error(f"Operator wait failed: {msg}")
        return ok

    def _run_step(self, executor: SingleThreadedExecutor, kind: str, profile: str, step: dict) -> bool:
        if kind == "handle_approach":
            return self._run_handle_approach(executor, profile, step)
        if kind == "prepare":
            return self._run_prepare(executor, profile)
        if kind == "cut_round":
            round_index = int(step.get("round_index", 0)) or profile_round_index(profile)
            return self._run_cut_round(executor, profile, round_index)
        if kind == "vertical_cut":
            return self._run_vertical(executor, profile)
        if kind == "cucumber_hold":
            return self._run_cucumber_hold(executor, profile)
        self.get_logger().error(f"Unknown skill kind: {kind}")
        return False

    def _apply_step_parameters(self, executor: SingleThreadedExecutor, step: dict) -> bool:
        class_filter = str(step.get("tofu_state_class_filter", "")).strip()
        if not class_filter:
            return True
        return self._set_node_parameter(
            executor,
            str(self.get_parameter("tofu_state_node_name").value),
            "class_filter",
            class_filter,
        )

    def _set_node_parameter(
        self,
        executor: SingleThreadedExecutor,
        node_name: str,
        param_name: str,
        value: str,
    ) -> bool:
        from rcl_interfaces.msg import Parameter, ParameterType, ParameterValue
        from rcl_interfaces.srv import SetParameters

        node_name = node_name.strip()
        if not node_name.startswith("/"):
            node_name = f"/{node_name}"
        client = self.create_client(SetParameters, f"{node_name}/set_parameters")
        if not client.wait_for_service(timeout_sec=self._wait_server_timeout()):
            self.get_logger().info(
                f"No {node_name} (skills use in-process vision); skip {param_name}={value!r}"
            )
            return True

        req = SetParameters.Request()
        param = Parameter()
        param.name = param_name
        param.value = ParameterValue(
            type=ParameterType.PARAMETER_STRING,
            string_value=str(value),
        )
        req.parameters = [param]
        future = client.call_async(req)
        if not self._spin_wait_future(
            executor, future, self._wait_server_timeout(), f"set {param_name}"
        ):
            return False
        resp = future.result()
        if resp is None:
            return False
        for result in resp.results:
            if not result.successful:
                self.get_logger().error(
                    f"set_parameter {param_name} failed: {result.reason}"
                )
                return False
        self.get_logger().info(f"Set {node_name} {param_name}={value!r}")
        return True

    def _run_handle_approach(
        self, executor: SingleThreadedExecutor, profile: str, step: dict
    ) -> bool:
        action_name = str(self.get_parameter("handle_approach_action_name").value)
        client = ActionClient(self, ExecuteHandleApproach, action_name)
        if not client.wait_for_server(timeout_sec=self._wait_server_timeout()):
            self.get_logger().error(f"Handle approach action server not available: {action_name}")
            return False

        goal = ExecuteHandleApproach.Goal()
        goal.profile = profile
        goal.use_perception = bool(step.get("use_perception", True))
        lock_timeout = step.get("lock_timeout_s")
        goal.lock_timeout_s = (
            float(lock_timeout)
            if lock_timeout is not None
            else float(self.get_parameter("handle_approach_lock_timeout_s").value)
        )
        if "handle_pose" in step and isinstance(step["handle_pose"], dict):
            pose = step["handle_pose"]
            pos = pose.get("position", {})
            goal.handle_pose.position.x = float(pos.get("x", 0.0))
            goal.handle_pose.position.y = float(pos.get("y", 0.0))
            goal.handle_pose.position.z = float(pos.get("z", 0.0))
            ori = pose.get("orientation", {})
            goal.handle_pose.orientation.x = float(ori.get("x", 0.0))
            goal.handle_pose.orientation.y = float(ori.get("y", 0.0))
            goal.handle_pose.orientation.z = float(ori.get("z", 0.0))
            goal.handle_pose.orientation.w = float(ori.get("w", 1.0))

        return self._run_action_to_completion(
            executor,
            client,
            goal,
            f"handle_approach:{profile}",
            self._result_timeout(),
        )

    def _run_prepare(self, executor: SingleThreadedExecutor, profile: str) -> bool:
        action_name = str(self.get_parameter("prepare_action_name").value)
        client = ActionClient(self, ExecuteTofuPrepare, action_name)
        if not client.wait_for_server(timeout_sec=self._wait_server_timeout()):
            self.get_logger().error(f"Prepare action server not available: {action_name}")
            return False

        goal = ExecuteTofuPrepare.Goal()
        goal.profile = profile
        goal.use_vision = True
        goal.timeout_s = float(self.get_parameter("vision_timeout_s").value)

        return self._run_action_to_completion(
            executor, client, goal, f"prepare:{profile}", self._result_timeout()
        )

    def _run_cucumber_hold(self, executor: SingleThreadedExecutor, profile: str) -> bool:
        action_name = str(self.get_parameter("cucumber_hold_action_name").value)
        client = ActionClient(self, ExecuteCucumberHold, action_name)
        if not client.wait_for_server(timeout_sec=self._wait_server_timeout()):
            self.get_logger().error(f"Cucumber hold action server not available: {action_name}")
            return False

        goal = ExecuteCucumberHold.Goal()
        goal.profile = profile
        goal.use_vision = profile != "release"
        goal.timeout_s = float(self.get_parameter("vision_timeout_s").value)
        return self._run_action_to_completion(
            executor, client, goal, f"cucumber_hold:{profile}", self._result_timeout()
        )

    def _run_vertical(self, executor: SingleThreadedExecutor, profile: str) -> bool:
        action_name = str(self.get_parameter("vertical_cut_action_name").value)
        client = ActionClient(self, ExecuteTofuVerticalCut, action_name)
        if not client.wait_for_server(timeout_sec=self._wait_server_timeout()):
            self.get_logger().error(f"Vertical cut action server not available: {action_name}")
            return False

        goal = ExecuteTofuVerticalCut.Goal()
        goal.profile = profile
        return self._run_action_to_completion(
            executor, client, goal, f"vertical_cut:{profile}", self._result_timeout()
        )

    def _call_resume(self, executor: SingleThreadedExecutor, round_index: int) -> bool:
        service_name = str(self.get_parameter("cut_round_resume_service_name").value)
        client = self.create_client(ResumeTofuCutRound, service_name)
        if not client.wait_for_service(timeout_sec=self._wait_server_timeout()):
            self.get_logger().error(f"Resume service not available: {service_name}")
            return False

        req = ResumeTofuCutRound.Request()
        req.round_index = int(round_index)
        future = client.async_send_request(req)
        if not self._spin_wait_future(executor, future, self._wait_server_timeout(), "cut_round resume"):
            return False
        resp = future.result()
        if resp is None or not resp.accepted:
            msg = resp.message if resp else "empty response"
            self.get_logger().error(f"Resume rejected: {msg}")
            return False
        self.get_logger().info(f"Resume accepted: round_index={round_index}")
        return True

    def _run_cut_round(self, executor: SingleThreadedExecutor, profile: str, round_index: int) -> bool:
        action_name = str(self.get_parameter("cut_round_action_name").value)
        client = ActionClient(self, ExecuteTofuCutRound, action_name)
        if not client.wait_for_server(timeout_sec=self._wait_server_timeout()):
            self.get_logger().error(f"Cut round action server not available: {action_name}")
            return False

        goal = ExecuteTofuCutRound.Goal()
        goal.profile = profile

        state: dict[str, Any] = {
            "waiting_for_resume": False,
            "resume_handled": False,
            "goal_handle": None,
            "result_future": None,
        }

        def _feedback_cb(feedback_msg):
            fb = feedback_msg.feedback
            state["waiting_for_resume"] = bool(fb.waiting_for_resume)
            if self._feedback_enabled():
                self.get_logger().info(
                    f"cut_round:{profile} feedback stage={fb.current_stage} "
                    f"progress={fb.progress:.2f} waiting_for_resume={fb.waiting_for_resume} "
                    f"round_index={fb.round_index}"
                )

        send_future = client.send_goal_async(goal, feedback_callback=_feedback_cb)
        if not self._spin_wait_future(executor, send_future, self._wait_server_timeout(), "send cut_round goal"):
            return False

        goal_handle = send_future.result()
        if goal_handle is None or not goal_handle.accepted:
            self.get_logger().error(f"cut_round:{profile} goal rejected")
            return False

        state["goal_handle"] = goal_handle
        state["result_future"] = goal_handle.get_result_async()

        import time

        deadline = time.time() + self._result_timeout()
        while time.time() < deadline:
            if g_exit_requested or not rclpy.ok():
                self.get_logger().warn(f"cut_round:{profile} interrupted by exit request")
                goal_handle.cancel_goal_async()
                return False
            if state["result_future"].done():
                break

            if state["waiting_for_resume"] and not state["resume_handled"]:
                wait_cfg = dict(self._operator_wait.get(profile, {}))
                ok, msg = wait_for_operator(self, profile, wait_cfg)
                if not ok:
                    self.get_logger().error(f"Operator wait failed: {msg}")
                    goal_handle.cancel_goal_async()
                    return False
                if not self._call_resume(executor, round_index):
                    goal_handle.cancel_goal_async()
                    return False
                state["resume_handled"] = True
                state["waiting_for_resume"] = False

            executor.spin_once(timeout_sec=0.05)

        if not state["result_future"].done():
            self.get_logger().error(f"cut_round:{profile} result timeout")
            goal_handle.cancel_goal_async()
            return False

        wrapped = state["result_future"].result()
        result = wrapped.result
        if not result.success:
            self.get_logger().error(f"cut_round:{profile} failed: {result.message}")
            return False
        self.get_logger().info(f"cut_round:{profile} success")
        return True

    def _run_action_to_completion(
        self,
        executor: SingleThreadedExecutor,
        client,
        goal,
        label: str,
        timeout_sec: float,
    ) -> bool:
        def _feedback_cb(feedback_msg):
            if not self._feedback_enabled():
                return
            fb = feedback_msg.feedback
            self.get_logger().info(
                f"{label} feedback stage={fb.current_stage} progress={fb.progress:.2f}"
            )

        send_future = client.send_goal_async(goal, feedback_callback=_feedback_cb)
        if not self._spin_wait_future(executor, send_future, self._wait_server_timeout(), f"send {label}"):
            return False

        goal_handle = send_future.result()
        if goal_handle is None or not goal_handle.accepted:
            self.get_logger().error(f"{label} goal rejected")
            return False

        result_future = goal_handle.get_result_async()
        if not self._spin_wait_future(executor, result_future, timeout_sec, f"wait {label}"):
            goal_handle.cancel_goal_async()
            return False

        result = result_future.result().result
        if not result.success:
            self.get_logger().error(f"{label} failed: {result.message}")
            return False
        self.get_logger().info(f"{label} success")
        return True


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
