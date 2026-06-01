#!/usr/bin/env python3
"""Select a prepare joint pose by previewing future tofu-cut motion.

This is an offline/RViz-only selector. It does not connect to xCore hardware.
It solves many IK candidates for the same prepare flange pose, rolls out a
short down-cut preview from each candidate, scores future motion quality, and
publishes the best prepare joint state to /joint_states.
"""

from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

_SCRIPT_DIR = Path(__file__).resolve().parent
if str(_SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPT_DIR))

import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as R

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState

from offline_urdf_kinematics import OfflineURDFKinematics
from cuttofo_xcore.ar5_toolbox_paths import resolve_urdf_rel_path


URDF_PATH = resolve_urdf_rel_path(
    "dexbot_middle_layer/CutTofo/toolbox/"
    "ar5_07r_w4c1c1_description/urdf/AR5-5_07R-W4C1C1.urdf"
)

ACTIVE_JOINT_NAMES = [
    "AR5-5_07R-W4C1C1_joint_1",
    "AR5-5_07R-W4C1C1_joint_2",
    "AR5-5_07R-W4C1C1_joint_3",
    "AR5-5_07R-W4C1C1_joint_4",
    "AR5-5_07R-W4C1C1_joint_5",
    "AR5-5_07R-W4C1C1_joint_6",
    "AR5-5_07R-W4C1C1_joint_7",
]

HAND_JOINT_NAMES = [
    "rh_thumb_cmc_yaw",
    "rh_thumb_cmc_pitch",
    "rh_index_mcp_pitch",
    "rh_middle_mcp_pitch",
    "rh_ring_mcp_pitch",
    "rh_pinky_mcp_pitch",
]

HAND_JOINT_DEFAULT_POSITIONS = np.array([
    1.36,
    0.58,
    0.0,
    0.0,
    0.0,
    0.0,
])

Q_HOME = np.deg2rad([0.0, -30.0, 0.0, 60.0, 0.0, 45.0, 0.0])
POS_TOL_M = 1e-4
ROT_TOL_RAD = np.deg2rad(0.06)


def wrap_to_pi(values):
    return (np.asarray(values) + np.pi) % (2.0 * np.pi) - np.pi


def build_target_rotation_from_constraints(plane_angle_deg=90.0):
    alpha = np.deg2rad(plane_angle_deg)

    x_axis = np.array([0.0, -np.cos(alpha), -np.sin(alpha)])
    y_axis = np.array([1.0, 0.0, 0.0])
    z_axis = np.array([0.0, -np.sin(alpha), np.cos(alpha)])

    return np.column_stack([x_axis, y_axis, z_axis])


def pose_errors(kin, q, target_pos, target_R):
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

    print("\n========== JOINT LIMITS ==========")
    for i, name in enumerate(ACTIVE_JOINT_NAMES):
        if upper_safe[i] <= lower_safe[i]:
            raise ValueError(
                f"Safe range is empty for {name}: "
                f"raw=({np.rad2deg(lower[i]):.2f}, {np.rad2deg(upper[i]):.2f}) deg, "
                f"margin={np.rad2deg(safety_margin_rad):.2f} deg"
            )
        print(
            f"{name}: raw=({np.rad2deg(lower[i]): .2f}, {np.rad2deg(upper[i]): .2f}) deg "
            f"safe=({np.rad2deg(lower_safe[i]): .2f}, {np.rad2deg(upper_safe[i]): .2f}) deg "
            f"range={np.rad2deg(upper_safe[i] - lower_safe[i]):.2f} deg"
        )
    print("==================================\n")
    return lower_safe, upper_safe


class CurrentJointStateReader(Node):
    def __init__(self, joint_names):
        super().__init__("prepare_pose_current_joint_reader")
        self.joint_names = list(joint_names)
        self.positions = None
        self.create_subscription(JointState, "/joint_states", self._cb, 10)

    def _cb(self, msg):
        name_to_pos = {name: pos for name, pos in zip(msg.name, msg.position)}
        if all(name in name_to_pos for name in self.joint_names):
            self.positions = np.array([name_to_pos[name] for name in self.joint_names], dtype=float)


def get_current_joints_from_joint_states(joint_names, timeout_sec=1.0):
    need_shutdown = False
    if not rclpy.ok():
        rclpy.init()
        need_shutdown = True

    node = CurrentJointStateReader(joint_names)
    deadline = time.time() + timeout_sec
    try:
        while time.time() < deadline and node.positions is None:
            rclpy.spin_once(node, timeout_sec=0.05)
        return None if node.positions is None else node.positions.copy()
    finally:
        node.destroy_node()
        if need_shutdown:
            rclpy.shutdown()


