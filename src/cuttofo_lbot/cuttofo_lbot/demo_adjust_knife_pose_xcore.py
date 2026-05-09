#!/usr/bin/env python3
"""Adjust xCore flange orientation for knife pose setup.

This script keeps the current flange position fixed and only changes the
orientation. Internally it builds the target orientation from axis constraints
using rotation matrices and quaternions, then converts to Euler angles only at
the final API call because the current xCore facade accepts ``LbotEuler``.

Two configurable constraints:
  1. Line-plane angle: a configurable flange axis forms a configurable angle
     with a configurable base plane.
  2. Axis parallel:    a configurable flange axis must be parallel to a
     configurable base axis.
"""

from __future__ import annotations

import argparse
import math
import os
import sys
import time
from pathlib import Path


# =============================================================================
# Tunable parameters
# =============================================================================

# ---------- robot connection ----------
DEFAULT_ROBOT_IP = "192.168.2.84"
DEFAULT_ARM_SIDE = "right"

# ---------- constraint 1: line-plane angle ----------
# 法兰坐标系中参与线面角约束的轴 (x / y / z)
DEFAULT_CONSTRAINT_AXIS = "z"
# 法兰该轴的正方向符号 (+1.0 或 -1.0)
DEFAULT_CONSTRAINT_AXIS_SIGN = 1.0
# base坐标系中组成基准水平面的两个轴 (从 x/y/z 中选两个)
DEFAULT_PLANE_AXIS_1 = "x"
DEFAULT_PLANE_AXIS_2 = "z"
# base基准面轴1的正方向符号
DEFAULT_PLANE_AXIS_1_SIGN = 1.0
# base基准面轴2的正方向符号
DEFAULT_PLANE_AXIS_2_SIGN = 1.0
# 法兰constraint_axis轴正方向与基准水平面之间的线面角（度）
DEFAULT_PLANE_ANGLE_DEG = 20.0

# ---------- constraint 2: axis parallel ----------
# 法兰坐标系中参与平行约束的轴 (x / y / z)
DEFAULT_PARALLEL_FLANGE_AXIS = "x"
# 法兰该轴的正方向符号
DEFAULT_PARALLEL_FLANGE_AXIS_SIGN = 1.0
# base坐标系中要与法兰该轴平行的轴 (x / y / z)
DEFAULT_PARALLEL_BASE_AXIS = "z"
# base该轴的正方向符号
DEFAULT_PARALLEL_BASE_AXIS_SIGN = 1.0

# ---------- motion ----------
DEFAULT_SPEED = 0.08
DEFAULT_ACCEL = 0.05
DEFAULT_SETTLE_S = 0.3
DEFAULT_ACC_PERCENT = 0.10
DEFAULT_JERK_PERCENT = 0.06

# ---------- debug ----------
DEFAULT_DRY_RUN = False
DEFAULT_SKIP_MOTION = False
POSITION_TOL_M = 1e-4
AXIS_DOT_TOL = 1e-4
ANGLE_TOL_DEG = 1.0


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


def clamp(value: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, value))


def norm3(vec: tuple[float, float, float]) -> float:
    return math.sqrt(vec[0] * vec[0] + vec[1] * vec[1] + vec[2] * vec[2])


def normalize3(vec: tuple[float, float, float]) -> tuple[float, float, float]:
    length = norm3(vec)
    if length <= 1e-12:
        raise ValueError(f"cannot normalize near-zero vector: {vec}")
    return vec[0] / length, vec[1] / length, vec[2] / length


def dot3(a: tuple[float, float, float], b: tuple[float, float, float]) -> float:
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def cross3(a: tuple[float, float, float], b: tuple[float, float, float]) -> tuple[float, float, float]:
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def mat_vec_mul3(
    mat: tuple[tuple[float, float, float], tuple[float, float, float], tuple[float, float, float]],
    vec: tuple[float, float, float],
) -> tuple[float, float, float]:
    return (
        mat[0][0] * vec[0] + mat[0][1] * vec[1] + mat[0][2] * vec[2],
        mat[1][0] * vec[0] + mat[1][1] * vec[1] + mat[1][2] * vec[2],
        mat[2][0] * vec[0] + mat[2][1] * vec[1] + mat[2][2] * vec[2],
    )


