from __future__ import annotations

import time
from typing import Callable

from cuttofo_skill_common.arm.xcore_arm_adapter import XcoreArmAdapter
from cuttofo_skill_common.config.loader import get_arm_config
from cuttofo_skill_common.errors import ErrorModule, build_biz_error, format_error_msg
from cuttofo_skill_common.trajectory.cut_round_path import flange_matrix_from_arm
from cuttofo_skill_common.trajectory.cut_trajectory import build_cut_waypoints, matrix16_to_pose
from cuttofo_skill_interfaces.action import ExecuteTofuCutRound
from cuttofo_skill_tofu_second_cross_cut.debug_hook_lift import _build_hook_lift_waypoints, _parse_stiffness
from cuttofo_skill_tofu_second_cross_cut.tofu_second_cross_cut_config import get_second_cross_cut_profile


def _fail(result, stage: str, detail: str, profile: str = ""):
    desc = build_biz_error(ErrorModule.TOFU_CUT_ROUND, stage, detail, profile=profile)
    result.success = False
    result.message = format_error_msg(desc)
    result.error_code = int(desc.code)
    result.error_tag = str(desc.tag)
    result.stage_path = str(desc.context.stage_path)
    return result


def _motion_params(phase_cfg: dict) -> dict:
    return {
        "duration_s": float(phase_cfg.get("duration_s", 0.0)),
        "speed_scale": float(phase_cfg.get("speed_scale", 1.0)),
        "max_linear_velocity": float(phase_cfg.get("max_linear_velocity", 0.03)),
        "max_acceleration": float(phase_cfg.get("max_acceleration", 0.2)),
        "max_angular_velocity": float(phase_cfg.get("max_angular_velocity", 0.35)),
        "use_impedance": bool(phase_cfg.get("use_impedance", phase_cfg.get("prefer_rt_impedance", False))),
        "stiffness": list(phase_cfg.get("stiffness", [3000.0, 3000.0, 3000.0, 300.0, 300.0, 300.0])),
    }


def _run_rt(arm, waypoints, phase_cfg: dict, timeout_s: float):
    params = _motion_params(phase_cfg)
    return arm.move_rt_cartesian_path(
        waypoints,
        duration_s=params["duration_s"],
        speed_scale=params["speed_scale"],
        max_linear_velocity=params["max_linear_velocity"],
        max_acceleration=params["max_acceleration"],
        max_angular_velocity=params["max_angular_velocity"],
        use_impedance=params["use_impedance"],
        stiffness=params["stiffness"],
        timeout_s=timeout_s,
    )


def _single_cycle_cut_waypoints(anchor_mat: list[float], cut_cfg: dict) -> tuple[list[list[float]], list]:
    single_cut_cfg = dict(cut_cfg)
    single_cut_cfg["cycles"] = 1
    single_cut_cfg["step_x"] = 0.0
    single_cut_cfg["step_y"] = 0.0
    single_cut_cfg["step_z"] = 0.0
    matrices = build_cut_waypoints(anchor_mat, _build_cut_cfg(single_cut_cfg))
    return matrices, [matrix16_to_pose(mat) for mat in matrices]


def _build_cut_cfg(cut_cfg: dict):
    from cuttofo_skill_common.trajectory.cut_trajectory import CutTrajectoryConfig

    return CutTrajectoryConfig(
        cycles=max(1, int(cut_cfg.get("cycles", 1))),
        cut_direction=str(cut_cfg.get("cut_direction", "flange_z")),
        cut_move_m=float(cut_cfg.get("cut_move", 0.02)),
        step_x_m=float(cut_cfg.get("step_x", 0.0)),
        step_y_m=float(cut_cfg.get("step_y", 0.0)),
        step_z_m=float(cut_cfg.get("step_z", 0.0)),
        duration_s=float(cut_cfg.get("duration_s", 0.0)),
        speed_scale=float(cut_cfg.get("speed_scale", 1.0)),
        max_linear_velocity=float(cut_cfg.get("max_linear_velocity", 0.05)),
        max_acceleration=float(cut_cfg.get("max_acceleration", 0.35)),
        max_angular_velocity=float(cut_cfg.get("max_angular_velocity", 0.5)),
        use_impedance=bool(cut_cfg.get("prefer_rt_impedance", False)),
        stiffness=list(cut_cfg.get("stiffness", [])),
    )


def _cycle_anchor(anchor_mat: list[float], cut_cfg: dict, cycle_index: int) -> list[float]:
    anchor_i = list(anchor_mat)
    anchor_i[3] += float(cut_cfg.get("step_x", 0.0)) * cycle_index
    anchor_i[7] += float(cut_cfg.get("step_y", 0.0)) * cycle_index
    anchor_i[11] += float(cut_cfg.get("step_z", 0.0)) * cycle_index
    return anchor_i


def _next_anchor_waypoints(base_anchor: list[float], cut_cfg: dict, cycle_index: int) -> list:
    target = _cycle_anchor(base_anchor, cut_cfg, cycle_index + 1)
    return [matrix16_to_pose(target)]


