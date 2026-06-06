from __future__ import annotations

from cuttofo_skill_common.config.skill_config import load_skill_yaml

_PACKAGE = "cuttofo_skill_scene_visualization"
_FILE = "scene_visualization_params.yaml"
_ENV = "CUTTOFO_SCENE_VISUALIZATION_CONFIG"
_cached: dict | None = None


def _config() -> dict:
    global _cached
    if _cached is None:
        _cached = load_skill_yaml(_PACKAGE, _FILE, env_var=_ENV)
    return _cached


def defaults() -> dict:
    return dict(_config())
