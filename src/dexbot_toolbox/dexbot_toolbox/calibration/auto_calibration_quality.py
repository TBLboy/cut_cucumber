"""Quality gates for auto hand-eye calibration sampling."""

from typing import Optional, Sequence, Tuple

import numpy as np


def _rotation_angle_deg(R_a: np.ndarray, R_b: np.ndarray) -> float:
    """Angular distance (deg) between two rotation matrices."""
    R_err = R_a @ R_b.T
    cos_angle = (np.trace(R_err) - 1.0) / 2.0
    cos_angle = float(np.clip(cos_angle, -1.0, 1.0))
    return float(np.degrees(np.arccos(cos_angle)))


def is_transform_window_stable(
    transforms: Sequence[np.ndarray],
    trans_thresh_m: float,
    rot_thresh_deg: float,
) -> bool:
    """Check whether a transform window is stable in translation and rotation."""
    if len(transforms) < 2:
        return False

    positions = np.array([T[:3, 3] for T in transforms], dtype=float)
    trans_spread = float(np.max(np.ptp(positions, axis=0)))
    if trans_spread >= trans_thresh_m:
        return False

    R_ref = transforms[0][:3, :3]
    max_rot_spread = 0.0
    for T in transforms[1:]:
        max_rot_spread = max(max_rot_spread, _rotation_angle_deg(T[:3, :3], R_ref))
        if max_rot_spread >= rot_thresh_deg:
            return False
    return True


def max_joint_step_deg(prev_joints: np.ndarray, target_joints: np.ndarray) -> float:
    """Max absolute joint step in degrees."""
    return float(np.max(np.abs(np.degrees(target_joints - prev_joints))))


def choose_reliable_state_joints(
    state_joint_samples: Sequence[np.ndarray],
    target_joints: np.ndarray,
    tol_deg: float,
) -> Tuple[Optional[np.ndarray], float]:
    """Choose a state sample synced with target joints under tolerance."""
    best = None
    min_delta = float("inf")
    for sample in state_joint_samples:
        delta = max_joint_step_deg(sample, target_joints)
        if delta < min_delta:
            min_delta = delta
            best = sample
        if delta <= tol_deg:
            return sample, delta
    if best is None:
        return None, float("inf")
    return None, min_delta
