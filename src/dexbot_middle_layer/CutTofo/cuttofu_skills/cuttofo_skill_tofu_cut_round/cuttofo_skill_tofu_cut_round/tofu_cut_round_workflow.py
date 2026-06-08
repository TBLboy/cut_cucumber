from __future__ import annotations

import time
from typing import Callable

import rclpy

from cuttofo_skill_common.arm.xcore_arm_adapter import XcoreArmAdapter
from cuttofo_skill_common.config.loader import get_arm_config
from cuttofo_skill_tofu_cut_round.tofu_cut_round_config import get_cut_round_profile
from cuttofo_skill_common.errors import ErrorModule, build_biz_error, format_error_msg
from cuttofo_skill_common.trajectory.cut_round_path import (
    build_cut_cycle_waypoints,
    flange_matrix_from_arm,
    return_to_prepare_offsets,
    return_to_prepare_waypoints,
    rt_motion_params,
)


def profile_round_index(profile_name: str) -> int:
    name = (profile_name or "").strip().lower()
    if name == "round_1":
        return 1
    if name == "round_2":
        return 2
    return 0


def _fail(result, stage: str, detail: str, profile: str = ""):
    desc = build_biz_error(ErrorModule.TOFU_CUT_ROUND, stage, detail, profile=profile)
    result.success = False
    result.message = format_error_msg(desc)
    result.error_code = int(desc.code)
    result.error_tag = str(desc.tag)
    result.stage_path = str(desc.context.stage_path)
    return result


def _run_rt(arm, waypoints, phase_cfg, use_impedance, timeout_s):
    params = rt_motion_params(phase_cfg, use_impedance)
    return arm.move_rt_cartesian_path(
        waypoints,
        duration_s=params["duration_s"],
        speed_scale=params["speed_scale"],
        max_linear_velocity=params["max_linear_velocity"],
        max_acceleration=params["max_acceleration"],
        max_angular_velocity=params["max_angular_velocity"],
        use_impedance=use_impedance,
        stiffness=params["stiffness"],
        timeout_s=timeout_s,
    )


def _wait_for_resume(
    node,
    profile_name: str,
    human_wait: dict,
    resume_event: Callable[[], bool] | None,
    feedback_cb,
    round_index: int,
    executed: int,
    *,
    stop_event: Callable[[], bool] | None = None,
) -> tuple[bool, str]:
    timeout_s = float(human_wait.get("resume_timeout_s", 600.0))
    poll_s = float(human_wait.get("resume_poll_s", 0.2))
    deadline = time.time() + timeout_s

    feedback_cb("wait_human", 0.85, executed, executed, True, round_index)
    node.get_logger().info(
        f"[{profile_name}] At wait pose; orchestrator should call /tofu_cut_round/resume "
        f"(round_index={round_index}) after rotating tofu."
    )

    while time.time() < deadline:
        if stop_event is not None and stop_event():
            return False, "interrupted_by_stop_request"
        if resume_event is not None and resume_event():
            feedback_cb("wait_human", 0.95, executed, executed, False, round_index)
            return True, ""
        rclpy.spin_once(node, timeout_sec=poll_s)

    return False, f"resume_timeout after {timeout_s:.0f}s"


