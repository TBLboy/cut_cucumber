"""Left-arm pick small ingredients → place on plate workflow."""

from __future__ import annotations

import math
import os
import time
from typing import TYPE_CHECKING, Callable, List, Optional, Tuple

import numpy as np
from scipy.spatial.transform import Rotation as R

from cuttofo_skill_common.arm.xcore_direct_executor import XcoreDirectExecutor
from cuttofo_skill_common.config.paths import cuttofo_root, find_ws_root
from cuttofo_skill_common.errors import ErrorModule, build_biz_error, format_error_msg
from cuttofo_skill_common.geometry.dual_arm_transform import right_base_point_to_left
from cuttofo_skill_pick_place.pick_place_config import (
    get_arm_waypoints,
    get_hand_waypoints,
    workflow_defaults,
)

if TYPE_CHECKING:
    from cuttofo_skill_common.perception import VisionPromptClient
    from cuttofo_skill_pick_place.pick_place_perception import PlatePerceptionLock
    from rclpy.node import Node


_ERROR_MODULE = ErrorModule.PICK_PLACE


def _fail(result, stage: str, detail: str, profile: str = ""):
    desc = build_biz_error(_ERROR_MODULE, stage, detail, profile=profile)
    result.success = False
    result.message = format_error_msg(desc)
    result.error_code = int(desc.code)
    result.error_tag = str(desc.tag)
    result.stage_path = str(desc.context.stage_path)
    return result


def _find_waypoint_by_note(waypoints: list, note: str) -> Optional[dict]:
    note_lower = note.strip().lower()
    for wp in waypoints:
        if (wp.get("note") or "").strip().lower() == note_lower:
            return wp
    return None


def _get_o6_angles(hand_wp: dict) -> List[float]:
    return list(map(float, hand_wp.get("angles", [])))


def _angles_csv(hand_wp: dict) -> str:
    angles = _get_o6_angles(hand_wp)
    return ",".join(str(a) for a in angles)


def _merge_node_pick_params(node: Node, defaults: dict) -> dict:
    """Overlay pick-motion keys from ROS parameters when the node declares them."""
    merged = dict(defaults)
    for key in (
        "plate_y_offset_m",
        "plate_x_offset_m",
        "plate_z_offset_m",
        "retract_y_offset_m",
        "nrt_max_step_m",
        "nrt_speed",
        "plate_z_stage_m",
        "sequence_inter_sleep_sec",
        "joint_speed",
        "arrival_tolerance_deg",
        "arrival_timeout_s",
    ):
        if node.has_parameter(key):
            merged[key] = node.get_parameter(key).value
    return merged


def _plan_base_axis_sequence(
    tcp_pos: np.ndarray,
    tcp_quat: np.ndarray,
    axis: str,
    target_value: float,
    *,
    step_m: float,
    inter_sleep_sec: float = 0.05,
    label_prefix: str = "axis",
) -> dict:
    """Straight-line move along one base axis (X/Y/Z fixed on the other two)."""
    axis_key = str(axis).strip().lower()
    axis_idx = {"x": 0, "y": 1, "z": 2}[axis_key]
    anchor = np.asarray(tcp_pos, dtype=float).reshape(3)
    q_fix = [float(v) for v in np.asarray(tcp_quat, dtype=float).reshape(4)]
    v0 = float(anchor[axis_idx])
    v1 = float(target_value)
    span = v1 - v0
    step = max(0.03, float(step_m))
    n_seg = max(1, int(math.ceil(abs(span) / step)))
    waypoints: List[dict] = []
    for i in range(1, n_seg + 1):
        p = anchor.copy()
        p[axis_idx] = v0 + span * (float(i) / float(n_seg))
        waypoints.append(
            {
                "x": float(p[0]),
                "y": float(p[1]),
                "z": float(p[2]),
                "label": f"{label_prefix} {axis_key.upper()} {i}/{n_seg}",
            }
        )
    return {
        "schema": "xcore_follow_sequence_v1",
        "quat": q_fix,
        "inter_sleep_sec": float(inter_sleep_sec),
        "waypoints": waypoints,
    }


