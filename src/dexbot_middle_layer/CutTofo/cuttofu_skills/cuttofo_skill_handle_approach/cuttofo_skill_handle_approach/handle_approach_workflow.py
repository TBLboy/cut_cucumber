from __future__ import annotations

import math
import time
from typing import TYPE_CHECKING, Callable, Optional, Tuple

import numpy as np
from geometry_msgs.msg import Pose

from cuttofo_skill_handle_approach.handle_approach_config import (
    geometry_from_profile,
    get_approach_profile,
    workflow_defaults,
)
from cuttofo_skill_handle_approach.handle_approach_executor import Phase1RobotExecutor
from cuttofo_skill_handle_approach.handle_approach_perception import (
    HandlePerceptionLock,
    default_calibration_path,
)
from cuttofo_skill_handle_approach.handle_approach_planner import (
    plan_handle_approach,
    plan_post_grasp_tcp_target,
    post_grasp_tcp_y_axis_label,
)

if TYPE_CHECKING:
    from cuttofo_skill_common.perception import VisionPromptClient
    from rclpy.node import Node


def _fail(result, stage: str, message: str, code: int = 3409) -> object:
    result.success = False
    result.message = message
    result.error_code = int(code)
    result.error_tag = stage
    result.stage_path = f"handle_approach:{stage}"
    return result


def _fmt_err_m(err_m: float | None) -> str:
    if err_m is None:
        return "tcp_err=?"
    return f"tcp_err={err_m * 1000.0:.1f}mm"


def _log_approach_plan(
    node: Node,
    *,
    tcp_pos: np.ndarray,
    handle_xyz: Tuple[float, float, float],
    sequence_spec: dict,
    ik_tol_m: float,
) -> None:
    xh, yh, zh = handle_xyz
    handle = np.array([xh, yh, zh], dtype=float)
    dist_mm = float(np.linalg.norm(tcp_pos - handle)) * 1000.0
    node.get_logger().info(
        f"approach plan: start_tcp=({tcp_pos[0]:.4f},{tcp_pos[1]:.4f},{tcp_pos[2]:.4f}) "
        f"handle=({xh:.4f},{yh:.4f},{zh:.4f}) dist_to_handle={dist_mm:.1f}mm "
        f"ik_tol={ik_tol_m * 1000.0:.1f}mm"
    )
    for i, wp in enumerate(sequence_spec.get("waypoints", [])):
        px, py, pz = float(wp["x"]), float(wp["y"]), float(wp["z"])
        label = str(wp.get("label", f"{i + 1}/?")).strip()
        step_mm = float(np.linalg.norm(np.array([px, py, pz]) - tcp_pos)) * 1000.0
        node.get_logger().info(
            f"approach waypoint[{i + 1}] {label} "
            f"target=({px:.4f},{py:.4f},{pz:.4f}) Δfrom_start={step_mm:.1f}mm"
        )


def _pose_from_msg(pose: Pose) -> Optional[Tuple[float, float, float]]:
    px = float(pose.position.x)
    py = float(pose.position.y)
    pz = float(pose.position.z)
    if not all(math.isfinite(v) for v in (px, py, pz)):
        return None
    if abs(px) + abs(py) + abs(pz) < 1e-5:
        return None
    return px, py, pz


