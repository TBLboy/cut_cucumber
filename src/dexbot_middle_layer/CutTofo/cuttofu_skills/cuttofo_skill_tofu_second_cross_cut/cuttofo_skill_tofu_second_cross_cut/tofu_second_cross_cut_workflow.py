from __future__ import annotations

import threading
import time
from typing import Callable

import numpy as np
from scipy.spatial.transform import Rotation as R

from cuttofo_skill_common.arm.xcore_arm_adapter import XcoreArmAdapter
from cuttofo_skill_common.arm.xcore_direct_executor import XcoreDirectExecutor
from cuttofo_skill_common.config.loader import get_arm_config
from cuttofo_skill_common.errors import ErrorModule, build_biz_error, format_error_msg
from cuttofo_skill_common.geometry.tofu_geometry import build_rotation_with_edge_dir, rotation_to_euler
from cuttofo_skill_common.trajectory.cut_round_path import (
    build_prepare_clearance_waypoint,
    flange_matrix_from_arm,
    return_extra_offset_m,
)
from cuttofo_skill_common.trajectory.cut_trajectory import (
    build_cut_waypoints,
    matrix16_to_pose,
    pose6_to_matrix16,
)
from cuttofo_skill_interfaces.action import ExecuteTofuCutRound
from cuttofo_skill_tofu_second_cross_cut.debug_hook_lift import _build_hook_lift_waypoints, _current_edge_dir
from cuttofo_skill_tofu_second_cross_cut.hook_lift_solver import build_hook_lift_solver
from cuttofo_skill_tofu_second_cross_cut.left_handoff_pose import (
    left_handoff_ros_move_pose_from_selection,
    select_left_handoff_target,
)
from cuttofo_skill_tofu_second_cross_cut.left_scrape_drop import execute_left_scrape_drop
from cuttofo_skill_tofu_second_cross_cut.tofu_second_cross_cut_config import (
    get_second_cross_cut_profile,
)

_DEBUG_CHECKPOINT_NAMES = ("after_cut_down", "after_transfer", "left_hand_on_knife")


def _fail(result, stage: str, detail: str, profile: str = ""):
    desc = build_biz_error(ErrorModule.TOFU_CUT_ROUND, stage, detail, profile=profile)
    result.success = False
    result.message = format_error_msg(desc)
    result.error_code = int(desc.code)
    result.error_tag = str(desc.tag)
    result.stage_path = str(desc.context.stage_path)
    return result


def _checkpoint_active(debug_cfg: dict, name: str, cycle_index: int) -> bool:
    cp = dict(debug_cfg.get(name, {}))
    if not bool(cp.get("enabled", False)):
        return False
    return (cycle_index + 1) == int(cp.get("trigger_cycle", 1))


def _validate_debug_checkpoints(debug_cfg: dict, cycles: int) -> str | None:
    for name in _DEBUG_CHECKPOINT_NAMES:
        cp = dict(debug_cfg.get(name, {}))
        if not bool(cp.get("enabled", False)):
            continue
        trigger = int(cp.get("trigger_cycle", 1))
        if trigger < 1 or trigger > cycles:
            return (
                f"debug_checkpoints.{name}.trigger_cycle={trigger} out of range "
                f"[1, {cycles}]"
            )
    return None


def _split_cut_rt_enabled(debug_cfg: dict) -> bool:
    return bool(dict(debug_cfg.get("after_cut_down", {})).get("enabled", False))


def _return_checkpoint(
    result,
    *,
    profile_name: str,
    checkpoint_name: str,
    cycle_index: int,
    cycles: int,
    executed: int,
    message: str,
    stage_path: str,
    logger,
):
    logger.warn(
        "[%s] debug checkpoint '%s' cycle %d/%d triggered"
        % (profile_name, checkpoint_name, cycle_index + 1, cycles)
    )
    result.success = True
    result.message = message
    result.error_code = 0
    result.error_tag = ""
    result.stage_path = stage_path
    result.executed_waypoints = executed
    result.elapsed_s = 0.0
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


def _run_rt_return_with_fallback(arm, waypoints, return_cfg: dict, timeout_s: float) -> tuple[bool, str]:
    prefer = bool(return_cfg.get("prefer_rt_impedance", False))
    fallback = bool(return_cfg.get("fallback_to_rt_position", True))
    if prefer and fallback:
        attempts = [True, False]
    elif fallback:
        attempts = [False, True]
    else:
        attempts = [prefer]

    last_msg = ""
    for use_impedance in attempts:
        phase_cfg = dict(return_cfg)
        phase_cfg["prefer_rt_impedance"] = use_impedance
        phase_cfg["use_impedance"] = use_impedance
        resp = _run_rt(arm, waypoints, phase_cfg, timeout_s)
        if resp is not None and resp.success:
            return True, str(getattr(resp, "message", "") or "return_rt_ok")
        last_msg = str(getattr(resp, "message", "") if resp else "return_rt_timeout")
    return False, last_msg or "return_rt_failed"


