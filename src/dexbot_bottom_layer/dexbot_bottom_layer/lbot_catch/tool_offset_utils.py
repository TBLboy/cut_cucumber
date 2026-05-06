"""Tool offset helpers (pure functions, testable)."""

from __future__ import annotations

import os
from typing import List, Mapping, Optional, Tuple


def _arm_aliases(arm: str) -> List[str]:
    arm_norm = str(arm).strip().lower()
    if arm_norm.startswith("l"):
        return ["left", "left_arm", "l"]
    return ["right", "right_arm", "r"]


def _extract_xyz(entry: Mapping) -> Optional[Tuple[float, float, float]]:
    if not isinstance(entry, Mapping):
        return None
    if not all(k in entry for k in ("x_offset", "y_offset", "z_offset")):
        return None
    return (
        float(entry["x_offset"]),
        float(entry["y_offset"]),
        float(entry["z_offset"]),
    )


def _extract_by_aliases(root: Mapping, aliases: List[str]) -> Optional[Tuple[float, float, float]]:
    for key in aliases:
        xyz = _extract_xyz(root.get(key))
        if xyz is not None:
            return xyz
    return None


def _mirror_y(xyz: Tuple[float, float, float]) -> Tuple[float, float, float]:
    # 左右臂镜像假设：X/Z 不变，Y 翻转
    return (xyz[0], -xyz[1], xyz[2])


def resolve_grasp_orientation_hint(
    position_only: bool,
    provided_rpy: Optional[Tuple[float, float, float]],
    current_rpy: Optional[Tuple[float, float, float]],
) -> Tuple[float, float, float]:
    """Resolve orientation used by grasp->tcp offset conversion."""
    if not position_only:
        return provided_rpy if provided_rpy is not None else (0.0, 0.0, 0.0)

    if provided_rpy is not None:
        return (
            float(provided_rpy[0]),
            float(provided_rpy[1]),
            float(provided_rpy[2]),
        )

    if current_rpy is not None:
        return (
            float(current_rpy[0]),
            float(current_rpy[1]),
            float(current_rpy[2]),
        )

    return (0.0, 0.0, 0.0)


def extract_tool_offset(data: Mapping, arm: str) -> Optional[Tuple[float, float, float]]:
    """Extract per-arm or generic tool offset from parsed YAML mapping."""
    if not isinstance(data, Mapping):
        return None

    root = data.get("tool_offset", data)
    if not isinstance(root, Mapping):
        return None

    aliases = _arm_aliases(arm)
    left_aliases = _arm_aliases("left")
    right_aliases = _arm_aliases("right")
    mirror_y_between_arms = bool(root.get("mirror_y_between_arms", False))

    by_arm = root.get("by_arm")
    if isinstance(by_arm, Mapping):
        xyz = _extract_by_aliases(by_arm, aliases)
        if xyz is not None:
            return xyz

    xyz = _extract_by_aliases(root, aliases)
    if xyz is not None:
        return xyz

    if mirror_y_between_arms:
        left_xyz = None
        right_xyz = None
        if isinstance(by_arm, Mapping):
            left_xyz = _extract_by_aliases(by_arm, left_aliases)
            right_xyz = _extract_by_aliases(by_arm, right_aliases)
        if left_xyz is None:
            left_xyz = _extract_by_aliases(root, left_aliases)
        if right_xyz is None:
            right_xyz = _extract_by_aliases(root, right_aliases)

        if aliases == right_aliases and left_xyz is not None:
            return _mirror_y(left_xyz)
        if aliases == left_aliases and right_xyz is not None:
            return _mirror_y(right_xyz)

    return _extract_xyz(root)


def get_tool_offset_candidate_paths(
    module_file: str,
    env: Optional[Mapping[str, str]] = None,
) -> List[str]:
    """Build ordered candidate paths for tool_offset.yaml."""
    if env is None:
        env = os.environ

    candidates: List[str] = []

    module_dir = os.path.dirname(os.path.abspath(module_file))
    candidates.append(os.path.join(module_dir, "config", "tool_offset.yaml"))

    explicit = env.get("DEXBOT_TOOL_OFFSET_FILE")
    if explicit:
        candidates.append(os.path.abspath(os.path.expanduser(explicit)))

    ws_env = env.get("DEXBOT_WS")
    if ws_env:
        candidates.append(
            os.path.join(
                os.path.abspath(os.path.expanduser(ws_env)),
                "src",
                "config",
                "tool_offset.yaml",
            )
        )

    p = module_dir
    while True:
        if os.path.basename(p) == "dexbot_ros2_ws":
            candidates.append(
                os.path.join(p, "src", "config", "tool_offset.yaml")
            )
            break
        parent = os.path.dirname(p)
        if parent == p:
            break
        p = parent

    home_default = os.path.join(
        os.path.expanduser("~"), "project", "dexbot_ros2_ws", "src","config", "tool_offset.yaml"
    )
    candidates.append(home_default)

    dedup: List[str] = []
    for c in candidates:
        norm = os.path.normpath(c)
        if norm not in dedup:
            dedup.append(norm)
    return dedup
