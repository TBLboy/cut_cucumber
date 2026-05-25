#!/usr/bin/env python3
"""Move real xCore arm to best prepare pose with cut preview scoring.

Target positions are in **TCP** (tool center point) coordinate frame.
TCP offset (flange→knife center) is loaded from cuttofo_config.yaml.

Usage:
  # Specify target TCP position
  ros2 run cuttofo_xcore execute_prepare_pose --x 0.35 --y 0.10 --z 0.40 --plane-angle-deg 40

  # Keep current TCP position, only adjust orientation
  ros2 run cuttofo_xcore execute_prepare_pose --plane-angle-deg 40

  # Dry-run: print the plan without moving
  ros2 run cuttofo_xcore execute_prepare_pose --x 0.35 --y 0.10 --z 0.40 --dry-run

Prerequisites:
  xcore_controller_node must be running for the target arm.
  e.g.: ros2 run dexbot_bottom_layer xcore_controller_node
          --ros-args -p robot_ip:=192.168.2.161 -p arm_side:=right
"""

from __future__ import annotations

import argparse
import logging
import os
import sys

import numpy as np
from scipy.spatial.transform import Rotation as R

import rclpy
from rclpy.node import Node

from cuttofo_xcore.xcore_arm_adapter import XcoreArmAdapter
from cuttofo_xcore.config_loader import get_arm_config
from cuttofo_xcore.prepare_pose_selector import (
    build_target_rotation_from_constraints,
    make_safe_bounds,
    solve_prepare_candidates,
    generate_cut_preview_poses,
    rollout_cut_preview,
    score_preview_trajectory,
    pose_errors,
    print_top_candidates,
    print_final_report,
    Q_HOME,
)
from cuttofo_xcore.xcore_sdk_kinematics import XcoreSdkKinematics

logger = logging.getLogger(__name__)


def parse_args():
    parser = argparse.ArgumentParser(
        description="Move xCore arm to best prepare pose with cut preview scoring"
    )
    parser.add_argument("--x", type=float, default=None, help="Target TCP X in base frame (m)")
    parser.add_argument("--y", type=float, default=None, help="Target TCP Y in base frame (m)")
    parser.add_argument("--z", type=float, default=None, help="Target TCP Z in base frame (m)")
    parser.add_argument("--plane-angle-deg", type=float, default=40.0,
                        help="Plane angle (default: %(default)s)")
    parser.add_argument("--cut-depth", type=float, default=0.017,
                        help="Cut depth in meters (default: %(default)s)")
    parser.add_argument("--preview-steps", type=int, default=15,
                        help="Preview trajectory steps (default: %(default)s)")
    parser.add_argument("--candidate-count", type=int, default=240,
                        help="IK candidate count (default: %(default)s)")
    parser.add_argument("--safety-margin-deg", type=float, default=15.0,
                        help="Joint limit safety margin deg (default: %(default)s)")
    parser.add_argument("--arm-side", type=str, default="right",
                        choices=["right", "left"], help="Arm side (default: %(default)s)")
    parser.add_argument("--dry-run", action="store_true",
                        help="Print plan without moving the arm")
    parser.add_argument("--speed", type=float, default=0.3,
                        help="Joint move speed (default: %(default)s)")
    return parser.parse_args()


def print_separator(title: str):
    n = 70
    print(f"\n{'=' * n}")
    print(f"  {title}")
    print(f"{'=' * n}\n")


