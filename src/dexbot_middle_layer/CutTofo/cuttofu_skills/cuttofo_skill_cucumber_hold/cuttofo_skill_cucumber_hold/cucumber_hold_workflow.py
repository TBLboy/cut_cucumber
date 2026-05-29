from __future__ import annotations

import os
import time
from typing import TYPE_CHECKING, Callable, Sequence

import numpy as np
from geometry_msgs.msg import Point

from cuttofo_skill_common.arm.xcore_direct_executor import RtPathResult, XcoreDirectExecutor
from cuttofo_skill_common.errors import ErrorModule, build_biz_error, format_error_msg
from cuttofo_skill_common.geometry.dual_arm_transform import right_base_point_to_left
from cuttofo_skill_common.perception.cucumber_hold_lock import CucumberHoldLock
from cuttofo_skill_common.perception.topics import OBJECTS_WITH_POSE_TOPIC
from cuttofo_skill_common.trajectory.cut_round_path import rt_motion_params
from cuttofo_skill_cucumber_hold.cucumber_hold_config import get_hold_profile

if TYPE_CHECKING:
    from rclpy.node import Node


def _fail(result, stage: str, detail: str, profile: str = ""):
    desc = build_biz_error(ErrorModule.CUCUMBER_HOLD, stage, detail, profile=profile)
    result.success = False
    result.message = format_error_msg(desc)
    result.error_code = int(desc.code)
    result.error_tag = str(desc.tag)
    result.stage_path = str(desc.context.stage_path)
    return result


def _vec3(raw: Sequence[float], default: Sequence[float]) -> np.ndarray:
    if raw is None or len(raw) < 3:
        return np.array(default, dtype=float)
    return np.array([float(raw[0]), float(raw[1]), float(raw[2])], dtype=float)


def _point_to_msg(arr: np.ndarray) -> Point:
    p = Point()
    p.x = float(arr[0])
    p.y = float(arr[1])
    p.z = float(arr[2])
    return p


def _verify_arm_moved(
    executor: XcoreDirectExecutor,
    joints_before: np.ndarray | None,
    flange_before: tuple[tuple[float, float, float], tuple[float, float, float]] | None,
    *,
    min_joint_delta_deg: float = 0.5,
    min_flange_delta_m: float = 0.01,
    poll_s: float = 2.0,
    poll_interval_s: float = 0.2,
) -> tuple[bool, str]:
    deadline = time.time() + max(poll_interval_s, poll_s)
    max_delta_deg = 0.0
    max_flange_m = 0.0
    while time.time() < deadline:
        joints_after = executor.get_joints(force_fresh=True)
        if joints_before is not None and joints_after is not None and joints_before.shape == joints_after.shape:
            max_delta_deg = max(
                max_delta_deg,
                float(np.max(np.rad2deg(np.abs(joints_after - joints_before)))),
            )
            if max_delta_deg >= min_joint_delta_deg:
                return True, f"joint_delta_deg={max_delta_deg:.2f}"

        flange_after = executor.get_flange_pose(force_fresh=True)
        if flange_after[0] is not None and flange_before is not None and flange_before[0] is not None:
            p0 = np.array(flange_before[0], dtype=float)
            p1 = np.array(flange_after[0], dtype=float)
            max_flange_m = max(max_flange_m, float(np.linalg.norm(p1 - p0)))
            if max_flange_m >= min_flange_delta_m:
                return True, f"flange_delta_m={max_flange_m:.3f}"

        time.sleep(poll_interval_s)

    return (
        False,
        f"joints/flange barely changed (max_joint_delta_deg={max_delta_deg:.3f}, "
        f"max_flange_delta_m={max_flange_m:.3f})",
    )


