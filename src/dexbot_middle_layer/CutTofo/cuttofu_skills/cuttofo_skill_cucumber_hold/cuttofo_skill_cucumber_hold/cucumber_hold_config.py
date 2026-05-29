from __future__ import annotations

import os

from cuttofo_skill_common.config.skill_config import load_skill_yaml, resolve_skill_config_path

_PACKAGE = "cuttofo_skill_cucumber_hold"
_FILE = "cucumber_hold_params.yaml"
_ENV = "CUTTOFO_CUCUMBER_HOLD_CONFIG"

_loaded_path: str = ""
_loaded_mtime: float = -1.0
_cached: dict | None = None


def config_file_path() -> str:
    return resolve_skill_config_path(_PACKAGE, _FILE, env_var=_ENV)


def _config() -> dict:
    global _loaded_path, _loaded_mtime, _cached
    path = config_file_path()
    mtime = os.path.getmtime(path)
    if _cached is None or path != _loaded_path or mtime != _loaded_mtime:
        _cached = load_skill_yaml(_PACKAGE, _FILE, env_var=_ENV)
        _loaded_path = path
        _loaded_mtime = mtime
    return _cached


def get_hold_profile(name: str) -> dict:
    cfg = _config()
    profiles = dict(cfg.get("profiles", {}))
    key = (name or cfg.get("default_profile", "default")).strip() or "default"
    if key not in profiles:
        raise KeyError(f"Unknown cucumber_hold profile '{key}', available: {sorted(profiles)}")
    out = dict(profiles[key])
    out["_profile"] = key
    return out


def workflow_defaults() -> dict:
    cfg = _config()
    perception = dict(cfg.get("perception", {}))
    transform = dict(cfg.get("transform", {}))
    robot = dict(cfg.get("robot", {}))
    tool = dict(robot.get("tool_offset", {}))
    return {
        "vision_timeout_s": float(cfg.get("vision_timeout_s", 5.0)),
        "motion_timeout_s": float(cfg.get("motion_timeout_s", cfg.get("service_timeout_s", 120.0))),
        "rt_settle_delay_s": float(cfg.get("rt_settle_delay_s", 0.5)),
        "default_profile": str(cfg.get("default_profile", "default")),
        "robot_ip": str(robot.get("ip", "192.168.2.160")),
        "arm_type": str(robot.get("arm_type", "left")),
        "xcore_sdk_root": str(robot.get("xcore_sdk_root", "")),
        "xcore_local_ip": str(robot.get("xcore_local_ip", "")),
        "xcore_robot_class": str(robot.get("xcore_robot_class", "")),
        "linkerbot_sdk_src": str(robot.get("linkerbot_sdk_src", "")),
        "vel_scale": float(robot.get("vel_scale", 0.15)),
        "accel_scale": float(robot.get("accel_scale", 0.15)),
        "ik_pos_tol_m": float(robot.get("ik_pos_tol_m", 0.012)),
        "tool_frame_name": str(robot.get("tool_frame_name", "cut_tofo_tcp")),
        "tool_offset_x": float(tool.get("x", 0.0150588146973331646)),
        "tool_offset_y": float(tool.get("y", 0.05044204654026327)),
        "tool_offset_z": float(tool.get("z", 0.14337748587283807)),
        "tool_offset_roll": float(tool.get("roll", 0.0)),
        "tool_offset_pitch": float(tool.get("pitch", 0.0)),
        "tool_offset_yaw": float(tool.get("yaw", 0.0)),
        "use_tool0_only": bool(robot.get("use_tool0_only", False)),
        "perception_text_prompt": str(perception.get("text_prompt", "cucumber")),
        "publish_text_prompt_on_start": bool(
            perception.get("publish_text_prompt_on_start", False)
        ),
        "startup_prompt_delay_sec": float(perception.get("startup_prompt_delay_sec", 0.0)),
        "wait_for_sam_subscriber_sec": float(
            perception.get("wait_for_sam_subscriber_sec", 5.0)
        ),
        "prompt_settle_sec": float(perception.get("prompt_settle_sec", 0.35)),
        "left_calibration_file": str(transform.get("left_calibration_file", "")).strip(),
        "perception": {
            "class_keywords": str(perception.get("class_keywords", "cucumber")),
            "min_confidence": float(perception.get("min_confidence", 0.25)),
            "lock_min_samples": int(perception.get("lock_min_samples", 6)),
            "lock_max_std_m": float(perception.get("lock_max_std_m", 0.01)),
            "hold_along_axis_fraction": float(perception.get("hold_along_axis_fraction", 0.0)),
            "press_down_m": float(perception.get("press_down_m", 0.0)),
        },
    }
