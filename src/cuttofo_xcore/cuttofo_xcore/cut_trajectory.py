from __future__ import annotations

import math
from dataclasses import dataclass

from geometry_msgs.msg import Pose


def rpy_to_rot(rx: float, ry: float, rz: float) -> list[list[float]]:
    cx, sx = math.cos(rx), math.sin(rx)
    cy, sy = math.cos(ry), math.sin(ry)
    cz, sz = math.cos(rz), math.sin(rz)

    Rz = [[cz, -sz, 0.0], [sz, cz, 0.0], [0.0, 0.0, 1.0]]
    Ry = [[cy, 0.0, sy], [0.0, 1.0, 0.0], [-sy, 0.0, cy]]
    Rx = [[1.0, 0.0, 0.0], [0.0, cx, -sx], [0.0, sx, cx]]

    def mm(a: list[list[float]], b: list[list[float]]) -> list[list[float]]:
        return [
            [
                a[i][0] * b[0][j] + a[i][1] * b[1][j] + a[i][2] * b[2][j]
                for j in range(3)
            ]
            for i in range(3)
        ]

    return mm(mm(Rz, Ry), Rx)


def pose6_to_matrix16(pose6: list[float]) -> list[float]:
    x, y, z, rx, ry, rz = pose6
    R = rpy_to_rot(rx, ry, rz)
    return [
        R[0][0], R[0][1], R[0][2], x,
        R[1][0], R[1][1], R[1][2], y,
        R[2][0], R[2][1], R[2][2], z,
        0.0, 0.0, 0.0, 1.0,
    ]


def matrix16_to_pose6(mat16: list[float]) -> list[float]:
    x = float(mat16[3])
    y = float(mat16[7])
    z = float(mat16[11])
    r11, r12, r13 = float(mat16[0]), float(mat16[1]), float(mat16[2])
    r21, r22, r23 = float(mat16[4]), float(mat16[5]), float(mat16[6])
    r31, r32, r33 = float(mat16[8]), float(mat16[9]), float(mat16[10])
    if abs(r31) < 1.0 - 1e-12:
        ry = math.asin(-r31)
        rx = math.atan2(r32, r33)
        rz = math.atan2(r21, r11)
    else:
        ry = math.asin(-r31)
        rx = 0.0
        rz = math.atan2(-r12, r22)
    return [x, y, z, rx, ry, rz]


def matrix16_to_pose(mat16: list[float]) -> Pose:
    pose6 = matrix16_to_pose6(mat16)
    pose = Pose()
    pose.position.x = float(pose6[0])
    pose.position.y = float(pose6[1])
    pose.position.z = float(pose6[2])
    rx, ry, rz = pose6[3], pose6[4], pose6[5]
    cx, sx = math.cos(rx * 0.5), math.sin(rx * 0.5)
    cy, sy = math.cos(ry * 0.5), math.sin(ry * 0.5)
    cz, sz = math.cos(rz * 0.5), math.sin(rz * 0.5)
    pose.orientation.w = float(cx * cy * cz + sx * sy * sz)
    pose.orientation.x = float(sx * cy * cz - cx * sy * sz)
    pose.orientation.y = float(cx * sy * cz + sx * cy * sz)
    pose.orientation.z = float(cx * cy * sz - sx * sy * cz)
    return pose


def flange_z_unit_in_base(mat16: list[float]) -> tuple[float, float, float]:
    zx, zy, zz = float(mat16[2]), float(mat16[6]), float(mat16[10])
    ln = math.sqrt(zx * zx + zy * zy + zz * zz)
    if ln < 1e-12:
        return (0.0, 0.0, 1.0)
    return (zx / ln, zy / ln, zz / ln)


@dataclass(frozen=True)
class CutTrajectoryConfig:
    cycles: int
    cut_direction: str
    cut_move_m: float
    step_x_m: float
    step_y_m: float
    step_z_m: float
    duration_s: float
    speed_scale: float
    max_linear_velocity: float
    max_acceleration: float
    max_angular_velocity: float
    use_impedance: bool
    stiffness: list[float]


