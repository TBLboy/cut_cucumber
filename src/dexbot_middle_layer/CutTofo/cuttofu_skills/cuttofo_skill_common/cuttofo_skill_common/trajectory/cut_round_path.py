from __future__ import annotations

from cuttofo_skill_common.trajectory.cut_trajectory import (
    CutTrajectoryConfig,
    build_cut_waypoints,
    matrix16_to_pose,
    pose6_to_matrix16,
)


def build_cut_cfg(phase_cfg: dict, use_impedance: bool) -> CutTrajectoryConfig:
    stiffness = list(phase_cfg.get("stiffness", [])) if use_impedance else []
    if use_impedance and not stiffness:
        stiffness = [3000.0, 3000.0, 3000.0, 300.0, 300.0, 300.0]
    return CutTrajectoryConfig(
        cycles=int(phase_cfg.get("cycles", 1)),
        cut_direction=str(phase_cfg.get("cut_direction", "base_y")),
        cut_move_m=float(phase_cfg.get("cut_move", 0.02)),
        step_x_m=float(phase_cfg.get("step_x", 0.0)),
        step_y_m=float(phase_cfg.get("step_y", 0.0)),
        step_z_m=float(phase_cfg.get("step_z", 0.0)),
        duration_s=float(phase_cfg.get("duration_s", 0.0)),
        speed_scale=float(phase_cfg.get("speed_scale", 1.0)),
        max_linear_velocity=float(phase_cfg.get("max_linear_velocity", 0.05)),
        max_acceleration=float(phase_cfg.get("max_acceleration", 0.35)),
        max_angular_velocity=float(phase_cfg.get("max_angular_velocity", 0.5)),
        use_impedance=use_impedance,
        stiffness=stiffness,
    )


def rt_motion_params(phase_cfg: dict, use_impedance: bool) -> dict:
    cfg = build_cut_cfg(phase_cfg, use_impedance)
    return {
        "duration_s": cfg.duration_s,
        "speed_scale": cfg.speed_scale,
        "max_linear_velocity": cfg.max_linear_velocity,
        "max_acceleration": cfg.max_acceleration,
        "max_angular_velocity": cfg.max_angular_velocity,
        "stiffness": cfg.stiffness,
    }


def build_cut_cycle_waypoints(anchor_mat: list[float], cut_cfg: dict, use_impedance: bool):
    cfg = build_cut_cfg(cut_cfg, use_impedance)
    waypoints16 = build_cut_waypoints(anchor_mat, cfg)
    return [matrix16_to_pose(m) for m in waypoints16], cfg


def return_to_prepare_offsets(return_cfg: dict, cut_cfg: dict) -> tuple[float, float, float]:
    source_key = str(return_cfg.get("source", return_cfg.get("source_phase", "cut")))
    if source_key not in ("cut", "same_profile"):
        raise ValueError(
            f"return.source must be 'cut' (use same profile cut block), got {source_key!r}"
        )
    source = dict(cut_cfg)
    cycles = max(1, int(source.get("cycles", 1)))
    dx = -float(cycles - 1) * float(source.get("step_x", 0.0))
    dy = -float(cycles - 1) * float(source.get("step_y", 0.0))
    dz = -float(cycles - 1) * float(source.get("step_z", 0.0))
    dz += float(return_cfg.get("return_extra_offset_m", 0.0))
    return dx, dy, dz


def return_to_prepare_waypoints(anchor_mat: list[float], return_cfg: dict, cut_cfg: dict) -> list:
    dx, dy, dz = return_to_prepare_offsets(return_cfg, cut_cfg)
    target = list(anchor_mat)
    target[3] += dx
    target[7] += dy
    target[11] += dz
    return [matrix16_to_pose(target)]


def return_extra_offset_m(return_cfg: dict) -> float:
    """Extra +Z clearance (m). Config: return_extra_offset_cm (default 6) or return_extra_offset_m."""
    if "return_extra_offset_m" in return_cfg:
        return float(return_cfg["return_extra_offset_m"])
    return float(return_cfg.get("return_extra_offset_cm", 6.0)) / 100.0


def build_prepare_clearance_waypoint(base_anchor_mat: list[float], return_cfg: dict):
    """Absolute prepare anchor + base +Z clearance (for container → prepare before wait joints)."""
    target = list(base_anchor_mat)
    target[11] += return_extra_offset_m(return_cfg)
    return matrix16_to_pose(target)


def flange_matrix_from_arm(arm) -> list[float] | None:
    flange_pos, flange_eul = arm.get_flange_pose()
    if flange_pos is None or flange_eul is None:
        return None
    return pose6_to_matrix16([
        float(flange_pos[0]),
        float(flange_pos[1]),
        float(flange_pos[2]),
        float(flange_eul[0]),
        float(flange_eul[1]),
        float(flange_eul[2]),
    ])
