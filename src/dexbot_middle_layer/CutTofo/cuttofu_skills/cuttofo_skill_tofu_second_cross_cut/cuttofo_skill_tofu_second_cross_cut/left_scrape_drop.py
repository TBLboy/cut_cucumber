"""Left-arm scrape/drop replay after handoff (spatial delta trajectory)."""

from __future__ import annotations

import os
from typing import Callable, Tuple

from cuttofo_skill_common.flange_motion.spatial_delta import (
    apply_delta_trajectory,
    load_delta_yaml,
    validate_spatial_delta,
)
from cuttofo_skill_common.trajectory.cut_trajectory import matrix16_to_pose, pose6_to_matrix16
from cuttofo_skill_tofu_second_cross_cut.tofu_second_cross_cut_config import (
    left_scrape_drop_delta_path,
)


def _scrape_rt_phase_cfg(left_handoff_cfg: dict, motion_cfg: dict) -> dict:
    move_speed = float(left_handoff_cfg.get("move_speed", 0.12))
    return {
        "duration_s": 0.0,
        "speed_scale": move_speed,
        "max_linear_velocity": move_speed,
        "max_acceleration": float(motion_cfg.get("max_acceleration", 0.2)),
        "max_angular_velocity": float(motion_cfg.get("max_angular_velocity", 0.35)),
        "prefer_rt_impedance": bool(motion_cfg.get("prefer_rt_impedance", False)),
        "stiffness": list(
            motion_cfg.get("stiffness", [3000.0, 3000.0, 3000.0, 300.0, 300.0, 300.0])
        ),
    }


def _pose6_list_to_ros_poses(pose6_list: list[list[float]]) -> list:
    return [matrix16_to_pose(pose6_to_matrix16(p)) for p in pose6_list]


def execute_left_scrape_drop(
    left_arm,
    *,
    left_handoff_cfg: dict,
    motion_cfg: dict,
    scrape_cfg: dict,
    run_rt: Callable,
    logger=None,
) -> Tuple[bool, str]:
    delta_name = str(scrape_cfg.get("delta_yaml", "left_scrape_drop_delta.yaml")).strip()
    delta_path = left_scrape_drop_delta_path(delta_name)
    if not os.path.isfile(delta_path):
        return False, f"scrape delta file not found: {delta_path}"

    try:
        delta_data = load_delta_yaml(delta_path)
        deltas, motion_name = validate_spatial_delta(delta_data)
    except (OSError, ValueError, TypeError) as exc:
        return False, f"invalid scrape delta yaml: {exc}"

    flange_pos, eul = left_arm.get_flange_pose()
    if flange_pos is None or eul is None:
        return False, "failed_to_read_left_flange_pose_before_scrape"

    current_pose6 = [float(flange_pos[0]), float(flange_pos[1]), float(flange_pos[2]),
                     float(eul[0]), float(eul[1]), float(eul[2])]
    waypoints_pose6 = apply_delta_trajectory(current_pose6, deltas)
    waypoints_ros = _pose6_list_to_ros_poses(waypoints_pose6)

    rt_cfg = _scrape_rt_phase_cfg(left_handoff_cfg, motion_cfg)
    timeout_s = float(left_handoff_cfg.get("timeout_s", 120.0))

    if logger is not None:
        logger.info(
            "left_scrape_drop: motion=%s delta=%s waypoints=%d speed_scale=%.3f timeout=%.1fs"
            % (
                motion_name,
                delta_path,
                len(waypoints_ros),
                rt_cfg["speed_scale"],
                timeout_s,
            )
        )

    resp = run_rt(left_arm, waypoints_ros, rt_cfg, timeout_s)
    if resp is None:
        return False, "left_scrape_drop_rt_timeout"
    if not resp.success:
        return False, str(getattr(resp, "message", "") or "left_scrape_drop_rt_failed")
    return True, str(getattr(resp, "message", "") or "left_scrape_drop_ok")