def rot_to_quat(
    rot: tuple[tuple[float, float, float], tuple[float, float, float], tuple[float, float, float]]
) -> tuple[float, float, float, float]:
    trace = rot[0][0] + rot[1][1] + rot[2][2]
    if trace > 0.0:
        s = math.sqrt(trace + 1.0) * 2.0
        qw = 0.25 * s
        qx = (rot[2][1] - rot[1][2]) / s
        qy = (rot[0][2] - rot[2][0]) / s
        qz = (rot[1][0] - rot[0][1]) / s
    elif rot[0][0] > rot[1][1] and rot[0][0] > rot[2][2]:
        s = math.sqrt(1.0 + rot[0][0] - rot[1][1] - rot[2][2]) * 2.0
        qw = (rot[2][1] - rot[1][2]) / s
        qx = 0.25 * s
        qy = (rot[0][1] + rot[1][0]) / s
        qz = (rot[0][2] + rot[2][0]) / s
    elif rot[1][1] > rot[2][2]:
        s = math.sqrt(1.0 + rot[1][1] - rot[0][0] - rot[2][2]) * 2.0
        qw = (rot[0][2] - rot[2][0]) / s
        qx = (rot[0][1] + rot[1][0]) / s
        qy = 0.25 * s
        qz = (rot[1][2] + rot[2][1]) / s
    else:
        s = math.sqrt(1.0 + rot[2][2] - rot[0][0] - rot[1][1]) * 2.0
        qw = (rot[1][0] - rot[0][1]) / s
        qx = (rot[0][2] + rot[2][0]) / s
        qy = (rot[1][2] + rot[2][1]) / s
        qz = 0.25 * s
    q = (qw, qx, qy, qz)
    qn = math.sqrt(sum(v * v for v in q))
    return (q[0] / qn, q[1] / qn, q[2] / qn, q[3] / qn)


def quat_to_rot(
    quat_wxyz: tuple[float, float, float, float]
) -> tuple[tuple[float, float, float], tuple[float, float, float], tuple[float, float, float]]:
    qw, qx, qy, qz = quat_wxyz
    xx = qx * qx
    yy = qy * qy
    zz = qz * qz
    xy = qx * qy
    xz = qx * qz
    yz = qy * qz
    wx = qw * qx
    wy = qw * qy
    wz = qw * qz
    return (
        (1.0 - 2.0 * (yy + zz), 2.0 * (xy - wz), 2.0 * (xz + wy)),
        (2.0 * (xy + wz), 1.0 - 2.0 * (xx + zz), 2.0 * (yz - wx)),
        (2.0 * (xz - wy), 2.0 * (yz + wx), 1.0 - 2.0 * (xx + yy)),
    )


def quat_to_euler_xyz(quat_wxyz: tuple[float, float, float, float]) -> tuple[float, float, float]:
    qw, qx, qy, qz = quat_wxyz

    sinr_cosp = 2.0 * (qw * qx + qy * qz)
    cosr_cosp = 1.0 - 2.0 * (qx * qx + qy * qy)
    roll = math.atan2(sinr_cosp, cosr_cosp)

    sinp = 2.0 * (qw * qy - qz * qx)
    if abs(sinp) >= 1.0:
        pitch = math.copysign(math.pi / 2.0, sinp)
    else:
        pitch = math.asin(sinp)

    siny_cosp = 2.0 * (qw * qz + qx * qy)
    cosy_cosp = 1.0 - 2.0 * (qy * qy + qz * qz)
    yaw = math.atan2(siny_cosp, cosy_cosp)
    return roll, pitch, yaw


def euler_xyz_to_rot(
    roll: float, pitch: float, yaw: float
) -> tuple[tuple[float, float, float], tuple[float, float, float], tuple[float, float, float]]:
    cr = math.cos(roll)
    sr = math.sin(roll)
    cp = math.cos(pitch)
    sp = math.sin(pitch)
    cy = math.cos(yaw)
    sy = math.sin(yaw)
    return (
        (cy * cp, cy * sp * sr - sy * cr, cy * sp * cr + sy * sr),
        (sy * cp, sy * sp * sr + cy * cr, sy * sp * cr - cy * sr),
        (-sp, cp * sr, cp * cr),
    )


