from __future__ import annotations

import time
from typing import TYPE_CHECKING

import numpy as np
from geometry_msgs.msg import Pose

from cuttofo_skill_common.arm.xcore_arm_adapter import XcoreArmAdapter
from cuttofo_skill_common.config.loader import get_arm_config, mirror_rotmat
from cuttofo_skill_tofu_prepare.tofu_prepare_config import get_prepare_profile
from cuttofo_skill_common.errors import ErrorModule, build_biz_error, format_error_msg
from cuttofo_skill_common.geometry.tofu_geometry import (
    build_rotation_with_edge_dir,
    build_target_rotation_from_constraints,
    compute_tcp_target_from_corners,
    rotation_to_euler,
)
from cuttofo_skill_common.kinematics.offline_urdf_kinematics import OfflineURDFKinematics
from cuttofo_skill_common.kinematics.prepare_solver import (
    Q_HOME,
    generate_cut_preview_poses,
    make_safe_bounds,
    rollout_cut_preview,
    score_preview_trajectory,
    solve_prepare_candidates,
)
from cuttofo_skill_common.config.loader import get_urdf_path
from cuttofo_skill_common.perception.vision_geometry_tracker import VisionGeometryTracker
from cuttofo_skill_tofu_prepare.tofu_prepare_vision_offset import (
    apply_cucumber_prepare_target_offsets,
)

if TYPE_CHECKING:
    from rclpy.node import Node


def _fail(result, stage: str, detail: str, profile: str = ""):
    desc = build_biz_error(ErrorModule.TOFU_PREPARE, stage, detail, profile=profile)
    result.success = False
    result.message = format_error_msg(desc)
    result.error_code = int(desc.code)
    result.error_tag = str(desc.tag)
    result.stage_path = str(desc.context.stage_path)
    return result


