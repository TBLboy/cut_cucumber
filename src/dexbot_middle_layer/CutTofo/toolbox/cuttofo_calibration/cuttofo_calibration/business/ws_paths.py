"""Resolve dexbot workspace root and config paths (portable after move under CutTofo/toolbox)."""

from __future__ import annotations

import os


def find_ws_root() -> str:
    env_root = os.environ.get("DEXBOT_WS_ROOT", "").strip()
    if env_root and os.path.isdir(os.path.join(env_root, "src", "dexbot_bottom_layer")):
        return os.path.normpath(env_root)

    here = os.path.dirname(os.path.abspath(__file__))
    candidate = here
    for _ in range(16):
        if os.path.isdir(os.path.join(candidate, "src", "dexbot_bottom_layer")):
            return candidate
        parent = os.path.dirname(candidate)
        if parent == candidate:
            break
        candidate = parent

    if env_root:
        return os.path.normpath(env_root)
    return os.path.expanduser("~/projects/dexbot_ros2_ws_525/dexbot_ros2_ws")


def default_calib_output_dir(arm_side: str) -> str:
    """Default directory for saved hand-eye YAML/CSV (src/config/calib_<side>)."""
    side = (arm_side or "right").strip().lower()
    return os.path.join(find_ws_root(), "src", "config", f"calib_{side}")