def signed_line_plane_angle_deg_to_xz_plane(vec: tuple[float, float, float]) -> float:
    unit = normalize3(vec)
    return math.degrees(math.asin(clamp(unit[1], -1.0, 1.0)))


def format_vec(vec: tuple[float, float, float]) -> str:
    return f"({vec[0]: .6f}, {vec[1]: .6f}, {vec[2]: .6f})"


def format_quat_wxyz(quat: tuple[float, float, float, float]) -> str:
    return f"(w={quat[0]: .6f}, x={quat[1]: .6f}, y={quat[2]: .6f}, z={quat[3]: .6f})"


def get_pose(robot: LbotRobot, arm: LbotArm) -> tuple[LbotPosition, LbotEuler]:
    pose = robot.get_cartesian_pose(arm)
    if not pose:
        raise RuntimeError("get_cartesian_pose failed")
    return pose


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
        f"[{label}] target_pos=({target_pos.x:.6f}, {target_pos.y:.6f}, {target_pos.z:.6f}) "
        f"target_rpy=({target_eul.x:.6f}, {target_eul.y:.6f}, {target_eul.z:.6f})"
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


def _axis_name_to_vector(
    axis_name: str, sign: float
) -> tuple[float, float, float]:
    """Return unit vector for base axis name ('x'/'y'/'z') multiplied by sign."""
    ax = axis_name.strip().lower()
    if ax == "x":
        return (sign, 0.0, 0.0)
    if ax == "y":
        return (0.0, sign, 0.0)
    if ax == "z":
        return (0.0, 0.0, sign)
    raise ValueError(f"unsupported axis name: {axis_name}")


def _build_orthonormal_basis(
    parallel_axis: str,
    parallel_sign: float,
    plane_axis_1: str,
    plane_axis_1_sign: float,
    plane_axis_2: str,
    plane_axis_2_sign: float,
) -> tuple[
    tuple[float, float, float],
    tuple[float, float, float],
    tuple[float, float, float],
]:
    """Build orthonormal basis: (parallel_axis, reference_dir, plane_normal).

    All three vectors are mutually orthogonal and unit length.
    """
    v_parallel = _axis_name_to_vector(parallel_axis, parallel_sign)

    plane_v1 = _axis_name_to_vector(plane_axis_1, plane_axis_1_sign)
    plane_v2 = _axis_name_to_vector(plane_axis_2, plane_axis_2_sign)

    plane_normal = normalize3(cross3(plane_v1, plane_v2))

    if abs(dot3(v_parallel, plane_normal)) > 1e-8:
        raise RuntimeError(
            f"parallel axis and plane normal are not orthogonal: "
            f"dot={dot3(v_parallel, plane_normal)}"
        )

    reference_dir = normalize3(cross3(plane_normal, v_parallel))

    if abs(dot3(reference_dir, plane_normal)) > 1e-8:
        raise RuntimeError("reference_dir not orthogonal to plane_normal")
    if abs(dot3(reference_dir, v_parallel)) > 1e-8:
        raise RuntimeError("reference_dir not orthogonal to parallel_axis")

    return v_parallel, reference_dir, plane_normal


