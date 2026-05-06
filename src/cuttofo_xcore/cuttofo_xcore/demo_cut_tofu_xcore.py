#!/usr/bin/env python3
"""xCore tofu cutting demo using flange-axis linear moves.

This script is a simplified xCore version of the old lbot cutting demos.
It does not use manual IK, weighted constraints, or trajectory cache.
Instead it relies on xCore's built-in Cartesian linear motion.

Motion pattern per cycle:
1. Move along a configurable flange axis by a configurable signed distance.
2. Move back along the same axis.
3. Shift in base frame for the next cut.

The "slanted cut" effect comes from the fact that the tool moves along the
current flange coordinate axis, so the actual path in base frame follows the
tool orientation.
"""

from __future__ import annotations

import argparse
import math
import os
import sys
from pathlib import Path
from typing import Tuple


DEFAULT_ROBOT_IP = "192.168.2.84"
DEFAULT_ARM_SIDE = "right"
DEFAULT_AXIS = "z"
DEFAULT_DISTANCE = -0.017
DEFAULT_CYCLES = 1
DEFAULT_SHIFT_AXIS = "y"
DEFAULT_SHIFT_DISTANCE = 0.015
DEFAULT_SPEED = 0.12
DEFAULT_ACCEL = 0.05
DEFAULT_SETTLE_S = 0.0


def _setup_env_and_path() -> None:
    os.environ.setdefault("DEXBOT_ARM_BACKEND", "xcore")

    here = Path(__file__).resolve()
    src_root = here.parents[1]
    bottom_layer = src_root / "dexbot_bottom_layer" / "dexbot_bottom_layer"
    xcore_sdk_root = bottom_layer / "xcoresdk_python-v0.5.1.ar_12"
    arm_api_python = bottom_layer / "lbot_catch" / "arm_api" / "Python"

    if xcore_sdk_root.is_dir():
        os.environ.setdefault("DEXBOT_XCORE_SDK_ROOT", str(xcore_sdk_root))

    if arm_api_python.is_dir():
        p = str(arm_api_python)
        if p not in sys.path:
            sys.path.insert(0, p)


_setup_env_and_path()

from lbot.lbot_robot import LbotArm, LbotEuler, LbotPosition, LbotRobot


def rpy_to_rot(roll: float, pitch: float, yaw: float) -> list[list[float]]:
    cr, sr = math.cos(roll), math.sin(roll)
    cp, sp = math.cos(pitch), math.sin(pitch)
    cy, sy = math.cos(yaw), math.sin(yaw)
    return [
        [cy * cp, cy * sp * sr - sy * cr, cy * sp * cr + sy * sr],
        [sy * cp, sy * sp * sr + cy * cr, sy * sp * cr - cy * sr],
        [-sp, cp * sr, cp * cr],
    ]


def axis_to_local_vector(axis: str, distance: float) -> Tuple[float, float, float]:
    axis = axis.strip().lower()
    if axis == "x":
        return distance, 0.0, 0.0
    if axis == "y":
        return 0.0, distance, 0.0
    if axis == "z":
        return 0.0, 0.0, distance
    raise ValueError(f"unsupported flange axis: {axis}")


def transform_local_to_base(
    local_dx: float, local_dy: float, local_dz: float, rot: list[list[float]]
) -> Tuple[float, float, float]:
    base_dx = rot[0][0] * local_dx + rot[0][1] * local_dy + rot[0][2] * local_dz
    base_dy = rot[1][0] * local_dx + rot[1][1] * local_dy + rot[1][2] * local_dz
    base_dz = rot[2][0] * local_dx + rot[2][1] * local_dy + rot[2][2] * local_dz
    return base_dx, base_dy, base_dz


def get_pose(robot: LbotRobot, arm: LbotArm) -> tuple[LbotPosition, LbotEuler]:
    pose = robot.get_cartesian_pose(arm)
    if not pose:
        raise RuntimeError("get_cartesian_pose failed")
    return pose


