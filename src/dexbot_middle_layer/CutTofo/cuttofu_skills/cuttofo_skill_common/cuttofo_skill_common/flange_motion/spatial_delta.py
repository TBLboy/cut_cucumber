"""Load and apply spatial-only SE(3) delta trajectories (no capture timing)."""

from __future__ import annotations

from pathlib import Path
from typing import List, Tuple

import numpy as np
import yaml
from scipy.spatial.transform import Rotation as R

TRAJECTORY_SEMANTIC = "spatial_only"


def pose6_to_matrix(pose6: List[float]) -> np.ndarray:
    x, y, z, rx, ry, rz = [float(v) for v in pose6[:6]]
    mat = np.eye(4)
    mat[:3, :3] = R.from_euler("xyz", [rx, ry, rz]).as_matrix()
    mat[:3, 3] = [x, y, z]
    return mat


def matrix_to_pose6(mat: np.ndarray) -> np.ndarray:
    pos = mat[:3, 3]
    rpy = R.from_matrix(mat[:3, :3]).as_euler("xyz")
    return np.concatenate([pos, rpy])


def load_delta_yaml(path: Path | str) -> dict:
    with open(path, encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def validate_spatial_delta(data: dict) -> Tuple[List[dict], str]:
    semantic = str(data.get("trajectory_semantic", TRAJECTORY_SEMANTIC))
    if semantic != TRAJECTORY_SEMANTIC:
        raise ValueError(
            f"Expected trajectory_semantic={TRAJECTORY_SEMANTIC!r}, got {semantic!r}"
        )
    deltas = list(data.get("deltas") or data.get("waypoints") or [])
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
    t_current = pose6_to_matrix(current_flange_pose6)
    waypoints: List[List[float]] = []
    for entry in deltas:
        delta_i = pose6_to_matrix(entry["delta"])
        t_i = t_current @ delta_i
        waypoints.append(matrix_to_pose6(t_i).tolist())
    return waypoints