def execute_cut_round(goal, node, feedback_cb, resume_event: Callable[[], bool] | None = None, *, stop_event: Callable[[], bool] | None = None):
    from cuttofo_skill_interfaces.action import ExecuteTofuCutRound

    result = ExecuteTofuCutRound.Result()
    profile_name = (goal.profile or "round_1").strip() or "round_1"
    round_index = profile_round_index(profile_name)
    profile = get_cut_round_profile(profile_name)
    cut_cfg = profile["cut"]
    return_cfg = profile["return"]
    human_wait = profile["human_wait"]

    settle_delay_s = float(node.get_parameter("rt_settle_delay_s").value)
    service_timeout_s = float(node.get_parameter("service_timeout_s").value)

    def _should_stop() -> bool:
        if stop_event is not None and stop_event():
            return True
        return False

    if _should_stop():
        return _fail(result, "init", "interrupted before init", profile_name)

    feedback_cb("init", 0.05, 0, 0, False, round_index)
    arm_cfg = get_arm_config()
    arm = XcoreArmAdapter(node, namespace=arm_cfg["namespace"], arm_side=arm_cfg["side"])
    if not arm.connect():
        return _fail(result, "init", "Failed to connect to xCore services", profile_name)
    if not arm.enable_arm(True):
        return _fail(result, "enable_arm", "Failed to enable arm", profile_name)

    if _should_stop():
        return _fail(result, "enable_arm", "interrupted after enable", profile_name)

    if settle_delay_s > 0:
        time.sleep(settle_delay_s)

    prefer_impedance = bool(cut_cfg.get("prefer_rt_impedance", True))
    fallback = bool(cut_cfg.get("fallback_to_rt_position", True))
    attempts = [True, False] if prefer_impedance and fallback else [prefer_impedance]

    feedback_cb("cut_cycles", 0.15, 0, 0, False, round_index)
    anchor = flange_matrix_from_arm(arm)
    if anchor is None:
        return _fail(result, "cut_cycles", "failed_to_read_flange_pose", profile_name)

    cut_ok = False
    last_msg = ""
    executed = 0
    elapsed = 0.0
    for use_impedance in attempts:
        waypoints, _ = build_cut_cycle_waypoints(anchor, cut_cfg, use_impedance)
        feedback_cb("cut_cycles", 0.3, 0, len(waypoints), False, round_index)
        start = time.time()
        resp = _run_rt(arm, waypoints, cut_cfg, use_impedance, service_timeout_s)
        elapsed = time.time() - start
        if resp is not None and resp.success:
            cut_ok = True
            executed = int(resp.executed_steps)
            last_msg = resp.message or "cut_cycles_ok"
            break
        last_msg = resp.message if resp else "move_rt_cartesian_path_timeout"

    if not cut_ok:
        return _fail(result, "cut_cycles", last_msg or "cut_cycles_failed", profile_name)

    skip_return_anchor = bool(return_cfg.get("skip_return_anchor", False))
    if not skip_return_anchor:
        if settle_delay_s > 0:
            time.sleep(settle_delay_s)

        feedback_cb("return_anchor", 0.55, executed, executed, False, round_index)
        anchor = flange_matrix_from_arm(arm)
        if anchor is None:
            return _fail(result, "return_anchor", "failed_to_read_flange_pose", profile_name)

        dx, dy, dz = return_to_prepare_offsets(return_cfg, cut_cfg)
        return_wps = return_to_prepare_waypoints(anchor, return_cfg, cut_cfg)
        return_target = return_wps[0]
        node.get_logger().info(
            f"[{profile_name}] return-to-prepare from cut end "
            f"pose=({anchor[3]:.4f}, {anchor[7]:.4f}, {anchor[11]:.4f}) "
            f"offset=({dx:.4f}, {dy:.4f}, {dz:.4f})m "
            f"extra={float(return_cfg.get('return_extra_offset_m', 0.0)):.4f}m "
            f"target=({return_target.position.x:.4f}, {return_target.position.y:.4f}, {return_target.position.z:.4f})"
        )
        return_ok = False
        if bool(return_cfg.get("use_nrt_cartesian", False)):
            nrt_speed = float(return_cfg.get("nrt_speed", 0.15))
            if arm.move_cartesian(
                return_wps[0], speed=nrt_speed, label=f"cut_round_return:{profile_name}"
            ):
                return_ok = True
                executed += 1
                last_msg = "return_nrt_ok"
            else:
                last_msg = "return_nrt_cartesian_failed"
        else:
            return_prefer = bool(return_cfg.get("prefer_rt_impedance", False))
            return_fallback = bool(return_cfg.get("fallback_to_rt_position", True))
            return_attempts = [True, False] if return_prefer and return_fallback else [return_prefer]
            for use_impedance in return_attempts:
                resp = _run_rt(arm, return_wps, return_cfg, use_impedance, service_timeout_s)
                if resp is not None and resp.success:
                    return_ok = True
                    executed += int(resp.executed_steps)
                    break
                last_msg = resp.message if resp else "return_rt_timeout"
                if settle_delay_s > 0:
                    time.sleep(settle_delay_s)
        if not return_ok:
            return _fail(result, "return_anchor", last_msg or "return_anchor_failed", profile_name)
    elif settle_delay_s > 0:
        time.sleep(settle_delay_s)

    joints = human_wait.get("wait_joint_positions")
    if joints is not None:
        joints = list(joints)
        if len(joints) != 7:
            return _fail(result, "config", f"wait_joint_positions_len={len(joints)}", profile_name)
        feedback_cb("wait_joints", 0.7, executed, executed, False, round_index)
        wait_speed = float(human_wait.get("wait_joint_speed", 0.3))
        if not arm.move_to_joints(joints, speed=wait_speed):
            return _fail(result, "wait_joints", "move_to_wait_joint_pose_failed", profile_name)

    if bool(human_wait.get("skip_human_wait", False)):
        result.success = True
        result.message = last_msg or "Success"
        result.error_code = 0
        result.error_tag = ""
        result.stage_path = "tofu_cut_round:done"
        result.executed_waypoints = executed
        result.elapsed_s = float(elapsed)
        return result

    if joints is None:
        return _fail(result, "config", "wait_joint_positions_missing", profile_name)

    ok, msg = _wait_for_resume(
        node, profile_name, human_wait, resume_event, feedback_cb, round_index, executed,
        stop_event=_should_stop,
    )
    if not ok:
        return _fail(result, "wait_human", msg or "wait_human_failed", profile_name)

    result.success = True
    result.message = last_msg or "Success"
    result.error_code = 0
    result.error_tag = ""
    result.stage_path = "tofu_cut_round:done"
    result.executed_waypoints = executed
    result.elapsed_s = float(elapsed)
    return result
