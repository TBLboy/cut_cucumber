from __future__ import annotations

import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as R

from cuttofo_skill_common.kinematics.offline_urdf_kinematics import OfflineURDFKinematics

Q_HOME = np.deg2rad([0.0, -30.0, 0.0, 60.0, 0.0, 45.0, 0.0])
POS_TOL_M = 1e-4
ROT_TOL_RAD = np.deg2rad(0.06)


def wrap_to_pi(values):
    return (np.asarray(values) + np.pi) % (2.0 * np.pi) - np.pi


def pose_errors(kin: OfflineURDFKinematics, q, target_pos, target_R):
    T = kin.fk_matrix(q)
    pos = T[:3, 3]
    R_now = T[:3, :3]
    pos_error_m = float(np.linalg.norm(pos - target_pos))
    rot_error_rad = float(np.linalg.norm(R.from_matrix(target_R.T @ R_now).as_rotvec()))
    return pos_error_m, rot_error_rad, T


def joint_margins(q, lower, upper):
    q = np.asarray(q, dtype=float)
    return np.minimum(q - lower, upper - q)


def make_safe_bounds(lower, upper, safety_margin_rad):
    lower_safe = lower + safety_margin_rad
    upper_safe = upper - safety_margin_rad
    for i in range(len(lower)):
        if upper_safe[i] <= lower_safe[i]:
            raise ValueError(
                f"Safe joint range empty at index {i}: "
                f"raw=({np.rad2deg(lower[i]):.2f}, {np.rad2deg(upper[i]):.2f}) deg, "
                f"margin={np.rad2deg(safety_margin_rad):.2f} deg"
            )
    return lower_safe, upper_safe


def _prepare_residual(kin, target_pos, target_R, joint_center, half_range):
    def residual(q):
        T = kin.fk_matrix(q)
        pos = T[:3, 3]
        R_now = T[:3, :3]
        pos_err = pos - target_pos
        rot_err = R.from_matrix(target_R.T @ R_now).as_rotvec()
        center_err = (q - joint_center) / half_range
        return np.concatenate([100.0 * pos_err, 10.0 * rot_err, 0.005 * center_err])

    return residual


def solve_prepare_candidates(
    kin,
    target_pos,
    target_R,
    current_joints,
    lower_safe,
    upper_safe,
    candidate_count=80,
):
    joint_center = 0.5 * (lower_safe + upper_safe)
    half_range = 0.5 * (upper_safe - lower_safe)
    rng = np.random.default_rng(42)

    seeds = [
        np.clip(current_joints, lower_safe, upper_safe),
        np.clip(Q_HOME, lower_safe, upper_safe),
        joint_center.copy(),
    ]
    for _ in range(20):
        seeds.append(
            np.clip(current_joints + rng.normal(0.0, np.deg2rad(20.0), size=7), lower_safe, upper_safe)
        )
    for _ in range(candidate_count):
        seeds.append(rng.uniform(lower_safe, upper_safe))

    candidates = []
    attempts = 0
    rejected_pose = 0
    duplicates = 0
    residual_fn = _prepare_residual(kin, target_pos, target_R, joint_center, half_range)

    for q_seed in seeds:
        attempts += 1
        result = least_squares(
            residual_fn,
            q_seed,
            bounds=(lower_safe, upper_safe),
            max_nfev=2000,
            xtol=1e-10,
            ftol=1e-10,
            gtol=1e-10,
        )
        q = result.x
        pos_err, rot_err, _ = pose_errors(kin, q, target_pos, target_R)
        min_margin = float(np.min(joint_margins(q, lower_safe, upper_safe)))
        if pos_err > POS_TOL_M or rot_err > ROT_TOL_RAD or min_margin < -1e-8:
            rejected_pose += 1
            continue
        duplicate = any(np.linalg.norm(wrap_to_pi(q - old)) < np.deg2rad(3.0) for old in candidates)
        if duplicate:
            duplicates += 1
            continue
        candidates.append(q)

    stats = {
        "seeds_tried": attempts,
        "valid_prepare_candidates": len(candidates),
        "rejected_pose": rejected_pose,
        "duplicates": duplicates,
    }
    return candidates, stats