def build_target_pose_along_flange_axis(
    robot: LbotRobot,
    arm: LbotArm,
    axis: str,
    distance: float,
) -> tuple[LbotPosition, LbotEuler]:
    pos, eul = get_pose(robot, arm)
    local_dx, local_dy, local_dz = axis_to_local_vector(axis, distance)
    rot = rpy_to_rot(eul.x, eul.y, eul.z)
    base_dx, base_dy, base_dz = transform_local_to_base(
        local_dx, local_dy, local_dz, rot
    )
    target_pos = LbotPosition(pos.x + base_dx, pos.y + base_dy, pos.z + base_dz)
    target_eul = LbotEuler(eul.x, eul.y, eul.z)
    return target_pos, target_eul


def build_target_pose_in_base(
    robot: LbotRobot,
    arm: LbotArm,
    axis: str,
    distance: float,
) -> tuple[LbotPosition, LbotEuler]:
    pos, eul = get_pose(robot, arm)
    axis = axis.strip().lower()
    dx = distance if axis == "x" else 0.0
    dy = distance if axis == "y" else 0.0
    dz = distance if axis == "z" else 0.0
    if axis not in {"x", "y", "z"}:
        raise ValueError(f"unsupported base axis: {axis}")
    return LbotPosition(pos.x + dx, pos.y + dy, pos.z + dz), LbotEuler(
        eul.x, eul.y, eul.z
    )


def move_linear_or_die(
    robot: LbotRobot,
    arm: LbotArm,
    target_pos: LbotPosition,
    target_eul: LbotEuler,
    speed: float,
    accel: float,
    label: str,
) -> None:
    print(
        f"[{label}] target=({target_pos.x:.4f}, {target_pos.y:.4f}, {target_pos.z:.4f}) "
        f"rpy=({target_eul.x:.4f}, {target_eul.y:.4f}, {target_eul.z:.4f})"
    )
    ok = robot.linear_move_to_pose(
        arm,
        target_pos,
        target_eul,
        speed=speed,
        accel=accel,
        block=True,
    )
    if not ok:
        raise RuntimeError(f"{label} failed: {robot.get_last_error()}")


def maybe_set_jerk(robot: LbotRobot, acc: float, jerk: float) -> None:
    try:
        if hasattr(robot, "adjust_acceleration"):
            ok = robot.adjust_acceleration(acc, jerk)
            print(
                f"[Jerk] {'enabled' if ok else 'skipped'} acc={acc:.3f}, jerk={jerk:.3f}"
            )
    except Exception as exc:
        print(f"[Jerk] skipped: {exc}")