def _nrt_tcp_targets(
    press_left: np.ndarray,
    approach_left: np.ndarray,
    profile: dict,
    *,
    logger=None,
) -> list[np.ndarray]:
    """NRT: one or two TCP goals. Two-step approach skipped if separation < min_sep."""
    direct = bool(profile.get("nrt_direct_to_press", True))
    min_sep_m = float(profile.get("nrt_approach_min_separation_m", 0.10))
    press = np.asarray(press_left, dtype=float).reshape(3)
    approach = np.asarray(approach_left, dtype=float).reshape(3)
    sep_m = float(np.linalg.norm(approach - press))
    if direct:
        return [press]
    if sep_m < min_sep_m:
        if logger is not None:
            logger.info(
                f"NRT skip approach_left: separation {sep_m * 1000:.1f}mm "
                f"< nrt_approach_min_separation_m={min_sep_m * 1000:.1f}mm "
                f"(increase approach_offset_m or lower min_separation)"
            )
        return [press]
    return [approach, press]


def _run_nrt_waypoints(
    executor: XcoreDirectExecutor,
    positions: Sequence[np.ndarray],
    *,
    speed: float,
    max_step_m: float,
) -> tuple[bool, str]:
    for i, pos in enumerate(positions):
        p = np.asarray(pos, dtype=float).reshape(3)
        if not executor.move_position_only(
            float(p[0]),
            float(p[1]),
            float(p[2]),
            speed=speed,
            max_step_m=max_step_m,
        ):
            detail = executor.last_error.strip() or f"nrt_segment_failed_at_waypoint_{i}"
            return False, detail
    return True, "nrt_ok"


def _run_nrt_hold(
    node: Node,
    executor: XcoreDirectExecutor,
    press_left: np.ndarray,
    approach_left: np.ndarray,
    profile: dict,
    *,
    speed: float,
    max_step_m: float,
) -> tuple[bool, str]:
    targets = _nrt_tcp_targets(press_left, approach_left, profile, logger=node.get_logger())
    labels = ["press_left"] if len(targets) == 1 else ["approach_left", "press_left"]
    node.get_logger().info(
        f"NRT plan: {len(targets)} TCP waypoint(s) "
        f"({', '.join(labels)}; direct_to_press={bool(profile.get('nrt_direct_to_press', True))})"
    )
    move_ok, move_diag = _run_nrt_waypoints(
        executor, targets, speed=speed, max_step_m=max_step_m
    )
    if move_ok:
        return True, move_diag

    fine_step_m = max(0.03, float(max_step_m) * 0.5)
    press = np.asarray(press_left, dtype=float).reshape(3)
    node.get_logger().warning(
        f"NRT failed ({move_diag}); retry press_left only with "
        f"{fine_step_m * 1000:.0f}mm/step"
    )
    if executor.move_position_only(
        float(press[0]),
        float(press[1]),
        float(press[2]),
        speed=speed,
        max_step_m=fine_step_m,
    ):
        return True, f"nrt_ok_fine_retry ({move_diag})"
    retry_diag = executor.last_error.strip() or move_diag
    return False, retry_diag


def _run_rt(
    executor: XcoreDirectExecutor,
    waypoints_pose6: list[list[float]],
    rt_cfg: dict,
    use_impedance: bool,
    timeout_s: float,
) -> RtPathResult:
    params = rt_motion_params(rt_cfg, use_impedance)
    return executor.move_rt_cartesian_path(
        waypoints_pose6,
        duration_s=params["duration_s"],
        speed_scale=params["speed_scale"],
        max_linear_velocity=params["max_linear_velocity"],
        max_acceleration=params["max_acceleration"],
        max_angular_velocity=params["max_angular_velocity"],
        use_impedance=use_impedance,
        stiffness=params["stiffness"],
        timeout_s=timeout_s,
    )