def execute_prepare(goal, node: Node, vision_tracker: VisionGeometryTracker, feedback_cb):
    from cuttofo_skill_interfaces.action import ExecuteTofuPrepare

    result = ExecuteTofuPrepare.Result()
    profile_name = (goal.profile or "first_cut").strip() or "first_cut"
    profile = get_prepare_profile(profile_name)
    arm_cfg = get_arm_config()

    feedback_cb("connecting", 0.0, [])
    arm = XcoreArmAdapter(node, namespace=arm_cfg["namespace"], arm_side=arm_cfg["side"])
    if not arm.connect():
        return _fail(result, "connecting", "Failed to connect to xCore services", profile_name)
    if not arm.enable_arm(True):
        return _fail(result, "enable_arm", "Failed to enable arm", profile_name)

    plane_angle = float(goal.plane_angle_deg) if goal.plane_angle_deg else float(profile.get("plane_angle_deg", 40.0))
    edge_align = bool(goal.edge_align) if goal.edge_align else bool(profile.get("edge_align", False))
    offset_a = float(goal.offset_a) if goal.offset_a else float(profile.get("offset_a", 0.03))
    vertical_offset = float(goal.vertical_offset) if goal.vertical_offset else float(profile.get("vertical_offset", 0.03))
    offset_x = float(profile.get("offset_x", 0.0))
    candidate_count = int(goal.candidate_count) if goal.candidate_count > 0 else int(profile.get("candidate_count", 240))
    preview_steps = int(goal.preview_steps) if goal.preview_steps > 0 else int(profile.get("preview_steps", 15))
    cut_depth = float(goal.cut_depth) if goal.cut_depth > 0 else float(profile.get("cut_depth", 0.017))
    safety_margin_deg = float(goal.safety_margin_deg) if goal.safety_margin_deg > 0 else float(
        profile.get("safety_margin_deg", 15.0)
    )
    joint_speed = float(goal.joint_speed) if goal.joint_speed > 0 else float(profile.get("joint_speed", 0.3))
    arrival_tol = float(goal.arrival_tolerance_deg) if goal.arrival_tolerance_deg > 0 else float(
        profile.get("arrival_tolerance_deg", 2.0)
    )
    arrival_timeout = float(goal.arrival_timeout_s) if goal.arrival_timeout_s > 0 else float(
        profile.get("arrival_timeout_s", 10.0)
    )
    fk_verify = bool(goal.fk_verify)
    use_vision = bool(goal.use_vision)
    vision_timeout = float(goal.timeout_s) if goal.timeout_s > 0 else 5.0

    if use_vision:
        feedback_cb("waiting_tofu", 0.1, [])
        class_filter = str(profile.get("class_filter", "")).strip() or None
        min_buf = profile.get("min_buffer_frames")
        vision_tracker.configure(
            class_filter=class_filter,
            offset_a=offset_a,
            vertical_offset=vertical_offset,
            offset_x=offset_x,
            min_buffer_frames=int(min_buf) if min_buf is not None else None,
        )
        vision_settle = float(
            profile.get("vision_settle_before_acquire_sec")
            or profile.get("vision_settle_after_hold_sec", 0.0)
            or 0.0
        )
        if vision_settle > 0.0:
            node.get_logger().info(
                f"prepare:{profile_name} vision settle {vision_settle:.1f}s before acquire …"
            )
            time.sleep(vision_settle)
        prefer_shared = bool(profile.get("use_shared_hold_geometry", False))
        shared_max_age = float(profile.get("shared_hold_geometry_max_age_s", 120.0))
        tofu = vision_tracker.wait_valid(
            vision_timeout,
            prefer_shared_hold_geometry=prefer_shared,
            shared_max_age_s=shared_max_age,
        )
        if tofu is None:
            detail = (
                "No valid vision geometry within timeout "
                f"({vision_tracker._objects_topic}); {vision_tracker.diagnostics_summary()}"
            )
            return _fail(result, "waiting_tofu", detail, profile_name)
        if len(tofu.top_corners) >= 4:
            corners_4 = np.array([[p.x, p.y, p.z] for p in tofu.top_corners[:4]], dtype=float)
            target_pos = compute_tcp_target_from_corners(
                corners_4,
                offset_a=offset_a,
                vertical_offset=vertical_offset,
                offset_x=offset_x,
            )
        else:
            target_pos = np.array([tofu.tcp_target.x, tofu.tcp_target.y, tofu.tcp_target.z])
        if profile_name == "cucumber":
            target_pos = apply_cucumber_prepare_target_offsets(target_pos, tofu, profile, node)
        if edge_align:
            edge_dir = np.array([tofu.edge_dir.x, tofu.edge_dir.y, tofu.edge_dir.z])
            target_R = build_rotation_with_edge_dir(plane_angle, edge_dir)
        else:
            target_R = build_target_rotation_from_constraints(plane_angle)
            if arm_cfg["side"] == "left":
                target_R = mirror_rotmat(target_R)
    else:
        p = goal.manual_target_pose.position
        target_pos = np.array([p.x, p.y, p.z])
        target_R = build_target_rotation_from_constraints(plane_angle)
        if arm_cfg["side"] == "left":
            target_R = mirror_rotmat(target_R)

    feedback_cb("computing_ik", 0.3, [])
    tcp_offset = np.array(arm_cfg.get("tcp_offset", [0.0, 0.0, 0.0]), dtype=float)
    kin = OfflineURDFKinematics(
        urdf_path=get_urdf_path(arm_cfg),
        active_joint_names=arm_cfg["urdf"]["joint_names"],
        base_link=arm_cfg["urdf"]["base_link"],
        tip_link=arm_cfg["urdf"]["tip_link"],
    )
    flange_target_pos = target_pos - target_R @ tcp_offset
    current_joints = arm.get_joints()
    lower_raw, upper_raw = kin.joint_bounds()
    safety_rad = np.deg2rad(safety_margin_deg)
    try:
        lower_safe, upper_safe = make_safe_bounds(lower_raw, upper_raw, safety_rad)
    except ValueError as exc:
        return _fail(result, "computing_ik", f"Invalid IK safety bounds: {exc}", profile_name)

    if current_joints is None:
        current_joints = np.clip(Q_HOME, lower_safe, upper_safe)
    else:
        current_joints = np.clip(np.asarray(current_joints, dtype=float), lower_safe, upper_safe)

    candidates, stats = solve_prepare_candidates(
        kin=kin,
        target_pos=flange_target_pos,
        target_R=target_R,
        current_joints=current_joints,
        lower_safe=lower_safe,
        upper_safe=upper_safe,
        candidate_count=candidate_count,
    )
    node.get_logger().info(
        f"Prepare IK profile={profile_name}: seeds={stats['seeds_tried']} "
        f"valid={stats['valid_prepare_candidates']} rejected={stats['rejected_pose']}"
    )
    if not candidates:
        return _fail(result, "computing_ik", "ik_no_solution: valid_candidates=0", profile_name)

    feedback_cb("previewing_cut", 0.45, [])
    preview_poses = generate_cut_preview_poses(flange_target_pos, target_R, cut_depth, preview_steps)
    evaluated = []
    for q_prepare in candidates:
        rollout = rollout_cut_preview(kin, preview_poses, q_prepare, lower_safe, upper_safe)
        if not rollout["success"]:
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
        if score["min_margin_deg"] < safety_margin_deg - 1e-6:
            continue
        evaluated.append({"q_prepare": q_prepare, "score": score})

    if not evaluated:
        return _fail(result, "previewing_cut", "no_candidate_passed_cut_preview", profile_name)

    evaluated.sort(key=lambda item: item["score"]["total"])
    joints = evaluated[0]["q_prepare"]

    if fk_verify:
        feedback_cb("fk_verify", 0.55, joints.tolist())
        fk_result = arm.compute_fk(joints)
        if fk_result is not None:
            fk_pos, _ = fk_result
            pos_err = np.linalg.norm(np.array(fk_pos) - target_pos) * 1000.0
            result.position_error_mm = pos_err
            if pos_err > 5.0:
                return _fail(
                    result,
                    "fk_verify",
                    f"fk_position_error_mm={pos_err:.2f}>5.0",
                    profile_name,
                )

    feedback_cb("moving", 0.6, joints.tolist())
    if not arm.move_to_joints(joints, speed=joint_speed, block=True):
        return _fail(result, "moving", "move_to_joints_failed", profile_name)

    feedback_cb("verifying", 0.9, joints.tolist())
    arrived, error_deg = arm.verify_arrival(joints, tolerance_deg=arrival_tol, timeout_s=arrival_timeout)
    if not arrived:
        return _fail(
            result,
            "verifying",
            f"arrival_verification_failed error_deg={error_deg:.2f}",
            profile_name,
        )

    result.success = True
    result.message = "Success"
    result.error_code = 0
    result.error_tag = ""
    result.stage_path = f"tofu_prepare:done"
    result.reached_joints = joints.tolist()
    reached_pose = Pose()
    reached_pose.position.x = float(target_pos[0])
    reached_pose.position.y = float(target_pos[1])
    reached_pose.position.z = float(target_pos[2])
    result.reached_tcp_pose = reached_pose
    return result