def main():
    args = parse_args()

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(name)s] %(levelname)s: %(message)s",
        datefmt="%H:%M:%S",
    )

    arm_cfg = get_arm_config(args.arm_side)
    tcp_offset = np.array(arm_cfg.get("tcp_offset", [0.0, 0.0, 0.0]), dtype=float)
    cfg = arm_cfg.get("config", {})
    phase1_robot_cfg = cfg.get("phase1_grab", {}).get("robot", {})
    robot_ip = str(
        phase1_robot_cfg.get(f"{args.arm_side}_ip", phase1_robot_cfg.get("right_ip", "192.168.2.161"))
    )
    xcore_local_ip = os.environ.get("DEXBOT_XCORE_LOCAL_IP", "")
    xcore_robot_class = os.environ.get("DEXBOT_XCORE_ROBOT_CLASS", "xMateErProRobot")

    print_separator(f"机械臂配置: {args.arm_side} 臂")
    print(f"  namespace:       {arm_cfg['namespace']}")
    print(f"  robot_ip:        {robot_ip}")
    print(f"  xcore_local_ip:  {xcore_local_ip or '(auto)'}")
    print(f"  robot_class:     {xcore_robot_class}")
    print(f"  q_home_deg:      {arm_cfg['q_home_deg']}")
    print(f"  tcp_offset:      ({tcp_offset[0]*1000:.1f}, {tcp_offset[1]*1000:.1f}, {tcp_offset[2]*1000:.1f}) mm")

    kin = XcoreSdkKinematics(
        robot_ip=robot_ip,
        local_ip=xcore_local_ip,
        robot_class=xcore_robot_class,
    )

    lower_raw, upper_raw = kin.joint_bounds()
    safety_rad = np.deg2rad(args.safety_margin_deg)
    lower_safe, upper_safe = make_safe_bounds(lower_raw, upper_raw, safety_rad)

    rclpy.init()
    node = Node("execute_prepare_pose")
    arm = XcoreArmAdapter(node, namespace="", arm_side=args.arm_side)

    print_separator("连接 xCore 控制器")
    if not arm.connect(timeout=10.0):
        logger.error("无法连接到 xCore 控制器。请确保 xcore_controller_node 正在运行。")
        rclpy.shutdown()
        return 1
    logger.info("xCore 控制器连接成功")

    current_joints = arm.get_joints()
    if current_joints is None:
        logger.warning("无法读取当前关节角，使用 Q_HOME")
        current_joints = np.clip(Q_HOME, lower_safe, upper_safe)
    else:
        current_joints = np.clip(current_joints, lower_safe, upper_safe)
        logger.info("当前关节角 (deg): %s", np.rad2deg(current_joints).round(2).tolist())

    # Get current TCP pose from adapter (already includes tcp_offset compensation)
    current_tcp_pose = arm.get_pose()
    if current_tcp_pose is None:
        logger.error("无法读取当前 TCP 位姿")
        rclpy.shutdown()
        return 1

    tcp_pos, tcp_eul = current_tcp_pose
    tcp_pos = np.array(tcp_pos)
    logger.info("当前 TCP 位姿:  pos=(%.4f, %.4f, %.4f) eul_xyz=(%.4f, %.4f, %.4f)",
                *tcp_pos, *tcp_eul)

    # Compute current flange position for reference
    R_current = R.from_euler("xyz", tcp_eul).as_matrix()
    flange_pos = tcp_pos - R_current @ tcp_offset
    logger.info("当前法兰位姿:  pos=(%.4f, %.4f, %.4f)", *flange_pos)

    has_explicit_pos = all(v is not None for v in [args.x, args.y, args.z])
    if has_explicit_pos:
        target_pos = np.array([args.x, args.y, args.z], dtype=float)
        logger.info("目标 TCP 位置 (用户指定): (%.4f, %.4f, %.4f)", *target_pos)
    else:
        target_pos = tcp_pos.copy()
        logger.info("目标 TCP 位置 (保持当前): (%.4f, %.4f, %.4f)", *target_pos)

    target_R = build_target_rotation_from_constraints(args.plane_angle_deg)
    logger.info("目标旋转 (plane_angle=%s°):\n%s", args.plane_angle_deg, target_R)

    # Convert TCP target to flange target for IK (same logic as adapter)
    flange_target_pos = target_pos - target_R @ tcp_offset

    pos_err, rot_err, _ = pose_errors(kin, current_joints, flange_target_pos, target_R)
    logger.info("当前距目标(法兰): pos_err=%.4f m, rot_err=%.4f deg",
                pos_err, np.rad2deg(rot_err))

    print_separator("IK 多候选求解")
    candidates, candidate_stats = solve_prepare_candidates(
        kin=kin,
        target_pos=flange_target_pos,
        target_R=target_R,
        current_joints=current_joints,
        lower_safe=lower_safe,
        upper_safe=upper_safe,
        candidate_count=args.candidate_count,
    )
    if len(candidates) == 0:
        logger.error("目标位姿在安全边界内无 IK 解")
        arm.disconnect()
        rclpy.shutdown()
        return 1
    logger.info("IK 候选: seeds_tried=%d valid=%d rejected=%d duplicates=%d",
                candidate_stats["seeds_tried"], candidate_stats["valid_prepare_candidates"],
                candidate_stats["rejected_pose"], candidate_stats["duplicates"])

    print_separator("切预览轨迹仿真")
    # Preview uses flange target positions (cut trajectory in flange space)
    preview_poses = generate_cut_preview_poses(
        flange_target_pos, target_R, args.cut_depth, args.preview_steps,
    )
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
            lower_raw=lower_raw,
            upper_raw=upper_raw,
        )
        if score["min_margin_deg"] < args.safety_margin_deg - 1e-6:
            margin_rejects += 1
            continue
        evaluated.append({"q_prepare": q_prepare, "q_traj": rollout["q_traj"], "score": score})

    logger.info("预览: candidates=%d failure=%d margin_reject=%d success=%d",
                len(candidates), preview_failures, margin_rejects, len(evaluated))

    if not evaluated:
        logger.error("没有候选能通过切预览仿真")
        arm.disconnect()
        rclpy.shutdown()
        return 1

    evaluated.sort(key=lambda item: item["score"]["total"])
    best = evaluated[0]
    best_q = best["q_prepare"]

    print_separator("最优候选位姿")
    print_top_candidates(evaluated[:5])
    print_final_report(best, kin, flange_target_pos, target_R,
                       args.plane_angle_deg, current_joints, lower_raw, upper_raw)

    best_fk = arm.compute_fk(best_q)
    if best_fk is not None:
        bp, be = best_fk
        logger.info("FK 验证(TCP):   pos=(%.4f, %.4f, %.4f) eul=(%.4f, %.4f, %.4f)",
                    *bp, *be)
        tcp_err = np.linalg.norm(np.array(bp) - target_pos)
        logger.info("TCP 位置误差:   %.4f mm", tcp_err * 1000)

    if args.dry_run:
        logger.info("DRY RUN: 不执行运动")
        print("\n  使用 --dry-run 模式，未移动机械臂。\n")
    else:
        print_separator("执行运动")
        logger.info("运动至最优候选位姿...")

        if not arm.enable_arm(True):
            logger.error("上电失败")
            arm.disconnect()
            rclpy.shutdown()
            return 1

        if not arm.move_to_joints(best_q, speed=args.speed):
            logger.error("运动失败")
            arm.disconnect()
            rclpy.shutdown()
            return 1

        arrived, max_err = arm.verify_arrival(best_q, tolerance_deg=2.0, timeout_s=10.0)
        if arrived:
            logger.info("到位成功, 最大误差=%.2f°", max_err)
        else:
            logger.warning("到位超时, 最大误差=%.2f°", max_err)

    arm.disconnect()
    rclpy.shutdown()
    return 0


if __name__ == "__main__":
    sys.exit(main())
