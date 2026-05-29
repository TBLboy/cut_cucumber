"""Direct xCore TCP motion helpers (MoveJ + IK fallback, batch sequence)."""

from __future__ import annotations

import logging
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


def quat_to_euler_xyz(qx: float, qy: float, qz: float, qw: float) -> Tuple[float, float, float]:
    rpy = R.from_quat([float(qx), float(qy), float(qz), float(qw)]).as_euler("xyz")
    return float(rpy[0]), float(rpy[1]), float(rpy[2])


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
) -> bool:
    resolved = robot.tcp_goal_base_to_flange_pose(wx, wy, wz, qx, qy, qz, qw)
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
) -> bool:
    qx, qy, qz, qw = [float(v) for v in spec["quat"]]
    inter = max(0.0, float(spec.get("inter_sleep_sec", 0.05)))
    wps = list(spec["waypoints"])
    for i, wp in enumerate(wps):
        if cancel_check is not None and cancel_check():
            return False
        px, py, pz = float(wp["x"]), float(wp["y"]), float(wp["z"])
        label = str(wp.get("label", f"{i + 1}/{len(wps)}")).strip()
        logger.info("sequence %s: (%.4f, %.4f, %.4f)", label, px, py, pz)
        if not move_tcp_fixed_orientation(
            robot,
            arm,
            px,
            py,
            pz,
            qx,
            qy,
            qz,
            qw,
            speed=speed,
            accel=accel,
            block=block,
            ik_pos_tol_m=ik_pos_tol_m,
        ):
            logger.error("sequence failed at %s", label)
            return False
        if i + 1 < len(wps) and inter > 0.0:
            time.sleep(inter)
    return True