def execute_second_cross_cut(
    goal,
    node,
    feedback_cb,
    *,
    stop_event: Callable[[], bool] | None = None,
):
    result = ExecuteTofuCutRound.Result()
    profile_name = (goal.profile or "round_2").strip() or "round_2"
    profile = get_second_cross_cut_profile(profile_name)
    cut_cfg = dict(profile.get("cut", {}))
    hook_cfg = dict(profile.get("hook_lift", {}))
    motion_cfg = dict(profile.get("motion", {}))
    human_wait = dict(profile.get("human_wait", {}))
    cycles = max(1, int(cut_cfg.get("cycles", 1)))
    settle_delay_s = float(node.get_parameter("rt_settle_delay_s").value)
    service_timeout_s = float(node.get_parameter("service_timeout_s").value)

    def _should_stop() -> bool:
        return bool(stop_event is not None and stop_event())

    if _should_stop():
        return _fail(result, "init", "interrupted before init", profile_name)

    feedback_cb("init", 0.05, 0, cycles * 3, False, 2)
    arm_cfg = get_arm_config()
    arm = XcoreArmAdapter(node, namespace=arm_cfg["namespace"], arm_side=arm_cfg["side"])
    if not arm.connect():
        return _fail(result, "init", "Failed to connect to xCore services", profile_name)
    if not arm.enable_arm(True):
        return _fail(result, "enable_arm", "Failed to enable arm", profile_name)

    if settle_delay_s > 0:
        time.sleep(settle_delay_s)

    base_anchor = flange_matrix_from_arm(arm)
    if base_anchor is None:
        return _fail(result, "init", "failed_to_read_flange_pose", profile_name)

    executed = 0
    last_msg = ""

    class HookArgs:
        mode = str(hook_cfg.get("mode", hook_cfg.get("hook_motion_mode", "tilt_then_translate")))
        hook_dx_m = float(hook_cfg.get("hook_dx_m", 0.0))
        hook_dy_m = float(hook_cfg.get("hook_dy_m", hook_cfg.get("hook_lift_clearance_m", 0.03)))
        lift_dz_m = float(hook_cfg.get("lift_dz_m", 0.0))
        hook_target_plane_angle_deg = float(hook_cfg.get("hook_target_plane_angle_deg", 160.0))
        orientation_waypoint_count = int(hook_cfg.get("orientation_waypoint_count", 2))
        lift_waypoint_count = int(hook_cfg.get("lift_waypoint_count", 2))

    hook_args = HookArgs()
    all_waypoints = []

    for cycle_index in range(cycles):
        if _should_stop():
            return _fail(result, "cycle", f"interrupted_before_cycle_{cycle_index + 1}", profile_name)

        cycle_anchor = _cycle_anchor(base_anchor, cut_cfg, cycle_index)
        node.get_logger().info(
            "[%s] cycle %d/%d anchor=(%.4f, %.4f, %.4f)"
            % (profile_name, cycle_index + 1, cycles, cycle_anchor[3], cycle_anchor[7], cycle_anchor[11])
        )

        cut_matrices, cut_waypoints = _single_cycle_cut_waypoints(cycle_anchor, cut_cfg)
        cut_end_anchor = cut_matrices[0]
        hook_waypoints, _, _, _ = _build_hook_lift_waypoints(cut_end_anchor, hook_args)

        all_waypoints.append(cut_waypoints[0])
        all_waypoints.extend(hook_waypoints)
        if cycle_index + 1 < cycles:
            all_waypoints.extend(_next_anchor_waypoints(base_anchor, cut_cfg, cycle_index))

    feedback_cb("cut_down", 0.15, executed, len(all_waypoints), False, 2)
    cycle_resp = _run_rt(arm, all_waypoints, motion_cfg, service_timeout_s)
    if cycle_resp is None or not cycle_resp.success:
        return _fail(result, "cycle", cycle_resp.message if cycle_resp else "cycle_timeout", profile_name)
    executed += int(cycle_resp.executed_steps)
    last_msg = cycle_resp.message or "cycle_ok"

    joints = human_wait.get("wait_joint_positions")
    if joints is not None:
        joints = list(joints)
        feedback_cb("wait_joints", 0.95, executed, len(all_waypoints), False, 2)
        wait_speed = float(human_wait.get("wait_joint_speed", 0.3))
        if not arm.move_to_joints(joints, speed=wait_speed):
            return _fail(result, "wait_joints", "move_to_wait_joint_pose_failed", profile_name)

    result.success = True
    result.message = last_msg or "Success"
    result.error_code = 0
    result.error_tag = ""
    result.stage_path = "tofu_second_cross_cut:done"
    result.executed_waypoints = executed
    result.elapsed_s = 0.0
    return result


def workflow_summary() -> dict:
    return {
        "stages": [
            "cut_down",
            "hook_lift",
            "return_to_next_cut_anchor",
        ],
        "implemented": ["action_server_minimal_loop", "hook_lift_debug_entrypoint"],
    }
