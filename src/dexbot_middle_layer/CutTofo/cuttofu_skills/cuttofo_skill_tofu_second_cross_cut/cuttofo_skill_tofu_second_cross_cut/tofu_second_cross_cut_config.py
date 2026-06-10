from __future__ import annotations

from cuttofo_skill_common.config.skill_config import load_skill_yaml

_PACKAGE = "cuttofo_skill_tofu_second_cross_cut"
_FILE = "tofu_second_cross_cut_params.yaml"
_ENV = "CUTTOFO_SECOND_CROSS_CUT_CONFIG"

_cached: dict | None = None


def _config() -> dict:
    global _cached
    if _cached is None:
        _cached = load_skill_yaml(_PACKAGE, _FILE, env_var=_ENV)
    return _cached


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
    return {
        "rt_settle_delay_s": float(cfg.get("rt_settle_delay_s", 1.0)),
        "service_timeout_s": float(cfg.get("service_timeout_s", 120.0)),
        "default_profile": str(cfg.get("default_profile", "default")),
    }
