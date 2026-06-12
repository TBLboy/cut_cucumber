"""Load and replay spatial-only delta trajectories (no capture timing)."""

from __future__ import annotations

from pathlib import Path
from typing import List, Tuple

import yaml

from process_flange_motion import (
    TRAJECTORY_SEMANTIC,
    matrix_to_pose6,
    path_arc_length_m,
    pose6_to_matrix,
)


def load_delta_yaml(path: Path) -> dict:
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def validate_spatial_delta(data: dict) -> Tuple[List[dict], str]:
    semantic = str(data.get("trajectory_semantic", TRAJECTORY_SEMANTIC))
    if semantic != TRAJECTORY_SEMANTIC:
        raise ValueError(
            f"Expected trajectory_semantic={TRAJECTORY_SEMANTIC!r}, got {semantic!r}"
        )
    deltas = list(data.get("deltas") or [])
    if len(deltas) < 2:
        raise ValueError(f"Delta trajectory needs at least 2 points, got {len(deltas)}")
    for i, entry in enumerate(deltas):
        if "delta" not in entry:
            raise ValueError(f"Delta entry {i} missing 'delta' field")
        if len(entry["delta"]) != 6:
            raise ValueError(f"Delta entry {i} must have 6 values")
    return deltas, str(data.get("motion_name", "motion"))


def apply_delta_trajectory(
    current_flange_pose6: List[float],
    deltas: List[dict],
) -> List[List[float]]:
    """Apply spatial SE(3) deltas from the current flange pose."""
    T_current = pose6_to_matrix(current_flange_pose6)
    waypoints: List[List[float]] = []
    for entry in deltas:
        Delta_i = pose6_to_matrix(entry["delta"])
        T_i = T_current @ Delta_i
        waypoints.append(matrix_to_pose6(T_i).tolist())
    return waypoints


def summarize_absolute_path(waypoints: List[List[float]]) -> dict:
    poses = [{"pose6": wp} for wp in waypoints]
    return {
        "waypoint_count": len(waypoints),
        "total_arc_length_m": path_arc_length_m(poses),
    }
