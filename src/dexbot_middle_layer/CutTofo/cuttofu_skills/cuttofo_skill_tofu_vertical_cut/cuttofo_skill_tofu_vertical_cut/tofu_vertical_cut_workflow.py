from __future__ import annotations

import time

from cuttofo_skill_common.arm.xcore_arm_adapter import XcoreArmAdapter
from cuttofo_skill_common.config.loader import get_arm_config
from cuttofo_skill_tofu_vertical_cut.tofu_vertical_cut_config import get_vertical_cut_profile
from cuttofo_skill_common.errors import ErrorModule, build_biz_error, format_error_msg
from cuttofo_skill_common.trajectory.cut_trajectory import (
    build_vertical_cut_waypoints,
    matrix16_to_pose,
    pose6_to_matrix16,
)
from cuttofo_skill_common.trajectory.cut_round_path import rt_motion_params


def _fail(result, stage: str, detail: str, profile: str = ""):
    desc = build_biz_error(ErrorModule.TOFU_VERTICAL_CUT, stage, detail, profile=profile)
    result.success = False
    result.message = format_error_msg(desc)
    result.error_code = int(desc.code)
    result.error_tag = str(desc.tag)
    result.stage_path = str(desc.context.stage_path)
    return result


def execute_vertical_cut(goal, node, feedback_cb):
    from cuttofo_skill_interfaces.action import ExecuteTofuVerticalCut

    result = ExecuteTofuVerticalCut.Result()
    profile_name = (goal.profile or "default").strip() or "default"
    phase_cfg = get_vertical_cut_profile(profile_name)
    settle_delay_s = float(node.get_parameter("rt_settle_delay_s").value)
    service_timeout_s = float(node.get_parameter("service_timeout_s").value)

    feedback_cb("init", 0.05, 0, 0)
    arm_cfg = get_arm_config()
    arm = XcoreArmAdapter(node, namespace=arm_cfg["namespace"], arm_side=arm_cfg["side"])
    if not arm.connect():
        return _fail(result, "init", "Failed to connect to xCore services", profile_name)
    if not arm.enable_arm(True):
        return _fail(result, "enable_arm", "Failed to enable arm", profile_name)
    if settle_delay_s > 0:
        time.sleep(settle_delay_s)

    prefer_impedance = bool(phase_cfg.get("prefer_rt_impedance", True))
    fallback = bool(phase_cfg.get("fallback_to_rt_position", True))
    force_rt_position = bool(phase_cfg.get("force_rt_position", False))
    use_impedance = False if force_rt_position else prefer_impedance

    flange_pos, flange_eul = arm.get_flange_pose()
    if flange_pos is None or flange_eul is None:
        return _fail(result, "read_pose", "failed_to_read_flange_pose", profile_name)

    anchor_mat = pose6_to_matrix16([
        float(flange_pos[0]), float(flange_pos[1]), float(flange_pos[2]),
        float(flange_eul[0]), float(flange_eul[1]), float(flange_eul[2]),
    ])
    cycles = max(1, int(phase_cfg.get("cycles", 1)))
    upper_cut_count = max(1, cycles // 2)
    lower_cut_count = cycles - upper_cut_count
    upper_last_ci = upper_cut_count - 1
    mid_ci = upper_last_ci
    last_ci = cycles - 1
    cut_move_m = float(phase_cfg.get("cut_move", 0.05))
    step_z_m = float(phase_cfg.get("step_z", -0.005))
    push_forward_z = float(phase_cfg.get("push_forward_z", 0.01))
    mid_push_speed = float(phase_cfg.get("mid_push_speed", 0.01))
    push_backward_z = float(phase_cfg.get("push_backward_z", -0.01))
    push_tail_z = float(phase_cfg.get("push_tail_z", -0.01))
    push_tail_speed = float(phase_cfg.get("push_tail_speed", 0.01))
    push_lift_y = float(phase_cfg.get("push_lift_y", 0.005))
    push_lift_speed = float(phase_cfg.get("push_lift_speed", 0.05))
    tail_move_cut_speed = float(
        phase_cfg.get("tail_move_cut_speed", phase_cfg.get("max_linear_velocity", 0.05))
    )
    tail_push_drop_m = max(0.0, cut_move_m - push_lift_y)

    rt_params = rt_motion_params(phase_cfg, use_impedance)
    waypoints = [matrix16_to_pose(m) for m in build_vertical_cut_waypoints(anchor_mat, phase_cfg)]
    mid_anchor_mat = list(anchor_mat)
    mid_anchor_mat[11] = float(anchor_mat[11]) + mid_ci * step_z_m

    node.get_logger().info(
        f"[{profile_name}] vertical phase7: cycles={cycles} upper={upper_cut_count} lower={lower_cut_count} "
        f"cut_move={cut_move_m:.4f} step_z={step_z_m:.4f} force_rt_position={force_rt_position}"
    )
    node.get_logger().info(
        f"[{profile_name}] vertical speeds: cut={rt_params['max_linear_velocity']:.3f} lift={push_lift_speed:.3f} "
        f"mid_push={mid_push_speed:.3f} tail_push={push_tail_speed:.3f} tail_move_cut={tail_move_cut_speed:.3f}"
    )

    start_time = time.time()
    executed_count = 0

    def _move_segment(wps, override_velocity=None, label="", stage_on_fail="rt_path"):
        nonlocal use_impedance, executed_count, rt_params
        v = override_velocity if override_velocity is not None else rt_params["max_linear_velocity"]
        if not wps:
            return True, ""
        resp = arm.move_rt_cartesian_path(
            wps,
            duration_s=rt_params["duration_s"],
            speed_scale=rt_params["speed_scale"],
            max_linear_velocity=v,
            max_acceleration=rt_params["max_acceleration"],
            max_angular_velocity=rt_params["max_angular_velocity"],
            use_impedance=use_impedance,
            stiffness=rt_params["stiffness"],
            timeout_s=service_timeout_s,
        )
        if use_impedance and fallback and not force_rt_position and (resp is None or not resp.success):
            use_impedance = False
            rt_params = rt_motion_params(phase_cfg, use_impedance)
            resp = arm.move_rt_cartesian_path(
                wps,
                duration_s=rt_params["duration_s"],
                speed_scale=rt_params["speed_scale"],
                max_linear_velocity=v,
                max_acceleration=rt_params["max_acceleration"],
                max_angular_velocity=rt_params["max_angular_velocity"],
                use_impedance=use_impedance,
                stiffness=rt_params["stiffness"],
                timeout_s=service_timeout_s,
            )
        if resp is not None:
            executed_count += int(resp.executed_steps)
        if resp is None or not resp.success:
            return False, f"{label or stage_on_fail}: {resp.message if resp else 'timeout'}"
        return True, ""

    def _fail_stage(stage, msg):
        return _fail(result, stage, msg, profile_name)

    feedback_cb("seg1", 0.2, 0, len(waypoints))
    upper_cut_end_idx = upper_last_ci * 3
    ok, msg = _move_segment(
        waypoints[: upper_cut_end_idx + 1],
        label=f"seg1 upper 1-{upper_cut_count}",
        stage_on_fail="seg1",
    )
    if not ok:
        return _fail_stage("seg1", msg)

    if cycles > 1:
        feedback_cb("mid_push", 0.4, executed_count, len(waypoints))
        cur_pos, cur_eul = arm.get_flange_pose()
        if cur_pos is None or cur_eul is None:
            return _fail_stage("mid_push", "failed_to_read_pose_before_mid_push")
        cur_mat = pose6_to_matrix16([
            float(cur_pos[0]), float(cur_pos[1]), float(cur_pos[2]),
            float(cur_eul[0]), float(cur_eul[1]), float(cur_eul[2]),
        ])
        lift_mat = list(cur_mat)
        lift_mat[7] += push_lift_y
        push_fwd = list(lift_mat)
        push_fwd[11] += push_forward_z
        push_back = list(lift_mat)
        push_back[11] += push_backward_z

        ok, msg = _move_segment(
            [matrix16_to_pose(lift_mat)],
            override_velocity=push_lift_speed,
            label="mid-push lift",
            stage_on_fail="mid_push",
        )
        if not ok:
            return _fail_stage("mid_push", msg)

        ok, msg = _move_segment(
            [
                matrix16_to_pose(push_fwd),
                matrix16_to_pose(lift_mat),
                matrix16_to_pose(push_back),
                matrix16_to_pose(lift_mat),
            ],
            override_velocity=mid_push_speed,
            label="mid-push fwd+ret+bwd+ret",
            stage_on_fail="mid_push",
        )
        if not ok:
            return _fail_stage("mid_push", msg)

        mid_retract_idx = upper_last_ci * 3 + 1
        ok, msg = _move_segment(
            waypoints[mid_retract_idx: mid_retract_idx + 1],
            override_velocity=push_lift_speed,
            label="mid-push re-rise",
            stage_on_fail="mid_push",
        )
        if not ok:
            return _fail_stage("mid_push", msg)

        next_anchor_idx = upper_last_ci * 3 + 2
        ok, msg = _move_segment(
            waypoints[next_anchor_idx: next_anchor_idx + 1],
            override_velocity=tail_move_cut_speed,
            label="mid-push step",
            stage_on_fail="mid_push",
        )
        if not ok:
            return _fail_stage("mid_push", msg)

    feedback_cb("seg2", 0.6, executed_count, len(waypoints))
    lower_start_idx = upper_last_ci * 3 + 3
    last_cut_idx = last_ci * 3
    last_retract_idx = last_ci * 3 + 1
    lower_wps = list(waypoints[lower_start_idx: last_cut_idx + 1])
    lower_wps.extend(waypoints[last_retract_idx: last_retract_idx + 1])
    ok, msg = _move_segment(
        lower_wps,
        label=f"seg2 lower {upper_cut_count + 1}-{cycles}+retract",
        stage_on_fail="seg2",
    )
    if not ok:
        return _fail_stage("seg2", msg)

    if cycles > 1:
        feedback_cb("tail_push", 0.8, executed_count, len(waypoints))
        node.get_logger().info(
            f"[{profile_name}] tail push anchor_z={float(mid_anchor_mat[11]):.4f} push_tail_z={push_tail_z:.4f}"
        )
        tail_push_anchor_mat = list(mid_anchor_mat)
        tail_push_anchor_mat[7] -= tail_push_drop_m
        tail_push_mat = list(tail_push_anchor_mat)
        tail_push_mat[11] += push_tail_z

        for wps, spd, lbl in (
            ([matrix16_to_pose(mid_anchor_mat)], tail_move_cut_speed, "tail-move-to-mid"),
            ([matrix16_to_pose(tail_push_anchor_mat)], tail_move_cut_speed, "tail-move-to-push-height"),
            ([matrix16_to_pose(tail_push_mat)], push_tail_speed, "tail-push"),
            ([matrix16_to_pose(tail_push_anchor_mat)], push_tail_speed, "tail-push-ret"),
            ([matrix16_to_pose(mid_anchor_mat)], tail_move_cut_speed, "tail-final-retract"),
        ):
            ok, msg = _move_segment(
                wps,
                override_velocity=spd,
                label=lbl,
                stage_on_fail="tail_push",
            )
            if not ok:
                return _fail_stage("tail_push", msg)

    result.success = True
    result.message = "vertical_cut_completed"
    result.error_code = 0
    result.error_tag = ""
    result.stage_path = "tofu_vertical_cut:done"
    result.executed_waypoints = executed_count
    result.elapsed_s = time.time() - start_time
    return result