def build_target_rotation(
    constraint_axis: str,
    constraint_axis_sign: float,
    plane_axis_1: str,
    plane_axis_1_sign: float,
    plane_axis_2: str,
    plane_axis_2_sign: float,
    plane_angle_deg: float,
    parallel_flange_axis: str,
    parallel_flange_axis_sign: float,
    parallel_base_axis: str,
    parallel_base_axis_sign: float,
) -> tuple[
    tuple[tuple[float, float, float], tuple[float, float, float], tuple[float, float, float]],
    tuple[float, float, float],
    tuple[float, float, float],
    tuple[float, float, float],
]:
    """Build target flange orientation from all quoted-term parameters.

    Constraint 1 - line-plane angle:
      法兰 constraint_axis 轴的正方向 与
      base 由 plane_axis_1 × plane_axis_2 张成的基准平面 之间
      的线面角等于 plane_angle_deg。

    Constraint 2 - axis parallel:
      法兰 parallel_flange_axis 轴的正方向 与
      base parallel_base_axis 轴的正方向 平行（点积=+1）。

    Args:
        constraint_axis:           法兰坐标系中参与线面角约束的轴 (x / y / z)
        constraint_axis_sign:      法兰该轴的正方向符号 (+1.0 / -1.0)
        plane_axis_1:            base基准平面的第一个轴 (x / y / z)
        plane_axis_1_sign:       base该轴的正方向符号
        plane_axis_2:            base基准平面的第二个轴 (x / y / z)
        plane_axis_2_sign:       base该轴的正方向符号
        plane_angle_deg:          法兰constraint_axis轴与基准平面的线面角（度）
        parallel_flange_axis:     法兰坐标系中参与平行约束的轴 (x / y / z)
        parallel_flange_axis_sign: 法兰该轴的正方向符号
        parallel_base_axis:      base坐标系中要与法兰该轴平行的轴 (x / y / z)
        parallel_base_axis_sign:  base该轴的正方向符号
    """
    (
        v_parallel,
        reference_dir,
        plane_normal,
    ) = _build_orthonormal_basis(
        parallel_base_axis,
        parallel_base_axis_sign,
        plane_axis_1,
        plane_axis_1_sign,
        plane_axis_2,
        plane_axis_2_sign,
    )

    angle_rad = math.radians(plane_angle_deg)
    constraint_sign_scalar = constraint_axis_sign

    target_direction = (
        constraint_sign_scalar * math.sin(angle_rad) * plane_normal[0]
        + math.cos(angle_rad) * reference_dir[0],
        constraint_sign_scalar * math.sin(angle_rad) * plane_normal[1]
        + math.cos(angle_rad) * reference_dir[1],
        constraint_sign_scalar * math.sin(angle_rad) * plane_normal[2]
        + math.cos(angle_rad) * reference_dir[2],
    )
    target_direction = normalize3(target_direction)

    if abs(abs(dot3(target_direction, plane_normal)) - abs(math.sin(angle_rad))) > 1e-6:
        raise RuntimeError(
            f"constructed direction does not satisfy line-plane angle constraint"
        )

    if abs(dot3(target_direction, v_parallel)) > 1e-8:
        raise RuntimeError(
            f"constructed direction not orthogonal to parallel axis: "
            f"dot={dot3(target_direction, v_parallel)}"
        )

    if constraint_axis == parallel_flange_axis and abs(constraint_axis_sign - parallel_flange_axis_sign) > 1e-8:
        raise RuntimeError(
            f"constraint_axis and parallel_flange_axis cannot be the same axis "
            f"with different signs"
        )

    third_axis = normalize3(cross3(target_direction, v_parallel))

    if constraint_axis == "x":
        flange_x = target_direction
        flange_y = third_axis
        flange_z = v_parallel
    elif constraint_axis == "y":
        flange_y = target_direction
        flange_z = third_axis
        flange_x = v_parallel
    elif constraint_axis == "z":
        flange_z = target_direction
        flange_x = third_axis
        flange_y = v_parallel
    else:
        raise ValueError(f"unsupported constraint_axis: {constraint_axis}")

    rot = (
        (flange_x[0], flange_y[0], flange_z[0]),
        (flange_x[1], flange_y[1], flange_z[1]),
        (flange_x[2], flange_y[2], flange_z[2]),
    )
    return rot, flange_x, flange_y, flange_z


def extract_axes_from_rotation(
    rot: tuple[tuple[float, float, float], tuple[float, float, float], tuple[float, float, float]]
) -> tuple[tuple[float, float, float], tuple[float, float, float], tuple[float, float, float]]:
    return (
        (rot[0][0], rot[1][0], rot[2][0]),
        (rot[0][1], rot[1][1], rot[2][1]),
        (rot[0][2], rot[1][2], rot[2][2]),
    )


