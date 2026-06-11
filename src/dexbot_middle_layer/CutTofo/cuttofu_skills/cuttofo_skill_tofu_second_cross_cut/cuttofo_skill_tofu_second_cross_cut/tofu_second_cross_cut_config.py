from __future__ import annotations

import os

import yaml

from cuttofo_skill_common.config.skill_config import load_skill_yaml, resolve_skill_config_path

_PACKAGE = "cuttofo_skill_tofu_second_cross_cut"
_FILE = "tofu_second_cross_cut_params.yaml"
_ENV = "CUTTOFO_SECOND_CROSS_CUT_CONFIG"
_LEFT_FLANGE_CANDIDATES_FILE = "left_flange_pose_candidates.yaml"

_cached: dict | None = None


def _config() -> dict:
    global _cached
    if _cached is None:
        _cached = load_skill_yaml(_PACKAGE, _FILE, env_var=_ENV)
    return _cached


def left_flange_pose_candidates_file_path() -> str:
    return resolve_skill_config_path(_PACKAGE, _LEFT_FLANGE_CANDIDATES_FILE)


def left_handoff_offset_mean() -> list[float]:
    path = left_flange_pose_candidates_file_path()
    if not os.path.isfile(path):
        return [0.0, 0.0, 0.0]
    with open(path, "r", encoding="utf-8") as fh:
        data = yaml.safe_load(fh) or {}
    raw = data.get("derived_right_flange_target_offset_mean")
    if not isinstance(raw, list) or len(raw) < 3:
        return [0.0, 0.0, 0.0]
    return [float(raw[0]), float(raw[1]), float(raw[2])]


def get_second_cross_cut_profile(name: str = "default") -> dict:
    cfg = _config()
    profiles = dict(cfg.get("profiles", {}))
    key = (name or cfg.get("default_profile", "default")).strip() or "default"
    if key not in profiles:
        raise KeyError(f"Unknown second_cross_cut profile '{key}', available: {sorted(profiles)}")
    out = dict(profiles[key])
    out["_profile"] = key
    return out


def workflow_defaults() -> dict:
    cfg = _config()
    profiles = dict(cfg.get("profiles", {}))
    default_profile = str(cfg.get("default_profile", "default"))
    profile_defaults = dict(profiles.get(default_profile, {}))
    vision_defaults = dict(profile_defaults.get("vision", {}))
    transfer_defaults = dict(profile_defaults.get("transfer", {}))
    left_handoff_defaults = dict(profile_defaults.get("left_handoff", {}))
    return {
        "rt_settle_delay_s": float(cfg.get("rt_settle_delay_s", 1.0)),
        "service_timeout_s": float(cfg.get("service_timeout_s", 120.0)),
        "default_profile": default_profile,
        "vision": {
            "enable_container_tracking": bool(
                vision_defaults.get("enable_container_tracking", True)
            ),
            "container_detection_prompt": str(
                vision_defaults.get("container_detection_prompt", "non-plastic ceramic bowl")
            ),
            "restore_prompt": str(vision_defaults.get("restore_prompt", "ridged_tofu_block")),
            "objects_with_pose_topic": str(
                vision_defaults.get("objects_with_pose_topic", "/cuttofu/perception/objects_with_pose")
            ),
            "container_class_keywords": str(
                vision_defaults.get(
                    "container_class_keywords", "non-plastic ceramic bowl,ceramic bowl,bowl"
                )
            ),
            "min_confidence": float(vision_defaults.get("min_confidence", 0.20)),
            "prompt_settle_sec": float(vision_defaults.get("prompt_settle_sec", 0.35)),
            "ready_timeout_sec": float(vision_defaults.get("ready_timeout_sec", 3.0)),
            "ready_poll_interval_sec": float(
                vision_defaults.get("ready_poll_interval_sec", 0.05)
            ),
        },
        "transfer": {
            "container_tcp_offset": list(
                transfer_defaults.get("container_tcp_offset", [0.0, 0.0, 0.0])
            ),
            "waypoint_count": int(transfer_defaults.get("waypoint_count", 2)),
        },
        "left_handoff": {
            "enabled": bool(left_handoff_defaults.get("enabled", False)),
            "tcp_offset": list(left_handoff_defaults.get("tcp_offset", [0.0, 0.0, 0.0])),
            "right_flange_target_offset": list(
                left_handoff_defaults.get("right_flange_target_offset", [0.0, 0.0, 0.0])
            ),
            "left_calibration_file": str(
                left_handoff_defaults.get("left_calibration_file", "")
            ).strip(),
            "flange_pose_candidates_file": str(
                left_handoff_defaults.get("flange_pose_candidates_file", "")
            ).strip(),
            "robot_ip": str(left_handoff_defaults.get("robot_ip", "192.168.2.160")).strip(),
            "xcore_sdk_root": str(left_handoff_defaults.get("xcore_sdk_root", "")).strip(),
            "xcore_local_ip": str(left_handoff_defaults.get("xcore_local_ip", "")).strip(),
            "xcore_robot_class": str(left_handoff_defaults.get("xcore_robot_class", "")).strip(),
            "linkerbot_sdk_src": str(left_handoff_defaults.get("linkerbot_sdk_src", "")).strip(),
            "ik_pos_tol_m": float(left_handoff_defaults.get("ik_pos_tol_m", 0.012)),
            "move_speed": float(left_handoff_defaults.get("move_speed", 0.12)),
            "timeout_s": float(left_handoff_defaults.get("timeout_s", 120.0)),
            "label": str(left_handoff_defaults.get("label", "left_handoff")),
        },
    }
