"""Direct xCore TCP motion helpers (MoveJ + IK fallback, batch sequence)."""

from __future__ import annotations

import logging
import math
import time
from typing import Callable, List, Optional, Tuple

import numpy as np
from scipy.spatial.transform import Rotation as R

from dexbot_bottom_layer.lbot_catch.arm_api.Python.lbot.lbot_api import (
    LbotArm,
    LbotEuler,
    LbotPosition,
)
from dexbot_bottom_layer.lbot_catch.arm_api.Python.lbot.lbot_robot_xcore import (
    XCoreLbotRobot,
)

logger = logging.getLogger(__name__)

_TCP_VERIFY_SLACK_M = 2.5e-4


def _refresh_robot_cartesian_cache(robot: XCoreLbotRobot) -> None:
    """Force fresh flange/joint cache after MoveL/MoveJ (avoid stale TCP error)."""
    query_joints = getattr(robot, "_query_joint_positions", None)
    query_pose = getattr(robot, "_query_cartesian_pose", None)
    update_cache = getattr(robot, "_update_cache", None)
    if not (
        callable(query_joints)
        and callable(query_pose)
        and callable(update_cache)
    ):
        return
    joints = query_joints()
    pose = query_pose()
    if joints is not None and pose is not None:
        update_cache(joints, pose)


def quat_to_euler_xyz(qx: float, qy: float, qz: float, qw: float) -> Tuple[float, float, float]:
    rpy = R.from_quat([float(qx), float(qy), float(qz), float(qw)]).as_euler("xyz")
    return float(rpy[0]), float(rpy[1]), float(rpy[2])


def _read_tcp_xyz(robot: XCoreLbotRobot, arm: LbotArm) -> Optional[np.ndarray]:
    pose = robot.get_cartesian_pose(arm)
    if pose is None:
        return None
    pos, euler = pose
    conv = getattr(robot, "flange_pose_to_tcp_base_xyz", None)
    if callable(conv):
        tcp_xyz = conv(
            float(pos.x),
            float(pos.y),
            float(pos.z),
            float(euler.x),
            float(euler.y),
            float(euler.z),
        )
        if tcp_xyz is not None:
            return np.asarray(tcp_xyz, dtype=np.float64).reshape(3)
    return np.array([float(pos.x), float(pos.y), float(pos.z)], dtype=np.float64)


def _cartesian_interp_points(
    start: np.ndarray,
    goal: np.ndarray,
    *,
    step_length_m: float,
    max_steps: int,
) -> List[Tuple[float, float, float]]:
    """TCP straight-line sub-goals (matches xcore_follow cartesian_interp)."""
    delta = goal - start
    dist = float(np.linalg.norm(delta))
    if dist < 1e-9:
        return [(float(goal[0]), float(goal[1]), float(goal[2]))]
    step_len = max(0.03, float(step_length_m))
    n = max(1, min(int(max_steps), int(math.ceil(dist / step_len))))
    if n <= 1:
        return [(float(goal[0]), float(goal[1]), float(goal[2]))]
    out: List[Tuple[float, float, float]] = []
    for k in range(1, n + 1):
        p = start + delta * (k / n)
        out.append((float(p[0]), float(p[1]), float(p[2])))
    return out


def _prefer_joint_ik_for_arm(arm: LbotArm, override: Optional[bool]) -> bool:
    """auto_by_arm: right arm IK-first (same as xcore_follow_tcp_chain_node_movej)."""
    if override is not None:
        return bool(override)
    return arm == LbotArm.RIGHT_ARM


def tcp_position_error_m(
    robot: XCoreLbotRobot,
    arm: LbotArm,
    wx: float,
    wy: float,
    wz: float,
) -> Optional[float]:
    pose = robot.get_cartesian_pose(arm)
    if pose is None:
        return None
    pos, euler = pose
    conv = getattr(robot, "flange_pose_to_tcp_base_xyz", None)
    if callable(conv):
        tcp_xyz = conv(
            float(pos.x),
            float(pos.y),
            float(pos.z),
            float(euler.x),
            float(euler.y),
            float(euler.z),
        )
        if tcp_xyz is not None:
            return float(
                np.linalg.norm(
                    tcp_xyz - np.array([float(wx), float(wy), float(wz)], dtype=np.float64)
                )
            )
    return float(
        np.linalg.norm(
            np.array([float(pos.x) - wx, float(pos.y) - wy, float(pos.z) - wz])
        )
    )


