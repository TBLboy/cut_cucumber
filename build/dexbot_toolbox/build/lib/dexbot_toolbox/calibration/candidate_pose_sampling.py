"""Utilities for generating calibration pose candidates in joint space."""

from typing import Callable, Dict, List, Optional, Sequence, Tuple

import numpy as np


PoseCandidate = Tuple[Tuple[float, float, float], Tuple[float, float, float], np.ndarray]


def _within_joint_limits(
    target_joints: np.ndarray,
    joint_limits_rad: Sequence[Tuple[float, float]],
    limit_margin_rad: float,
) -> bool:
    """Return True when all joints stay inside soft limits."""
    for idx, (lo, hi) in enumerate(joint_limits_rad):
        val = target_joints[idx]
        if val < lo + limit_margin_rad or val > hi - limit_margin_rad:
            return False
    return True


def generate_candidate_poses(
    *,
    current_joints: np.ndarray,
    fk_func: Callable[[np.ndarray], Optional[np.ndarray]],
    in_workspace_fn: Callable[[np.ndarray], bool],
    joint_limits_rad: Sequence[Tuple[float, float]],
    perturbations_deg: Sequence[Sequence[float]],
    min_count: int,
    limit_margin_rad: float = 0.05,
    random_trials: int = 300,
    random_step_deg: Sequence[float] = (28.0, 28.0, 22.0, 22.0, 16.0, 16.0, 16.0),
    dedup_tol_deg: float = 3.0,
    random_seed: Optional[int] = None,
) -> Tuple[List[PoseCandidate], Dict[str, int]]:
    """Generate FK-valid and workspace-valid candidate poses with random fallback."""
    poses: List[PoseCandidate] = []
    accepted_targets: List[np.ndarray] = []

    stats: Dict[str, int] = {
        "deterministic_total": 0,
        "deterministic_valid": 0,
        "random_trials_executed": 0,
        "random_added": 0,
        "rejected_joint_limit": 0,
        "rejected_fk": 0,
        "rejected_workspace": 0,
        "rejected_duplicate": 0,
    }

    dedup_tol_rad = np.radians(dedup_tol_deg)
    dedup_tol_sq = float(dedup_tol_rad * dedup_tol_rad)

    def _is_duplicate(target_joints: np.ndarray) -> bool:
        for accepted in accepted_targets:
            if float(np.sum((accepted - target_joints) ** 2)) <= dedup_tol_sq:
                return True
        return False

    def _try_add_target(target_joints: np.ndarray, source: str) -> bool:
        if not _within_joint_limits(target_joints, joint_limits_rad, limit_margin_rad):
            stats["rejected_joint_limit"] += 1
            return False

        if _is_duplicate(target_joints):
            stats["rejected_duplicate"] += 1
            return False

        pose = fk_func(target_joints)
        if pose is None:
            stats["rejected_fk"] += 1
            return False

        if not in_workspace_fn(pose[:3]):
            stats["rejected_workspace"] += 1
            return False

        pos = (float(pose[0]), float(pose[1]), float(pose[2]))
        ori = (float(pose[3]), float(pose[4]), float(pose[5]))
        poses.append((pos, ori, target_joints.copy()))
        accepted_targets.append(target_joints.copy())

        if source == "deterministic":
            stats["deterministic_valid"] += 1
        else:
            stats["random_added"] += 1

        return True

    for pert_deg in perturbations_deg:
        stats["deterministic_total"] += 1
        target = current_joints + np.radians(np.asarray(pert_deg, dtype=float))
        _try_add_target(target, source="deterministic")

    if len(poses) >= min_count or random_trials <= 0:
        return poses, stats

    step_deg = np.asarray(random_step_deg, dtype=float)
    if step_deg.shape != (7,):
        raise ValueError("random_step_deg must have 7 entries for a 7-DOF arm")

    rng = np.random.default_rng(seed=random_seed)

    for _ in range(random_trials):
        if len(poses) >= min_count:
            break

        stats["random_trials_executed"] += 1
        random_perturb_deg = rng.uniform(-step_deg, step_deg)
        target = current_joints + np.radians(random_perturb_deg)
        _try_add_target(target, source="random")

    return poses, stats