def print_pose_debug(
    title: str,
    pos: LbotPosition,
    eul: LbotEuler,
) -> tuple[
    tuple[tuple[float, float, float], tuple[float, float, float], tuple[float, float, float]],
    tuple[float, float, float],
    tuple[float, float, float],
    tuple[float, float, float],
    tuple[float, float, float, float],
]:
    rot = euler_xyz_to_rot(eul.x, eul.y, eul.z)
    quat = rot_to_quat(rot)
    flange_x, flange_y, flange_z = extract_axes_from_rotation(rot)

    print("=" * 80)
    print(title)
    print("=" * 80)
    print(f"Position (m)        : ({pos.x:.6f}, {pos.y:.6f}, {pos.z:.6f})")
    print(f"Euler xyz (rad)     : ({eul.x:.6f}, {eul.y:.6f}, {eul.z:.6f})")
    print(
        f"Euler xyz (deg)     : ({math.degrees(eul.x):.3f}, {math.degrees(eul.y):.3f}, {math.degrees(eul.z):.3f})"
    )
    print(f"Quaternion wxyz     : {format_quat_wxyz(quat)}")
    print(f"Flange +X in base   : {format_vec(flange_x)}")
    print(f"Flange +Y in base   : {format_vec(flange_y)}")
    print(f"Flange +Z in base   : {format_vec(flange_z)}")
    print(
        f"+Z vs XZ plane (deg): {signed_line_plane_angle_deg_to_xz_plane(flange_z):.6f}"
    )
    return rot, flange_x, flange_y, flange_z, quat


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Adjust xCore flange orientation for knife pose setup"
    )
    parser.add_argument("--robot-ip", default=DEFAULT_ROBOT_IP, help="xCore robot IP")
    parser.add_argument(
        "--arm-side",
        choices=("left", "right"),
        default=DEFAULT_ARM_SIDE,
        help="API-compatible arm side selector",
    )

    # ---- constraint 1: line-plane angle ----
    parser.add_argument(
        "--constraint-axis",
        choices=("x", "y", "z"),
        default=DEFAULT_CONSTRAINT_AXIS,
        help="flange axis that participates in line-plane angle constraint",
    )
    parser.add_argument(
        "--constraint-axis-sign",
        type=float,
        choices=(-1.0, 1.0),
        default=DEFAULT_CONSTRAINT_AXIS_SIGN,
        help="sign of the flange constraint axis positive direction",
    )
    parser.add_argument(
        "--plane-axis-1",
        choices=("x", "y", "z"),
        default=DEFAULT_PLANE_AXIS_1,
        help="first base axis that forms the reference plane",
    )
    parser.add_argument(
        "--plane-axis-1-sign",
        type=float,
        choices=(-1.0, 1.0),
        default=DEFAULT_PLANE_AXIS_1_SIGN,
        help="sign of base plane axis 1 positive direction",
    )
    parser.add_argument(
        "--plane-axis-2",
        choices=("x", "y", "z"),
        default=DEFAULT_PLANE_AXIS_2,
        help="second base axis that forms the reference plane",
    )
    parser.add_argument(
        "--plane-axis-2-sign",
        type=float,
        choices=(-1.0, 1.0),
        default=DEFAULT_PLANE_AXIS_2_SIGN,
        help="sign of base plane axis 2 positive direction",
    )
    parser.add_argument(
        "--plane-angle-deg",
        type=float,
        default=DEFAULT_PLANE_ANGLE_DEG,
        help="line-plane angle between flange constraint axis and reference plane (degrees)",
    )

    # ---- constraint 2: axis parallel ----
    parser.add_argument(
        "--parallel-flange-axis",
        choices=("x", "y", "z"),
        default=DEFAULT_PARALLEL_FLANGE_AXIS,
        help="flange axis that must be parallel to a base axis",
    )
    parser.add_argument(
        "--parallel-flange-axis-sign",
        type=float,
        choices=(-1.0, 1.0),
        default=DEFAULT_PARALLEL_FLANGE_AXIS_SIGN,
        help="sign of the flange parallel axis positive direction",
    )
    parser.add_argument(
        "--parallel-base-axis",
        choices=("x", "y", "z"),
        default=DEFAULT_PARALLEL_BASE_AXIS,
        help="base axis that the flange parallel axis must be parallel to",
    )
    parser.add_argument(
        "--parallel-base-axis-sign",
        type=float,
        choices=(-1.0, 1.0),
        default=DEFAULT_PARALLEL_BASE_AXIS_SIGN,
        help="sign of the base parallel axis positive direction",
    )

    # ---- motion ----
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
        help="Cartesian accel factor passed to xCore API",
    )
    parser.add_argument(
        "--settle-s",
        type=float,
        default=DEFAULT_SETTLE_S,
        help="optional sleep after the motion for pose settling",
    )
    parser.add_argument(
        "--acc-percent",
        type=float,
        default=DEFAULT_ACC_PERCENT,
        help="jerk control acceleration ratio if supported",
    )
    parser.add_argument(
        "--jerk-percent",
        type=float,
        default=DEFAULT_JERK_PERCENT,
        help="jerk control ratio if supported",
    )

    # ---- debug ----
    parser.add_argument(
        "--dry-run",
        action="store_true",
        default=DEFAULT_DRY_RUN,
        help="compute and print target orientation without moving the robot",
    )
    parser.add_argument(
        "--skip-motion",
        action="store_true",
        default=DEFAULT_SKIP_MOTION,
        help="connect and inspect pose only, then exit before motion",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    arm = LbotArm.RIGHT_ARM if args.arm_side == "right" else LbotArm.LEFT_ARM
    robot = LbotRobot(args.robot_ip)

    print("=" * 80)
    print("xCore knife pose adjustment")
    print("=" * 80)
    print(f"robot_ip                    : {args.robot_ip}")
    print(f"arm_side                    : {args.arm_side}")
    print(f"backend requested           : xcore")
    print()
    print("Constraint 1 (line-plane angle):")
    print(f"  constraint_axis           : {args.constraint_axis}")
    print(f"  constraint_axis_sign      : {args.constraint_axis_sign:+.0f}")
    print(f"  plane_axis_1              : {args.plane_axis_1}")
    print(f"  plane_axis_1_sign         : {args.plane_axis_1_sign:+.0f}")
    print(f"  plane_axis_2              : {args.plane_axis_2}")
    print(f"  plane_axis_2_sign         : {args.plane_axis_2_sign:+.0f}")
    print(f"  plane_angle_deg           : {args.plane_angle_deg}")
    print()
    print("Constraint 2 (axis parallel):")
    print(f"  parallel_flange_axis      : {args.parallel_flange_axis}")
    print(f"  parallel_flange_axis_sign : {args.parallel_flange_axis_sign:+.0f}")
    print(f"  parallel_base_axis        : {args.parallel_base_axis}")
    print(f"  parallel_base_axis_sign   : {args.parallel_base_axis_sign:+.0f}")
    print()
    print(f"speed / accel              : {args.speed} / {args.accel}")
    print(f"dry_run / skip_motion      : {args.dry_run} / {args.skip_motion}")
    print("=" * 80)

    if not robot.connect(timeout=15.0):
        raise SystemExit(f"connect failed: {robot.get_last_error()}")

    try:
        print(f"[Connect] backend={getattr(robot, 'backend_name', 'unknown')}")
        start_pos, start_eul = get_pose(robot, arm)
        _, start_x, _, start_z, start_quat = print_pose_debug(
            "Current flange pose", start_pos, start_eul
        )

        target_rot, target_x, target_y, target_z = build_target_rotation(
            constraint_axis=args.constraint_axis,
            constraint_axis_sign=args.constraint_axis_sign,
            plane_axis_1=args.plane_axis_1,
            plane_axis_1_sign=args.plane_axis_1_sign,
            plane_axis_2=args.plane_axis_2,
            plane_axis_2_sign=args.plane_axis_2_sign,
            plane_angle_deg=args.plane_angle_deg,
            parallel_flange_axis=args.parallel_flange_axis,
            parallel_flange_axis_sign=args.parallel_flange_axis_sign,
            parallel_base_axis=args.parallel_base_axis,
            parallel_base_axis_sign=args.parallel_base_axis_sign,
        )
        target_quat = rot_to_quat(target_rot)
        target_rpy = quat_to_euler_xyz(target_quat)

        base_parallel_vec = _axis_name_to_vector(
            args.parallel_base_axis, args.parallel_base_axis_sign
        )

        print("=" * 80)
        print("Target orientation derived from constraints")
        print("=" * 80)
        print(f"Target flange +X in base : {format_vec(target_x)}")
        print(f"Target flange +Y in base : {format_vec(target_y)}")
        print(f"Target flange +Z in base : {format_vec(target_z)}")

        parallel_vec_in_base = _axis_name_to_vector(
            args.parallel_base_axis, args.parallel_base_axis_sign
        )
        dot_parallel = dot3(target_x, parallel_vec_in_base)
        print(f"dot(flange +X, base {args.parallel_base_axis} axis): {dot_parallel:.8f}")
        print(f"Target quaternion wxyz   : {format_quat_wxyz(target_quat)}")
        print(
            f"Target Euler xyz (rad)   : ({target_rpy[0]:.6f}, {target_rpy[1]:.6f}, {target_rpy[2]:.6f})"
        )
        print(
            f"Target Euler xyz (deg)   : ({math.degrees(target_rpy[0]):.3f}, {math.degrees(target_rpy[1]):.3f}, {math.degrees(target_rpy[2]):.3f})"
        )

        if args.dry_run or args.skip_motion:
            print("[Exit] Motion skipped by option")
            return

        maybe_set_jerk(robot, args.acc_percent, args.jerk_percent)

        target_pos = LbotPosition(start_pos.x, start_pos.y, start_pos.z)
        target_eul = LbotEuler(target_rpy[0], target_rpy[1], target_rpy[2])
        move_linear_or_die(
            robot,
            arm,
            target_pos,
            target_eul,
            args.speed,
            args.accel,
            "adjust-knife-pose",
        )

        if args.settle_s > 0.0:
            time.sleep(args.settle_s)

        final_pos, final_eul = get_pose(robot, arm)
        _, final_x, final_y, final_z, final_quat = print_pose_debug(
            "Final flange pose", final_pos, final_eul
        )

        pos_delta = (
            final_pos.x - start_pos.x,
            final_pos.y - start_pos.y,
            final_pos.z - start_pos.z,
        )
        pos_delta_norm = norm3(pos_delta)

        if args.parallel_flange_axis == "x":
            final_flange_parallel_vec = final_x
        elif args.parallel_flange_axis == "y":
            final_flange_parallel_vec = final_y
        else:
            final_flange_parallel_vec = final_z

        final_base_parallel_vec = _axis_name_to_vector(
            args.parallel_base_axis, args.parallel_base_axis_sign
        )
        final_dot_parallel = dot3(final_flange_parallel_vec, final_base_parallel_vec)

        plane_n1 = _axis_name_to_vector(args.plane_axis_1, args.plane_axis_1_sign)
        plane_n2 = _axis_name_to_vector(args.plane_axis_2, args.plane_axis_2_sign)
        plane_normal = normalize3(cross3(plane_n1, plane_n2))

        if args.constraint_axis == "x":
            final_constraint_vec = final_x
        elif args.constraint_axis == "y":
            final_constraint_vec = final_y
        else:
            final_constraint_vec = final_z

        final_plane_angle_deg = math.degrees(
            math.asin(clamp(dot3(final_constraint_vec, plane_normal), -1.0, 1.0))
        )
        angle_error = final_plane_angle_deg - args.plane_angle_deg

        print("=" * 80)
        print("Verification summary")
        print("=" * 80)
        print(f"Start quaternion wxyz    : {format_quat_wxyz(start_quat)}")
        print(f"Final quaternion wxyz    : {format_quat_wxyz(final_quat)}")
        print(f"Position delta (m)       : {format_vec(pos_delta)}")
        print(f"Position delta norm (m)  : {pos_delta_norm:.8f}")
        print(f"dot(flange {args.parallel_flange_axis}, base {args.parallel_base_axis}): {final_dot_parallel:.8f}")
        print(f"Final plane angle (deg)  : {final_plane_angle_deg:.6f}")
        print(f"Angle error (deg)        : {angle_error:.6f}")
        print(
            f"Position stable          : {'PASS' if pos_delta_norm <= POSITION_TOL_M else 'WARN'}"
        )
        print(
            f"Axis parallel            : {'PASS' if abs(final_dot_parallel - 1.0) <= AXIS_DOT_TOL else 'WARN'}"
        )
        print(
            f"Plane angle reached      : {'PASS' if abs(angle_error) <= ANGLE_TOL_DEG else 'WARN'}"
        )
    finally:
        restore_default_jerk(robot)
        robot.disconnect()
        print("[Disconnect] robot disconnected")


if __name__ == "__main__":
    main()