def move_tcp_fixed_orientation(
    robot: XCoreLbotRobot,
    arm: LbotArm,
    wx: float,
    wy: float,
    wz: float,
    qx: float,
    qy: float,
    qz: float,
    qw: float,
    *,
    speed: float,
    accel: float,
    block: bool = True,
    ik_pos_tol_m: float = 0.012,
    verify_movej: bool = False,
    prefer_joint_ik: bool = False,
) -> bool:
    resolved = robot.tcp_goal_base_to_flange_pose(wx, wy, wz, qx, qy, qz, qw)
    if not prefer_joint_ik:
        if resolved is not None:
            pos, eul = resolved
            if robot.move_to_pose_target(arm, pos, eul, speed, accel, block=block):
                if verify_movej:
                    err = tcp_position_error_m(robot, arm, wx, wy, wz)
                    thr = max(float(ik_pos_tol_m) * 4.0, 0.015) + _TCP_VERIFY_SLACK_M
                    if err is not None and err > thr:
                        logger.warning(
                            "MoveJ ok but TCP err %.4f m > %.4f m, try IK",
                            err,
                            thr,
                        )
                    else:
                        return True
                else:
                    return True

    rx, ry, rz = quat_to_euler_xyz(qx, qy, qz, qw)
    js = robot.get_joint_positions(arm)
    initial = list(js[:7]) if js is not None and len(js) >= 7 else [0.0] * 7
    if resolved is not None:
        pos, eul = resolved
        q_tgt = robot.compute_inverse_kinematics(arm, pos, eul, initial_joints=initial)
    else:
        pos = LbotPosition(float(wx), float(wy), float(wz))
        eul = LbotEuler(rx, ry, rz)
        q_tgt = robot.compute_inverse_kinematics(arm, pos, eul, initial_joints=initial)

    if q_tgt is None or len(q_tgt) < 7:
        logger.warning("IK failed: tcp=(%.4f,%.4f,%.4f)", wx, wy, wz)
        return False
    if not robot.move_to_joint_target(arm, list(q_tgt[:7]), speed=speed, accel=accel, block=block):
        logger.warning("MoveAbsJ failed: %s", robot.get_last_error())
        return False
    err = tcp_position_error_m(robot, arm, wx, wy, wz)
    if err is not None and err > float(ik_pos_tol_m):
        logger.warning("joint ok but TCP err %.4f m > tol %.4f m", err, ik_pos_tol_m)
        return False
    return True


def move_tcp_linear_fixed_orientation(
    robot: XCoreLbotRobot,
    arm: LbotArm,
    wx: float,
    wy: float,
    wz: float,
    qx: float,
    qy: float,
    qz: float,
    qw: float,
    *,
    speed: float,
    accel: float,
    block: bool = True,
    ik_pos_tol_m: float = 0.012,
    allow_movej_fallback: bool = True,
    hold_flange_orientation: bool = False,
) -> bool:
    """Cartesian straight line (MoveL) toward a TCP position goal.

    ``hold_flange_orientation=True`` keeps the **current flange RPY** during MoveL
    while the goal position comes from the TCP FK chain. This is often incompatible
    with a TCP position goal (arm does not move); leave it False for pick retract.
    """
    query_pose = getattr(robot, "_query_cartesian_pose", None)
    flange_eul: Optional[LbotEuler] = None
    if hold_flange_orientation and callable(query_pose):
        live = query_pose()
        if live is not None:
            _, flange_eul = live

    resolved = robot.tcp_goal_base_to_flange_pose(wx, wy, wz, qx, qy, qz, qw)
    if resolved is not None:
        pos, eul_goal = resolved
        move_eul = flange_eul if flange_eul is not None else eul_goal
        if robot.linear_move_to_pose(arm, pos, move_eul, speed, accel, block=block):
            _refresh_robot_cartesian_cache(robot)
            err = tcp_position_error_m(robot, arm, wx, wy, wz)
            thr = float(ik_pos_tol_m) + _TCP_VERIFY_SLACK_M
            if err is None or err <= thr:
                return True
            logger.warning(
                "MoveL done (hold_flange=%s) but TCP err %.4f m > %.4f m",
                hold_flange_orientation,
                err,
                thr,
            )
        elif not allow_movej_fallback:
            return False
        else:
            logger.warning(
                "MoveL failed at tcp=(%.4f,%.4f,%.4f): %s; try MoveJ",
                wx,
                wy,
                wz,
                robot.get_last_error(),
            )
        if allow_movej_fallback:
            logger.warning(
                "MoveL retract fallback → MoveJ at tcp=(%.4f,%.4f,%.4f) "
                "(path may drift in X/Z)",
                wx,
                wy,
                wz,
            )
            ok = move_tcp_fixed_orientation(
                robot,
                arm,
                wx,
                wy,
                wz,
                qx,
                qy,
                qz,
                qw,
                speed=speed,
                accel=accel,
                block=block,
                ik_pos_tol_m=ik_pos_tol_m,
                verify_movej=False,
            )
            if ok:
                _refresh_robot_cartesian_cache(robot)
            return ok
        return False

    if allow_movej_fallback:
        ok = move_tcp_fixed_orientation(
            robot,
            arm,
            wx,
            wy,
            wz,
            qx,
            qy,
            qz,
            qw,
            speed=speed,
            accel=accel,
            block=block,
            ik_pos_tol_m=ik_pos_tol_m,
            verify_movej=False,
        )
        if ok:
            _refresh_robot_cartesian_cache(robot)
        return ok
    return False


