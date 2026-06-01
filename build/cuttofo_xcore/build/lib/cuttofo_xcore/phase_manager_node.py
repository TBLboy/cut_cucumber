from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Callable

import rclpy
from rclpy.action import ActionClient
from rclpy.node import Node
from std_msgs.msg import Bool, String

from cuttofo_lbot_interfaces.action import ExecuteKnifeCut, MoveToPreparePose
from cuttofo_lbot_interfaces.msg import TofuState
from cuttofo_xcore.config_loader import load_config


PHASE_IDLE = "IDLE"
PHASE_1_GRAB_KNIFE = "PHASE_1_GRAB_KNIFE"
PHASE_2_MOVE_TO_PREPARE = "PHASE_2_MOVE_TO_PREPARE"
PHASE_3_FIRST_CUT = "PHASE_3_FIRST_CUT"
PHASE_4_ROTATE_TOFU = "PHASE_4_ROTATE_TOFU"
PHASE_5_SECOND_CUT = "PHASE_5_SECOND_CUT"
PHASE_6_ROTATE_TOFU = "PHASE_6_ROTATE_TOFU"
PHASE_7_THIRD_CUT = "PHASE_7_THIRD_CUT"
PHASE_DONE = "DONE"
PHASE_ERROR = "ERROR"


@dataclass
class PhaseContext:
    current_phase: str = PHASE_IDLE
    previous_phase: str = PHASE_IDLE
    tofu_health: int = TofuState.HEALTH_LOST
    tofu_valid: bool = False
    knife_grabbed: bool = False
    tofu_rotated: bool = False
    prepare_done: bool = False
    prepare_next_phase: str = PHASE_3_FIRST_CUT
    phase2_goal_active: bool = False
    cut_goal_active: bool = False
    publish_cutting_start: bool = True
    skip_return_motion: bool = False
    error_reason: str = ""


class PhaseHandler:
    def __init__(
        self,
        name: str,
        can_enter: Callable[[PhaseContext], bool] | None = None,
        next_phase: str | None = None,
    ):
        self.name = name
        self.can_enter = can_enter or (lambda _ctx: True)
        self.next_phase = next_phase