def generate_cut_preview_poses(target_pos, target_R, cut_depth, preview_steps):
    poses = []
    cut_dir_base = np.asarray(target_R, dtype=float)[:, 2]
    norm = np.linalg.norm(cut_dir_base)
    if norm < 1e-12:
        cut_dir_base = np.array([0.0, 0.0, 1.0])
    else:
        cut_dir_base = cut_dir_base / norm
    for i in range(preview_steps + 1):
        s = i / preview_steps if preview_steps > 0 else 0.0
        pos_i = target_pos + s * cut_depth * cut_dir_base
        poses.append((pos_i, target_R))
    return poses


def _preview_residual(kin, target_pos, target_R, q_prev, q_prepare, joint_center, half_range):
    def residual(q):
        T = kin.fk_matrix(q)
        pos = T[:3, 3]
        R_now = T[:3, :3]
        pos_err = pos - target_pos
        rot_err = R.from_matrix(target_R.T @ R_now).as_rotvec()
        center_err = (q - joint_center) / half_range
        return np.concatenate([
            100.0 * pos_err,
            10.0 * rot_err,
            0.05 * (q - q_prev),
            0.3 * np.array([q[0] - q_prepare[0]]),
            0.02 * center_err,
        ])

    return residual


def rollout_cut_preview(kin, preview_poses, q_prepare, lower_safe, upper_safe):
    joint_center = 0.5 * (lower_safe + upper_safe)
    half_range = 0.5 * (upper_safe - lower_safe)
    q_prev = q_prepare.copy()
    trajectory = [q_prepare.copy()]

    for idx, (target_pos, target_R) in enumerate(preview_poses[1:], start=1):
        result = least_squares(
            _preview_residual(kin, target_pos, target_R, q_prev, q_prepare, joint_center, half_range),
            q_prev,
            bounds=(lower_safe, upper_safe),
            max_nfev=1000,
            xtol=1e-10,
            ftol=1e-10,
            gtol=1e-10,
        )
        q = result.x
        pos_err, rot_err, _ = pose_errors(kin, q, target_pos, target_R)
        min_margin = float(np.min(joint_margins(q, lower_safe, upper_safe)))
        if (not result.success) or pos_err > POS_TOL_M or rot_err > ROT_TOL_RAD or min_margin < -1e-8:
            return {
                "success": False,
                "failed_step": idx,
                "message": result.message,
                "pos_error_m": pos_err,
                "rot_error_rad": rot_err,
                "min_margin_rad": min_margin,
            }
        trajectory.append(q.copy())
        q_prev = q

    return {"success": True, "q_traj": np.asarray(trajectory)}


def score_preview_trajectory(
    q_traj,
    lower_safe,
    upper_safe,
    q_prepare,
    current_joints,
    lower_raw=None,
    upper_raw=None,
):
    q_traj = np.asarray(q_traj)
    dq = np.diff(q_traj, axis=0)
    if len(dq) > 0:
        step_norms = np.linalg.norm(dq, axis=1)
        path_cost = float(np.sum(step_norms**2))
        jump_cost = float(np.max(step_norms))
    else:
        path_cost = 0.0
        jump_cost = 0.0

    joint1_cost = float(np.sum((q_traj[:, 0] - q_prepare[0]) ** 2))
    margin = np.minimum(q_traj - lower_safe, upper_safe - q_traj)
    if lower_raw is not None and upper_raw is not None:
        report_margin = np.minimum(q_traj - lower_raw, upper_raw - q_traj)
    else:
        report_margin = margin
    eps = 1e-6
    limit_cost = float(np.sum(1.0 / (margin + eps) ** 2))
    wrist_cost = float(np.sum(q_traj[:, 5] ** 2) + np.sum(q_traj[:, 6] ** 2))
    current_cost = float(np.linalg.norm(wrap_to_pi(q_prepare - current_joints)) ** 2)
    total = (
        1.0 * path_cost
        + 5.0 * jump_cost
        + 3.0 * joint1_cost
        + 0.001 * limit_cost
        + 0.02 * wrist_cost
        + 0.01 * current_cost
    )
    return {
        "total": float(total),
        "path_cost": path_cost,
        "jump_cost": jump_cost,
        "joint1_cost": joint1_cost,
        "limit_cost": limit_cost,
        "wrist_cost": wrist_cost,
        "current_cost": current_cost,
        "min_margin_deg": float(np.rad2deg(np.min(report_margin))),
        "max_step_deg": float(np.rad2deg(jump_cost)),
        "joint1_range_deg": float(np.rad2deg(np.max(q_traj[:, 0]) - np.min(q_traj[:, 0]))),
    }
