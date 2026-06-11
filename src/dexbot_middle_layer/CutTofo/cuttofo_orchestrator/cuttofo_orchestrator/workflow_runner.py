"""Tick-driven workflow runner: one spin loop, no nested blocking waits."""

from __future__ import annotations

import os
import signal
import subprocess
import time
import traceback
from enum import Enum, auto
from typing import Any, TYPE_CHECKING

import rclpy
from rcl_interfaces.srv import SetParameters
from rclpy.action import ActionClient
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import SingleThreadedExecutor

from cuttofo_orchestrator.operator_wait import (
    operator_wait_ack_source,
    operator_wait_begin,
    operator_wait_end,
    operator_wait_poll,
    operator_wait_prompt,
)
from cuttofo_skill_interfaces.action import (
    ExecuteCucumberHold,
    ExecuteHandleApproach,
    ExecutePickPlace,
    ExecuteSaucePour,
    ExecuteTofuCutRound,
    ExecuteTofuPrepare,
    ExecuteTofuVerticalCut,
)
from cuttofo_skill_common.config.loader import get_arm_config
from cuttofo_skill_interfaces.srv import ResumeTofuCutRound
from cuttofo_skill_tofu_cut_round.tofu_cut_round_workflow import profile_round_index
from cuttofo_skill_tofu_perception.tofu_perception_config import (
    runtime_override as tofu_perception_runtime_override,
)
from dexbot_interfaces_low.srv import EnableArm

if TYPE_CHECKING:
    from cuttofo_orchestrator.tofu_task_orchestrator import TofuTaskOrchestrator


class _Phase(Enum):
    PREFLIGHT = auto()
    STEP_BEGIN = auto()
    WAIT_OPERATOR = auto()
    SETTLE = auto()
    APPLY_PARAMS = auto()
    START_TOFU_PERCEPTION = auto()
    ACTION_CHECK_SERVER = auto()
    ACTION_SEND = auto()
    ACTION_WAIT_RESULT = auto()
    CUT_ROUND = auto()
    FINISHED = auto()
    FAILED = auto()