def build_cut_waypoints(anchor_pose16: list[float], cfg: CutTrajectoryConfig) -> list[list[float]]:
    if cfg.cycles <= 0:
        raise ValueError("cycles must be >= 1")
    has_x = abs(cfg.step_x_m) > 1e-12
    has_y = abs(cfg.step_y_m) > 1e-12
    has_z = abs(cfg.step_z_m) > 1e-12
    if sum(1 for h in (has_x, has_y, has_z) if h) > 1:
        raise ValueError("step axes are mutually exclusive")

    base_rot = list(anchor_pose16)
    base_rot[3] = 0.0
    base_rot[7] = 0.0
    base_rot[11] = 0.0

    delta = [0.0, 0.0, 0.0]
    if has_x:
        delta[0] = cfg.step_x_m
    elif has_y:
        delta[1] = cfg.step_y_m
    elif has_z:
        delta[2] = cfg.step_z_m

    waypoints: list[list[float]] = []
    for ci in range(cfg.cycles):
        anchor_i = list(base_rot)
        anchor_i[3] = float(anchor_pose16[3]) + ci * delta[0]
        anchor_i[7] = float(anchor_pose16[7]) + ci * delta[1]
        anchor_i[11] = float(anchor_pose16[11]) + ci * delta[2]

        cut = list(anchor_i)
        if cfg.cut_direction == "flange_z":
            nx, ny, nz = flange_z_unit_in_base(anchor_i)
            cut[3] += nx * cfg.cut_move_m
            cut[7] += ny * cfg.cut_move_m
            cut[11] += nz * cfg.cut_move_m
        else:
            cut[7] += cfg.cut_move_m

        retract = list(anchor_i)

        next_anchor = list(base_rot)
        if ci + 1 < cfg.cycles:
            next_anchor[3] = float(anchor_pose16[3]) + (ci + 1) * delta[0]
            next_anchor[7] = float(anchor_pose16[7]) + (ci + 1) * delta[1]
            next_anchor[11] = float(anchor_pose16[11]) + (ci + 1) * delta[2]
        else:
            next_anchor = list(anchor_i)

        waypoints.extend([cut, retract, next_anchor])

    return waypoints


def build_vertical_cut_waypoints(
    anchor_pose16: list[float], phase_cfg: dict
) -> list[list[float]]:
    """Generate Phase7 vertical-cut waypoints with press-normal, half-split push, and tail push.

    Per cycle: press along flange +Z -> cut along cut_direction -> retract along flange -Z -> return to anchor.
    Front-half last cycle appends: push_half_z -> anchor -> push_half_back_z -> anchor.
    Last cycle appends: push_tail_z (single push, no return).
    Step between cycles moves anchor along base Z by step_z_m.
    """
    cycles = max(1, int(phase_cfg.get("cycles", 1)))
    cut_direction = str(phase_cfg.get("cut_direction", "base_y"))
    cut_move_m = float(phase_cfg.get("cut_move", 0.02))
    press_normal_m = float(phase_cfg.get("press_normal", 0.0))
    step_z_m = float(phase_cfg.get("step_z", 0.0))
    push_half_z_m = float(phase_cfg.get("push_half_z", 0.0))
    push_half_back_z_m = float(phase_cfg.get("push_half_back_z", 0.0))
    push_tail_z_m = float(phase_cfg.get("push_tail_z", 0.0))

    base_rot = list(anchor_pose16)
    base_rot[3] = 0.0
    base_rot[7] = 0.0
    base_rot[11] = 0.0

    front_half_cycles = (cycles + 1) // 2
    front_last_ci = front_half_cycles - 1
    last_ci = cycles - 1

    waypoints: list[list[float]] = []

    for ci in range(cycles):
        anchor_i = list(base_rot)
        anchor_i[3] = float(anchor_pose16[3]) + ci * step_z_m * 0.0  # X unchanged
        anchor_i[7] = float(anchor_pose16[7]) + ci * 0.0             # Y unchanged
        anchor_i[11] = float(anchor_pose16[11]) + ci * step_z_m      # Z step

        nx, ny, nz = flange_z_unit_in_base(anchor_i)

        press = list(anchor_i)
        press[3] += nx * press_normal_m
        press[7] += ny * press_normal_m
        press[11] += nz * press_normal_m

        cut = list(press)
        if cut_direction == "flange_z":
            cut[3] += nx * cut_move_m
            cut[7] += ny * cut_move_m
            cut[11] += nz * cut_move_m
        else:
            cut[7] += cut_move_m

        retract = list(cut)
        retract[3] -= nx * press_normal_m
        retract[7] -= ny * press_normal_m
        retract[11] -= nz * press_normal_m

        anchor_return = list(anchor_i)

        waypoints.extend([press, cut, retract, anchor_return])

        is_front_last = (ci == front_last_ci)
        is_last = (ci == last_ci)

        if is_front_last:
            push_half = list(anchor_i)
            push_half[11] += push_half_z_m
            push_half_back = list(anchor_i)
            push_half_back[11] += push_half_back_z_m
            waypoints.extend([push_half, list(anchor_i), push_half_back, list(anchor_i)])

        if is_last:
            if push_tail_z_m is not None and abs(push_tail_z_m) > 1e-12:
                push_tail = list(anchor_i)
                push_tail[11] += push_tail_z_m
                waypoints.append(push_tail)

        if ci + 1 < cycles:
            next_anchor = list(base_rot)
            next_anchor[3] = float(anchor_pose16[3])
            next_anchor[7] = float(anchor_pose16[7])
            next_anchor[11] = float(anchor_pose16[11]) + (ci + 1) * step_z_m
            waypoints.append(next_anchor)

    return waypoints