def run_follow_sequence(
    robot: XCoreLbotRobot,
    arm: LbotArm,
    spec: dict,
    *,
    speed: float,
    accel: float,
    block: bool,
    ik_pos_tol_m: float,
    cancel_check: Callable[[], bool] | None = None,
    step_callback: Callable[[str, float, float, float, float | None], None] | None = None,
) -> bool:
    """Execute a fixed-orientation waypoint chain (phase-1 handle approach).

    Restores behavior from ``xcore_follow_tcp_chain_node_movej``:
    - Cartesian interpolation (~100 mm sub-steps) for long segments
    - Right arm IK-first (``cartesian_primary_mode=auto_by_arm``)
    - MoveJ TCP verify + IK fallback; abort if final TCP err exceeds tolerance
    """
    qx, qy, qz, qw = [float(v) for v in spec["quat"]]
    inter = max(0.0, float(spec.get("inter_sleep_sec", 0.05)))
    wps = list(spec["waypoints"])
    interp_on = bool(spec.get("cartesian_interp_enabled", True))
    interp_step_m = max(0.03, float(spec.get("cartesian_interp_step_m", 0.1)))
    interp_max_steps = max(1, int(spec.get("cartesian_interp_max_steps", 48)))
    verify_movej = bool(spec.get("verify_movej", True))
    prefer_joint_ik = _prefer_joint_ik_for_arm(
        arm, spec.get("prefer_joint_ik")
    )
    waypoint_tol_m = float(
        spec.get("ik_waypoint_tol_m", max(float(ik_pos_tol_m) * 2.0, 0.018))
    )

    for i, wp in enumerate(wps):
        if cancel_check is not None and cancel_check():
            return False
        px, py, pz = float(wp["x"]), float(wp["y"]), float(wp["z"])
        label = str(wp.get("label", f"{i + 1}/{len(wps)}")).strip()
        goal = np.array([px, py, pz], dtype=np.float64)
        start = _read_tcp_xyz(robot, arm)
        if start is None:
            logger.error("sequence %s: cannot read current TCP", label)
            return False

        if interp_on:
            sub_wps = _cartesian_interp_points(
                start,
                goal,
                step_length_m=interp_step_m,
                max_steps=interp_max_steps,
            )
        else:
            sub_wps = [(px, py, pz)]

        logger.info(
            "sequence %s: goal=(%.4f, %.4f, %.4f) sub_steps=%d prefer_joint_ik=%s",
            label,
            px,
            py,
            pz,
            len(sub_wps),
            prefer_joint_ik,
        )

        for j, (sx, sy, sz) in enumerate(sub_wps):
            if cancel_check is not None and cancel_check():
                return False
            is_last_sub = j == len(sub_wps) - 1
            tol = float(ik_pos_tol_m) if is_last_sub else waypoint_tol_m
            if not move_tcp_fixed_orientation(
                robot,
                arm,
                sx,
                sy,
                sz,
                qx,
                qy,
                qz,
                qw,
                speed=speed,
                accel=accel,
                block=block,
                ik_pos_tol_m=tol,
                verify_movej=verify_movej,
                prefer_joint_ik=prefer_joint_ik,
            ):
                logger.error(
                    "sequence failed at %s sub %d/%d",
                    label,
                    j + 1,
                    len(sub_wps),
                )
                return False
            _refresh_robot_cartesian_cache(robot)

        err_m = tcp_position_error_m(robot, arm, px, py, pz)
        if step_callback is not None:
            step_callback(label, px, py, pz, err_m)
        if err_m is not None and err_m > float(ik_pos_tol_m):
            logger.error(
                "sequence %s: TCP err %.1f mm > tol %.1f mm",
                label,
                err_m * 1000.0,
                float(ik_pos_tol_m) * 1000.0,
            )
            return False
        if i + 1 < len(wps) and inter > 0.0:
            time.sleep(inter)
    return True