def _execute_final_right_return(
    arm,
    node,
    profile_name: str,
    base_anchor: list[float],
    return_cfg: dict,
    wait_joints,
    wait_speed: float,
    service_timeout_s: float,
) -> tuple[bool, str]:
    if bool(return_cfg.get("skip_return_anchor", False)):
        if wait_joints is None:
            return True, "skip_return_anchor_no_wait_joints"
        if arm.move_to_joints(wait_joints, speed=wait_speed):
            return True, "wait_joints_ok"
        return False, "move_to_wait_joint_pose_failed"

    return_wps = [build_prepare_clearance_waypoint(base_anchor, return_cfg)]
    extra_m = return_extra_offset_m(return_cfg)
    target = return_wps[0]
    node.get_logger().info(
        "[%s] final return: container → prepare clearance "
        "base_anchor=(%.4f, %.4f, %.4f) extra_z_cm=%.1f "
        "target=(%.4f, %.4f, %.4f)"
        % (
            profile_name,
            float(base_anchor[3]),
            float(base_anchor[7]),
            float(base_anchor[11]),
            extra_m * 100.0,
            float(target.position.x),
            float(target.position.y),
            float(target.position.z),
        )
    )

    return_ok = False
    last_msg = ""
    if bool(return_cfg.get("use_nrt_cartesian", False)):
        nrt_speed = float(return_cfg.get("nrt_speed", 0.15))
        if arm.move_cartesian(
            return_wps[0],
            speed=nrt_speed,
            label=f"second_cross_cut_return:{profile_name}",
        ):
            return_ok = True
            last_msg = "return_nrt_ok"
        else:
            last_msg = "return_nrt_cartesian_failed"
    else:
        return_ok, last_msg = _run_rt_return_with_fallback(
            arm, return_wps, return_cfg, service_timeout_s
        )

    if not return_ok:
        return False, last_msg or "return_prepare_clearance_failed"

    if wait_joints is None:
        return True, last_msg or "return_prepare_clearance_ok"
    if not arm.move_to_joints(wait_joints, speed=wait_speed):
        return False, "move_to_wait_joint_pose_failed"
    return True, last_msg or "final_return_ok"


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


def _prepare_container_tracking(node, profile_name: str, vision_cfg: dict) -> bool:
    if not bool(vision_cfg.get("enable_container_tracking", True)):
        return True
    prompt = str(vision_cfg.get("container_detection_prompt", "")).strip()
    settle_sec = float(vision_cfg.get("prompt_settle_sec", 0.35))
    ok = node.begin_container_tracking(prompt=prompt, settle_sec=settle_sec)
    state = node.get_container_pose_state()
    node.get_logger().info(
        "[%s] container tracking prepared prompt=%r msgs=%d matches=%d cached=%s"
        % (
            profile_name,
            prompt,
            int(state.get("message_count", 0)),
            int(state.get("match_count", 0)),
            state.get("cached_pose"),
        )
    )
    return ok


def _wait_for_container_ready(
    node,
    profile_name: str,
    vision_cfg: dict,
    should_stop: Callable[[], bool],
) -> bool:
    if not bool(vision_cfg.get("enable_container_tracking", True)):
        return True
    timeout_sec = max(0.0, float(vision_cfg.get("ready_timeout_sec", 3.0)))
    poll_sec = max(0.01, float(vision_cfg.get("ready_poll_interval_sec", 0.05)))
    deadline = time.monotonic() + timeout_sec
    while True:
        if should_stop():
            return False
        state = node.get_container_pose_state()
        cached_pose = state.get("cached_pose")
        if int(state.get("match_count", 0)) > 0 and cached_pose is not None:
            node.get_logger().info(
                "[%s] container ready msgs=%d matches=%d cached=%s class=%r"
                % (
                    profile_name,
                    int(state.get("message_count", 0)),
                    int(state.get("match_count", 0)),
                    cached_pose,
                    state.get("last_class_id", ""),
                )
            )
            return True
        if time.monotonic() >= deadline:
            node.get_logger().warn(
                "[%s] container ready timeout msgs=%d matches=%d cached=%s class=%r"
                % (
                    profile_name,
                    int(state.get("message_count", 0)),
                    int(state.get("match_count", 0)),
                    cached_pose,
                    state.get("last_class_id", ""),
                )
            )
            return False
        time.sleep(poll_sec)


def _restore_detection_prompt(node, profile_name: str, vision_cfg: dict) -> None:
    if not bool(vision_cfg.get("enable_container_tracking", True)):
        return
    prompt = str(vision_cfg.get("restore_prompt", "ridged_tofu_block")).strip()
    if not prompt:
        return
    ok = node.restore_tracking_prompt(prompt)
    if ok:
        node.get_logger().info("[%s] restored perception prompt to %r" % (profile_name, prompt))
    else:
        node.get_logger().warn("[%s] failed to restore perception prompt to %r" % (profile_name, prompt))


