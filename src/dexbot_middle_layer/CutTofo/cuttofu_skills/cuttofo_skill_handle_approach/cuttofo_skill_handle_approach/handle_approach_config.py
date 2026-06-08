from __future__ import annotations

from cuttofo_skill_common.config.skill_config import load_skill_yaml

from cuttofo_skill_handle_approach.handle_approach_planner import ApproachGeometryParams

_PACKAGE = "cuttofo_skill_handle_approach"
_FILE = "handle_approach_params.yaml"
_ENV = "CUTTOFO_HANDLE_APPROACH_CONFIG"

_cached: dict | None = None


def _config() -> dict:
    global _cached
    if _cached is None:
        _cached = load_skill_yaml(_PACKAGE, _FILE, env_var=_ENV)
    return _cached


def get_approach_profile(name: str) -> dict:
    cfg = _config()
    profiles = dict(cfg.get("profiles", {}))
    key = (name or cfg.get("default_profile", "default")).strip() or "default"
    if key not in profiles:
        raise KeyError(f"Unknown handle approach profile '{key}', available: {sorted(profiles)}")
    out = dict(profiles[key])
    out["_profile"] = key
    return out


def workflow_defaults() -> dict:
    cfg = _config()
    robot = dict(cfg.get("robot", {}))
    perception = dict(cfg.get("perception", {}))
    return {
        "default_profile": str(cfg.get("default_profile", "default")),
        "lock_timeout_s": float(cfg.get("lock_timeout_s", 30.0)),
        "publish_phase1_complete": bool(cfg.get("publish_phase1_complete", True)),
        "phase1_complete_topic": str(cfg.get("phase1_complete_topic", "/task/phase1_complete")),
        "robot_ip": str(robot.get("ip", "192.168.10.21")),
        "arm_type": str(robot.get("arm_type", "right")),
        "xcore_sdk_root": str(robot.get("xcore_sdk_root", "")),
        "xcore_local_ip": str(robot.get("xcore_local_ip", "")),
        "xcore_robot_class": str(robot.get("xcore_robot_class", "")),
        "linkerbot_sdk_src": str(robot.get("linkerbot_sdk_src", "")),
        "vel_scale": float(robot.get("vel_scale", 0.15)),
        "accel_scale": float(robot.get("accel_scale", 0.15)),
        "ik_pos_tol_m": float(robot.get("ik_pos_tol_m", 0.012)),
        "hand_o6_enable": bool(robot.get("hand_o6_enable", True)),
        "hand_can_interface": str(robot.get("hand_can_interface", "can0")),
        "hand_can_interface_type": str(robot.get("hand_can_interface_type", "socketcan")),
        "hand_o6_side": str(robot.get("hand_o6_side", "left")),
        "hand_o6_settle_sec": float(robot.get("hand_o6_settle_sec", 0.45)),
        "hand_o6_torque": float(robot.get("hand_o6_torque", 100.0)),
        "hand_o6_preshape_torque": float(robot.get("hand_o6_preshape_torque", 5.0)),
        "perception_subscribe_enable": bool(perception.get("subscribe_enable", False)),
        "publish_text_prompt_on_start": bool(
            perception.get("publish_text_prompt_on_start", True)
        ),
        "startup_prompt_delay_sec": float(perception.get("startup_prompt_delay_sec", 1.0)),
        "handle_objects_topic": str(
            perception.get("handle_objects_topic", "/cuttofu/perception/objects_with_pose")
        ),
        "depth_topic": str(
            perception.get(
                "depth_topic",
                "/camera/camera/aligned_depth_to_color/image_raw",
            )
        ),
        "camera_info_topic": str(
            perception.get("camera_info_topic", "/camera/camera/color/camera_info")
        ),
        "perception_text_prompt": str(
            perception.get("text_prompt", "knife")
        ),
        "prompt_settle_sec": float(perception.get("prompt_settle_sec", 0.35)),
        "wait_for_sam_subscriber_sec": float(
            perception.get("wait_for_sam_subscriber_sec", 3.0)
        ),
        "handle_class_keywords": str(
            perception.get(
                "handle_class_keywords",
                "knife,handle,knife handle",
            )
        ),
        "handle_min_confidence": float(perception.get("handle_min_confidence", 0.20)),
        "depth_scale": float(perception.get("depth_scale", 1.0)),
        "calibration_file": str(perception.get("calibration_file", "")),
        "lock_min_samples": int(perception.get("lock_min_samples", 6)),
        "lock_max_std_m": float(perception.get("lock_max_std_m", 0.004)),
        "multi_frame_lock_enabled": bool(perception.get("multi_frame_lock_enabled", False)),
    }


def geometry_from_profile(profile: dict, defaults: dict) -> ApproachGeometryParams:
    arm = str(profile.get("arm_type", defaults.get("arm_type", "right")))
    return ApproachGeometryParams(
        arm_type=arm,
        y_before_handle_m=float(profile.get("y_before_handle_m", 0.13)),
        z_before_handle_m=float(profile.get("z_before_handle_m", 0.05)),
        y_step_after_z_m=float(profile.get("y_step_after_z_m", 0.11)),
        z_clearance_above_table_m=float(profile.get("z_clearance_above_table_m", 0.05)),
        target_x_compensation_m=float(profile.get("target_x_compensation_m", -0.03)),
        target_y_compensation_m=float(profile.get("target_y_compensation_m", 0.0)),
        target_z_compensation_m=float(profile.get("target_z_compensation_m", 0.01)),
        sequence_inter_sleep_sec=float(profile.get("sequence_inter_sleep_sec", 0.05)),
        cartesian_interp_enabled=bool(profile.get("cartesian_interp_enabled", True)),
        cartesian_interp_step_m=float(profile.get("cartesian_interp_step_m", 0.1)),
        cartesian_interp_max_steps=int(profile.get("cartesian_interp_max_steps", 48)),
        verify_movej=bool(profile.get("verify_movej", True)),
        prefer_joint_ik=(
            bool(profile["prefer_joint_ik"])
            if "prefer_joint_ik" in profile
            else None
        ),
        post_grasp_tcp_plus_y_m=float(profile.get("post_grasp_tcp_plus_y_m", 0.35)),
        pre_grasp_o6_enable=bool(profile.get("pre_grasp_o6_enable", True)),
        pre_grasp_o6_degrees_csv=str(
            profile.get("pre_grasp_o6_degrees_csv", "100,70,100,100,100,100")
        ),
        pre_grasp_joint_preplace_enable=bool(profile.get("pre_grasp_joint_preplace_enable", True)),
        pre_grasp_joint_preplace_rad_csv=str(
            profile.get(
                "pre_grasp_joint_preplace_rad_csv",
                ApproachGeometryParams.pre_grasp_joint_preplace_rad_csv,
            )
        ),
        hand_o6_close_degrees_csv=str(
            profile.get("hand_o6_close_degrees_csv", "0,70,0,0,0,0")
        ),
        post_grasp_joint_home_rad_csv=str(
            profile.get(
                "post_grasp_joint_home_rad_csv",
                ApproachGeometryParams.post_grasp_joint_home_rad_csv,
            )
        ),
        post_sequence_o6_grasp_enable=bool(profile.get("post_sequence_o6_grasp_enable", True)),
        post_grasp_joint_home_enable=bool(profile.get("post_grasp_joint_home_enable", True)),
        table_z_m=profile.get("table_z_m"),
    )