def execute_handle_approach(
    goal,
    node: Node,
    *,
    feedback_cb: Callable[[str, float], None],
    cancel_check: Callable[[], bool],
    perception_lock: HandlePerceptionLock | None,
    vision_prompt: VisionPromptClient | None = None,
    perception_text_prompt: str = "",
    prompt_settle_sec: float = 0.35,
    executor: Phase1RobotExecutor,
    hand_o6_preshape_torque: float = 5.0,
    publish_phase1_complete: Callable[[bool], None] | None = None,
):
    from cuttofo_skill_interfaces.action import ExecuteHandleApproach

    result = ExecuteHandleApproach.Result()
    defaults = workflow_defaults()
    profile_name = (goal.profile or defaults["default_profile"]).strip() or defaults["default_profile"]
    try:
        profile = get_approach_profile(profile_name)
    except KeyError as exc:
        return _fail(result, "config", str(exc), 3401)

    geom = geometry_from_profile(profile, defaults)
    lock_timeout = (
        float(goal.lock_timeout_s)
        if float(goal.lock_timeout_s) > 0.0
        else float(defaults["lock_timeout_s"])
    )
    use_perception = bool(goal.use_perception)

    feedback_cb("connecting", 0.02)
    if cancel_check():
        return _fail(result, "cancelled", "cancelled before connect", 3410)
    if not executor.connect():
        return _fail(result, "connecting", "robot connect failed", 3402)

    if geom.pre_grasp_o6_enable:
        feedback_cb("pre_grasp_hand_preshape", 0.04)
        if cancel_check():
            return _fail(result, "cancelled", "cancelled before pre-grasp hand preshape", 3410)
        if not executor.set_o6_pose(
            geom.pre_grasp_o6_degrees_csv,
            torque=hand_o6_preshape_torque,
        ):
            return _fail(result, "pre_grasp_hand", "O6 preshape failed", 3408)

    if geom.pre_grasp_joint_preplace_enable:
        feedback_cb("pre_grasp_joint_preplace", 0.06)
        if cancel_check():
            return _fail(result, "cancelled", "cancelled before pre-grasp joint preplace", 3410)
        if not executor.move_abs_joints_rad(geom.pre_grasp_joint_preplace_rad_csv):
            return _fail(result, "pre_grasp_joint_preplace", "MoveAbsJ pre-grasp preplace failed", 3407)

    try:
        feedback_cb("locking", 0.08)
        handle_xyz: Optional[Tuple[float, float, float]] = None
        if use_perception:
            if perception_lock is None:
                return _fail(
                    result,
                    "locking",
                    "use_perception=true but perception_subscribe_enable is false in yaml",
                    3403,
                )
            prompt = (perception_text_prompt or "").strip()
            if not prompt:
                kw = str(defaults.get("handle_class_keywords", "")).split(",")
                prompt = (kw[0].strip() if kw else "") or "wooden cleaver knife"
            if vision_prompt is not None:
                feedback_cb("vision_prompt", 0.06)
                if cancel_check():
                    return _fail(result, "cancelled", "cancelled before vision prompt", 3410)
                vision_prompt.publish_prompt(prompt, source="handle_approach")
                settle = max(0.0, float(prompt_settle_sec))
                if settle > 0.0:
                    time.sleep(settle)
            perception_lock.reset()
            handle_xyz = perception_lock.wait_locked(lock_timeout, cancel_check=cancel_check)
            if handle_xyz is None:
                if cancel_check():
                    return _fail(result, "cancelled", "cancelled during lock", 3410)
                return _fail(
                    result,
                    "locking",
                    f"handle lock timeout ({lock_timeout:.1f}s)",
                    3404,
                )
        else:
            handle_xyz = _pose_from_msg(goal.handle_pose)
            if handle_xyz is None:
                return _fail(
                    result,
                    "locking",
                    "handle_pose invalid; set use_perception or provide Body_Base_link pose",
                    3405,
                )

        xh, yh, zh = handle_xyz
        node.get_logger().info(
            f"handle center ({xh:.4f}, {yh:.4f}, {zh:.4f}) profile={profile_name}"
        )
        feedback_cb("handle_locked", 0.12)

        tcp_pos, tcp_quat = executor.read_tcp_pose()
        if tcp_pos is None or tcp_quat is None:
            return _fail(result, "read_tcp", "cannot read current TCP from robot", 3406)

        plan = plan_handle_approach(xh, yh, zh, tcp_pos, tcp_quat, geom)
        _log_approach_plan(
            node,
            tcp_pos=tcp_pos,
            handle_xyz=(xh, yh, zh),
            sequence_spec=plan.sequence_spec,
            ik_tol_m=float(defaults.get("ik_pos_tol_m", 0.012)),
        )

        def _on_approach_step(
            label: str, px: float, py: float, pz: float, err_m: float | None
        ) -> None:
            node.get_logger().info(
                f"approach done {label} target=({px:.4f},{py:.4f},{pz:.4f}) "
                f"{_fmt_err_m(err_m)}"
            )

        feedback_cb("approach", 0.25)
        if not executor.run_sequence(
            plan.sequence_spec,
            cancel_check=cancel_check,
            step_callback=_on_approach_step,
        ):
            if cancel_check():
                return _fail(result, "cancelled", "cancelled during approach", 3410)
            return _fail(result, "approach", "five-step approach sequence failed", 3407)

        tcp_after, _ = executor.read_tcp_pose()
        if tcp_after is not None:
            handle_pt = np.array([xh, yh, zh], dtype=float)
            err_mm = float(np.linalg.norm(tcp_after - handle_pt)) * 1000.0
            node.get_logger().info(
                f"approach finished tcp=({tcp_after[0]:.4f},{tcp_after[1]:.4f},"
                f"{tcp_after[2]:.4f}) dist_to_handle={err_mm:.1f}mm"
            )

        if geom.post_sequence_o6_grasp_enable:
            feedback_cb("grasp", 0.78)
            if cancel_check():
                return _fail(result, "cancelled", "cancelled before grasp", 3410)
            if not executor.close_o6(geom.hand_o6_close_degrees_csv):
                return _fail(result, "grasp", "O6 grasp failed", 3408)

            tcp_pos, tcp_quat = executor.read_tcp_pose()
            if tcp_pos is None or tcp_quat is None:
                return _fail(result, "retract", "no TCP after grasp", 3406)
            p2 = plan_post_grasp_tcp_target(tcp_pos, tcp_quat, geom)
            if p2 is not None:
                feedback_cb("retract", 0.88)
                axis = post_grasp_tcp_y_axis_label(geom.arm_type)
                node.get_logger().info(
                    f"post_grasp along {axis} → ({p2[0]:.4f},{p2[1]:.4f},{p2[2]:.4f})"
                )
                q = plan.q_fix
                if not executor.move_tcp(
                    float(p2[0]),
                    float(p2[1]),
                    float(p2[2]),
                    q[0],
                    q[1],
                    q[2],
                    q[3],
                ):
                    return _fail(result, "retract", "TCP retract after grasp failed", 3407)
                retract_err = executor.tcp_goal_error_m(float(p2[0]), float(p2[1]), float(p2[2]))
                node.get_logger().info(
                    f"post_grasp done target=({p2[0]:.4f},{p2[1]:.4f},{p2[2]:.4f}) "
                    f"{_fmt_err_m(retract_err)}"
                )

        if geom.post_grasp_joint_home_enable:
            feedback_cb("home", 0.95)
            if cancel_check():
                return _fail(result, "cancelled", "cancelled before joint home", 3410)
            if not executor.move_abs_joints_rad(geom.post_grasp_joint_home_rad_csv):
                return _fail(result, "home", "MoveAbsJ home failed", 3407)

        tcp_pos, tcp_quat = executor.read_tcp_pose()
        if tcp_pos is not None and tcp_quat is not None:
            result.final_tcp_pose.position.x = float(tcp_pos[0])
            result.final_tcp_pose.position.y = float(tcp_pos[1])
            result.final_tcp_pose.position.z = float(tcp_pos[2])
            result.final_tcp_pose.orientation.x = float(tcp_quat[0])
            result.final_tcp_pose.orientation.y = float(tcp_quat[1])
            result.final_tcp_pose.orientation.z = float(tcp_quat[2])
            result.final_tcp_pose.orientation.w = float(tcp_quat[3])

        feedback_cb("done", 1.0)
        result.success = True
        result.message = "handle approach complete"
        result.error_code = 0
        result.error_tag = ""
        result.stage_path = "handle_approach:done"
        if publish_phase1_complete is not None:
            publish_phase1_complete(True)
        return result
    except Exception as exc:
        node.get_logger().error(f"handle approach internal error: {exc}")
        if publish_phase1_complete is not None:
            publish_phase1_complete(False)
        return _fail(result, "internal", f"internal error: {exc}", 3409)
    finally:
        executor.disconnect()
