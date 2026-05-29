from __future__ import annotations

from cuttofo_skill_common.config.skill_config import load_skill_yaml

_PACKAGE = "cuttofo_skill_tofu_cut_round"
_FILE = "tofu_cut_round_params.yaml"
_ENV = "CUTTOFO_CUT_ROUND_CONFIG"

_cached: dict | None = None


def _config() -> dict:
    global _cached
    if _cached is None:
        _cached = load_skill_yaml(_PACKAGE, _FILE, env_var=_ENV)
    return _cached


def get_cut_round_profile(name: str) -> dict:
    cfg = _config()
    profiles = dict(cfg.get("profiles", {}))
    key = (name or cfg.get("default_profile", "round_1")).strip() or "round_1"
    if key not in profiles:
        raise KeyError(f"Unknown cut_round profile '{key}', available: {sorted(profiles)}")
    raw = dict(profiles[key])
    return {
        "_profile": key,
        "cut": dict(raw.get("cut", {})),
        "return": dict(raw.get("return", {})),
        "human_wait": dict(raw.get("human_wait", {})),
    }


def workflow_defaults() -> dict:
    cfg = _config()
    return {
        "rt_settle_delay_s": float(cfg.get("rt_settle_delay_s", 1.0)),
        "service_timeout_s": float(cfg.get("service_timeout_s", 120.0)),
        "default_profile": str(cfg.get("default_profile", "round_1")),
    }