class TofuWorkflowRunner:
    def __init__(self, node: TofuTaskOrchestrator, executor: SingleThreadedExecutor):
        self._node = node
        self._executor = executor
        self._steps = node._steps
        self._entry = dict(getattr(node, "_workflow_entry", {}))
        self._entry_name = str(self._entry.get("name", "full") or "full")
        self._entry_prompt = str(self._entry.get("operator_prompt", "") or "")
        self._entry_requires_confirmation = bool(self._entry.get("requires_confirmation", False))
        self._entry_skip_initial_wait_before = bool(
            self._entry.get("skip_initial_wait_before", False)
        )
        self._entry_start_step_id = str(self._entry.get("start_step_id", "") or "")
        self._entry_is_initial_step = True
        self._entry_prompt_consumed = False
        self._exit_code: int | None = None
        self._phase = _Phase.PREFLIGHT
        self._preflight_deadline = 0.0
        self._preflight_hint_at = 0.0
        self._step_index = int(self._entry.get("start_step_index", 0) or 0)
        self._settle_deadline = 0.0
        self._operator_continue_file: str | None = None
        self._operator_wait_key = ""
        self._operator_wait_cfg: dict[str, Any] = {}
        self._operator_hint_at = 0.0
        self._param_future = None
        self._param_label = ""
        self._action_label = ""
        self._action_timeout = 0.0
        self._send_future = None
        self._goal_handle = None
        self._result_future = None
        self._send_deadline = 0.0
        self._result_deadline = 0.0
        self._server_deadline = 0.0
        self._cut_round: dict[str, Any] = {}
        self._param_applied = False
        self._wait_before_pending = False
        self._action_cb_group = ReentrantCallbackGroup()
        self._tofu_perception_start_requested = False
        self._tofu_perception_start_requested_at = 0.0
        self._tofu_perception_lock_feedback_seen = False
        self._tofu_perception_proc: subprocess.Popen | None = None
        self._tofu_perception_started = False
        self._tofu_perception_start_deadline = 0.0
        self._tofu_perception_client = None
        self._tofu_perception_resume_phase: _Phase | None = None
        self._resume_client = node.create_client(
            ResumeTofuCutRound,
            str(node.get_parameter("cut_round_resume_service_name").value),
            callback_group=self._action_cb_group,
        )
        self._clients = self._make_action_clients()
        arm_cfg = get_arm_config()
        arm_ns = str(arm_cfg["namespace"]).rstrip("/")
        self._enable_arm_cli = node.create_client(EnableArm, f"{arm_ns}/robot/enable_arm")
        self._preflight_deadline = time.time() + float(
            node.get_parameter("preflight_timeout_sec").value
        )
        self._preflight_hint_at = time.time()

    def _make_action_clients(self) -> dict[str, ActionClient]:
        node = self._node
        group = self._action_cb_group
        return {
            "handle_approach": ActionClient(
                node,
                ExecuteHandleApproach,
                str(node.get_parameter("handle_approach_action_name").value),
                callback_group=group,
            ),
            "prepare": ActionClient(
                node,
                ExecuteTofuPrepare,
                str(node.get_parameter("prepare_action_name").value),
                callback_group=group,
            ),
            "cut_round": ActionClient(
                node,
                ExecuteTofuCutRound,
                str(node.get_parameter("cut_round_action_name").value),
                callback_group=group,
            ),
            "second_cross_cut": ActionClient(
                node,
                ExecuteTofuCutRound,
                str(node.get_parameter("second_cross_cut_action_name").value),
                callback_group=group,
            ),
            "vertical_cut": ActionClient(
                node,
                ExecuteTofuVerticalCut,
                str(node.get_parameter("vertical_cut_action_name").value),
                callback_group=group,
            ),
            "cucumber_hold": ActionClient(
                node,
                ExecuteCucumberHold,
                str(node.get_parameter("cucumber_hold_action_name").value),
                callback_group=group,
            ),
            "pick_place": ActionClient(
                node,
                ExecutePickPlace,
                str(node.get_parameter("pick_place_action_name").value),
                callback_group=group,
            ),
            "sauce_pour": ActionClient(
                node,
                ExecuteSaucePour,
                str(node.get_parameter("sauce_pour_action_name").value),
                callback_group=group,
            ),
        }

    def _refresh_prepare_client(self) -> None:
        """New ActionClient after cut_round so phase-2+ prepare goals are not stuck."""
        self._clients = self._make_action_clients()
        deadline = time.time() + 2.0
        while time.time() < deadline:
            if self._clients["prepare"].server_is_ready():
                self._node.get_logger().info(
                    "Refreshed prepare ActionClient (ready for next phase)"
                )
                return
            self._executor.spin_once(timeout_sec=0.05)
        self._node.get_logger().warn(
            "Refreshed prepare ActionClient but server not ready yet"
        )

    def run(self) -> int:
        from cuttofo_orchestrator.tofu_task_orchestrator import g_exit_requested

        self._node.get_logger().info(
            "Starting tofu_workflow "
            f"({len(self._steps)} steps, tick-driven) "
            f"entry={self._entry_name} start_step={self._entry_start_step_id or self._step_index}"
        )
        try:
            while self._exit_code is None and rclpy.ok() and not g_exit_requested:
                self._tick()
                self._executor.spin_once(timeout_sec=0.05)
            if self._exit_code is None:
                if g_exit_requested:
                    self._node.get_logger().warn("Workflow interrupted by exit request")
                    return 1
                return 0
            return self._exit_code
        except Exception as exc:
            self._node.get_logger().error(
                f"Workflow exception: {exc}\n{traceback.format_exc()}"
            )
            return 1
        finally:
            self._stop_tofu_perception_process()

    def _fail(self, message: str, code: int = 1) -> None:
        self._node.get_logger().error(message)
        self._exit_code = code
        self._phase = _Phase.FAILED

    def _current_step(self) -> dict | None:
        if self._step_index >= len(self._steps):
            return None
        return self._steps[self._step_index]

    def _advance_step(self) -> None:
        self._step_index += 1
        self._entry_is_initial_step = False
        self._param_applied = False
        self._wait_before_pending = False
        self._param_future = None
        self._phase = _Phase.STEP_BEGIN

    def _build_entry_wait_step(self, step: dict, profile: str) -> dict:
        wait_step = dict(step)
        wait_step["wait_before"] = True
        wait_step["wait_profile"] = f"workflow_entry:{self._entry_name}"
        wait_step["wait_message"] = self._entry_prompt or (
            f"[workflow_entry:{self._entry_name}] 请先确认现场状态已满足 {profile} 的前置条件，再继续... "
        )
        return wait_step

    def _begin_operator_wait(self, step: dict, profile: str) -> bool:
        wait_key = str(step.get("wait_profile", profile) or profile)
        wait_cfg = dict(self._node._operator_wait.get(wait_key, {}))
        wait_cfg.setdefault("wait_for_enter", True)
        if step.get("wait_message"):
            wait_cfg["message"] = str(step["wait_message"])
        elif "message" not in wait_cfg:
            wait_cfg["message"] = (
                f"[orchestrator] Next: {str(step.get('skill', ''))}:{profile} — adjust tofu, then continue... "
            )
        if step.get("wait_continue_file"):
            wait_cfg["wait_continue_file"] = str(step["wait_continue_file"])
        continue_file, err = operator_wait_begin(self._node, wait_key, wait_cfg)
        if err:
            self._fail(f"Operator wait setup failed: {err}")
            return False
        if continue_file is None:
            self._phase = _Phase.APPLY_PARAMS
        else:
            self._operator_continue_file = continue_file
            self._operator_wait_key = wait_key
            self._operator_wait_cfg = wait_cfg
            self._operator_wait_started = time.time()
            self._operator_hint_at = self._operator_wait_started
            self._phase = _Phase.WAIT_OPERATOR
        return True

    def _tick(self) -> None:
        from cuttofo_orchestrator.tofu_task_orchestrator import g_exit_requested

        if g_exit_requested:
            self._fail("Workflow interrupted by exit request")
            return

        if self._phase == _Phase.PREFLIGHT:
            self._tick_preflight()
        elif self._phase == _Phase.STEP_BEGIN:
            self._tick_step_begin()
        elif self._phase == _Phase.WAIT_OPERATOR:
            self._tick_wait_operator()
        elif self._phase == _Phase.SETTLE:
            self._tick_settle()
        elif self._phase == _Phase.APPLY_PARAMS:
            self._tick_apply_params()
        elif self._phase == _Phase.START_TOFU_PERCEPTION:
            self._tick_start_tofu_perception()
        elif self._phase == _Phase.ACTION_CHECK_SERVER:
            self._tick_action_check_server()
        elif self._phase == _Phase.ACTION_SEND:
            self._tick_action_send()
        elif self._phase == _Phase.ACTION_WAIT_RESULT:
            self._tick_action_wait_result()
        elif self._phase == _Phase.CUT_ROUND:
            self._tick_cut_round()

    def _tick_preflight(self) -> None:
        skill_servers = self._clients
        need: list[tuple[str, ActionClient]] = []
        for step in self._steps[self._step_index :]:
            skill = str(step.get("skill", ""))
            if skill in skill_servers:
                entry = (skill, skill_servers[skill])
                if entry not in need:
                    need.append(entry)
        if not need:
            need = [("prepare", self._clients["prepare"])]
        for label, client in need:
            if not client.server_is_ready():
                now = time.time()
                if now >= self._preflight_deadline:
                    self._fail(
                        f"PREFLIGHT timeout: {label} action server not ready. "
                        "Check skill server launch and ros2 action info."
                    )
                    return
                if now - self._preflight_hint_at >= 10.0:
                    self._node.get_logger().info(
                        f"PREFLIGHT: waiting for {label} action server …"
                    )
                    self._preflight_hint_at = now
                return
        if not self._enable_arm_cli.service_is_ready():
            now = time.time()
            if now >= self._preflight_deadline:
                srv = self._enable_arm_cli.srv_name
                self._fail(
                    f"PREFLIGHT timeout: {srv} unavailable. "
                    "Start dexbot_bringup dual_xcore_controllers first (see README_CUTTOFU.md)."
                )
                return
            if now - self._preflight_hint_at >= 10.0:
                self._node.get_logger().info(
                    f"PREFLIGHT: waiting for {self._enable_arm_cli.srv_name} (xCore arm) …"
                )
                self._preflight_hint_at = now
            return
        self._node.get_logger().info("PREFLIGHT ok (skill servers + xCore enable_arm)")
        self._phase = _Phase.STEP_BEGIN

    def _tick_step_begin(self) -> None:
        step = self._current_step()
        if step is None:
            self._node.get_logger().info("tofu_workflow completed successfully")
            self._exit_code = 0
            self._phase = _Phase.FINISHED
            return

        kind = str(step.get("skill", ""))
        profile = str(step.get("profile", ""))
        step_id = str(step.get("id", "")).strip()
        self._node.get_logger().info(
            f"Workflow step: {kind} profile={profile} id={step_id or '<none>'}"
        )

        if (
            self._entry_is_initial_step
            and kind == "prepare"
            and self._should_auto_start_tofu_perception()
        ):
            self._begin_start_tofu_perception(resume_phase=_Phase.APPLY_PARAMS)
            return

        if (
            self._entry_is_initial_step
            and self._entry_requires_confirmation
            and not self._entry_prompt_consumed
        ):
            self._entry_prompt_consumed = True
            if self._begin_operator_wait(self._build_entry_wait_step(step, profile), profile):
                return

        if bool(step.get("wait_before", False)):
            if self._entry_is_initial_step and self._entry_skip_initial_wait_before:
                self._phase = _Phase.APPLY_PARAMS
                return
            class_filter = str(step.get("tofu_state_class_filter", "")).strip()
            vision_override = str(step.get("vision_override", "")).strip()
            if bool(step.get("apply_params_before_wait", False)) and (
                class_filter or vision_override
            ):
                self._wait_before_pending = True
                self._phase = _Phase.APPLY_PARAMS
                return
            if self._begin_operator_wait(step, profile):
                return

        self._phase = _Phase.APPLY_PARAMS

    def _tick_wait_operator(self) -> None:
        continue_file = self._operator_continue_file
        if continue_file is None:
            self._phase = _Phase.APPLY_PARAMS
            return

        if operator_wait_poll(self._node, continue_file):
            source = operator_wait_ack_source(self._node, continue_file)
            self._node._operator_continue_requested = False
            self._node.get_logger().info(
                "Operator continue accepted "
                f"({operator_wait_prompt(self._operator_wait_key, self._operator_wait_cfg)}): {source}"
            )
            ok, msg = operator_wait_end(self._node, continue_file)
            self._operator_continue_file = None
            if not ok:
                self._fail(f"Operator wait cleanup failed: {msg}")
                return
            self._phase = _Phase.APPLY_PARAMS
            return

        now = time.time()
        if now - self._operator_hint_at >= 15.0:
            tty_hint = (
                "Press Enter in launch terminal, "
                if getattr(self._node, "_operator_tty_stream", None)
                else ""
            )
            started = getattr(self, "_operator_wait_started", self._operator_hint_at)
            self._node.get_logger().info(
                f"Still waiting [{self._operator_wait_key}] ({now - started:.0f}s): "
                f"{tty_hint}touch {continue_file} OR "
                "ros2 service call /cuttofo_operator/continue std_srvs/srv/Trigger"
            )
            self._operator_hint_at = now

    def _tick_settle(self) -> None:
        if time.time() < self._settle_deadline:
            return
        step = self._current_step()
        if step is None:
            self._fail("Settle finished but no current workflow step")
            return
        kind = str(step.get("skill", ""))
        profile = str(step.get("profile", ""))
        self._node.get_logger().info(f"Settle done, starting {kind}:{profile}")
        if kind == "cut_round":
            self._begin_cut_round(step)
        else:
            self._begin_simple_action(step)

    def _tick_apply_params(self) -> None:
        step = self._current_step()
        assert step is not None
        class_filter = str(step.get("tofu_state_class_filter", "")).strip()
        vision_override = str(step.get("vision_override", "")).strip()

        if not self._param_applied and (class_filter or vision_override):
            if self._param_future is None:
                self._begin_perception_override(
                    class_filter=class_filter,
                    vision_override=vision_override,
                )
                return
            if not self._param_future.done():
                return
            if not self._finish_param_future():
                return
            self._param_future = None
            self._param_applied = True

        if self._wait_before_pending:
            self._wait_before_pending = False
            if self._begin_operator_wait(step, str(step.get("profile", ""))):
                return
            return

        settle_s = float(step.get("settle_before_sec", 0.0) or 0.0)
        if settle_s > 0.0:
            kind = str(step.get("skill", ""))
            profile = str(step.get("profile", ""))
            self._node.get_logger().info(
                f"Settling {settle_s:.1f}s before {kind}:{profile} …"
            )
            self._settle_deadline = time.time() + settle_s
            self._phase = _Phase.SETTLE
            return

        kind = str(step.get("skill", ""))
        if kind == "cut_round":
            self._begin_cut_round(step)
        else:
            self._begin_simple_action(step)

    def _should_auto_start_tofu_perception(self) -> bool:
        if self._tofu_perception_started or self._tofu_perception_start_requested:
            return False
        return bool(self._node.get_parameter("tofu_perception_auto_start").value)

    def _tofu_perception_service_name(self) -> str:
        node_name = str(self._node.get_parameter("tofu_perception_node_name").value).strip()
        if not node_name.startswith("/"):
            node_name = f"/{node_name}"
        return f"{node_name}/set_parameters"

    def _begin_start_tofu_perception(self, resume_phase: _Phase | None = None) -> None:
        if self._tofu_perception_started:
            if resume_phase is not None:
                self._phase = resume_phase
            else:
                self._advance_step()
            return
        if self._tofu_perception_start_requested and self._phase != _Phase.START_TOFU_PERCEPTION:
            return

        service_name = self._tofu_perception_service_name()
        if self._tofu_perception_client is None:
            self._tofu_perception_client = self._node.create_client(
                SetParameters,
                service_name,
                callback_group=self._action_cb_group,
            )

        package = str(self._node.get_parameter("tofu_perception_launch_package").value).strip()
        launch_file = str(self._node.get_parameter("tofu_perception_launch_file").value).strip()
        launch_args = [
            str(arg).strip()
            for arg in self._node.get_parameter("tofu_perception_launch_args").value
            if str(arg).strip()
        ]
        if not package or not launch_file:
            self._fail("tofu perception auto-start is enabled but launch package/file is empty")
            return

        cmd = ["ros2", "launch", package, launch_file, *launch_args]
        env = os.environ.copy()
        env.setdefault("PYTHONUNBUFFERED", "1")
        trigger = (
            "after handle lock"
            if self._tofu_perception_lock_feedback_seen
            else "after handle_approach"
        )
        self._tofu_perception_start_requested = True
        self._tofu_perception_start_requested_at = time.time()
        self._tofu_perception_resume_phase = resume_phase
        self._node.get_logger().info(
            "Starting dedicated tofu perception " + trigger + ": " + " ".join(cmd)
        )
        self._tofu_perception_proc = subprocess.Popen(
            cmd,
            env=env,
            start_new_session=True,
        )
        self._tofu_perception_start_deadline = time.time() + float(
            self._node.get_parameter("tofu_perception_startup_timeout_sec").value
        )
        self._phase = _Phase.START_TOFU_PERCEPTION

    def _tick_start_tofu_perception(self) -> None:
        proc = self._tofu_perception_proc
        if proc is not None:
            rc = proc.poll()
            if rc is not None:
                self._fail(f"tofu perception launch exited early with code {rc}")
                return

        if self._tofu_perception_client is None:
            self._fail("missing tofu perception parameter client during startup")
            return

        if self._tofu_perception_client.service_is_ready():
            self._tofu_perception_started = True
            elapsed = 0.0
            if self._tofu_perception_start_requested_at > 0.0:
                elapsed = max(0.0, time.time() - self._tofu_perception_start_requested_at)
            self._node.get_logger().info(
                f"Dedicated tofu perception is ready ({elapsed:.2f}s after start request)"
            )
            resume_phase = self._tofu_perception_resume_phase
            self._tofu_perception_resume_phase = None
            if resume_phase is not None:
                self._phase = resume_phase
            elif self._result_future is None and self._goal_handle is None:
                self._advance_step()
            else:
                self._phase = _Phase.ACTION_WAIT_RESULT
            return

        if time.time() >= self._tofu_perception_start_deadline:
            self._fail(
                "Timed out waiting for dedicated tofu perception to expose set_parameters"
            )

    def _stop_tofu_perception_process(self) -> None:
        proc = self._tofu_perception_proc
        self._tofu_perception_proc = None
        if proc is None:
            return
        if proc.poll() is not None:
            return
        self._node.get_logger().info("Stopping dedicated tofu perception subprocess group")
        try:
            pgid = os.getpgid(proc.pid)
        except ProcessLookupError:
            return
        try:
            os.killpg(pgid, signal.SIGTERM)
        except ProcessLookupError:
            return
        deadline = time.time() + 5.0
        while time.time() < deadline:
            if proc.poll() is not None:
                return
            time.sleep(0.1)
        try:
            os.killpg(pgid, signal.SIGKILL)
        except ProcessLookupError:
            return

    def _begin_perception_override(
        self,
        *,
        class_filter: str = "",
        vision_override: str = "",
    ) -> None:
        from rcl_interfaces.msg import Parameter, ParameterType, ParameterValue
        from rcl_interfaces.srv import SetParameters

        def _parameter_value(value):
            msg = ParameterValue()
            if isinstance(value, bool):
                msg.type = ParameterType.PARAMETER_BOOL
                msg.bool_value = value
            elif isinstance(value, int) and not isinstance(value, bool):
                msg.type = ParameterType.PARAMETER_INTEGER
                msg.integer_value = int(value)
            elif isinstance(value, float):
                msg.type = ParameterType.PARAMETER_DOUBLE
                msg.double_value = float(value)
            else:
                msg.type = ParameterType.PARAMETER_STRING
                msg.string_value = str(value)
            return msg

        node_name = str(self._node.get_parameter("tofu_perception_node_name").value).strip()
        if not node_name.startswith("/"):
            node_name = f"/{node_name}"
        client = self._node.create_client(SetParameters, f"{node_name}/set_parameters")
        if not client.service_is_ready():
            if time.time() < self._server_deadline:
                return
            self._node.get_logger().info(
                f"No tofu perception node {node_name}; skip class_filter={class_filter!r} "
                f"vision_override={vision_override!r}"
            )
            self._param_applied = True
            return

        params = []
        labels = []
        if class_filter:
            param = Parameter()
            param.name = "class_filter"
            param.value = _parameter_value(str(class_filter))
            params.append(param)
            labels.append(f"class_filter={class_filter!r}")

        if vision_override:
            try:
                override_params = tofu_perception_runtime_override(vision_override)
            except KeyError:
                self._node.get_logger().warn(
                    f"Unknown vision_override={vision_override!r}, skipping"
                )
            else:
                for name, value in override_params.items():
                    param = Parameter()
                    param.name = str(name)
                    param.value = _parameter_value(value)
                    params.append(param)
                labels.append(
                    f"vision_override={vision_override!r}({len(override_params)} params)"
                )

        if not params:
            self._param_applied = True
            return

        req = SetParameters.Request()
        req.parameters = params
        self._param_future = client.call_async(req)
        self._param_label = f"set tofu perception {' '.join(labels)}"
        self._server_deadline = time.time() + self._node._wait_server_timeout()

    def _finish_param_future(self) -> bool:
        resp = self._param_future.result()
        if resp is None:
            self._fail(f"{self._param_label}: empty response")
            return False
        for result in resp.results:
            if not result.successful:
                self._fail(f"{self._param_label} failed: {result.reason}")
                return False
        self._node.get_logger().info(f"{self._param_label} ok")
        return True

    def _begin_simple_action(self, step: dict) -> None:
        kind = str(step.get("skill", ""))
        profile = str(step.get("profile", ""))
        if kind == "prepare" and self._step_index > 0:
            self._refresh_prepare_client()
        self._action_label = f"{kind}:{profile}"
        self._node.get_logger().info(f"Dispatching action {self._action_label}")
        step_timeout = step.get("timeout_s")
        self._action_timeout = (
            float(step_timeout) if step_timeout is not None else self._node._result_timeout()
        )
        self._send_future = None
        self._goal_handle = None
        self._result_future = None
        self._pending_goal = self._build_goal(kind, profile, step)
        self._pending_client_key = kind
        self._server_deadline = time.time() + self._node._wait_server_timeout()
        self._phase = _Phase.ACTION_CHECK_SERVER

    def _build_goal(self, kind: str, profile: str, step: dict):
        if kind == "handle_approach":
            goal = ExecuteHandleApproach.Goal()
            goal.profile = profile
            goal.use_perception = bool(step.get("use_perception", True))
            lock_timeout = step.get("lock_timeout_s")
            goal.lock_timeout_s = (
                float(lock_timeout)
                if lock_timeout is not None
                else float(self._node.get_parameter("handle_approach_lock_timeout_s").value)
            )
            return goal
        if kind == "prepare":
            goal = ExecuteTofuPrepare.Goal()
            goal.profile = profile
            goal.use_vision = True
            timeout = step.get("vision_timeout_s")
            goal.timeout_s = (
                float(timeout)
                if timeout is not None
                else float(self._node.get_parameter("vision_timeout_s").value)
            )
            return goal
        if kind == "second_cross_cut":
            goal = ExecuteTofuCutRound.Goal()
            goal.profile = profile
            return goal
        if kind == "vertical_cut":
            goal = ExecuteTofuVerticalCut.Goal()
            goal.profile = profile
            return goal
        if kind == "cucumber_hold":
            goal = ExecuteCucumberHold.Goal()
            goal.profile = profile
            goal.use_vision = profile != "release"
            goal.timeout_s = float(self._node.get_parameter("vision_timeout_s").value)
            return goal
        if kind == "pick_place":
            goal = ExecutePickPlace.Goal()
            goal.profile = profile
            timeout = step.get("timeout_s")
            goal.timeout_s = (
                float(timeout)
                if timeout is not None
                else float(self._node.get_parameter("vision_timeout_s").value)
            )
            return goal
        if kind == "sauce_pour":
            goal = ExecuteSaucePour.Goal()
            goal.profile = profile
            goal.use_vision = bool(step.get("use_vision", True))
            goal.replay_only = bool(step.get("replay_only", False))
            timeout = step.get("timeout_s")
            goal.timeout_s = (
                float(timeout) if timeout is not None else self._node._result_timeout()
            )
            return goal
        raise ValueError(f"unknown action kind: {kind}")

    def _tick_action_check_server(self) -> None:
        client = self._clients[self._pending_client_key]
        if client.server_is_ready():
            self._node.get_logger().info(
                f"Action server ready for {self._action_label}, sending goal …"
            )
            self._phase = _Phase.ACTION_SEND
            self._send_deadline = time.time() + self._node._send_goal_timeout()
            return
        if time.time() >= self._server_deadline:
            self._fail(
                f"Action server not available for {self._action_label} "
                f"(waited {self._node._wait_server_timeout():.1f}s)"
            )

    def _tick_action_send(self) -> None:
        client = self._clients[self._pending_client_key]
        if self._send_future is None:

            def _feedback_cb(feedback_msg):
                fb = feedback_msg.feedback
                if (
                    self._pending_client_key == "handle_approach"
                    and fb.current_stage == "handle_locked"
                    and self._should_auto_start_tofu_perception()
                ):
                    self._tofu_perception_lock_feedback_seen = True
                    self._node.get_logger().info(
                        "handle_approach locked handle; starting tofu perception in parallel"
                    )
                    self._begin_start_tofu_perception()
                if not self._node._feedback_enabled():
                    return
                self._node.get_logger().info(
                    f"{self._action_label} feedback stage={fb.current_stage} "
                    f"progress={fb.progress:.2f}"
                )

            self._send_future = client.send_goal_async(
                self._pending_goal,
                feedback_callback=_feedback_cb,
            )
            return

        if not self._send_future.done():
            self._executor.spin_once(timeout_sec=0.05)
            if time.time() >= self._send_deadline:
                self._fail(
                    f"send {self._action_label} timeout ({self._node._send_goal_timeout():.1f}s) "
                    "(prepare server busy? check tofu_prepare_node for 'goal request received')"
                )
            return

        self._goal_handle = self._send_future.result()
        self._send_future = None
        if self._goal_handle is None or not self._goal_handle.accepted:
            self._fail(f"{self._action_label} goal rejected")
            return
        self._node.get_logger().info(f"Goal accepted by server: {self._action_label}")
        self._result_future = self._goal_handle.get_result_async()
        self._result_deadline = time.time() + self._action_timeout
        self._phase = _Phase.ACTION_WAIT_RESULT

    def _tick_action_wait_result(self) -> None:
        if self._result_future is None:
            self._fail(f"{self._action_label}: missing result future")
            return
        if not self._result_future.done():
            if time.time() >= self._result_deadline:
                self._goal_handle.cancel_goal_async()
                self._fail(f"wait {self._action_label} timeout ({self._action_timeout:.1f}s)")
            return

        wrapped = self._result_future.result()
        result = wrapped.result
        self._result_future = None
        self._goal_handle = None
        if not result.success:
            self._fail(f"{self._action_label} failed: {result.message}")
            return
        self._node.get_logger().info(f"{self._action_label} success")
        if self._pending_client_key == "handle_approach" and self._should_auto_start_tofu_perception():
            self._begin_start_tofu_perception()
            return
        self._advance_step()

    def _begin_cut_round(self, step: dict) -> None:
        profile = str(step.get("profile", ""))
        round_index = int(step.get("round_index", 0)) or profile_round_index(profile)
        self._action_label = f"cut_round:{profile}"
        self._cut_round = {
            "profile": profile,
            "round_index": round_index,
            "waiting_for_resume": False,
            "resume_handled": False,
            "operator_active": False,
            "send_future": None,
            "goal_handle": None,
            "result_future": None,
            "operator_continue_file": None,
            "operator_hint_at": 0.0,
        }
        self._server_deadline = time.time() + self._node._wait_server_timeout()
        self._phase = _Phase.CUT_ROUND

    def _tick_cut_round(self) -> None:
        state = self._cut_round
        client = self._clients["cut_round"]

        if state["send_future"] is None and state["goal_handle"] is None:
            if not client.server_is_ready():
                if time.time() >= self._server_deadline:
                    self._fail("Cut round action server not available (timeout)")
                return
            goal = ExecuteTofuCutRound.Goal()
            goal.profile = state["profile"]

            def _feedback_cb(feedback_msg):
                fb = feedback_msg.feedback
                state["waiting_for_resume"] = bool(fb.waiting_for_resume)
                if self._node._feedback_enabled():
                    self._node.get_logger().info(
                        f"{self._action_label} feedback stage={fb.current_stage} "
                        f"progress={fb.progress:.2f} waiting_for_resume={fb.waiting_for_resume} "
                        f"round_index={fb.round_index}"
                    )

            state["send_future"] = client.send_goal_async(goal, feedback_callback=_feedback_cb)
            state["send_deadline"] = time.time() + self._node._send_goal_timeout()
            return

        if state["send_future"] is not None:
            if not state["send_future"].done():
                self._executor.spin_once(timeout_sec=0.05)
                if time.time() >= state["send_deadline"]:
                    self._fail(f"send {self._action_label} timeout")
                return
            gh = state["send_future"].result()
            state["send_future"] = None
            if gh is None or not gh.accepted:
                self._fail(f"{self._action_label} goal rejected")
                return
            state["goal_handle"] = gh
            state["result_future"] = gh.get_result_async()
            state["result_deadline"] = time.time() + self._node._result_timeout()
            return

        if state["operator_active"]:
            self._tick_cut_round_operator_wait(state)
            return

        if state["waiting_for_resume"] and not state["resume_handled"]:
            wait_cfg = dict(self._node._operator_wait.get(state["profile"], {}))
            continue_file, err = operator_wait_begin(self._node, state["profile"], wait_cfg)
            if err:
                self._fail(f"Operator wait setup failed: {err}")
                state["goal_handle"].cancel_goal_async()
                return
            state["operator_continue_file"] = continue_file
            state["operator_hint_at"] = time.time()
            state["operator_active"] = True
            return

        if state.get("resume_pending"):
            if not self._resume_client.service_is_ready():
                if time.time() >= state["resume_deadline"]:
                    state["goal_handle"].cancel_goal_async()
                    self._fail("Resume service not available")
                return
            if state.get("resume_future") is None:
                req = ResumeTofuCutRound.Request()
                req.round_index = int(state["round_index"])
                state["resume_future"] = self._resume_client.call_async(req)
                return
            if not state["resume_future"].done():
                return
            resp = state["resume_future"].result()
            state["resume_future"] = None
            state["resume_pending"] = False
            if resp is None or not resp.accepted:
                msg = resp.message if resp else "empty response"
                state["goal_handle"].cancel_goal_async()
                self._fail(f"Resume rejected: {msg}")
                return
            self._node.get_logger().info(
                f"Resume accepted: round_index={state['round_index']}"
            )
            state["resume_handled"] = True
            state["waiting_for_resume"] = False
            return

        if state["result_future"] is not None:
            if not state["result_future"].done():
                if time.time() >= state["result_deadline"]:
                    state["goal_handle"].cancel_goal_async()
                    self._fail(f"{self._action_label} result timeout")
                return
            wrapped = state["result_future"].result()
            result = wrapped.result
            if not result.success:
                self._fail(f"{self._action_label} failed: {result.message}")
                return
            self._node.get_logger().info(f"{self._action_label} success")
            self._advance_step()

    def _tick_cut_round_operator_wait(self, state: dict) -> None:
        continue_file = state["operator_continue_file"]
        if continue_file and operator_wait_poll(self._node, continue_file):
            source = operator_wait_ack_source(self._node, continue_file)
            self._node._operator_continue_requested = False
            self._node.get_logger().info(
                f"Operator continue accepted ({state['profile']}): {source}"
            )
            ok, msg = operator_wait_end(self._node, continue_file)
            state["operator_continue_file"] = None
            state["operator_active"] = False
            if not ok:
                state["goal_handle"].cancel_goal_async()
                self._fail(f"Operator wait cleanup failed: {msg}")
                return
            state["resume_pending"] = True
            state["resume_deadline"] = time.time() + self._node._wait_server_timeout()
            state["resume_future"] = None
            return

        now = time.time()
        if continue_file and now - state["operator_hint_at"] >= 15.0:
            self._node.get_logger().info(
                f"Still waiting [{state['profile']}] ({now - state['operator_hint_at']:.0f}s): "
                f"touch {continue_file} OR "
                "ros2 service call /cuttofo_operator/continue std_srvs/srv/Trigger"
            )
            state["operator_hint_at"] = now
