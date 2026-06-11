from __future__ import annotations

import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as R
from scipy.spatial.transform import Slerp

from cuttofo_skill_common.kinematics.offline_urdf_kinematics import OfflineURDFKinematics
from cuttofo_skill_common.config.loader import get_urdf_path
from cuttofo_skill_common.kinematics.prepare_solver import (
    Q_HOME,
    make_safe_bounds,
    pose_errors,
    joint_margins,
)

POS_TOL_M = 1e-4
ROT_TOL_RAD = np.deg2rad(0.06)

def _flange_target_from_pose(pose) -> tuple[np.ndarray, np.ndarray]:
    pos = np.array([pose.position.x, pose.position.y, pose.position.z], dtype=float)
    rot = R.from_quat([
        pose.orientation.x, pose.orientation.y,
        pose.orientation.z, pose.orientation.w,
    ]).as_matrix()
    return pos, rot

def _solve_waypoint_ik(kin, flange_pos, flange_R, q_seed, lower_safe, upper_safe):
    joint_center = 0.5 * (lower_safe + upper_safe)
    half_range = 0.5 * (upper_safe - lower_safe)

    def residual(q):
        T = kin.fk_matrix(q)
        pos = T[:3, 3]
        R_now = T[:3, :3]
        pos_err = pos - flange_pos
        rot_err = R.from_matrix(flange_R.T @ R_now).as_rotvec()
        center_err = (q - joint_center) / half_range
        return np.concatenate([100.0 * pos_err, 10.0 * rot_err, 0.005 * center_err])

    result = least_squares(
        residual, q_seed,
        bounds=(lower_safe, upper_safe),
        max_nfev=500, xtol=1e-10, ftol=1e-10, gtol=1e-10,
    )
    q = result.x
    pos_err, rot_err, _ = pose_errors(kin, q, flange_pos, flange_R)
    min_margin = float(np.min(joint_margins(q, lower_safe, upper_safe)))
    return q, pos_err, rot_err, min_margin

def _interpolate_flange_poses(flange_pos_a, flange_R_a, flange_pos_b, flange_R_b, num_steps):
    rots = R.from_matrix(np.stack([flange_R_a, flange_R_b]))
    slerp = Slerp([0.0, 1.0], rots)
    result = []
    for i in range(1, num_steps + 1):
        frac = i / (num_steps + 1)
        pos_i = flange_pos_a + (flange_pos_b - flange_pos_a) * frac
        R_i = slerp([frac]).as_matrix()[0]
        result.append((pos_i, R_i))
    return result