class PhaseManagerNode(Node):
    """State machine for the full tofu demo flow."""

    def __init__(self):
        super().__init__("phase_manager_node")

        self.declare_parameter("start_phase", PHASE_1_GRAB_KNIFE)
        self.declare_parameter("manual_phase_override", False)
        self.declare_parameter("manual_jump_phase", PHASE_IDLE)
        self.declare_parameter("auto_advance", True)
        self.declare_parameter("plane_angle_deg", 40.0)
        self.declare_parameter("edge_align", False)
        self.declare_parameter("offset_a", 0.03)
        self.declare_parameter("vertical_offset", 0.03)
        self.declare_parameter("phase2_timeout_s", 5.0)

        self._ctx = PhaseContext(current_phase=self.get_parameter("start_phase").value)
        if self._ctx.current_phase in (PHASE_4_ROTATE_TOFU, PHASE_6_ROTATE_TOFU):
            self._ctx.skip_return_motion = True
            self._ctx.prepare_next_phase = PHASE_5_SECOND_CUT if self._ctx.current_phase == PHASE_4_ROTATE_TOFU else PHASE_7_THIRD_CUT
            self._ctx.publish_cutting_start = False
        self._config = load_config()
        self._manual_override = bool(self.get_parameter("manual_phase_override").value)
        self._manual_jump_phase = str(self.get_parameter("manual_jump_phase").value)
        self._auto_advance = bool(self.get_parameter("auto_advance").value)
        self._handlers = self._build_handlers()

        self._knife_sub = self.create_subscription(Bool, "/knife_grabbed", self._on_knife_grabbed, 10)
        self._tofu_sub = self.create_subscription(TofuState, "/tofu_state", self._on_tofu_state, 10)
        self._rotated_sub = self.create_subscription(Bool, "/tofu_rotated", self._on_tofu_rotated, 10)
        self._jump_sub = self.create_subscription(String, "/phase_jump", self._on_phase_jump, 10)

        self._prepare_client = ActionClient(self, MoveToPreparePose, "/move_to_prepare_pose")
        self._cut_client = ActionClient(self, ExecuteKnifeCut, "/execute_knife_cut")

        self._phase_pub = self.create_publisher(String, "/phase_state", 10)
        self._status_pub = self.create_publisher(String, "/phase_status", 10)
        self._cutting_start_pub = self.create_publisher(Bool, "/cutting_start", 10)
        self._timer = self.create_timer(0.5, self._publish_state)

        self.get_logger().info(
            f"PhaseManager started: phase={self._ctx.current_phase} auto_advance={self._auto_advance} manual_override={self._manual_override}"
        )

    def _build_handlers(self) -> dict[str, PhaseHandler]:
        return {
            PHASE_IDLE: PhaseHandler(PHASE_IDLE),
            PHASE_1_GRAB_KNIFE: PhaseHandler(
                PHASE_1_GRAB_KNIFE,
                can_enter=lambda ctx: ctx.knife_grabbed,
                next_phase=PHASE_2_MOVE_TO_PREPARE,
            ),
            PHASE_2_MOVE_TO_PREPARE: PhaseHandler(
                PHASE_2_MOVE_TO_PREPARE,
                can_enter=lambda ctx: ctx.prepare_done,
                next_phase=None,
            ),
            PHASE_3_FIRST_CUT: PhaseHandler(
                PHASE_3_FIRST_CUT,
                can_enter=lambda ctx: False,
                next_phase=None,
            ),
            PHASE_4_ROTATE_TOFU: PhaseHandler(
                PHASE_4_ROTATE_TOFU,
                can_enter=lambda ctx: False,
                next_phase=None,
            ),
            PHASE_5_SECOND_CUT: PhaseHandler(
                PHASE_5_SECOND_CUT,
                can_enter=lambda ctx: False,
                next_phase=None,
            ),
            PHASE_6_ROTATE_TOFU: PhaseHandler(
                PHASE_6_ROTATE_TOFU,
                can_enter=lambda ctx: False,
                next_phase=None,
            ),
            PHASE_7_THIRD_CUT: PhaseHandler(
                PHASE_7_THIRD_CUT,
                can_enter=lambda ctx: False,
                next_phase=None,
            ),
            PHASE_DONE: PhaseHandler(PHASE_DONE),
            PHASE_ERROR: PhaseHandler(PHASE_ERROR),
        }

    def _on_knife_grabbed(self, msg: Bool):
        self._ctx.knife_grabbed = bool(msg.data)

    def _on_tofu_state(self, msg: TofuState):
        self._ctx.tofu_health = int(msg.health_state)
        self._ctx.tofu_valid = bool(msg.is_valid)
        if msg.is_valid:
            self.get_logger().debug(
                f"Tofu state update: health={int(msg.health_state)} age={float(msg.last_update_age):.2f}s stable={int(msg.stable_frames)}"
            )

    def _on_tofu_rotated(self, msg: Bool):
        self._ctx.tofu_rotated = bool(msg.data)

    def _on_phase_jump(self, msg: String):
        target = msg.data.strip()
        self._set_phase(target, reason="manual_topic_jump")

    def _set_phase(self, target: str, reason: str):
        if target not in self._handlers:
            self._ctx.error_reason = f"unknown phase: {target}"
            self._set_phase(PHASE_ERROR, reason="invalid_phase")
            return
        if target == self._ctx.current_phase:
            return

        self._ctx.previous_phase = self._ctx.current_phase
        self._ctx.current_phase = target

        if target not in (PHASE_4_ROTATE_TOFU, PHASE_6_ROTATE_TOFU):
            self._ctx.skip_return_motion = False

        if target == PHASE_2_MOVE_TO_PREPARE:
            self._ctx.prepare_done = False
            self._ctx.phase2_goal_active = False
            if self._ctx.previous_phase not in (PHASE_4_ROTATE_TOFU, PHASE_6_ROTATE_TOFU):
                self._ctx.prepare_next_phase = PHASE_3_FIRST_CUT
                self._ctx.publish_cutting_start = True
        elif target == PHASE_3_FIRST_CUT:
            self._ctx.cut_goal_active = False
        elif target == PHASE_4_ROTATE_TOFU:
            self._ctx.tofu_rotated = False
            self._ctx.cut_goal_active = False
            if reason == "manual_topic_jump":
                self._ctx.skip_return_motion = True
                self._ctx.prepare_next_phase = PHASE_5_SECOND_CUT
                self._ctx.publish_cutting_start = False
                try:
                    if os.path.exists("/tmp/cuttofo_phase4_continue"):
                        os.unlink("/tmp/cuttofo_phase4_continue")
                except OSError:
                    pass
        elif target == PHASE_5_SECOND_CUT:
            self._ctx.cut_goal_active = False
        elif target == PHASE_6_ROTATE_TOFU:
            self._ctx.tofu_rotated = False
            self._ctx.cut_goal_active = False
            if reason == "manual_topic_jump":
                self._ctx.skip_return_motion = True
                self._ctx.prepare_next_phase = PHASE_7_THIRD_CUT
                self._ctx.publish_cutting_start = False
                try:
                    if os.path.exists("/tmp/cuttofo_phase6_continue"):
                        os.unlink("/tmp/cuttofo_phase6_continue")
                except OSError:
                    pass
        elif target == PHASE_7_THIRD_CUT:
            self._ctx.cut_goal_active = False
        elif target == PHASE_DONE:
            self._ctx.cut_goal_active = False
            self._ctx.phase2_goal_active = False

        if target in (
            PHASE_3_FIRST_CUT,
            PHASE_4_ROTATE_TOFU,
            PHASE_5_SECOND_CUT,
            PHASE_6_ROTATE_TOFU,
            PHASE_7_THIRD_CUT,
        ):
            self.get_logger().info(f"Entered {target}; reason={reason}")

        self.get_logger().info(
            f"Phase transition: {self._ctx.previous_phase} -> {self._ctx.current_phase} ({reason})"
        )

    def _advance_if_ready(self):
        if not self._auto_advance:
            return
        handler = self._handlers.get(self._ctx.current_phase)
        if handler is None or handler.next_phase is None:
            return
        if handler.can_enter(self._ctx):
            self._set_phase(handler.next_phase, reason="condition_met")

    def _tick_current_phase(self):
        if self._ctx.current_phase == PHASE_2_MOVE_TO_PREPARE:
            self._tick_phase2_prepare()
        elif self._ctx.current_phase == PHASE_3_FIRST_CUT:
            self._tick_phase3_cut()
        elif self._ctx.current_phase == PHASE_4_ROTATE_TOFU:
            self._tick_phase4_return()
        elif self._ctx.current_phase == PHASE_5_SECOND_CUT:
            self._tick_phase5_cut()
        elif self._ctx.current_phase == PHASE_6_ROTATE_TOFU:
            self._tick_phase6_return()
        elif self._ctx.current_phase == PHASE_7_THIRD_CUT:
            self._tick_phase7_cut()

    def _tick_phase2_prepare(self):
        if self._ctx.prepare_done or self._ctx.phase2_goal_active:
            return
        if not self._ctx.tofu_valid:
            self.get_logger().debug("Phase2 waiting for valid tofu state")
            return
        if not self._prepare_client.wait_for_server(timeout_sec=0.0):
            self.get_logger().debug("Phase2 waiting for /move_to_prepare_pose action server")
            return

        prepare_cfg = self._prepare_cfg_for_current_step()

        goal_msg = MoveToPreparePose.Goal()
        goal_msg.use_vision = True
        goal_msg.plane_angle_deg = float(prepare_cfg.get("plane_angle_deg", self.get_parameter("plane_angle_deg").value))
        goal_msg.edge_align = bool(prepare_cfg.get("edge_align", self.get_parameter("edge_align").value))
        goal_msg.offset_a = float(prepare_cfg.get("offset_a", self.get_parameter("offset_a").value))
        goal_msg.vertical_offset = float(prepare_cfg.get("vertical_offset", self.get_parameter("vertical_offset").value))
        goal_msg.timeout_s = float(self.get_parameter("phase2_timeout_s").value)
        goal_msg.candidate_count = int(prepare_cfg.get("candidate_count", 0))
        goal_msg.preview_steps = int(prepare_cfg.get("preview_steps", 0))
        goal_msg.cut_depth = float(prepare_cfg.get("cut_depth", 0.0))
        goal_msg.safety_margin_deg = float(prepare_cfg.get("safety_margin_deg", 0.0))
        goal_msg.joint_speed = float(prepare_cfg.get("joint_speed", 0.0))
        goal_msg.arrival_tolerance_deg = float(prepare_cfg.get("arrival_tolerance_deg", 0.0))
        goal_msg.arrival_timeout_s = float(prepare_cfg.get("arrival_timeout_s", 0.0))

        self._ctx.phase2_goal_active = True
        self.get_logger().info(
            f"Phase2 sending prepare goal: cfg={prepare_cfg.get('_name', 'phase2_prepare')} plane={goal_msg.plane_angle_deg:.1f} "
            f"edge_align={goal_msg.edge_align} offset_a={goal_msg.offset_a:.3f} vertical_offset={goal_msg.vertical_offset:.3f} "
            f"candidate_count={goal_msg.candidate_count} timeout={goal_msg.timeout_s:.1f}s"
        )
        future = self._prepare_client.send_goal_async(goal_msg, feedback_callback=self._phase2_feedback_callback)
        future.add_done_callback(self._phase2_goal_response_callback)

    def _prepare_cfg_for_current_step(self) -> dict:
        cutting = self._config.get("cutting", {})
        if self._ctx.prepare_next_phase == PHASE_7_THIRD_CUT:
            cfg = dict(cutting.get("phase6_prepare", cutting.get("phase2_prepare", {})))
            cfg["_name"] = "phase6_prepare"
            return cfg
        cfg = dict(cutting.get("phase2_prepare", {}))
        cfg["_name"] = "phase2_prepare"
        return cfg

    def _tick_phase3_cut(self):
        if self._ctx.cut_goal_active:
            return
        if not self._cut_client.wait_for_server(timeout_sec=0.0):
            self.get_logger().debug("Phase3 waiting for /execute_knife_cut action server")
            return

        goal_msg = ExecuteKnifeCut.Goal()
        goal_msg.phase_name = PHASE_3_FIRST_CUT
        self._ctx.cut_goal_active = True
        self.get_logger().info("Phase3 sending cut goal")
        future = self._cut_client.send_goal_async(goal_msg, feedback_callback=self._phase3_feedback_callback)
        future.add_done_callback(self._phase3_goal_response_callback)

    def _tick_phase5_cut(self):
        if self._ctx.cut_goal_active:
            return
        if not self._cut_client.wait_for_server(timeout_sec=0.0):
            self.get_logger().debug("Phase5 waiting for /execute_knife_cut action server")
            return

        goal_msg = ExecuteKnifeCut.Goal()
        goal_msg.phase_name = PHASE_5_SECOND_CUT
        self._ctx.cut_goal_active = True
        self.get_logger().info("Phase5 sending cut goal")
        future = self._cut_client.send_goal_async(goal_msg, feedback_callback=self._phase5_feedback_callback)
        future.add_done_callback(self._phase5_goal_response_callback)

    def _tick_phase6_return(self):
        if self._ctx.skip_return_motion:
            if os.path.exists("/tmp/cuttofo_phase6_continue"):
                self.get_logger().info("Phase6 jump: continue file detected")
                self._ctx.skip_return_motion = False
                self._ctx.tofu_rotated = True
                self._set_phase(PHASE_2_MOVE_TO_PREPARE, reason="phase6_jump_continue")
            return
        if self._ctx.cut_goal_active:
            return
        if not self._cut_client.wait_for_server(timeout_sec=0.0):
            self.get_logger().debug("Phase6 waiting for /execute_knife_cut action server")
            return

        goal_msg = ExecuteKnifeCut.Goal()
        goal_msg.phase_name = PHASE_6_ROTATE_TOFU
        self._ctx.cut_goal_active = True
        self.get_logger().info("Phase6 sending return-to-prepare goal")
        future = self._cut_client.send_goal_async(goal_msg, feedback_callback=self._phase6_feedback_callback)
        future.add_done_callback(self._phase6_goal_response_callback)

    def _tick_phase7_cut(self):
        if self._ctx.cut_goal_active:
            return
        if not self._cut_client.wait_for_server(timeout_sec=0.0):
            self.get_logger().debug("Phase7 waiting for /execute_knife_cut action server")
            return

        goal_msg = ExecuteKnifeCut.Goal()
        goal_msg.phase_name = PHASE_7_THIRD_CUT
        self._ctx.cut_goal_active = True
        self.get_logger().info("Phase7 sending vertical cut goal")
        future = self._cut_client.send_goal_async(goal_msg, feedback_callback=self._phase7_feedback_callback)
        future.add_done_callback(self._phase7_goal_response_callback)

    def _tick_phase4_return(self):
        if self._ctx.skip_return_motion:
            if os.path.exists("/tmp/cuttofo_phase4_continue"):
                self.get_logger().info("Phase4 jump: continue file detected")
                self._ctx.skip_return_motion = False
                self._ctx.tofu_rotated = True
                self._set_phase(PHASE_2_MOVE_TO_PREPARE, reason="phase4_jump_continue")
            return
        if self._ctx.cut_goal_active:
            return
        if not self._cut_client.wait_for_server(timeout_sec=0.0):
            self.get_logger().debug("Phase4 waiting for /execute_knife_cut action server")
            return

        goal_msg = ExecuteKnifeCut.Goal()
        goal_msg.phase_name = PHASE_4_ROTATE_TOFU
        self._ctx.cut_goal_active = True
        self.get_logger().info("Phase4 sending return-to-prepare goal")
        future = self._cut_client.send_goal_async(goal_msg, feedback_callback=self._phase4_feedback_callback)
        future.add_done_callback(self._phase4_goal_response_callback)

    def _phase2_feedback_callback(self, feedback_msg):
        fb = feedback_msg.feedback
        self.get_logger().debug(
            f"Phase2 feedback: {fb.current_phase} {fb.progress * 100.0:.0f}%"
        )

    def _phase3_feedback_callback(self, feedback_msg):
        fb = feedback_msg.feedback
        self.get_logger().debug(
            f"Phase3 feedback: {fb.current_phase} {fb.progress * 100.0:.0f}% waypoint={int(fb.waypoint_index)}/{int(fb.waypoint_count)}"
        )

    def _phase5_feedback_callback(self, feedback_msg):
        fb = feedback_msg.feedback
        self.get_logger().debug(
            f"Phase5 feedback: {fb.current_phase} {fb.progress * 100.0:.0f}% waypoint={int(fb.waypoint_index)}/{int(fb.waypoint_count)}"
        )

    def _phase4_feedback_callback(self, feedback_msg):
        fb = feedback_msg.feedback
        self.get_logger().debug(
            f"Phase4 feedback: {fb.current_phase} {fb.progress * 100.0:.0f}% waypoint={int(fb.waypoint_index)}/{int(fb.waypoint_count)}"
        )

    def _phase6_feedback_callback(self, feedback_msg):
        fb = feedback_msg.feedback
        self.get_logger().debug(
            f"Phase6 feedback: {fb.current_phase} {fb.progress * 100.0:.0f}% waypoint={int(fb.waypoint_index)}/{int(fb.waypoint_count)}"
        )

    def _phase7_feedback_callback(self, feedback_msg):
        fb = feedback_msg.feedback
        self.get_logger().debug(
            f"Phase7 feedback: {fb.current_phase} {fb.progress * 100.0:.0f}% waypoint={int(fb.waypoint_index)}/{int(fb.waypoint_count)}"
        )

    def _phase2_goal_response_callback(self, future):
        try:
            goal_handle = future.result()
        except Exception as exc:
            self._ctx.phase2_goal_active = False
            self._ctx.error_reason = f"phase2 goal send failed: {exc}"
            self._set_phase(PHASE_ERROR, reason="phase2_goal_send_failed")
            return
        if goal_handle is None or not goal_handle.accepted:
            self._ctx.phase2_goal_active = False
            self._ctx.error_reason = "phase2 goal rejected"
            self._set_phase(PHASE_ERROR, reason="phase2_goal_rejected")
            return
        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self._phase2_result_callback)

    def _phase3_goal_response_callback(self, future):
        try:
            goal_handle = future.result()
        except Exception as exc:
            self._ctx.cut_goal_active = False
            self._ctx.error_reason = f"phase3 goal send failed: {exc}"
            self._set_phase(PHASE_ERROR, reason="phase3_goal_send_failed")
            return
        if goal_handle is None or not goal_handle.accepted:
            self._ctx.cut_goal_active = False
            self._ctx.error_reason = "phase3 goal rejected"
            self._set_phase(PHASE_ERROR, reason="phase3_goal_rejected")
            return
        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self._phase3_result_callback)

    def _phase5_goal_response_callback(self, future):
        try:
            goal_handle = future.result()
        except Exception as exc:
            self._ctx.cut_goal_active = False
            self._ctx.error_reason = f"phase5 goal send failed: {exc}"
            self._set_phase(PHASE_ERROR, reason="phase5_goal_send_failed")
            return
        if goal_handle is None or not goal_handle.accepted:
            self._ctx.cut_goal_active = False
            self._ctx.error_reason = "phase5 goal rejected"
            self._set_phase(PHASE_ERROR, reason="phase5_goal_rejected")
            return
        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self._phase5_result_callback)

    def _phase4_goal_response_callback(self, future):
        try:
            goal_handle = future.result()
        except Exception as exc:
            self._ctx.cut_goal_active = False
            self._ctx.error_reason = f"phase4 goal send failed: {exc}"
            self._set_phase(PHASE_ERROR, reason="phase4_goal_send_failed")
            return
        if goal_handle is None or not goal_handle.accepted:
            self._ctx.cut_goal_active = False
            self._ctx.error_reason = "phase4 goal rejected"
            self._set_phase(PHASE_ERROR, reason="phase4_goal_rejected")
            return
        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self._phase4_result_callback)

    def _phase6_goal_response_callback(self, future):
        try:
            goal_handle = future.result()
        except Exception as exc:
            self._ctx.cut_goal_active = False
            self._ctx.error_reason = f"phase6 goal send failed: {exc}"
            self._set_phase(PHASE_ERROR, reason="phase6_goal_send_failed")
            return
        if goal_handle is None or not goal_handle.accepted:
            self._ctx.cut_goal_active = False
            self._ctx.error_reason = "phase6 goal rejected"
            self._set_phase(PHASE_ERROR, reason="phase6_goal_rejected")
            return
        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self._phase6_result_callback)

    def _phase7_goal_response_callback(self, future):
        try:
            goal_handle = future.result()
        except Exception as exc:
            self._ctx.cut_goal_active = False
            self._ctx.error_reason = f"phase7 goal send failed: {exc}"
            self._set_phase(PHASE_ERROR, reason="phase7_goal_send_failed")
            return
        if goal_handle is None or not goal_handle.accepted:
            self._ctx.cut_goal_active = False
            self._ctx.error_reason = "phase7 goal rejected"
            self._set_phase(PHASE_ERROR, reason="phase7_goal_rejected")
            return
        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self._phase7_result_callback)

    def _phase2_result_callback(self, future):
        self._ctx.phase2_goal_active = False
        try:
            result = future.result().result
        except Exception as exc:
            self._ctx.error_reason = f"phase2 result failed: {exc}"
            self._set_phase(PHASE_ERROR, reason="phase2_result_failed")
            return
        if not result.success:
            self._ctx.error_reason = f"phase2 failed: {result.message}"
            self._set_phase(PHASE_ERROR, reason="phase2_failed")
            return
        self._ctx.prepare_done = True
        self.get_logger().info(f"Phase2 prepare pose reached: {result.message}")
        next_phase = self._ctx.prepare_next_phase
        if next_phase == PHASE_3_FIRST_CUT and self._ctx.publish_cutting_start:
            self._cutting_start_pub.publish(Bool(data=True))
        if next_phase == PHASE_5_SECOND_CUT:
            self.get_logger().info("Phase2 re-prepare complete; proceeding to Phase5")
        elif next_phase == PHASE_7_THIRD_CUT:
            self.get_logger().info("Phase2 re-prepare complete; proceeding to Phase7 vertical cut")
        self._set_phase(next_phase, reason="phase2_done")

    def _phase3_result_callback(self, future):
        self._ctx.cut_goal_active = False
        try:
            result = future.result().result
        except Exception as exc:
            self._ctx.error_reason = f"phase3 result failed: {exc}"
            self._set_phase(PHASE_ERROR, reason="phase3_result_failed")
            return
        if not result.success:
            self._ctx.error_reason = f"phase3 failed: {result.message}"
            self._set_phase(PHASE_ERROR, reason="phase3_failed")
            return
        self.get_logger().info(f"Phase3 cut complete: {result.message}")
        self._set_phase(PHASE_4_ROTATE_TOFU, reason="phase3_done")

    def _phase5_result_callback(self, future):
        self._ctx.cut_goal_active = False
        try:
            result = future.result().result
        except Exception as exc:
            self._ctx.error_reason = f"phase5 result failed: {exc}"
            self._set_phase(PHASE_ERROR, reason="phase5_result_failed")
            return
        if not result.success:
            self._ctx.error_reason = f"phase5 failed: {result.message}"
            self._set_phase(PHASE_ERROR, reason="phase5_failed")
            return
        self.get_logger().info(f"Phase5 cut complete: {result.message}")
        self._set_phase(PHASE_6_ROTATE_TOFU, reason="phase5_done")

    def _phase4_result_callback(self, future):
        self._ctx.cut_goal_active = False
        try:
            result = future.result().result
        except Exception as exc:
            self._ctx.error_reason = f"phase4 result failed: {exc}"
            self._set_phase(PHASE_ERROR, reason="phase4_result_failed")
            return
        if not result.success:
            self._ctx.error_reason = f"phase4 failed: {result.message}"
            self._set_phase(PHASE_ERROR, reason="phase4_failed")
            return
        self._ctx.tofu_rotated = True
        self.get_logger().info(f"Phase4 return-to-prepare complete: {result.message}")
        self._ctx.prepare_next_phase = PHASE_5_SECOND_CUT
        self._ctx.publish_cutting_start = False
        self._set_phase(PHASE_2_MOVE_TO_PREPARE, reason="phase4_done_reprepare")

    def _phase6_result_callback(self, future):
        self._ctx.cut_goal_active = False
        try:
            result = future.result().result
        except Exception as exc:
            self._ctx.error_reason = f"phase6 result failed: {exc}"
            self._set_phase(PHASE_ERROR, reason="phase6_result_failed")
            return
        if not result.success:
            self._ctx.error_reason = f"phase6 failed: {result.message}"
            self._set_phase(PHASE_ERROR, reason="phase6_failed")
            return
        self._ctx.tofu_rotated = True
        self.get_logger().info(f"Phase6 return-to-prepare complete: {result.message}")
        self._ctx.prepare_next_phase = PHASE_7_THIRD_CUT
        self._ctx.publish_cutting_start = False
        self._set_phase(PHASE_2_MOVE_TO_PREPARE, reason="phase6_done_reprepare")

    def _phase7_result_callback(self, future):
        self._ctx.cut_goal_active = False
        try:
            result = future.result().result
        except Exception as exc:
            self._ctx.error_reason = f"phase7 result failed: {exc}"
            self._set_phase(PHASE_ERROR, reason="phase7_result_failed")
            return
        if not result.success:
            self._ctx.error_reason = f"phase7 failed: {result.message}"
            self._set_phase(PHASE_ERROR, reason="phase7_failed")
            return
        self.get_logger().info(f"Phase7 vertical cut complete: {result.message}")
        self._set_phase(PHASE_DONE, reason="phase7_done")

    def _publish_state(self):
        if self._manual_override and self._manual_jump_phase != PHASE_IDLE:
            self._set_phase(self._manual_jump_phase, reason="manual_override")

        self._tick_current_phase()
        self._advance_if_ready()

        phase_msg = String()
        phase_msg.data = self._ctx.current_phase
        self._phase_pub.publish(phase_msg)

        status = String()
        status.data = (
            f"phase={self._ctx.current_phase};"
            f"previous={self._ctx.previous_phase};"
            f"tofu_valid={self._ctx.tofu_valid};"
            f"tofu_health={self._ctx.tofu_health};"
            f"knife_grabbed={self._ctx.knife_grabbed};"
            f"tofu_rotated={self._ctx.tofu_rotated};"
            f"prepare_done={self._ctx.prepare_done};"
            f"error={self._ctx.error_reason}"
        )
        self._status_pub.publish(status)


def main(args=None):
    rclpy.init(args=args)
    node = PhaseManagerNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