def _mat16_rot_and_pos(mat16: list[float]) -> tuple[np.ndarray, np.ndarray]:
    rot = np.array(
        [
            [float(mat16[0]), float(mat16[1]), float(mat16[2])],
            [float(mat16[4]), float(mat16[5]), float(mat16[6])],
            [float(mat16[8]), float(mat16[9]), float(mat16[10])],
        ],
        dtype=float,
    )
    pos = np.array([float(mat16[3]), float(mat16[7]), float(mat16[11])], dtype=float)
    return rot, pos


def _build_left_handoff_executor(node, left_handoff_cfg: dict) -> XcoreDirectExecutor:
    robot_ip = str(left_handoff_cfg.get("robot_ip", "192.168.2.160")).strip()
    if not robot_ip:
        raise ValueError("left_handoff.robot_ip is empty")
    return XcoreDirectExecutor(
        robot_ip=robot_ip,
        arm_type="left",
        xcore_sdk_root=str(left_handoff_cfg.get("xcore_sdk_root", "")).strip(),
        xcore_local_ip=str(left_handoff_cfg.get("xcore_local_ip", "")).strip(),
        xcore_robot_class=str(left_handoff_cfg.get("xcore_robot_class", "")).strip(),
        linkerbot_sdk_src=str(left_handoff_cfg.get("linkerbot_sdk_src", "")).strip(),
        tool_frame_name="cut_tofo_tcp",
        tool_offset_x=float(left_handoff_cfg.get("tcp_offset", [0.0, 0.0, 0.0])[0]),
        tool_offset_y=float(left_handoff_cfg.get("tcp_offset", [0.0, 0.0, 0.0])[1]),
        tool_offset_z=float(left_handoff_cfg.get("tcp_offset", [0.0, 0.0, 0.0])[2]),
        tool_offset_roll=0.0,
        tool_offset_pitch=0.0,
        tool_offset_yaw=0.0,
        use_tool0_only=False,
        vel_scale=float(left_handoff_cfg.get("move_speed", 0.12)),
        accel_scale=float(left_handoff_cfg.get("move_speed", 0.12)),
        ik_pos_tol_m=float(left_handoff_cfg.get("ik_pos_tol_m", 0.012)),
        logger=node.get_logger(),
    )


def _pose_from_flange_rot_and_pos(flange_pos: np.ndarray, flange_rot: np.ndarray):
    euler = rotation_to_euler(flange_rot)
    pose6 = [
        float(flange_pos[0]), float(flange_pos[1]), float(flange_pos[2]),
        float(euler[0]), float(euler[1]), float(euler[2]),
    ]
    return matrix16_to_pose(pose6_to_matrix16(pose6))


def _transfer_waypoints(
    hook_end_mat: list[float],
    container_target_tcp: tuple[float, float, float],
    transfer_cfg: dict,
    tcp_offset: np.ndarray,
) -> list:
    flange_rot, flange_pos = _mat16_rot_and_pos(hook_end_mat)
    start_tcp = flange_pos + flange_rot @ tcp_offset
    target_tcp = np.asarray(container_target_tcp, dtype=float)
    count = max(1, int(transfer_cfg.get("waypoint_count", 2)))
    waypoints = []
    for idx in range(1, count + 1):
        frac = idx / count
        tcp_pos = start_tcp + (target_tcp - start_tcp) * frac
        flange_target = tcp_pos - flange_rot @ tcp_offset
        waypoints.append(_pose_from_flange_rot_and_pos(flange_target, flange_rot))
    return waypoints


def _flange_pos_from_pose(pose) -> np.ndarray:
    return np.array(
        [
            float(pose.position.x),
            float(pose.position.y),
            float(pose.position.z),
        ],
        dtype=float,
    )


def _build_transfer_reorient_waypoints(
    transfer_waypoints: list,
    *,
    fallback_flange_pos: np.ndarray,
    transfer_end_tcp: np.ndarray,
    tcp_offset: np.ndarray,
    edge_dir: np.ndarray,
    start_angle_deg: float,
    end_angle_deg: float,
    waypoint_count: int,
    frame: str,
) -> list:
    reorient_count = max(1, int(waypoint_count))
    waypoints = []
    if frame == "flange":
        if transfer_waypoints:
            fixed_flange_pos = _flange_pos_from_pose(transfer_waypoints[-1])
        else:
            fixed_flange_pos = np.asarray(fallback_flange_pos, dtype=float)
        for idx in range(1, reorient_count + 1):
            frac = idx / reorient_count
            plane_angle_deg = start_angle_deg + (end_angle_deg - start_angle_deg) * frac
            target_rot = build_rotation_with_edge_dir(plane_angle_deg, edge_dir)
            waypoints.append(_pose_from_flange_rot_and_pos(fixed_flange_pos, target_rot))
        return waypoints

    transfer_end_tcp_arr = np.asarray(transfer_end_tcp, dtype=float)
    for idx in range(1, reorient_count + 1):
        frac = idx / reorient_count
        plane_angle_deg = start_angle_deg + (end_angle_deg - start_angle_deg) * frac
        target_rot = build_rotation_with_edge_dir(plane_angle_deg, edge_dir)
        flange_pos = transfer_end_tcp_arr - target_rot @ tcp_offset
        waypoints.append(_pose_from_flange_rot_and_pos(flange_pos, target_rot))
    return waypoints