def restore_default_jerk(robot: LbotRobot) -> None:
    try:
        if hasattr(robot, "adjust_acceleration"):
            robot.adjust_acceleration(1.0, 1.0)
    except Exception:
        pass


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="xCore tofu cutting demo using flange-axis linear moves"
    )
    parser.add_argument("--robot-ip", default=DEFAULT_ROBOT_IP, help="xCore robot IP")
    parser.add_argument(
        "--arm-side",
        choices=("left", "right"),
        default=DEFAULT_ARM_SIDE,
        help="API-compatible arm side selector",
    )
    parser.add_argument(
        "--flange-axis",
        choices=("x", "y", "z"),
        default=DEFAULT_AXIS,
        help="flange axis used for in-and-out cutting motion",
    )
    parser.add_argument(
        "--flange-distance",
        type=float,
        default=DEFAULT_DISTANCE,
        help="signed cutting travel along the flange axis in meters",
    )
    parser.add_argument(
        "--cycles", type=int, default=DEFAULT_CYCLES, help="number of cut cycles"
    )
    parser.add_argument(
        "--shift-axis",
        choices=("x", "y", "z"),
        default=DEFAULT_SHIFT_AXIS,
        help="base-frame axis used between cycles",
    )
    parser.add_argument(
        "--shift-distance",
        type=float,
        default=DEFAULT_SHIFT_DISTANCE,
        help="signed base-frame shift distance between cycles in meters",
    )
    parser.add_argument(
        "--speed",
        type=float,
        default=DEFAULT_SPEED,
        help="Cartesian speed factor passed to xCore linear_move_to_pose",
    )
    parser.add_argument(
        "--accel",
        type=float,
        default=DEFAULT_ACCEL,
        help="Cartesian accel factor passed to API (xCore may ignore it)",
    )
    parser.add_argument(
        "--jerk-percent",
        type=float,
        default=0.06,
        help="jerk ratio for adjust_acceleration if supported",
    )
    parser.add_argument(
        "--acc-percent",
        type=float,
        default=0.10,
        help="acc ratio for adjust_acceleration if supported",
    )
    parser.add_argument(
        "--settle-s",
        type=float,
        default=DEFAULT_SETTLE_S,
        help="optional sleep between phases in seconds",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    if args.cycles < 1:
        raise SystemExit("--cycles must be >= 1")

    arm = LbotArm.RIGHT_ARM if args.arm_side == "right" else LbotArm.LEFT_ARM
    robot = LbotRobot(args.robot_ip)

    print("=" * 72)
    print("xCore tofu cutting demo")
    print("=" * 72)
    print(f"robot_ip        : {args.robot_ip}")
    print(f"arm_side        : {args.arm_side}")
    print(f"backend         : xcore")
    print(f"flange_axis     : {args.flange_axis}")
    print(f"flange_distance : {args.flange_distance * 1000:.2f} mm")
    print(f"shift_axis      : {args.shift_axis}")
    print(f"shift_distance  : {args.shift_distance * 1000:.2f} mm")
    print(f"cycles          : {args.cycles}")
    print(f"speed / accel   : {args.speed} / {args.accel}")
    print("=" * 72)

    if not robot.connect(timeout=15.0):
        raise SystemExit(f"connect failed: {robot.get_last_error()}")

    try:
        print(f"[Connect] backend={getattr(robot, 'backend_name', 'unknown')}")
        start_pos, start_eul = get_pose(robot, arm)
        print(
            f"[Start] pos=({start_pos.x:.4f}, {start_pos.y:.4f}, {start_pos.z:.4f}) "
            f"rpy=({start_eul.x:.4f}, {start_eul.y:.4f}, {start_eul.z:.4f})"
        )

        maybe_set_jerk(robot, args.acc_percent, args.jerk_percent)

        for cycle in range(args.cycles):
            cycle_idx = cycle + 1
            print("\n" + "-" * 72)
            print(f"[Cycle {cycle_idx}/{args.cycles}] cut-in phase")
            print("-" * 72)

            down_pos, down_eul = build_target_pose_along_flange_axis(
                robot, arm, args.flange_axis, args.flange_distance
            )
            move_linear_or_die(
                robot, arm, down_pos, down_eul, args.speed, args.accel, f"cut-in {cycle_idx}"
            )

            if args.settle_s > 0.0:
                import time

                time.sleep(args.settle_s)

            print(f"[Cycle {cycle_idx}/{args.cycles}] retract phase")
            up_pos, up_eul = build_target_pose_along_flange_axis(
                robot, arm, args.flange_axis, -args.flange_distance
            )
            move_linear_or_die(
                robot, arm, up_pos, up_eul, args.speed, args.accel, f"retract {cycle_idx}"
            )

            if args.settle_s > 0.0:
                import time

                time.sleep(args.settle_s)

            if cycle_idx < args.cycles:
                print(f"[Cycle {cycle_idx}/{args.cycles}] shift phase")
                shift_pos, shift_eul = build_target_pose_in_base(
                    robot, arm, args.shift_axis, args.shift_distance
                )
                move_linear_or_die(
                    robot,
                    arm,
                    shift_pos,
                    shift_eul,
                    args.speed,
                    args.accel,
                    f"shift {cycle_idx}",
                )

        final_pos, final_eul = get_pose(robot, arm)
        print("\n" + "=" * 72)
        print("[Done]")
        print(
            f"[Final] pos=({final_pos.x:.4f}, {final_pos.y:.4f}, {final_pos.z:.4f}) "
            f"rpy=({final_eul.x:.4f}, {final_eul.y:.4f}, {final_eul.z:.4f})"
        )
        print("=" * 72)
    finally:
        restore_default_jerk(robot)
        robot.disconnect()
        print("[Disconnect] robot disconnected")


if __name__ == "__main__":
    main()