def execute_cucumber_hold(
    goal,
    node: Node,
    hold_lock: CucumberHoldLock,
    *,
    executor: XcoreDirectExecutor,
    vision_prompt: str,
    vision_timeout_s: float,
    motion_timeout_s: float,
    rt_settle_delay_s: float,
    left_calib_file: str,
    feedback_cb: Callable[[str, float], None],
    shared_geometry_pub=None,
):
    from cuttofo_skill_interfaces.action import ExecuteCucumberHold

    result = ExecuteCucumberHold.Result()
    profile_name = (goal.profile or "default").strip() or "default"
    profile = get_hold_profile(profile_name)

    if profile_name == "release":
        return _execute_release(
            goal, node, profile, profile_name, feedback_cb, result, executor
        )

    use_vision = bool(goal.use_vision)
    timeout_s = float(goal.timeout_s) if goal.timeout_s > 0 else vision_timeout_s

    if not use_vision:
        return _fail(result, "waiting_vision", "use_vision=false not supported for hold profile", profile_name)

    hold_lock.configure(
        hold_along_axis_fraction=float(profile.get("hold_along_axis_fraction", 0.0)),
        press_down_m=float(profile.get("press_down_m", 0.0)),
    )

    feedback_cb("waiting_vision", 0.12)
    locked = hold_lock.wait_locked(timeout_s)
    if locked is None:
        diag = hold_lock.diagnostics_summary()
        return _fail(
            result,
            "waiting_vision",
            f"No stable cucumber on {OBJECTS_WITH_POSE_TOPIC} within {timeout_s:.1f}s "
            f"(prompt={vision_prompt!r}; {diag})",
            profile_name,
        )

    locked_obj = hold_lock.locked_object()
    if locked_obj is not None and shared_geometry_pub is not None:
        from cuttofo_skill_common.perception.shared_cucumber_geometry import (
            publish_shared_cucumber_geometry,
        )

        publish_shared_cucumber_geometry(
            shared_geometry_pub, locked_obj, logger=node.get_logger()
        )

    feedback_cb("connecting", 0.35)
    if not executor.connect():
        return _fail(result, "connecting", "Failed to connect to left arm xCore SDK", profile_name)

    try:
        if rt_settle_delay_s > 0:
            time.sleep(rt_settle_delay_s)

        b_right = np.array(locked, dtype=float)
        calib_path = left_calib_file.strip()
        if not calib_path:
            from cuttofo_skill_common.config.paths import cuttofo_root, find_ws_root

            calib_path = os.path.join(
                cuttofo_root(find_ws_root()), "config", "calibration_result_left.yaml"
            )
        b_left = right_base_point_to_left(b_right, calib_path=calib_path)

        manual = _vec3(profile.get("manual_offset_m"), [0.0, 0.0, 0.0])
        approach = _vec3(profile.get("approach_offset_m"), [0.0, 0.0, 0.04])
        press_left = b_left + manual
        approach_left = press_left + approach

        node.get_logger().info(
            "cucumber_hold targets (left base): "
            f"b_left=[{b_left[0]:.4f},{b_left[1]:.4f},{b_left[2]:.4f}] "
            f"manual={manual.tolist()} approach={approach.tolist()} "
            f"press_left=[{press_left[0]:.4f},{press_left[1]:.4f},{press_left[2]:.4f}] "
            f"approach_left=[{approach_left[0]:.4f},{approach_left[1]:.4f},{approach_left[2]:.4f}]"
        )

        result.hold_point_right = _point_to_msg(b_right)
        result.hold_point_left = _point_to_msg(press_left)

        feedback_cb("planning", 0.35)
        tcp_now, tcp_quat = executor.read_tcp_pose()
        if tcp_now is None or tcp_quat is None:
            return _fail(result, "read_pose", "failed_to_read_left_tcp_pose", profile_name)

        waypoints_pose6 = executor.build_locked_flange_waypoints(
            [approach_left, press_left],
        )
        if waypoints_pose6 is None:
            return _fail(result, "planning", "failed_to_build_locked_flange_waypoints", profile_name)

        flange_before = executor.get_flange_pose(force_fresh=True)
        joints_before = executor.get_joints(force_fresh=True)
        motion_mode = str(profile.get("motion_mode", "nrt")).strip().lower()
        nrt_speed = float(profile.get("nrt_speed", 0.12))
        nrt_max_step_m = float(profile.get("nrt_max_step_m", 0.08))
        rt_cfg = dict(profile.get("rt", {}))
        path_mm = float(np.linalg.norm(press_left - np.array(tcp_now, dtype=float))) * 1000.0
        node.get_logger().info(
            f"cucumber_hold: left arm SDK direct, motion_mode={motion_mode}, "
            f"~{path_mm:.0f} mm to press_left "
            f"[{float(press_left[0]):.3f}, {float(press_left[1]):.3f}, {float(press_left[2]):.3f}] "
            f"(MoveJ segments, ~{nrt_max_step_m*1000:.0f}mm/step)"
        )

        feedback_cb("rt_move", 0.55)
        move_ok = False
        move_diag = ""

        if motion_mode == "nrt":
            move_ok, move_diag = _run_nrt_hold(
                node,
                executor,
                press_left,
                approach_left,
                profile,
                speed=nrt_speed,
                max_step_m=nrt_max_step_m,
            )
        else:
            prefer_impedance = bool(rt_cfg.get("prefer_rt_impedance", True))
            fallback = bool(rt_cfg.get("fallback_to_rt_position", True))
            if prefer_impedance and fallback:
                attempts = [True, False]
            elif fallback:
                attempts = [False, True]
            else:
                attempts = [prefer_impedance]

            last_msg = ""
            for use_impedance in attempts:
                resp = _run_rt(
                    executor, waypoints_pose6, rt_cfg, use_impedance, motion_timeout_s
                )
                if resp.success:
                    move_ok = True
                    move_diag = (
                        f"rt_ok steps={resp.executed_steps} elapsed={resp.elapsed_s:.2f}s"
                    )
                    break
                last_msg = resp.message or "move_rt_cartesian_path_failed"
            if not move_ok:
                move_diag = last_msg or "rt_move_failed"

        if move_ok:
            moved, verify_diag = _verify_arm_moved(executor, joints_before, flange_before)
            if not moved and motion_mode == "rt":
                node.get_logger().warning(
                    f"RT finished but state unchanged ({verify_diag}); trying NRT fallback"
                )
                move_ok, move_diag = _run_nrt_hold(
                    node,
                    executor,
                    press_left,
                    approach_left,
                    profile,
                    speed=nrt_speed,
                    max_step_m=nrt_max_step_m,
                )
                if move_ok:
                    moved, verify_diag = _verify_arm_moved(executor, joints_before, flange_before)
            if move_ok and moved:
                result.success = True
                result.message = f"hold_ok ({motion_mode}, {move_diag}; {verify_diag})"
                result.error_code = 0
                result.error_tag = ""
                result.stage_path = "cucumber_hold:done"
                return result
            if move_ok and not moved:
                return _fail(
                    result,
                    "rt_move",
                    f"{motion_mode} move returned ok but arm did not move ({verify_diag}). "
                    "Check left arm pendant: auto mode + motor on.",
                    profile_name,
                )

        detail = move_diag or "hold_move_failed"
        low = detail.lower()
        if "udp socket" in low or "cannot assign requested address" in low:
            detail += (
                "; RT/UDP bind failed — set DEXBOT_XCORE_LOCAL_IP to the robot-subnet "
                "source IP (see config/robot_defaults.env)."
            )
        return _fail(result, "rt_move", detail, profile_name)
    finally:
        executor.disconnect()


def _execute_release(goal, node, profile, profile_name, feedback_cb, result, executor):
    feedback_cb("release", 0.1)
    if not executor.connect():
        return _fail(result, "connecting", "Failed to connect to left arm xCore SDK", profile_name)

    try:
        from cuttofo_skill_common.config.loader import get_arm_config

        arm_cfg = get_arm_config("left")
        home_deg = profile.get("home_joint_positions_deg")
        if home_deg is None:
            home_deg = arm_cfg.get("q_home_deg", [0.0] * 7)
        if len(home_deg) != 7:
            return _fail(result, "release", f"home_joint_positions_len={len(home_deg)}", profile_name)

        joints = np.deg2rad([float(v) for v in home_deg])
        speed = float(profile.get("joint_speed", 0.3))
        if not executor.move_to_joints(joints, speed=speed):
            return _fail(result, "release", "move_to_home_failed", profile_name)

        result.success = True
        result.message = "release_ok"
        result.error_code = 0
        result.error_tag = ""
        result.stage_path = "cucumber_hold:release"
        return result
    finally:
        executor.disconnect()
