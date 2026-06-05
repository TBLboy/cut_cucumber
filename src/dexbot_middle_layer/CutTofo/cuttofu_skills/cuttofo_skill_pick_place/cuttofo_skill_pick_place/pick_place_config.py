from __future__ import annotations

import json
import os
from typing import Any, Dict, List

from cuttofo_skill_common.config.skill_config import load_skill_yaml

_PACKAGE = "cuttofo_skill_pick_place"
_FILE = "pick_place_params.yaml"
_ENV = "CUTTOFO_PICK_PLACE_CONFIG"

_cached: dict | None = None


def _config() -> dict:
    global _cached
    if _cached is None:
        _cached = load_skill_yaml(_PACKAGE, _FILE, env_var=_ENV)
    return _cached


def workflow_defaults() -> dict:
    cfg = _config()
    robot = dict(cfg.get("robot", {}))
    perception = dict(cfg.get("perception", {}))
    transform = dict(cfg.get("transform", {}))
    o6_hand = dict(cfg.get("o6_hand", {}))
    pick = dict(cfg.get("pick", {}))
    return {
        "default_profile": str(cfg.get("default_profile", "default")),
        "vision_timeout_s": float(cfg.get("vision_timeout_s", 10.0)),
        # Robot / arm (direct xCore SDK)
        "robot_ip": str(robot.get("ip", "192.168.2.161")),
        "arm_type": str(robot.get("arm_type", "left")),
        "xcore_sdk_root": str(robot.get("xcore_sdk_root", "")),
        "xcore_local_ip": str(robot.get("xcore_local_ip", "")),
        "xcore_robot_class": str(robot.get("xcore_robot_class", "")),
        "linkerbot_sdk_src": str(robot.get("linkerbot_sdk_src", "")),
        "vel_scale": float(robot.get("vel_scale", 0.15)),
        "accel_scale": float(robot.get("accel_scale", 0.15)),
        "ik_pos_tol_m": float(robot.get("ik_pos_tol_m", 0.012)),
        "arm_side": str(robot.get("side", "left")),
        "arm_namespace": str(robot.get("namespace", "/arm_l")),
        # Perception
        "perception_text_prompt": str(perception.get("text_prompt", "white dinner plate")),
        "plate_class_keywords": str(
            perception.get("plate_class_keywords", "white dinner plate,plate,dinner plate")
        ),
        "plate_min_confidence": float(perception.get("plate_min_confidence", 0.20)),
        "lock_min_samples": int(perception.get("lock_min_samples", 3)),
        "lock_max_std_m": float(perception.get("lock_max_std_m", 0.01)),
        "prompt_settle_sec": float(perception.get("prompt_settle_sec", 0.35)),
        "wait_for_sam_subscriber_sec": float(perception.get("wait_for_sam_subscriber_sec", 3.0)),
        "publish_text_prompt_on_start": bool(perception.get("publish_text_prompt_on_start", False)),
        "startup_prompt_delay_sec": float(perception.get("startup_prompt_delay_sec", 0.0)),
        "objects_with_pose_topic": str(
            perception.get(
                "objects_with_pose_topic", "/cuttofu/perception/objects_with_pose"
            )
        ),
        "left_calibration_file": str(transform.get("left_calibration_file", "")).strip(),
        # O6 hand
        "hand_o6_enable": bool(o6_hand.get("enable", True)),
        "o6_side": str(o6_hand.get("side", "left")),
        "o6_can_interface": str(o6_hand.get("can_interface", "can0")),
        "o6_can_interface_type": str(o6_hand.get("can_interface_type", "socketcan")),
        "o6_settle_sec": float(o6_hand.get("settle_sec", 0.45)),
        # Pick / place
        "retract_y_offset_m": float(pick.get("retract_y_offset_m", 0.20)),
        "nrt_max_step_m": float(pick.get("nrt_max_step_m", 0.08)),
        "nrt_speed": float(pick.get("nrt_speed", 0.12)),
        "plate_y_offset_m": float(pick.get("plate_y_offset_m", 0.10)),
        "plate_x_offset_m": float(pick.get("plate_x_offset_m", 0.0)),
        "plate_z_offset_m": float(pick.get("plate_z_offset_m", 0.05)),
        "plate_z_stage_m": float(pick.get("plate_z_stage_m", 0.08)),
        "sequence_inter_sleep_sec": float(pick.get("sequence_inter_sleep_sec", 0.05)),
        "joint_speed": float(pick.get("joint_speed", 0.3)),
        "arrival_tolerance_deg": float(pick.get("arrival_tolerance_deg", 2.0)),
        "arrival_timeout_s": float(pick.get("arrival_timeout_s", 10.0)),
    }


def _resolve_data_path(filename: str) -> str:
    """Look for a data file next to the config directory first, then in share."""
    from cuttofo_skill_common.config.skill_config import resolve_skill_config_path

    config_path = resolve_skill_config_path(_PACKAGE, _FILE, env_var=_ENV)
    sibling = os.path.join(os.path.dirname(config_path), filename)
    if os.path.isfile(sibling):
        return sibling

    try:
        from ament_index_python.packages import get_package_share_directory

        return os.path.join(get_package_share_directory(_PACKAGE), "config", filename)
    except Exception:
        return sibling


def load_arm_json() -> Dict[str, Any]:
    path = _resolve_data_path("arm.json")
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def load_hand_json() -> Dict[str, Any]:
    path = _resolve_data_path("hand.json")
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def get_arm_waypoints() -> List[Dict[str, Any]]:
    data = load_arm_json()
    return list(data.get("waypoints", []))


def get_hand_waypoints() -> List[Dict[str, Any]]:
    data = load_hand_json()
    return list(data.get("hand_waypoints", []))
