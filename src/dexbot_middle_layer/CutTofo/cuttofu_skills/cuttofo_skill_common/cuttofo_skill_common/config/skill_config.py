from __future__ import annotations

import os
from typing import Any

import yaml

from cuttofo_skill_common.config.paths import find_ws_root

try:
    from ament_index_python.packages import PackageNotFoundError, get_package_share_directory
except ImportError:  # pragma: no cover
    PackageNotFoundError = Exception

    def get_package_share_directory(_name: str) -> str:
        raise PackageNotFoundError


_CUTTOFO_ROOT = os.path.join("dexbot_middle_layer", "CutTofo")
_SKILLS_ROOT = os.path.join(_CUTTOFO_ROOT, "cuttofu_skills")

_SKILL_SOURCE_DIRS = {
    "cuttofo_skill_common": os.path.join(_SKILLS_ROOT, "cuttofo_skill_common"),
    "cuttofo_skill_tofu_prepare": os.path.join(_SKILLS_ROOT, "cuttofo_skill_tofu_prepare"),
    "cuttofo_skill_tofu_cut_round": os.path.join(_SKILLS_ROOT, "cuttofo_skill_tofu_cut_round"),
    "cuttofo_skill_tofu_second_cross_cut": os.path.join(_SKILLS_ROOT, "cuttofo_skill_tofu_second_cross_cut"),
    "cuttofo_skill_tofu_vertical_cut": os.path.join(_SKILLS_ROOT, "cuttofo_skill_tofu_vertical_cut"),
    "cuttofo_skill_handle_approach": os.path.join(_SKILLS_ROOT, "cuttofo_skill_handle_approach"),
    "cuttofo_skill_cucumber_hold": os.path.join(_SKILLS_ROOT, "cuttofo_skill_cucumber_hold"),
    "cuttofo_skill_interfaces": os.path.join(_SKILLS_ROOT, "cuttofo_skill_interfaces"),
    "cuttofo_skill_pick_place": os.path.join(_SKILLS_ROOT, "cuttofo_skill_pick_place"),
    "cuttofo_orchestrator": os.path.join(_CUTTOFO_ROOT, "cuttofo_orchestrator"),
}


def resolve_skill_config_path(
    package_name: str,
    filename: str,
    *,
    env_var: str = "",
) -> str:
    if env_var:
        override = os.environ.get(env_var, "").strip()
        if override:
            return os.path.normpath(override)

    rel_dir = _SKILL_SOURCE_DIRS.get(package_name, os.path.join(_SKILLS_ROOT, package_name))
    src_path = os.path.join(find_ws_root(), "src", rel_dir, "config", filename)
    if os.path.isfile(src_path):
        return src_path

    try:
        return os.path.join(get_package_share_directory(package_name), "config", filename)
    except (PackageNotFoundError, LookupError):
        return src_path


def load_skill_yaml(
    package_name: str,
    filename: str,
    *,
    env_var: str = "",
) -> dict[str, Any]:
    path = resolve_skill_config_path(package_name, filename, env_var=env_var)
    with open(path, "r", encoding="utf-8") as handle:
        data = yaml.safe_load(handle) or {}
    if not isinstance(data, dict):
        raise ValueError(f"Expected mapping in {path}, got {type(data).__name__}")
    return data