def _plan_plate_approach_sequence(
    tcp_pos: np.ndarray,
    tcp_quat: np.ndarray,
    plate_x: float,
    plate_y: float,
    plate_z: float,
    *,
    z_stage_m: float,
    inter_sleep_sec: float = 0.05,
) -> dict:
    """Multi-waypoint plate move — same pattern as handle_approach ``run_sequence``."""
    x0, y0, z0 = (float(tcp_pos[0]), float(tcp_pos[1]), float(tcp_pos[2]))
    hover_z = z0
    q_fix = [float(v) for v in np.asarray(tcp_quat, dtype=float).reshape(4)]
    waypoints: List[dict] = [
        {
            "x": float(plate_x),
            "y": y0,
            "z": hover_z,
            "label": "1/N X at hover Z",
        },
        {
            "x": float(plate_x),
            "y": float(plate_y),
            "z": hover_z,
            "label": "2/N Y at hover Z",
        },
    ]
    dz = float(plate_z) - hover_z
    step = max(0.03, float(z_stage_m))
    n_z = max(1, int(math.ceil(abs(dz) / step)))
    for i in range(1, n_z + 1):
        z_i = hover_z + dz * (float(i) / float(n_z))
        waypoints.append(
            {
                "x": float(plate_x),
                "y": float(plate_y),
                "z": z_i,
                "label": f"{2 + i}/{2 + n_z} Z staged",
            }
        )
    return {
        "schema": "xcore_follow_sequence_v1",
        "quat": q_fix,
        "inter_sleep_sec": float(inter_sleep_sec),
        "waypoints": waypoints,
    }


def _move_tcp_nrt(
    executor: XcoreDirectExecutor,
    target: np.ndarray,
    *,
    speed: float,
    max_step_m: float,
    logger,
    axis: str | None = None,
) -> bool:
    """Subdivided MoveJ toward a base-frame TCP goal (delegates to executor)."""
    goal = np.asarray(target, dtype=float).reshape(3)
    if axis is not None:
        ok = executor.move_position_only_single_axis(
            axis,
            float(goal[{"x": 0, "y": 1, "z": 2}[axis.lower()]]),
            speed=speed,
            max_step_m=max_step_m,
        )
    else:
        ok = executor.move_position_only(
            float(goal[0]), float(goal[1]), float(goal[2]),
            speed=speed, max_step_m=max_step_m,
        )
    if not ok:
        logger.error(f"NRT move failed: {executor.last_error}")
    return ok