def _prepare_residual(kin, target_pos, target_R, q_seed, joint_center, half_range):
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
            0.005 * center_err,
        ])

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
        seeds.append(np.clip(current_joints + rng.normal(0.0, np.deg2rad(20.0), size=7), lower_safe, upper_safe))

    for _ in range(candidate_count):
        seeds.append(rng.uniform(lower_safe, upper_safe))

    candidates = []
    attempts = 0
    rejected_pose = 0
    duplicates = 0

    for q_seed in seeds:
        attempts += 1
        result = least_squares(
            _prepare_residual(kin, target_pos, target_R, q_seed, joint_center, half_range),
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

        duplicate = False
        for old in candidates:
            if np.linalg.norm(wrap_to_pi(q - old)) < np.deg2rad(3.0):
                duplicate = True
                break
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


class StaticJointStatePublisher(Node):
    def __init__(self, joint_names, q, publish_topic="/joint_states"):
        super().__init__("prepare_pose_joint_state_publisher")
        self.joint_names = list(joint_names)
        self.q = list(map(float, q))
        self.pub = self.create_publisher(JointState, publish_topic, 10)
        self.timer = self.create_timer(0.05, self.publish_once)

    def publish_once(self):
        msg = JointState()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.name = self.joint_names
        msg.position = self.q
        self.pub.publish(msg)


def print_top_candidates(evaluated, limit=5):
    print("\n========== TOP CANDIDATES ==========")
    for rank, item in enumerate(evaluated[:limit], start=1):
        score = item["score"]
        print(
            f"rank={rank} total={score['total']:.6f} path={score['path_cost']:.6f} "
            f"jump={score['jump_cost']:.6f} joint1_range={score['joint1_range_deg']:.3f}deg "
            f"min_margin={score['min_margin_deg']:.3f}deg wrist={score['wrist_cost']:.6f} "
            f"current={score['current_cost']:.6f}"
        )
        print("  q_prepare deg:")
        q_deg = np.rad2deg(item["q_prepare"])
        for i, name in enumerate(ACTIVE_JOINT_NAMES):
            print(f"    {name}: {q_deg[i]:.3f}°")
    print("====================================\n")


def print_final_report(best, kin, target_pos, target_R, plane_angle_deg, current_joints, lower_raw, upper_raw):
    q = best["q_prepare"]
    score = best["score"]
    pos_err, rot_err, T = pose_errors(kin, q, target_pos, target_R)
    R_now = T[:3, :3]
    y_axis = R_now[:, 1]
    z_axis = R_now[:, 2]
    base_x = np.array([1.0, 0.0, 0.0])
    base_y = np.array([0.0, 1.0, 0.0])
    actual_y_dot_base_x = float(np.dot(y_axis, base_x))
    actual_plane_angle = np.rad2deg(np.arcsin(np.clip(float(np.abs(np.dot(z_axis, base_y))), 0.0, 1.0)))
    min_raw_margin = float(np.rad2deg(np.min(joint_margins(q, lower_raw, upper_raw))))

    print("\n========== BEST CANDIDATE ==========")
    print("current_joints deg:")
    current_deg = np.rad2deg(current_joints)
    for i, name in enumerate(ACTIVE_JOINT_NAMES):
        print(f"  {name}: {current_deg[i]:.3f}°")
    print("\ntarget_prepare:")
    print("  position:", target_pos)
    print("  plane_angle:", plane_angle_deg)
    print("  target_R:")
    print(target_R)
    print("\nq_prepare deg:")
    q_deg = np.rad2deg(q)
    for i, name in enumerate(ACTIVE_JOINT_NAMES):
        print(f"  {name}: {q_deg[i]:.3f}°")
    print(f"\nprepare position error mm: {pos_err * 1000.0:.6f}")
    print(f"prepare rotation error deg: {np.rad2deg(rot_err):.6f}")
    print(f"min joint margin deg: {min_raw_margin:.6f}")

    print("\nfuture preview score:")
    for key in ["total", "path_cost", "jump_cost", "joint1_range_deg", "min_margin_deg", "wrist_cost", "current_cost"]:
        print(f"  {key}: {score[key]:.6f}")

    print("\nconstraint check:")
    print("  tcp_y dot base_X:", float(actual_y_dot_base_x))
    print("  actual plane angle deg:", float(actual_plane_angle))
    print("====================================\n")


def parse_args():
    parser = argparse.ArgumentParser(description="Select best prepare pose for future tofu cut preview")
    parser.add_argument("--x", type=float, default=0.35)
    parser.add_argument("--y", type=float, default=0.10)
    parser.add_argument("--z", type=float, default=0.40)
    parser.add_argument("--plane-angle-deg", type=float, default=90.0)
    parser.add_argument("--base-link", type=str, default="AR5-5_07R-W4C1C1_base")
    parser.add_argument("--tip-link", type=str, default="AR5-5_07R-W4C1C1_link7")
    parser.add_argument("--cut-depth", type=float, default=0.017)
    parser.add_argument("--preview-steps", type=int, default=8)
    parser.add_argument("--candidate-count", type=int, default=80)
    parser.add_argument("--safety-margin-deg", type=float, default=15.0)
    parser.add_argument("--joint-state-timeout", type=float, default=1.0)
    parser.add_argument("--no-rviz", action="store_true")
    parser.add_argument("--publish-once", action="store_true")
    parser.add_argument("--publish-topic", type=str, default="/joint_states",
                        help="Topic to publish joint states (default: /joint_states)")
    return parser.parse_args()


def main():
    args = parse_args()

    kin = OfflineURDFKinematics(
        urdf_path=URDF_PATH,
        active_joint_names=ACTIVE_JOINT_NAMES,
        base_link=args.base_link,
        tip_link=args.tip_link,
    )

    lower, upper = kin.joint_bounds()
    lower_safe, upper_safe = make_safe_bounds(lower, upper, np.deg2rad(args.safety_margin_deg))

    current_joints = get_current_joints_from_joint_states(ACTIVE_JOINT_NAMES, timeout_sec=args.joint_state_timeout)
    if current_joints is None:
        current_joints = np.clip(Q_HOME, lower_safe, upper_safe)
        print("[WARN] no /joint_states received, use q_home as current_joints")
    else:
        current_joints = np.clip(current_joints, lower_safe, upper_safe)

    target_pos = np.array([args.x, args.y, args.z], dtype=float)
    target_R = build_target_rotation_from_constraints(args.plane_angle_deg)

    print("\n========== CURRENT / TARGET ==========")
    print("current_joints deg:")
    print(np.rad2deg(current_joints))
    print("target_prepare position:", target_pos)
    print("target_prepare plane_angle:", args.plane_angle_deg)
    print("target_R:")
    print(target_R)
    print("======================================\n")

    candidates, candidate_stats = solve_prepare_candidates(
        kin=kin,
        target_pos=target_pos,
        target_R=target_R,
        current_joints=current_joints,
        lower_safe=lower_safe,
        upper_safe=upper_safe,
        candidate_count=args.candidate_count,
    )
    if len(candidates) == 0:
        raise RuntimeError("target_prepare has no IK solution inside safe bounds")
    if len(candidates) < 2:
        print("[WARN] only 1 candidate found, future selection may be weak")

    preview_poses = generate_cut_preview_poses(target_pos, target_R, args.cut_depth, args.preview_steps)
    evaluated = []
    preview_failures = 0
    margin_rejects = 0

    for q_prepare in candidates:
        rollout = rollout_cut_preview(kin, preview_poses, q_prepare, lower_safe, upper_safe)
        if not rollout["success"]:
            preview_failures += 1
            continue
        score = score_preview_trajectory(
            q_traj=rollout["q_traj"],
            lower_safe=lower_safe,
            upper_safe=upper_safe,
            q_prepare=q_prepare,
            current_joints=current_joints,
            lower_raw=lower,
            upper_raw=upper,
        )
        if score["min_margin_deg"] < args.safety_margin_deg - 1e-6:
            margin_rejects += 1
            continue
        evaluated.append({"q_prepare": q_prepare, "q_traj": rollout["q_traj"], "score": score})

    print("\n========== CANDIDATE SUMMARY ==========")
    print("seeds tried:", candidate_stats["seeds_tried"])
    print("valid prepare candidates:", candidate_stats["valid_prepare_candidates"])
    print("prepare rejected by pose:", candidate_stats["rejected_pose"])
    print("prepare duplicates:", candidate_stats["duplicates"])
    print("preview failures:", preview_failures)
    print("preview margin rejects:", margin_rejects)
    print("preview success candidates:", len(evaluated))
    print("=======================================\n")

    if not evaluated:
        raise RuntimeError("No prepare candidate can execute cut preview")

    evaluated.sort(key=lambda item: item["score"]["total"])
    best = evaluated[0]
    print_top_candidates(evaluated[:5])
    print_final_report(best, kin, target_pos, target_R, args.plane_angle_deg, current_joints, lower, upper)

    if args.no_rviz:
        return

    rclpy.init()
    all_joint_names = list(ACTIVE_JOINT_NAMES) + HAND_JOINT_NAMES
    all_joint_positions = np.concatenate([best["q_prepare"], HAND_JOINT_DEFAULT_POSITIONS])
    node = StaticJointStatePublisher(all_joint_names, all_joint_positions, args.publish_topic)
    print(f"Publishing {args.publish_topic} (7 arm + 6 hand joints). Open RViz RobotModel to see best_q_prepare.")
    try:
        if args.publish_once:
            rclpy.spin_once(node, timeout_sec=0.2)
        else:
            rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
