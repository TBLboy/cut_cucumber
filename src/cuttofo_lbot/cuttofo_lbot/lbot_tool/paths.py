"""Workspace path injection for dexbot_bottom_layer (arm_api + linkerbot SDK)."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

_CONFIG_FILENAME = "dexbot_workspace.json"

_DEFAULT_BOTTOM = Path(
    "/home/linkerhand/Project/dexbot_ros2_ws/src/dexbot_bottom_layer/dexbot_bottom_layer"
)


def toolkit_dir() -> Path:
    """Directory containing this package (lbot_tool)."""
    return Path(__file__).resolve().parent


def app_config_dir() -> Path:
    """GUI 持久化目录：路点、界面偏好等。"""
    d = toolkit_dir() / "config"
    d.mkdir(parents=True, exist_ok=True)
    return d


def persist_arm_waypoints_path() -> Path:
    return app_config_dir() / "arm_waypoints.json"


def persist_hand_waypoints_path() -> Path:
    return app_config_dir() / "hand_waypoints.json"


def persist_ui_prefs_path() -> Path:
    return app_config_dir() / "ui_prefs.json"


def workspace_config_path() -> Path:
    """JSON file storing dexbot_bottom_layer; same folder as main.py."""
    return toolkit_dir() / _CONFIG_FILENAME


def _load_saved_bottom() -> Path | None:
    cfg = workspace_config_path()
    if not cfg.is_file():
        return None
    try:
        data = json.loads(cfg.read_text(encoding="utf-8"))
        raw = str(data.get("dexbot_bottom_layer", "")).strip()
        if not raw:
            return None
        p = Path(raw).expanduser().resolve()
        if p.is_dir():
            return p
    except (OSError, json.JSONDecodeError, ValueError):
        pass
    return None


def dexbot_bottom_layer() -> Path:
    """Priority: env DEXBOT_BOTTOM_LAYER > dexbot_workspace.json > default."""
    raw = os.environ.get("DEXBOT_BOTTOM_LAYER", "").strip()
    if raw:
        return Path(raw).expanduser().resolve()
    saved = _load_saved_bottom()
    if saved is not None:
        return saved
    return _DEFAULT_BOTTOM


def arm_api_python_dir() -> Path:
    return dexbot_bottom_layer() / "lbot_catch" / "arm_api" / "Python"


def linkerbot_src_dir() -> Path:
    return dexbot_bottom_layer() / "linkerbot-python-sdk" / "src"


def xcore_sdk_root() -> Path:
    return dexbot_bottom_layer() / "xcoresdk_python-v0.5.1.ar_12"


def validate_workspace_root(root: Path) -> tuple[bool, str]:
    """Check that root looks like dexbot_bottom_layer (arm API + linkerbot src)."""
    root = root.expanduser().resolve()
    if not root.exists():
        return False, "路径不存在。"
    if not root.is_dir():
        return False, "不是文件夹。"
    arm = root / "lbot_catch" / "arm_api" / "Python"
    if not arm.is_dir():
        return False, "未找到 lbot_catch/arm_api/Python，请选 dexbot_bottom_layer 这一层目录。"
    lb = root / "linkerbot-python-sdk" / "src"
    if not lb.is_dir():
        return False, "未找到 linkerbot-python-sdk/src。"
    return True, ""


def save_dexbot_bottom_layer(root: Path | str) -> None:
    """Write dexbot_workspace.json (same effect as editing paths 默认值 + 重启)."""
    root = Path(root).expanduser().resolve()
    data = {"dexbot_bottom_layer": str(root)}
    workspace_config_path().write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


def ensure_sys_path() -> None:
    ap = str(arm_api_python_dir())
    lp = str(linkerbot_src_dir())
    if ap not in sys.path:
        sys.path.insert(0, ap)
    if lp not in sys.path:
        sys.path.insert(0, lp)


def setup_xcore_env() -> None:
    root = xcore_sdk_root()
    if root.is_dir():
        os.environ.setdefault("DEXBOT_XCORE_SDK_ROOT", str(root))
