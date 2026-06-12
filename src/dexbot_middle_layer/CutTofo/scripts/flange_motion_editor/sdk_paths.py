"""Resolve workspace paths for xCore SDK imports (no hardcoded home paths)."""

from __future__ import annotations

import sys
from pathlib import Path


def find_workspace_root(start: Path | None = None) -> Path:
    cur = (start or Path(__file__).resolve().parent).resolve()
    for _ in range(10):
        if (cur / "src" / "dexbot_high_layer").is_dir():
            return cur
        parent = cur.parent
        if parent == cur:
            break
        cur = parent
    raise FileNotFoundError(
        "无法定位工作空间：向上未找到 src/dexbot_high_layer。"
        "请从 dexbot_ros2_ws 内运行，或设置 PYTHONPATH 包含 dexbot_high_layer。"
    )


def setup_sdk_imports(script_dir: Path | None = None) -> Path:
    """Insert dexbot_high_layer onto sys.path; return that directory."""
    ws = find_workspace_root(script_dir)
    high_layer = ws / "src" / "dexbot_high_layer"
    path_str = str(high_layer)
    if path_str not in sys.path:
        sys.path.insert(0, path_str)
    return high_layer


def setup_lbot_imports(script_dir: Path | None = None) -> Path:
    """Insert lbot Python API onto sys.path."""
    ws = find_workspace_root(script_dir)
    lbot_root = ws / "src/dexbot_bottom_layer/dexbot_bottom_layer/lbot_catch/arm_api/Python"
    path_str = str(lbot_root)
    if path_str not in sys.path:
        sys.path.insert(0, path_str)
    return lbot_root