def execute_pick_place(
    goal,
    node: Node,
    *,
    feedback_cb: Callable[[str, float], None],
    cancel_check: Callable[[], bool],
    executor: XcoreDirectExecutor,
    vision_prompt: VisionPromptClient | None = None,
    plate_perception: PlatePerceptionLock | None = None,
):
    from cuttofo_skill_interfaces.action import ExecutePickPlace

    result = ExecutePickPlace.Result()
    defaults = _merge_node_pick_params(node, workflow_defaults())
    if node.has_parameter("left_calibration_file"):
        defaults["left_calibration_file"] = str(
            node.get_parameter("left_calibration_file").value
        ).strip()
    profile_name = (goal.profile or defaults["default_profile"]).strip() or defaults["default_profile"]

    vision_timeout = float(goal.timeout_s) if float(goal.timeout_s) > 0 else float(defaults["vision_timeout_s"])

    # Pick/place params
    plate_y_offset = float(defaults["plate_y_offset_m"])
    plate_x_offset = float(defaults.get("plate_x_offset_m", 0.0))
    plate_z_offset = float(defaults.get("plate_z_offset_m", 0.0))
    retract_y_offset = float(defaults.get("retract_y_offset_m", 0.20))
    nrt_step_m = float(defaults.get("nrt_max_step_m", 0.08))
    nrt_speed = float(defaults.get("nrt_speed", 0.12))
    plate_z_stage_m = float(defaults.get("plate_z_stage_m", 0.08))
    joint_speed = float(defaults["joint_speed"])
    node.get_logger().info(
        "Pick motion params: "
        f"plate_offset_xyz=({plate_x_offset*1000:.0f},{plate_y_offset*1000:.0f},{plate_z_offset*1000:.0f})mm "
        f"nrt_step={nrt_step_m*1000:.0f}mm "
        f"plate_z_stage={plate_z_stage_m*1000:.0f}mm"
    )
    perception_prompt = str(defaults["perception_text_prompt"])

    # ------------------------------------------------------------------
    # 1. Vision: detect plate
    # ------------------------------------------------------------------
    feedback_cb("vision_plate", 0.05)
    if cancel_check():
        return _fail(result, "cancelled", "cancelled before vision", profile_name)

    if vision_prompt is not None:
        vision_prompt.publish_prompt(perception_prompt, source="pick_place")
        settle = max(0.0, float(defaults["prompt_settle_sec"]))
        if settle > 0.0:
            time.sleep(settle)

    plate_xyz: Optional[Tuple[float, float, float]] = None
    if plate_perception is not None:
        plate_xyz = plate_perception.wait_locked(vision_timeout, cancel_check=cancel_check)
        if plate_xyz is None:
            if cancel_check():
                return _fail(result, "cancelled", "cancelled during plate lock", profile_name)
            return _fail(
                result,
                "vision_plate",
                f"Plate lock timeout ({vision_timeout:.1f}s): {plate_perception.diagnostics_summary()}",
                profile_name,
            )
    else:
        return _fail(result, "vision_plate", "plate_perception not configured", profile_name)

    px_r, py_r, pz_r = plate_xyz
    calib_path = str(defaults.get("left_calibration_file", "")).strip()
    if not calib_path:
        calib_path = os.path.join(
            cuttofo_root(find_ws_root()), "config", "calibration_result_left.yaml"
        )
    plate_left = right_base_point_to_left((px_r, py_r, pz_r), calib_path=calib_path)
    px, py, pz = float(plate_left[0]), float(plate_left[1]), float(plate_left[2])
    node.get_logger().info(
        f"Plate vision right_base=({px_r:.4f}, {py_r:.4f}, {pz_r:.4f}) "
        f"-> left_base=({px:.4f}, {py:.4f}, {pz:.4f}) "
        f"(calib={calib_path})"
    )

    # ------------------------------------------------------------------
    # 2. Connect arm & O6 hand via xCore direct SDK
    # ------------------------------------------------------------------
    feedback_cb("connect_arm", 0.10)
    if not executor.connect():
        return _fail(result, "connect_arm", f"xCore connect failed: {executor.last_error}", profile_name)

    try:
        if cancel_check():
            return _fail(result, "cancelled", "cancelled after connect", profile_name)

        # ------------------------------------------------------------------
        # 3. Record home TCP (arm at 左臂初始点2) — orientation reused after grab
        # ------------------------------------------------------------------
        feedback_cb("record_tcp", 0.15)
        tcp_pos, tcp_quat = executor.read_tcp_pose()
        if tcp_pos is None or tcp_quat is None:
            return _fail(result, "record_tcp", "Failed to read current TCP pose", profile_name)
        node.get_logger().info(
            f"Recorded TCP at start: pos=({tcp_pos[0]:.4f},{tcp_pos[1]:.4f},{tcp_pos[2]:.4f})"
        )

        # ------------------------------------------------------------------
        # Load waypoints from arm.json / hand.json
        # ------------------------------------------------------------------
        arm_wps = get_arm_waypoints()
        hand_wps = get_hand_waypoints()

        if len(hand_wps) < 3:
            return _fail(result, "config", f"hand.json needs 3 waypoints, got {len(hand_wps)}", profile_name)

        wp_home = _find_waypoint_by_note(arm_wps, "左臂初始点2")
        wp_grab1 = _find_waypoint_by_note(arm_wps, "抓丝1")
        wp_grab2 = _find_waypoint_by_note(arm_wps, "抓丝2")

        if wp_home is None:
            return _fail(result, "config", "arm.json missing '左臂初始点2'", profile_name)
        if wp_grab1 is None:
            return _fail(result, "config", "arm.json missing '抓丝1'", profile_name)
        if wp_grab2 is None:
            return _fail(result, "config", "arm.json missing '抓丝2'", profile_name)

        joints_home = list(map(float, wp_home["joints"]))
        joints_grab1 = list(map(float, wp_grab1["joints"]))
        joints_grab2 = list(map(float, wp_grab2["joints"]))

        # hand.json steps: [0]=semi-close, [1]=tight-close(grab), [2]=open(release)
        hw_semi_close = hand_wps[0]
        hw_tight_close = hand_wps[1]
        hw_open = hand_wps[2]

        # ------------------------------------------------------------------
        # 4. O6 semi-close (prepare hand for grabbing)
        # ------------------------------------------------------------------
        feedback_cb("o6_semi_close", 0.22)
        if cancel_check():
            return _fail(result, "cancelled", "cancelled before O6 semi-close", profile_name)
        if not executor.close_o6(_angles_csv(hw_semi_close)):
            return _fail(result, "o6_semi_close", f"O6 semi-close failed: {executor.last_error}", profile_name)

        # ------------------------------------------------------------------
        # 5. Move arm to grab positions: 抓丝1 → 抓丝2
        # ------------------------------------------------------------------
        feedback_cb("move_grab1", 0.30)
        if cancel_check():
            return _fail(result, "cancelled", "cancelled before move to grab1", profile_name)
        if not executor.move_to_joints(joints_grab1, speed=joint_speed):
            return _fail(result, "move_grab1", f"move_to_joints 抓丝1 failed: {executor.last_error}", profile_name)

        feedback_cb("move_grab2", 0.50)
        if cancel_check():
            return _fail(result, "cancelled", "cancelled before move to grab2", profile_name)
        if not executor.move_to_joints(joints_grab2, speed=joint_speed):
            return _fail(result, "move_grab2", f"move_to_joints 抓丝2 failed: {executor.last_error}", profile_name)

        # ------------------------------------------------------------------
        # 6. O6 tight close (grab small ingredients)
        # ------------------------------------------------------------------
        feedback_cb("o6_grab", 0.55)
        if cancel_check():
            return _fail(result, "cancelled", "cancelled before O6 grab", profile_name)
        if not executor.close_o6(_angles_csv(hw_tight_close)):
            return _fail(result, "o6_grab", f"O6 tight close failed: {executor.last_error}", profile_name)

        home_tcp_quat = executor.tcp_quat_from_joints(joints_home)
        if home_tcp_quat is None:
            home_tcp_quat = np.asarray(tcp_quat, dtype=float).reshape(4)
            node.get_logger().warn(
                "FK home TCP quat failed; using TCP quat recorded at workflow start"
            )
        else:
            home_eul = np.rad2deg(R.from_quat(home_tcp_quat).as_euler("xyz"))
            _, grab_q = executor.read_tcp_pose()
            if grab_q is not None:
                grab_eul = np.rad2deg(R.from_quat(np.asarray(grab_q, dtype=float)).as_euler("xyz"))
                node.get_logger().info(
                    f"TCP euler deg: home(初始点2)={home_eul.round(2).tolist()} "
                    f"grab2_now={grab_eul.round(2).tolist()}"
                )
        executor.set_tcp_orientation_lock(None)
        inter_sleep = float(defaults.get("sequence_inter_sleep_sec", 0.05))

        # ------------------------------------------------------------------
        # 7. 抓丝2 夹紧后回到抓丝1（关节空间，脱离限位）
        # ------------------------------------------------------------------
        feedback_cb("retract_up", 0.62)
        if cancel_check():
            return _fail(result, "cancelled", "cancelled before back to grab1", profile_name)

        node.get_logger().info("post_grab MoveAbsJ → 抓丝1")
        if not executor.move_to_joints(joints_grab1, speed=joint_speed):
            return _fail(
                result,
                "retract_up",
                f"move_to_joints 抓丝1 failed: {executor.last_error}",
                profile_name,
            )

        # 抓丝1 的 +X 工作空间不足（高 Z 长距 X 会 MoveJ 卡死）；经初始点2 过渡（X 已靠近盘子）
        node.get_logger().info("post_grab1 MoveAbsJ → 左臂初始点2 (transit toward plate)")
        if not executor.move_to_joints(joints_home, speed=joint_speed):
            return _fail(
                result,
                "retract_up",
                f"move_to_joints home failed: {executor.last_error}",
                profile_name,
            )

        # ------------------------------------------------------------------
        # 8. 对齐 XYZ 到盘子上方（单轴 position-only，小步长）
        # ------------------------------------------------------------------
        feedback_cb("move_to_plate", 0.74)
        if cancel_check():
            return _fail(result, "cancelled", "cancelled before plate move", profile_name)

        mid_pos, _ = executor.read_tcp_pose()
        if mid_pos is None:
            return _fail(result, "move_to_plate", "Failed to read TCP after grab1", profile_name)

        plate_y_target = float(py) - plate_y_offset
        plate_x_target = float(px) + plate_x_offset
        plate_z_target = float(pz) + plate_z_offset

        node.get_logger().info(
            f"Plate vision=({px:.4f},{py:.4f},{pz:.4f}) "
            f"offset(+X={plate_x_offset*1000:.0f}mm, Y_up={plate_y_offset*1000:.0f}mm, "
            f"+Z={plate_z_offset*1000:.0f}mm) → "
            f"target=({plate_x_target:.4f},{plate_y_target:.4f},{plate_z_target:.4f}) "
            f"current=({mid_pos[0]:.4f},{mid_pos[1]:.4f},{mid_pos[2]:.4f})"
        )

        plate_spec = _plan_plate_approach_sequence(
            mid_pos,
            home_tcp_quat,
            plate_x_target,
            plate_y_target,
            plate_z_target,
            z_stage_m=plate_z_stage_m,
            inter_sleep_sec=inter_sleep,
        )
        n_wp = len(plate_spec["waypoints"])
        node.get_logger().info(f"Plate XYZ: {n_wp} waypoints (position-only)")
        for wp in plate_spec["waypoints"]:
            node.get_logger().info(
                f"  {wp.get('label', '?')}: ({wp['x']:.4f},{wp['y']:.4f},{wp['z']:.4f})"
            )
        for i, wp in enumerate(plate_spec["waypoints"]):
            if cancel_check():
                return _fail(result, "cancelled", "cancelled during plate move", profile_name)
            label = str(wp.get("label", f"{i + 1}/{n_wp}"))
            px_wp, py_wp, pz_wp = float(wp["x"]), float(wp["y"]), float(wp["z"])
            node.get_logger().info(f"Plate {label}: ({px_wp:.4f},{py_wp:.4f},{pz_wp:.4f})")
            cur, _ = executor.read_tcp_pose()
            if cur is None:
                return _fail(result, "move_to_plate", f"lost TCP before {label}", profile_name)
            cx, cy, cz = float(cur[0]), float(cur[1]), float(cur[2])
            plate_step = min(nrt_step_m, 0.08)
            for axis, goal, cur_v in (
                ("x", px_wp, cx),
                ("y", py_wp, cy),
                ("z", pz_wp, cz),
            ):
                if abs(float(goal) - cur_v) <= 0.005:
                    continue
                if not executor.move_position_only_single_axis(
                    axis,
                    float(goal),
                    speed=nrt_speed,
                    max_step_m=plate_step,
                    pin_other_axes_to_start=False,
                ):
                    return _fail(
                        result,
                        "move_to_plate",
                        f"plate {label} axis {axis.upper()} failed: {executor.last_error}",
                        profile_name,
                    )
            if i + 1 < n_wp and inter_sleep > 0.0:
                time.sleep(inter_sleep)

        # ------------------------------------------------------------------
        # 9. O6 open (release on plate)
        # ------------------------------------------------------------------
        feedback_cb("o6_release", 0.84)
        if cancel_check():
            return _fail(result, "cancelled", "cancelled before O6 release", profile_name)
        if not executor.close_o6(_angles_csv(hw_open)):
            return _fail(result, "o6_release", f"O6 open failed: {executor.last_error}", profile_name)

        # ------------------------------------------------------------------
        # 10. Return to home position (左臂初始点2)
        # ------------------------------------------------------------------
        feedback_cb("return_home", 0.92)
        if cancel_check():
            return _fail(result, "cancelled", "cancelled before return home", profile_name)
        if not executor.move_to_joints(joints_home, speed=joint_speed):
            return _fail(result, "return_home", f"move_to_joints home failed: {executor.last_error}", profile_name)

        # Verify arrival at home
        joints_after = executor.get_joints(force_fresh=True)
        if joints_after is not None:
            error_deg = float(np.rad2deg(np.max(np.abs(np.array(joints_after) - np.array(joints_home)))))
            if error_deg > float(defaults.get("arrival_tolerance_deg", 2.0)):
                node.get_logger().warn(f"Home arrival error={error_deg:.2f}deg")

        # ------------------------------------------------------------------
        # Done
        # ------------------------------------------------------------------
        feedback_cb("done", 1.0)
        result.success = True
        result.message = "pick place complete"
        result.error_code = 0
        result.error_tag = ""
        result.stage_path = "pick_place:done"
        return result

    finally:
        executor.disconnect()
