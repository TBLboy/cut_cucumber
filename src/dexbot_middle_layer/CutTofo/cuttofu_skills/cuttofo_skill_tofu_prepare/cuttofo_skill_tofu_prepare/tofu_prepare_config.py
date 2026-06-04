from __future__ import annotations

from cuttofo_skill_common.config.skill_config import load_skill_yaml

_PACKAGE = "cuttofo_skill_tofu_prepare"
_FILE = "tofu_prepare_params.yaml"
_ENV = "CUTTOFO_PREPARE_CONFIG"

_cached: dict | None = None


def _config() -> dict:
    global _cached
    if _cached is None:
        _cached = load_skill_yaml(_PACKAGE, _FILE, env_var=_ENV)
    return _cached


def get_prepare_profile(name: str) -> dict:
    cfg = _config()
    profiles = dict(cfg.get("profiles", {}))
    key = (name or cfg.get("default_profile", "first_cut")).strip() or "first_cut"
    if key not in profiles:
        raise KeyError(f"Unknown prepare profile '{key}', available: {sorted(profiles)}")
    out = dict(profiles[key])
    out["_profile"] = key
    return out


def workflow_defaults() -> dict:
    cfg = _config()
    perception = dict(cfg.get("perception", {}))
    vision_geometry = dict(cfg.get("vision_geometry", {}))
    return {
        "vision_timeout_s": float(cfg.get("vision_timeout_s", 5.0)),
        "fk_verify": bool(cfg.get("fk_verify", False)),
        "default_profile": str(cfg.get("default_profile", "first_cut")),
        "perception_text_prompt": str(perception.get("text_prompt", "ridged tofu")),
        "publish_text_prompt_on_start": bool(
            perception.get("publish_text_prompt_on_start", True)
        ),
        "startup_prompt_delay_sec": float(perception.get("startup_prompt_delay_sec", 1.0)),
        "wait_for_sam_subscriber_sec": float(
            perception.get("wait_for_sam_subscriber_sec", 5.0)
        ),
        "prompt_settle_sec": float(perception.get("prompt_settle_sec", 0.35)),
        "vision_geometry": {
            "class_filter": str(vision_geometry.get("class_filter", "tofu")),
            "offset_a": float(vision_geometry.get("offset_a", 0.03)),
            "vertical_offset": float(vision_geometry.get("vertical_offset", 0.03)),
            "offset_x": float(vision_geometry.get("offset_x", 0.0)),
            "buffer_size": int(vision_geometry.get("buffer_size", 30)),
            "jump_threshold": float(vision_geometry.get("jump_threshold", 0.05)),
            "min_buffer_frames": int(vision_geometry.get("min_buffer_frames", 5)),
        },
    }