def _left_handoff_pose(
    left_handoff_executor: XcoreDirectExecutor,
    right_tcp_in_right_base: np.ndarray,
    right_target_flange_rot: np.ndarray,
    left_handoff_cfg: dict,
):
    handoff_point_in_right_base, selection = select_left_handoff_target(
        left_handoff_executor,
        right_tcp_in_right_base,
        right_target_flange_rot,
        left_handoff_cfg,
        label_prefix=str(left_handoff_cfg.get("label", "left_handoff")),
    )
    target_pose6 = left_handoff_ros_move_pose_from_selection(selection, left_handoff_cfg)
    return handoff_point_in_right_base, selection, matrix16_to_pose(pose6_to_matrix16(target_pose6))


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
    vision_cfg = dict(profile.get("vision", {}))
    transfer_cfg = dict(profile.get("transfer", {}))
    left_handoff_cfg = dict(profile.get("left_handoff", {}))
    return_cfg = dict(profile.get("return", {}))
    human_wait = dict(profile.get("human_wait", {}))
    debug_cfg = dict(profile.get("debug_checkpoints", {}))
    cycles = max(1, int(cut_cfg.get("cycles", 1)))
    settle_delay_s = float(node.get_parameter("rt_settle_delay_s").value)
    service_timeout_s = float(node.get_parameter("service_timeout_s").value)
    split_cut_rt = _split_cut_rt_enabled(debug_cfg)

    def _should_stop() -> bool:
        return bool(stop_event is not None and stop_event())

    try:
        if _should_stop():
            return _fail(result, "init", "interrupted before init", profile_name)

        debug_err = _validate_debug_checkpoints(debug_cfg, cycles)
        if debug_err is not None:
            return _fail(result, "config", debug_err, profile_name)

        feedback_cb("vision_switch", 0.02, 0, cycles * 4, False, 2)

        # Initialize these BEFORE any early return so the finally block can reference them
        arm_cfg = get_arm_config()
        arm = XcoreArmAdapter(node, namespace=arm_cfg["namespace"], arm_side=arm_cfg["side"])
        left_arm_cfg = get_arm_config("left")
        left_arm = None
        left_handoff_executor = None

        if not _prepare_container_tracking(node, profile_name, vision_cfg):
            return _fail(result, "vision_switch", "failed_to_publish_container_prompt", profile_name)
        if not _wait_for_container_ready(node, profile_name, vision_cfg, _should_stop):
            if _should_stop():
                return _fail(result, "vision_switch", "interrupted_while_waiting_container_ready", profile_name)
            return _fail(result, "vision_switch", "container_not_ready_before_cycle_1", profile_name)

        feedback_cb("init", 0.05, 0, cycles * 4, False, 2)
        if bool(left_handoff_cfg.get("enabled", False)):
            left_arm = XcoreArmAdapter(
                node,
                namespace=left_arm_cfg["namespace"],
                arm_side=left_arm_cfg["side"],
            )
            left_handoff_executor = _build_left_handoff_executor(node, left_handoff_cfg)
        if not arm.connect():
            return _fail(result, "init", "Failed to connect to xCore services", profile_name)
        if not arm.enable_arm(True):
            return _fail(result, "enable_arm", "Failed to enable arm", profile_name)
        if left_arm is not None:
            if not left_arm.connect():
                return _fail(result, "left_handoff", "Failed to connect left arm xCore services", profile_name)
            if not left_arm.enable_arm(True):
                return _fail(result, "left_handoff", "Failed to enable left arm", profile_name)
            if left_handoff_executor is None or not left_handoff_executor.connect():
                return _fail(result, "left_handoff", "Failed to connect left handoff IK executor", profile_name)

        left_wait_joints = human_wait.get("left_wait_joint_positions")
        if not left_wait_joints:
            left_wait_joints = [np.deg2rad(float(d)) for d in left_arm_cfg.get("q_home_deg", [])]
        left_wait_speed = float(human_wait.get("left_wait_joint_speed", 0.5))

        if settle_delay_s > 0:
            time.sleep(settle_delay_s)

        base_anchor = flange_matrix_from_arm(arm)
        if base_anchor is None:
            return _fail(result, "init", "failed_to_read_flange_pose", profile_name)

        tcp_offset = np.array(arm_cfg.get("tcp_offset", [0.0, 0.0, 0.0]), dtype=float)
        transfer_offset = list(transfer_cfg.get("container_tcp_offset", [0.0, 0.0, 0.0]))

        executed = 0
        last_msg = ""
        left_hand_first_grasp_sent = False  # Track if we've sent the initial hand grasp command

        pre_lift_cfg = dict(hook_cfg.get("pre_lift_neg_base_x", {}))

        class HookArgs:
            arm_side = arm_cfg["side"]
            mode = str(hook_cfg.get("mode", hook_cfg.get("hook_motion_mode", "tilt_then_translate")))
            hook_dx_m = float(hook_cfg.get("hook_dx_m", 0.0))
            hook_dy_m = float(hook_cfg.get("hook_dy_m", hook_cfg.get("hook_lift_clearance_m", 0.03)))
            lift_dz_m = float(hook_cfg.get("lift_dz_m", 0.0))
            hook_target_plane_angle_deg = float(hook_cfg.get("hook_target_plane_angle_deg", 160.0))
            orientation_waypoint_count = int(hook_cfg.get("orientation_waypoint_count", 2))
            lift_waypoint_count = int(hook_cfg.get("lift_waypoint_count", 2))
            transfer_end_plane_angle_deg = float(hook_cfg.get("transfer_end_plane_angle_deg", 160.0))
            pre_lift_neg_base_x_enabled = bool(pre_lift_cfg.get("enabled", False))
            pre_lift_neg_base_x_distance_m = float(pre_lift_cfg.get("distance_m", 0.0))
            pre_lift_neg_base_x_waypoint_count = int(pre_lift_cfg.get("waypoint_count", 2))

        hook_args = HookArgs()
        if hook_args.pre_lift_neg_base_x_enabled and hook_args.pre_lift_neg_base_x_distance_m <= 0.0:
            return _fail(
                result,
                "hook_lift",
                "pre_lift_neg_base_x.enabled=true requires distance_m > 0",
                profile_name,
            )
        node.get_logger().info(
            "[%s] hook_lift mode=%s pre_lift_neg_base_x=%s distance_m=%.4f waypoint_count=%d "
            "target_plane_angle_deg=%.2f hook_dy_m=%.4f"
            % (
                profile_name,
                hook_args.mode,
                hook_args.pre_lift_neg_base_x_enabled,
                hook_args.pre_lift_neg_base_x_distance_m,
                hook_args.pre_lift_neg_base_x_waypoint_count,
                hook_args.hook_target_plane_angle_deg,
                hook_args.hook_dy_m,
            )
        )
        hook_safety_margin_deg = float(hook_cfg.get("safety_margin_deg", 15.0))
        hook_rollout_steps = int(hook_cfg.get("rollout_steps", 15))
        solve_hook_lift = build_hook_lift_solver(
            arm_cfg,
            safety_margin_deg=hook_safety_margin_deg,
            rollout_steps=hook_rollout_steps,
        )
        cycle_plans = []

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
            hook_check = solve_hook_lift(hook_waypoints, arm.get_joints())
            if not hook_check["success"]:
                node.get_logger().error(
                    "[%s] hook_lift IK failed cycle %d, returning to wait position before exit"
                    % (profile_name, cycle_index + 1)
                )
                wait_joints = human_wait.get("wait_joint_positions")
                if wait_joints is not None:
                    try:
                        wait_joints = list(wait_joints)
                        wait_speed = float(human_wait.get("wait_joint_speed", 0.3))
                        arm.move_to_joints(wait_joints, speed=wait_speed)
                    except Exception as exc:
                        node.get_logger().error(
                            "[%s] failed to return to wait position: %s" % (profile_name, exc)
                        )
                return _fail(
                    result,
                    "hook_lift",
                    f"hook_lift_ik_failed_cycle_{cycle_index + 1}: {hook_check['message']}",
                    profile_name,
                )
            node.get_logger().info(
                "[%s] cycle %d/%d hook IK verified min_margin_deg=%.2f safety_margin_deg=%.2f"
                % (
                    profile_name,
                    cycle_index + 1,
                    cycles,
                    float(hook_check["min_margin_deg"]),
                    hook_safety_margin_deg,
                )
            )
            for detail in hook_check["waypoint_details"]:
                node.get_logger().info(
                    "[%s] hook waypoint[%d] pos_err_mm=%.3f rot_err_deg=%.4f min_margin_deg=%.2f"
                    % (
                        profile_name,
                        int(detail["index"]),
                        float(detail["pos_err_mm"]),
                        float(detail["rot_err_deg"]),
                        float(detail["min_margin_deg"]),
                    )
                )
            hook_end_anchor = cut_end_anchor
            if hook_waypoints:
                hook_quat = R.from_quat(
                    [
                        float(hook_waypoints[-1].orientation.x),
                        float(hook_waypoints[-1].orientation.y),
                        float(hook_waypoints[-1].orientation.z),
                        float(hook_waypoints[-1].orientation.w),
                    ]
                )
                hook_euler = hook_quat.as_euler("xyz")
                hook_end_anchor = pose6_to_matrix16(
                    [
                        float(hook_waypoints[-1].position.x),
                        float(hook_waypoints[-1].position.y),
                        float(hook_waypoints[-1].position.z),
                        float(hook_euler[0]),
                        float(hook_euler[1]),
                        float(hook_euler[2]),
                    ]
                )

            container_target, target_source = node.get_container_target(transfer_offset)
            if container_target is None:
                return _fail(
                    result,
                    "transfer_to_container",
                    f"container_target_missing_cycle_{cycle_index + 1}",
                    profile_name,
                )
            transfer_waypoints = _transfer_waypoints(
                hook_end_anchor,
                container_target,
                transfer_cfg,
                tcp_offset,
            )
            edge_dir = _current_edge_dir(hook_end_anchor)
            transfer_end_tcp = np.asarray(container_target, dtype=float)
            start_angle = float(hook_args.hook_target_plane_angle_deg)
            end_angle = float(hook_args.transfer_end_plane_angle_deg)
            transfer_reorient_frame = str(hook_cfg.get("transfer_reorient_frame", "flange")).strip().lower()
            if transfer_reorient_frame not in ("flange", "tcp"):
                return _fail(
                    result,
                    "transfer_reorient",
                    f"invalid transfer_reorient_frame '{transfer_reorient_frame}', expected: flange | tcp",
                    profile_name,
                )
            reorient_count = max(1, int(hook_cfg.get("orientation_waypoint_count", 3)))
            _, hook_flange_pos = _mat16_rot_and_pos(hook_end_anchor)
            transfer_waypoints.extend(
                _build_transfer_reorient_waypoints(
                    transfer_waypoints,
                    fallback_flange_pos=hook_flange_pos,
                    transfer_end_tcp=transfer_end_tcp,
                    tcp_offset=tcp_offset,
                    edge_dir=edge_dir,
                    start_angle_deg=start_angle,
                    end_angle_deg=end_angle,
                    waypoint_count=reorient_count,
                    frame=transfer_reorient_frame,
                )
            )
            transfer_target_pose = transfer_waypoints[-1] if transfer_waypoints else None

            cut_wps = [cut_waypoints[0]]
            hook_transfer_wps = list(hook_waypoints) + list(transfer_waypoints)
            cycle_plans.append({
                "cycle_index": cycle_index,
                "cut_waypoints": cut_wps,
                "hook_transfer_waypoints": hook_transfer_wps,
                "waypoints": cut_wps + hook_transfer_wps,
                "container_target": container_target,
                "target_source": target_source,
                "transfer_target_pose": transfer_target_pose,
            })

        state = node.get_container_pose_state()

        wait_joints = human_wait.get("wait_joint_positions")
        if wait_joints is not None:
            wait_joints = list(wait_joints)
        wait_speed = float(human_wait.get("wait_joint_speed", 0.3))

        for plan in cycle_plans:
            cycle_index = plan["cycle_index"]
            transfer_target_pose = plan["transfer_target_pose"]
            total_wps = len(plan["waypoints"])

            feedback_cb("cut_down", 0.15, executed, total_wps, False, 2)

            if split_cut_rt:
                cut_resp = _run_rt(arm, plan["cut_waypoints"], motion_cfg, service_timeout_s)
                if cut_resp is None or not cut_resp.success:
                    return _fail(
                        result,
                        "cycle",
                        cut_resp.message if cut_resp else "cut_down_timeout",
                        profile_name,
                    )
                executed += int(cut_resp.executed_steps)
                last_msg = cut_resp.message or "cut_down_ok"

                if _checkpoint_active(debug_cfg, "after_cut_down", cycle_index):
                    return _return_checkpoint(
                        result,
                        profile_name=profile_name,
                        checkpoint_name="after_cut_down",
                        cycle_index=cycle_index,
                        cycles=cycles,
                        executed=executed,
                        message="debug_after_cut_down: right arm held at cut end before hook_lift",
                        stage_path="tofu_second_cross_cut:debug_after_cut_down",
                        logger=node.get_logger(),
                    )

                hook_resp = _run_rt(
                    arm, plan["hook_transfer_waypoints"], motion_cfg, service_timeout_s
                )
                if hook_resp is None or not hook_resp.success:
                    return _fail(
                        result,
                        "cycle",
                        hook_resp.message if hook_resp else "hook_transfer_timeout",
                        profile_name,
                    )
                executed += int(hook_resp.executed_steps)
                last_msg = hook_resp.message or "hook_transfer_ok"
            else:
                cycle_resp = _run_rt(arm, plan["waypoints"], motion_cfg, service_timeout_s)
                if cycle_resp is None or not cycle_resp.success:
                    return _fail(
                        result, "cycle", cycle_resp.message if cycle_resp else "cycle_timeout", profile_name
                    )
                executed += int(cycle_resp.executed_steps)
                last_msg = cycle_resp.message or "cycle_ok"

            if _checkpoint_active(debug_cfg, "after_transfer", cycle_index):
                if transfer_target_pose is not None:
                    node.get_logger().warn(
                        "[%s] debug stop-after-transfer: right arm held at transfer+reorient end "
                        "flange=(%.4f, %.4f, %.4f) quat=(%.6f, %.6f, %.6f, %.6f)"
                        % (
                            profile_name,
                            float(transfer_target_pose.position.x),
                            float(transfer_target_pose.position.y),
                            float(transfer_target_pose.position.z),
                            float(transfer_target_pose.orientation.x),
                            float(transfer_target_pose.orientation.y),
                            float(transfer_target_pose.orientation.z),
                            float(transfer_target_pose.orientation.w),
                        )
                    )
                else:
                    node.get_logger().warn(
                        "[%s] debug stop-after-transfer: right arm held at transfer+reorient end (pose unavailable)"
                        % profile_name
                    )
                return _return_checkpoint(
                    result,
                    profile_name=profile_name,
                    checkpoint_name="after_transfer",
                    cycle_index=cycle_index,
                    cycles=cycles,
                    executed=executed,
                    message="debug_stop_after_transfer: right arm held at container transfer+reorient end",
                    stage_path="tofu_second_cross_cut:debug_stop_after_transfer",
                    logger=node.get_logger(),
                )

            if left_arm is not None:
                right_tcp_pos, _right_tcp_quat = arm.get_tcp_pose()
                right_flange_pos, right_flange_eul = arm.get_flange_pose()
                if right_tcp_pos is None or right_flange_pos is None or right_flange_eul is None:
                    return _fail(result, "left_handoff", "failed_read_actual_right_pose", profile_name)
                right_flange_rot = R.from_euler("xyz", np.asarray(right_flange_eul, dtype=float)).as_matrix()

                try:
                    handoff_point_right, left_handoff_selection, left_target_pose = _left_handoff_pose(
                        left_handoff_executor,
                        np.asarray(right_tcp_pos, dtype=float),
                        right_flange_rot,
                        left_handoff_cfg,
                    )
                except (FileNotFoundError, ValueError) as exc:
                    return _fail(result, "left_handoff", str(exc), profile_name)

                feedback_cb("left_handoff", 0.93, executed, total_wps, False, 2)
                left_tcp_goal = np.asarray(left_handoff_selection.tcp_target, dtype=float)
                left_flange_target = np.asarray(left_handoff_selection.flange_target, dtype=float)
                right_flange_offset = np.asarray(
                    left_handoff_selection.candidate.derived_right_flange_target_offset,
                    dtype=float,
                )
                node.get_logger().info(
                    "[%s] left handoff target candidate=%s right_tcp=(%.4f, %.4f, %.4f) right_flange_offset=(%.4f, %.4f, %.4f) handoff_right=(%.4f, %.4f, %.4f) left_tcp=(%.4f, %.4f, %.4f) left_flange=(%.4f, %.4f, %.4f) flange_quat=(%.6f, %.6f, %.6f, %.6f) diag=%s"
                    % (
                        profile_name,
                        left_handoff_selection.candidate.label,
                        float(right_tcp_pos[0]),
                        float(right_tcp_pos[1]),
                        float(right_tcp_pos[2]),
                        float(right_flange_offset[0]),
                        float(right_flange_offset[1]),
                        float(right_flange_offset[2]),
                        float(handoff_point_right[0]),
                        float(handoff_point_right[1]),
                        float(handoff_point_right[2]),
                        float(left_tcp_goal[0]),
                        float(left_tcp_goal[1]),
                        float(left_tcp_goal[2]),
                        float(left_flange_target[0]),
                        float(left_flange_target[1]),
                        float(left_flange_target[2]),
                        float(left_handoff_selection.flange_quat_xyzw[0]),
                        float(left_handoff_selection.flange_quat_xyzw[1]),
                        float(left_handoff_selection.flange_quat_xyzw[2]),
                        float(left_handoff_selection.flange_quat_xyzw[3]),
                        left_handoff_selection.diag,
                    )
                )
                left_move_speed = float(left_handoff_cfg.get("move_speed", 0.12))
                left_timeout_s = float(left_handoff_cfg.get("timeout_s", 120.0))
                left_label = str(left_handoff_cfg.get("label", f"left_handoff:{profile_name}"))
                
                # Send left hand grasp command on first cycle only
                if not left_hand_first_grasp_sent:
                    left_hand_first_grasp_sent = True
                    left_hand_grasp_joints = [0, 57, 100, 100, 100, 100]
                    node.get_logger().info(
                        "[%s] cycle %d: sending left hand grasp command before moving to knife: %s"
                        % (profile_name, cycle_index + 1, left_hand_grasp_joints)
                    )
                    try:
                        left_handoff_executor.send_hand_grasp_command(left_hand_grasp_joints)
                        time.sleep(0.5)
                    except Exception as exc:
                        node.get_logger().warn(
                            "[%s] cycle %d: failed to send left hand grasp command: %s"
                            % (profile_name, cycle_index + 1, exc)
                        )
                
                if not left_arm.move_cartesian(
                    left_target_pose,
                    speed=left_move_speed,
                    use_orientation=True,
                    label=left_label,
                    timeout_s=left_timeout_s,
                    target_is_flange=True,
                ):
                    return _fail(result, "left_handoff", "left_arm_move_cartesian_failed", profile_name)
                
                node.get_logger().info(
                    "[%s] cycle %d: left hand placed on knife."
                    % (profile_name, cycle_index + 1)
                )
                if _should_stop() or _checkpoint_active(debug_cfg, "left_hand_on_knife", cycle_index):
                    return _return_checkpoint(
                        result,
                        profile_name=profile_name,
                        checkpoint_name="left_hand_on_knife",
                        cycle_index=cycle_index,
                        cycles=cycles,
                        executed=executed,
                        message="checkpoint_left_hand_on_knife: right arm in container, left hand on knife",
                        stage_path="tofu_second_cross_cut:left_hand_on_knife",
                        logger=node.get_logger(),
                    )

                scrape_cfg = dict(left_handoff_cfg.get("scrape_motion", {}))
                if bool(scrape_cfg.get("enabled", False)):
                    feedback_cb("left_scrape_drop", 0.94, executed, total_wps, False, 2)
                    scrape_ok, scrape_detail = execute_left_scrape_drop(
                        left_arm,
                        left_handoff_cfg=left_handoff_cfg,
                        motion_cfg=motion_cfg,
                        scrape_cfg=scrape_cfg,
                        run_rt=_run_rt,
                        logger=node.get_logger(),
                    )
                    if not scrape_ok:
                        return _fail(result, "left_scrape_drop", scrape_detail, profile_name)
                    node.get_logger().info(
                        "[%s] cycle %d: left scrape/drop finished: %s"
                        % (profile_name, cycle_index + 1, scrape_detail)
                    )

            is_last = (cycle_index + 1 >= cycles)
            right_return_err: dict = {"msg": None}

            def _left_return():
                try:
                    node.get_logger().info(
                        "[%s] cycle %d _left_return START: target_joints (rad)=%s speed=%.2f"
                        % (profile_name, cycle_index + 1,
                           [f"{v:.4f}" for v in left_wait_joints],
                           left_wait_speed)
                    )
                    ok = left_arm.move_to_joints(left_wait_joints, speed=left_wait_speed)
                    node.get_logger().info(
                        "[%s] cycle %d _left_return move_to_joints returned: ok=%s"
                        % (profile_name, cycle_index + 1, ok)
                    )
                    if not ok:
                        node.get_logger().error(
                            "[%s] cycle %d left arm return to wait joints failed"
                            % (profile_name, cycle_index + 1)
                        )
                except Exception as exc:
                    node.get_logger().error(
                        "[%s] cycle %d left arm return exception: %s"
                        % (profile_name, cycle_index + 1, exc)
                    )

            def _right_return():
                if is_last:
                    ok, msg = _execute_final_right_return(
                        arm,
                        node,
                        profile_name,
                        base_anchor,
                        return_cfg,
                        wait_joints,
                        wait_speed,
                        service_timeout_s,
                    )
                    if not ok:
                        right_return_err["msg"] = msg
                        node.get_logger().error(
                            "[%s] cycle %d final right return failed: %s"
                            % (profile_name, cycle_index + 1, msg)
                        )
                else:
                    next_anchor = _next_anchor_waypoints(base_anchor, cut_cfg, cycle_index)
                    _run_rt(arm, next_anchor, motion_cfg, service_timeout_s)

            if left_arm is not None:
                t_left = threading.Thread(target=_left_return, daemon=True)
                t_right = threading.Thread(target=_right_return, daemon=True)
                t_left.start()
                t_right.start()
                t_left.join()
                t_right.join()
            else:
                _right_return()

            if right_return_err["msg"]:
                return _fail(
                    result,
                    "return_anchor",
                    str(right_return_err["msg"]),
                    profile_name,
                )

        result.success = True
        result.message = last_msg or "Success"
        result.error_code = 0
        result.error_tag = ""
        result.stage_path = "tofu_second_cross_cut:done"
        result.executed_waypoints = executed
        result.elapsed_s = 0.0
        return result
    finally:
        if left_handoff_executor is not None:
            left_handoff_executor.disconnect()
        _restore_detection_prompt(node, profile_name, vision_cfg)


def workflow_summary() -> dict:
    return {
        "stages": [
            "vision_switch",
            "cut_down",
            "hook_lift",
            "transfer_to_container",
            "left_scrape_drop",
            "return_prepare_clearance",
            "return_to_next_cut_anchor",
        ],
        "implemented": [
            "action_server_minimal_loop",
            "hook_lift_debug_entrypoint",
            "container_prompt_switch_and_pose_cache",
            "container_transfer_consumer",
            "yaml_debug_checkpoints",
        ],
    }
