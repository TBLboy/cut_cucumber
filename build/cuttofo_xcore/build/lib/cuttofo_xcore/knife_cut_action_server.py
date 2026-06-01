from __future__ import annotations

import logging
import math
import os
import sys
import time
from threading import Event

from rclpy.action import ActionServer, CancelResponse, GoalResponse
from rclpy.node import Node

from cuttofo_lbot_interfaces.action import ExecuteKnifeCut
from cuttofo_xcore.config_loader import get_arm_config
from cuttofo_xcore.cut_trajectory import (
    CutTrajectoryConfig,
    build_cut_waypoints,
    build_vertical_cut_waypoints,
    matrix16_to_pose,
    pose6_to_matrix16,
)
from cuttofo_xcore.xcore_arm_adapter import XcoreArmAdapter

logger = logging.getLogger(__name__)


def _phase_config(config: dict, phase_name: str) -> dict:
    cutting = config.get("cutting", {})
    return dict(cutting.get(phase_name, {}))


class KnifeCutActionServer(Node):
    def __init__(self):
        super().__init__("knife_cut_action_server")

        arm_cfg = get_arm_config()
        self._arm_side = arm_cfg["side"]
        self._arm_namespace = arm_cfg["namespace"]
        self._config = arm_cfg.get("config", {})

        self.declare_parameter("arm_namespace", self._arm_namespace)
        self.declare_parameter("phase3_name", "phase3_first_cut")
        self.declare_parameter("phase4_name", "phase4_return_to_prepare")
        self.declare_parameter("phase5_name", "phase5_second_cut")
        self.declare_parameter("phase6_name", "phase6_return_to_prepare")
        self.declare_parameter("phase7_name", "phase7_third_cut")
        self.declare_parameter("service_timeout_s", 120.0)
        self.declare_parameter("phase4_wait_for_enter", True)
        self.declare_parameter("rt_settle_delay_s", 1.0)

        self._arm: XcoreArmAdapter | None = None
        self._phase4_enter_event = Event()
        self._phase6_enter_event = Event()

        self._action_server = ActionServer(
            self,
            ExecuteKnifeCut,
            "/execute_knife_cut",
            execute_callback=self._execute_callback,
            goal_callback=self._goal_callback,
            cancel_callback=self._cancel_callback,
        )

        self.get_logger().info("KnifeCutActionServer ready")

    def _goal_callback(self, goal_request):
        return GoalResponse.ACCEPT

    def _cancel_callback(self, goal_handle):
        return CancelResponse.ACCEPT

    def _get_arm(self) -> XcoreArmAdapter | None:
        if self._arm is not None and self._arm.connected:
            return self._arm
        ns = self.get_parameter("arm_namespace").value
        self._arm = XcoreArmAdapter(self, namespace=ns, arm_side=self._arm_side)
        if not self._arm.connect():
            self._arm = None
            return None
        return self._arm

    def _current_phase_cfg(self, phase_name: str) -> dict:
        if phase_name == "PHASE_4_ROTATE_TOFU":
            return _phase_config(self._config, self.get_parameter("phase4_name").value)
        if phase_name == "PHASE_6_ROTATE_TOFU":
            return _phase_config(self._config, self.get_parameter("phase6_name").value)
        if phase_name == "PHASE_7_THIRD_CUT":
            return _phase_config(self._config, self.get_parameter("phase7_name").value)
        if phase_name == "PHASE_5_SECOND_CUT":
            return _phase_config(self._config, self.get_parameter("phase5_name").value)
        return _phase_config(self._config, self.get_parameter("phase3_name").value)

    def _return_to_prepare_waypoints(
        self, anchor_mat: list[float], phase_cfg: dict, phase_label: str
    ) -> list:
        source_phase = str(phase_cfg.get("source_phase", "phase3_first_cut"))
        source_cfg = _phase_config(self._config, source_phase)
        cycles = max(1, int(source_cfg.get("cycles", 1)))
        dx = -float(cycles - 1) * float(source_cfg.get("step_x", 0.0))
        dy = -float(cycles - 1) * float(source_cfg.get("step_y", 0.0))
        dz = -float(cycles - 1) * float(source_cfg.get("step_z", 0.0))
        return_extra_offset_m = float(phase_cfg.get("return_extra_offset_m", 0.0))
        dz += return_extra_offset_m

        target = list(anchor_mat)
        target[3] += dx
        target[7] += dy
        target[11] += dz
        self.get_logger().info(
            f"{phase_label} return-to-prepare: source={source_phase} cycles={cycles} "
            f"offset=({dx:.4f}, {dy:.4f}, {dz:.4f})m extra_z_plus={return_extra_offset_m:.4f}m"
        )
        return [matrix16_to_pose(target)]

    def _wait_joint_positions(self, phase_cfg: dict, phase_label: str) -> list[float]:
        joints = phase_cfg.get("wait_joint_positions")
        if joints is None:
            raise ValueError(f"{phase_label}.wait_joint_positions is required")
        joints = list(joints)
        if len(joints) != 7:
            raise ValueError(f"{phase_label} wait_joint_positions must contain 7 joints, got {len(joints)}")
        return [float(v) for v in joints]

    def _wait_for_enter_enabled(self, phase_cfg: dict) -> bool:
        if "wait_for_enter" in phase_cfg:
            return bool(phase_cfg.get("wait_for_enter"))
        return bool(self.get_parameter("phase4_wait_for_enter").value)

    def _settle_before_rt(self, phase_name: str):
        settle_delay_s = float(self.get_parameter("rt_settle_delay_s").value)
        if settle_delay_s <= 0.0:
            return
        if phase_name == "PHASE_3_FIRST_CUT":
            phase_label = "Phase3"
        elif phase_name == "PHASE_5_SECOND_CUT":
            phase_label = "Phase5"
        elif phase_name == "PHASE_7_THIRD_CUT":
            phase_label = "Phase7"
        else:
            phase_label = self._phase_label(phase_name)
        self.get_logger().info(
            f"{phase_label} settling before RT path: delay={settle_delay_s:.2f}s"
        )
        time.sleep(settle_delay_s)

    @staticmethod
    def _phase_label(phase_name: str) -> str:
        if phase_name == "PHASE_6_ROTATE_TOFU":
            return "Phase6"
        return "Phase4"

    def _build_cfg(self, phase_cfg: dict, use_impedance: bool) -> CutTrajectoryConfig:
        stiffness = list(phase_cfg.get("stiffness", [])) if use_impedance else []
        if use_impedance and not stiffness:
            stiffness = [3000.0, 3000.0, 3000.0, 300.0, 300.0, 300.0]
        return CutTrajectoryConfig(
            cycles=int(phase_cfg.get("cycles", 1)),
            cut_direction=str(phase_cfg.get("cut_direction", "base_y")),
            cut_move_m=float(phase_cfg.get("cut_move", 0.02)),
            step_x_m=float(phase_cfg.get("step_x", 0.0)),
            step_y_m=float(phase_cfg.get("step_y", 0.0)),
            step_z_m=float(phase_cfg.get("step_z", 0.0)),
            duration_s=float(phase_cfg.get("duration_s", 0.0)),
            speed_scale=float(phase_cfg.get("speed_scale", 1.0)),
            max_linear_velocity=float(phase_cfg.get("max_linear_velocity", 0.05)),
            max_acceleration=float(phase_cfg.get("max_acceleration", 0.35)),
            max_angular_velocity=float(phase_cfg.get("max_angular_velocity", 0.5)),
            use_impedance=use_impedance,
            stiffness=stiffness,
        )

    def _rt_params(self, phase_cfg: dict, use_impedance: bool) -> dict:
        stiffness = list(phase_cfg.get("stiffness", [])) if use_impedance else []
        if use_impedance and not stiffness:
            stiffness = [3000.0, 3000.0, 3000.0, 300.0, 300.0, 300.0]
        return {
            "duration_s": float(phase_cfg.get("duration_s", 0.0)),
            "speed_scale": float(phase_cfg.get("speed_scale", 1.0)),
            "max_linear_velocity": float(phase_cfg.get("max_linear_velocity", 0.05)),
            "max_acceleration": float(phase_cfg.get("max_acceleration", 0.35)),
            "max_angular_velocity": float(phase_cfg.get("max_angular_velocity", 0.5)),
            "stiffness": stiffness,
        }

    def _execute_once(self, arm: XcoreArmAdapter, phase_name: str, use_impedance: bool, goal_handle, feedback):
        phase_cfg = self._current_phase_cfg(phase_name)
        flange_pos, flange_eul = arm.get_flange_pose() or (None, None)
        if flange_pos is None or flange_eul is None:
            return False, "Failed to read current flange pose", 0, 0.0

        anchor_mat = pose6_to_matrix16([
            float(flange_pos[0]),
            float(flange_pos[1]),
            float(flange_pos[2]),
            float(flange_eul[0]),
            float(flange_eul[1]),
            float(flange_eul[2]),
        ])
        if phase_name in ("PHASE_4_ROTATE_TOFU", "PHASE_6_ROTATE_TOFU"):
            phase_label = self._phase_label(phase_name)
            waypoints = self._return_to_prepare_waypoints(anchor_mat, phase_cfg, phase_label)
            rt_params = self._rt_params(phase_cfg, use_impedance=use_impedance)
        elif phase_name == "PHASE_7_THIRD_CUT":
            return self._execute_phase7_cut(arm, phase_cfg, use_impedance, goal_handle, feedback)
        else:
            cfg = self._build_cfg(phase_cfg, use_impedance=use_impedance)
            waypoints16 = build_cut_waypoints(anchor_mat, cfg)
            if waypoints16:
                first = waypoints16[0]
                dx = float(first[3]) - float(anchor_mat[3])
                dy = float(first[7]) - float(anchor_mat[7])
                dz = float(first[11]) - float(anchor_mat[11])
                first_dist = math.sqrt(dx * dx + dy * dy + dz * dz)
                r_anchor = [
                    [float(anchor_mat[0]), float(anchor_mat[1]), float(anchor_mat[2])],
                    [float(anchor_mat[4]), float(anchor_mat[5]), float(anchor_mat[6])],
                    [float(anchor_mat[8]), float(anchor_mat[9]), float(anchor_mat[10])],
                ]
                r_first = [
                    [float(first[0]), float(first[1]), float(first[2])],
                    [float(first[4]), float(first[5]), float(first[6])],
                    [float(first[8]), float(first[9]), float(first[10])],
                ]
                trace_delta = sum(
                    r_anchor[k][i] * r_first[k][i]
                    for i in range(3)
                    for k in range(3)
                )
                rot_arg = max(-1.0, min(1.0, (trace_delta - 1.0) * 0.5))
                rot_deg = math.degrees(math.acos(rot_arg))
                msg = (
                    f"{phase_name} waypoint sanity: count={len(waypoints16)} "
                    f"anchor=({float(anchor_mat[3]):.4f},{float(anchor_mat[7]):.4f},{float(anchor_mat[11]):.4f}) "
                    f"first=({float(first[3]):.4f},{float(first[7]):.4f},{float(first[11]):.4f}) "
                    f"first_delta=({dx:.4f},{dy:.4f},{dz:.4f})m "
                    f"first_dist={first_dist:.4f}m expected_cut={cfg.cut_move_m:.4f}m "
                    f"first_rot_delta={rot_deg:.2f}deg"
                )
                if first_dist > max(0.10, cfg.cut_move_m * 2.5) or rot_deg > 5.0:
                    self.get_logger().warn(msg)
                else:
                    self.get_logger().info(msg)
            waypoints = [matrix16_to_pose(m) for m in waypoints16]
            rt_params = {
                "duration_s": cfg.duration_s,
                "speed_scale": cfg.speed_scale,
                "max_linear_velocity": cfg.max_linear_velocity,
                "max_acceleration": cfg.max_acceleration,
                "max_angular_velocity": cfg.max_angular_velocity,
                "stiffness": cfg.stiffness,
            }

        feedback.waypoint_index = 0
        feedback.waypoint_count = len(waypoints)
        goal_handle.publish_feedback(feedback)

        start = time.time()
        resp = arm.move_rt_cartesian_path(
            waypoints,
            duration_s=rt_params["duration_s"],
            speed_scale=rt_params["speed_scale"],
            max_linear_velocity=rt_params["max_linear_velocity"],
            max_acceleration=rt_params["max_acceleration"],
            max_angular_velocity=rt_params["max_angular_velocity"],
            use_impedance=use_impedance,
            stiffness=rt_params["stiffness"],
            timeout_s=float(self.get_parameter("service_timeout_s").value),
        )
        elapsed = time.time() - start
        feedback.waypoint_index = len(waypoints)
        feedback.waypoint_count = len(waypoints)
        feedback.progress = 1.0 if resp is not None and resp.success else feedback.progress
        goal_handle.publish_feedback(feedback)
        if resp is None:
            return False, "move_rt_cartesian_path timed out", len(waypoints), elapsed
        if not resp.success:
            return False, resp.message, resp.executed_steps, elapsed

        if phase_name in ("PHASE_4_ROTATE_TOFU", "PHASE_6_ROTATE_TOFU"):
            phase_label = self._phase_label(phase_name)
            wait_joints = self._wait_joint_positions(phase_cfg, phase_label)
            wait_speed = float(phase_cfg.get("wait_joint_speed", 0.3))
            self.get_logger().info(
                f"{phase_label} moving to user-rotation wait pose: joints={[round(v, 6) for v in wait_joints]} speed={wait_speed:.2f}"
            )
            if not arm.move_to_joints(wait_joints, speed=wait_speed):
                return False, f"Failed to move to {phase_label} wait pose", len(waypoints), elapsed

            wait_for_enter = self._wait_for_enter_enabled(phase_cfg)
            if wait_for_enter:
                default_continue_file = f"/tmp/cuttofo_{phase_label.lower()}_continue"
                continue_file = str(
                    phase_cfg.get("wait_continue_file", default_continue_file)
                )
                try:
                    if os.path.exists(continue_file):
                        os.unlink(continue_file)
                except OSError as exc:
                    return False, f"Failed to clear stale phase4 continue file: {exc}", len(waypoints), elapsed

                if sys.stdin is not None and sys.stdin.isatty():
                    self.get_logger().info(
                        f"{phase_label} ready: rotate tofu manually, then press Enter in this terminal to continue"
                    )
                    try:
                        input(f"[{phase_label}] Rotate tofu, then press Enter to re-run prepare... ")
                    except KeyboardInterrupt:
                        return False, "Interrupted while waiting for user confirmation", len(waypoints), elapsed
                else:
                    self.get_logger().info(
                        f"{phase_label} ready: rotate tofu manually, then signal continue with: "
                        f"touch {continue_file}"
                    )
                    self.get_logger().info(
                        "For Enter-style confirmation in another terminal: "
                        f"bash -lc 'read -p \"[{phase_label}] Rotate tofu, then press Enter...\"; touch {continue_file}'"
                    )
                    while not os.path.exists(continue_file):
                        time.sleep(0.2)

            enter_event = self._phase6_enter_event if phase_name == "PHASE_6_ROTATE_TOFU" else self._phase4_enter_event
            if not enter_event.is_set():
                enter_event.set()
            self.get_logger().info(f"{phase_label} user confirmed rotation; ready to re-run prepare")

        return True, resp.message or "Success", resp.executed_steps, elapsed

    def _execute_phase7_cut(self, arm: XcoreArmAdapter, phase_cfg: dict,
                            use_impedance: bool, goal_handle, feedback) -> tuple:
        """Execute Phase 7 vertical cut: standard cycles + mid-cycle push + tail push.

        Standard cycle: cut (base Y-) -> retract -> step (base Z).
        Mid cycle (ci == cycles//2): after cut, push forward (Z+), push backward (Z-),
            then retract+step. Record mid_anchor.
        Last cycle: cut -> retract -> move to mid_anchor -> cut -> push tail (Z-) -> retract.
        """
        flange_pos, flange_eul = arm.get_flange_pose()
        if flange_pos is None or flange_eul is None:
            return False, "Failed to read current flange pose", 0, 0.0

        anchor_mat = pose6_to_matrix16([
            float(flange_pos[0]), float(flange_pos[1]), float(flange_pos[2]),
            float(flange_eul[0]), float(flange_eul[1]), float(flange_eul[2]),
        ])

        cycles = max(1, int(phase_cfg.get("cycles", 1)))
        mid_ci = cycles // 2
        last_ci = cycles - 1

        cut_move_m = float(phase_cfg.get("cut_move", 0.05))
        step_z_m = float(phase_cfg.get("step_z", -0.005))

        push_forward_z = float(phase_cfg.get("push_forward_z", 0.01))
        push_forward_speed = float(phase_cfg.get("push_forward_speed", 0.01))
        push_backward_z = float(phase_cfg.get("push_backward_z", -0.01))
        push_backward_speed = float(phase_cfg.get("push_backward_speed", 0.01))
        push_tail_z = float(phase_cfg.get("push_tail_z", -0.01))
        push_tail_speed = float(phase_cfg.get("push_tail_speed", 0.01))
        push_lift_y = float(phase_cfg.get("push_lift_y", 0.005))

        rt_params = self._rt_params(phase_cfg, use_impedance=use_impedance)
        timeout_s = float(self.get_parameter("service_timeout_s").value)

        waypoints16 = build_vertical_cut_waypoints(anchor_mat, phase_cfg)
        waypoints = [matrix16_to_pose(m) for m in waypoints16]
        self.get_logger().info(
            f"PHASE_7_THIRD_CUT: cycles={cycles} mid_ci={mid_ci} last_ci={last_ci} "
            f"waypoints={len(waypoints)} cut_move={cut_move_m:.4f} step_z={step_z_m:.4f}"
        )

        mid_anchor_mat = list(anchor_mat)
        mid_anchor_mat[3] = float(anchor_mat[3])
        mid_anchor_mat[7] = float(anchor_mat[7])
        mid_anchor_mat[11] = float(anchor_mat[11]) + mid_ci * step_z_m

        start_time = time.time()
        executed_count = 0

        def _move_segment(wps: list, override_velocity: float | None = None,
                          label: str = "") -> tuple[bool, str, int]:
            nonlocal executed_count, use_impedance
            v = override_velocity if override_velocity is not None else rt_params["max_linear_velocity"]
            if not wps:
                return True, "", 0
            if label:
                self.get_logger().info(f"  Phase7 {label}: {len(wps)} waypoint(s) vel={v:.3f}")
            resp = arm.move_rt_cartesian_path(
                wps,
                duration_s=rt_params["duration_s"],
                speed_scale=rt_params["speed_scale"],
                max_linear_velocity=v,
                max_acceleration=rt_params["max_acceleration"],
                max_angular_velocity=rt_params["max_angular_velocity"],
                use_impedance=use_impedance,
                stiffness=rt_params["stiffness"],
                timeout_s=timeout_s,
            )
            if use_impedance and (resp is None or not resp.success):
                self.get_logger().warn(
                    f"Phase7 {label} failed in impedance mode, retrying with position mode"
                )
                use_impedance = False
                resp = arm.move_rt_cartesian_path(
                    wps,
                    duration_s=rt_params["duration_s"],
                    speed_scale=rt_params["speed_scale"],
                    max_linear_velocity=v,
                    max_acceleration=rt_params["max_acceleration"],
                    max_angular_velocity=rt_params["max_angular_velocity"],
                    use_impedance=use_impedance,
                    stiffness=rt_params["stiffness"],
                    timeout_s=timeout_s,
                )
            if resp is not None:
                executed_count += resp.executed_steps
            return (resp is not None and resp.success,
                    resp.message if resp else "timeout",
                    resp.executed_steps if resp else 0)

        failed = lambda ok_msg: (False, ok_msg, executed_count, time.time() - start_time)

        mid_cut_idx = mid_ci * 3
        pre_mid = waypoints[:mid_cut_idx + 1]
        ok, msg, _ = _move_segment(pre_mid, label="seg1 pre-mid+mid-cut")
        if not ok:
            return failed(msg or "Pre-mid segment failed")

        if cycles > 1:
            cur_pos, cur_eul = arm.get_flange_pose()
            if cur_pos is None:
                return failed("Failed to read pose before mid push")
            cur_mat = pose6_to_matrix16([
                float(cur_pos[0]), float(cur_pos[1]), float(cur_pos[2]),
                float(cur_eul[0]), float(cur_eul[1]), float(cur_eul[2]),
            ])

            lift_mat = list(cur_mat)
            lift_mat[7] += push_lift_y
            ok, msg, _ = _move_segment([matrix16_to_pose(lift_mat)],
                                       override_velocity=push_forward_speed,
                                       label="lift")
            if not ok:
                return failed(msg or "Lift before mid push failed")

            push_fwd_mat = list(lift_mat)
            push_fwd_mat[11] += push_forward_z
            ok, msg, _ = _move_segment([matrix16_to_pose(push_fwd_mat)],
                                       override_velocity=push_forward_speed,
                                       label="push-forward")
            if not ok:
                return failed(msg or "Push forward failed")

            ok, msg, _ = _move_segment([matrix16_to_pose(lift_mat)],
                                       override_velocity=push_forward_speed,
                                       label="push-forward-return")
            if not ok:
                return failed(msg or "Push forward return failed")

            push_back_mat = list(lift_mat)
            push_back_mat[11] += push_backward_z
            ok, msg, _ = _move_segment([matrix16_to_pose(push_back_mat)],
                                       override_velocity=push_backward_speed,
                                       label="push-backward")
            if not ok:
                return failed(msg or "Push backward failed")

            ok, msg, _ = _move_segment([matrix16_to_pose(lift_mat)],
                                       override_velocity=push_backward_speed,
                                       label="push-backward-return")
            if not ok:
                return failed(msg or "Push backward return failed")

            ok, msg, _ = _move_segment([matrix16_to_pose(cur_mat)],
                                       override_velocity=push_forward_speed,
                                       label="drop-back")
            if not ok:
                return failed(msg or "Drop back after mid push failed")

        mid_retract_idx = mid_ci * 3 + 1
        last_cut_idx = last_ci * 3
        post_mid = waypoints[mid_retract_idx : last_cut_idx + 1]
        ok, msg, _ = _move_segment(post_mid, label="seg2 post-mid-through-last-cut")
        if not ok:
            return failed(msg or "Post-mid segment failed")

        last_retract_idx = last_ci * 3 + 1
        last_retract = waypoints[last_retract_idx : last_retract_idx + 1]
        ok, msg, _ = _move_segment(last_retract, label="seg3 last-retract")
        if not ok:
            return failed(msg or "Last retract failed")

        if cycles > 1:
            self.get_logger().info(
                f"  Phase7 tail-push: mid_anchor_z={float(mid_anchor_mat[11]):.4f} "
                f"push_tail_z={push_tail_z:.4f}"
            )
            ok, msg, _ = _move_segment([matrix16_to_pose(mid_anchor_mat)], label="tail-move-to-mid")
            if not ok:
                return failed(msg or "Move to mid-anchor failed")

            mid_cut_mat = list(mid_anchor_mat)
            mid_cut_mat[7] -= cut_move_m
            ok, msg, _ = _move_segment([matrix16_to_pose(mid_cut_mat)], label="tail-cut")
            if not ok:
                return failed(msg or "Tail cut failed")

            tail_lift_mat = list(mid_cut_mat)
            tail_lift_mat[7] += push_lift_y
            ok, msg, _ = _move_segment([matrix16_to_pose(tail_lift_mat)],
                                       override_velocity=push_tail_speed,
                                       label="tail-lift")
            if not ok:
                return failed(msg or "Tail lift failed")

            tail_push_mat = list(tail_lift_mat)
            tail_push_mat[11] += push_tail_z
            ok, msg, _ = _move_segment([matrix16_to_pose(tail_push_mat)],
                                       override_velocity=push_tail_speed,
                                       label="push-tail")
            if not ok:
                return failed(msg or "Push tail failed")

            ok, msg, _ = _move_segment([matrix16_to_pose(tail_lift_mat)],
                                       override_velocity=push_tail_speed,
                                       label="tail-return-to-lift")
            if not ok:
                return failed(msg or "Tail return to lift failed")

            ok, msg, _ = _move_segment([matrix16_to_pose(mid_anchor_mat)], label="tail-retract")
            if not ok:
                return failed(msg or "Tail retract failed")

        elapsed = time.time() - start_time
        return True, "Phase 7 vertical cut completed", executed_count, elapsed

    def _execute_callback(self, goal_handle):
        goal = goal_handle.request
        result = ExecuteKnifeCut.Result()
        feedback = ExecuteKnifeCut.Feedback()

        arm = self._get_arm()
        if arm is None:
            result.success = False
            result.message = "Failed to connect to xCore services"
            goal_handle.abort()
            return result

        phase_name = goal.phase_name.strip()
        if phase_name not in (
            "PHASE_3_FIRST_CUT",
            "PHASE_4_ROTATE_TOFU",
            "PHASE_5_SECOND_CUT",
            "PHASE_6_ROTATE_TOFU",
            "PHASE_7_THIRD_CUT",
        ):
            result.success = False
            result.message = f"Unsupported phase: {phase_name}"
            goal_handle.abort()
            return result

        self._settle_before_rt(phase_name)

        if not arm.enable_arm(True):
            result.success = False
            result.message = "Failed to enable arm"
            goal_handle.abort()
            return result

        feedback.current_phase = phase_name
        feedback.progress = 0.05
        feedback.waypoint_index = 0
        goal_handle.publish_feedback(feedback)

        phase_cfg = self._current_phase_cfg(phase_name)
        prefer_impedance = bool(phase_cfg.get("prefer_rt_impedance", True))
        fallback_to_position = bool(phase_cfg.get("fallback_to_rt_position", True))

        attempts = [True, False] if prefer_impedance and fallback_to_position else [prefer_impedance]
        last_msg = ""
        last_count = 0
        last_elapsed = 0.0
        for use_impedance in attempts:
            feedback.current_phase = f"{phase_name}:{'impedance' if use_impedance else 'position'}"
            feedback.progress = 0.15 if use_impedance else 0.65
            goal_handle.publish_feedback(feedback)
            ok, msg, count, elapsed = self._execute_once(arm, phase_name, use_impedance, goal_handle, feedback)
            last_msg, last_count, last_elapsed = msg, count, elapsed
            if ok:
                result.success = True
                result.message = msg
                result.executed_waypoints = count
                result.elapsed_s = elapsed
                goal_handle.succeed()
                return result

        result.success = False
        result.message = last_msg or "Knife cut failed"
        result.executed_waypoints = last_count
        result.elapsed_s = last_elapsed
        goal_handle.abort()
        return result


def main(args=None):
    import rclpy

    rclpy.init(args=args)
    node = KnifeCutActionServer()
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