def solve_hook_lift(kin, hook_waypoints, current_joints, arm_cfg, safety_margin_deg, rollout_steps=15):
    if not hook_waypoints:
        return {"success": True, "message": "no waypoints to verify", "q_waypoints": [],
                "min_margin_deg": float("inf"), "waypoint_details": []}

    joint_limits_cfg = arm_cfg.get("joint_limits_deg")
    if isinstance(joint_limits_cfg, dict) and "lower" in joint_limits_cfg and "upper" in joint_limits_cfg:
        lower_raw = np.deg2rad([float(v) for v in joint_limits_cfg["lower"]])
        upper_raw = np.deg2rad([float(v) for v in joint_limits_cfg["upper"]])
    else:
        lower_raw, upper_raw = kin.joint_bounds()

    safety_rad = np.deg2rad(safety_margin_deg)
    try:
        lower_safe, upper_safe = make_safe_bounds(lower_raw, upper_raw, safety_rad)
    except ValueError as exc:
        return {"success": False, "message": f"Invalid IK safety bounds: {exc}", "q_waypoints": [],
                "min_margin_deg": float("inf"), "waypoint_details": []}

    q_current = np.clip(np.asarray(current_joints, dtype=float), lower_safe, upper_safe)
    q_waypoints = []
    waypoint_details = []
    min_margin_overall = float("inf")

    for idx, pose in enumerate(hook_waypoints):
        flange_pos, flange_R = _flange_target_from_pose(pose)
        q_seed = q_current if idx == 0 else q_waypoints[-1]

        q, pos_err, rot_err, min_margin = _solve_waypoint_ik(
            kin, flange_pos, flange_R, q_seed, lower_safe, upper_safe)

        if pos_err > POS_TOL_M or rot_err > ROT_TOL_RAD or min_margin < -1e-8:
            return {
                "success": False,
                "message": (
                    f"waypoint {idx}: IK failed pos_err={pos_err*1000:.2f}mm "
                    f"rot_err={np.rad2deg(rot_err):.3f}deg min_margin={np.rad2deg(min_margin):.2f}deg"
                ),
                "q_waypoints": [], "min_margin_deg": float(np.rad2deg(min_margin)),
                "waypoint_details": waypoint_details,
            }

        q_waypoints.append(q)
        min_margin_overall = min(min_margin_overall, min_margin)
        waypoint_details.append({
            "index": idx, "pos_err_mm": float(pos_err * 1000),
            "rot_err_deg": float(np.rad2deg(rot_err)),
            "min_margin_deg": float(np.rad2deg(min_margin)),
        })

    q_prev = q_current
    flange_pos_prev, flange_R_prev = None, None
    for idx, pose in enumerate(hook_waypoints):
        flange_pos, flange_R = _flange_target_from_pose(pose)
        if idx == 0:
            flange_pos_prev, flange_R_prev = flange_pos, flange_R
            q_prev = q_waypoints[idx]
            continue
        for sample_idx, (pos_i, R_i) in enumerate(
            _interpolate_flange_poses(flange_pos_prev, flange_R_prev, flange_pos, flange_R, rollout_steps),
            start=1,
        ):
            q_roll, pos_err, rot_err, min_margin = _solve_waypoint_ik(
                kin, pos_i, R_i, q_prev, lower_safe, upper_safe
            )
            if pos_err > POS_TOL_M or rot_err > ROT_TOL_RAD or min_margin < -1e-8:
                return {
                    "success": False,
                    "message": (
                        f"segment {idx - 1}->{idx} sample {sample_idx}: rollout failed "
                        f"pos_err={pos_err*1000:.2f}mm rot_err={np.rad2deg(rot_err):.3f}deg "
                        f"min_margin={np.rad2deg(min_margin):.2f}deg"
                    ),
                    "q_waypoints": [],
                    "min_margin_deg": float(np.rad2deg(min_margin)),
                    "waypoint_details": waypoint_details,
                }
            min_margin_overall = min(min_margin_overall, min_margin)
            q_prev = q_roll
        flange_pos_prev, flange_R_prev = flange_pos, flange_R
        q_prev = q_waypoints[idx]

    return {
        "success": True,
        "message": "hook_lift_ik_verified",
        "q_waypoints": [np.asarray(q, dtype=float) for q in q_waypoints],
        "min_margin_deg": float(np.rad2deg(min_margin_overall)),
        "waypoint_details": waypoint_details,
    }

def build_hook_lift_solver(arm_cfg, *, safety_margin_deg, rollout_steps=15):
    kin = OfflineURDFKinematics(
        urdf_path=get_urdf_path(arm_cfg),
        active_joint_names=arm_cfg["urdf"]["joint_names"],
        base_link=arm_cfg["urdf"]["base_link"],
        tip_link=arm_cfg["urdf"]["tip_link"],
    )

    def solve(hook_waypoints, current_joints):
        q_seed = np.asarray(Q_HOME if current_joints is None else current_joints, dtype=float)
        return solve_hook_lift(
            kin=kin,
            hook_waypoints=hook_waypoints,
            current_joints=q_seed,
            arm_cfg=arm_cfg,
            safety_margin_deg=safety_margin_deg,
            rollout_steps=rollout_steps,
        )

    return solve
