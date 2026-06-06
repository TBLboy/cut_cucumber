from __future__ import annotations

import os
from typing import Any, Dict

import numpy as np
import yaml

from cuttofo_xcore.ar5_toolbox_paths import resolve_urdf_rel_path

_WS_ROOT = os.environ.get(
    "DEXBOT_WS_ROOT",
    os.path.expanduser("~/Project/cucumber/dexbot_ros2_ws"),
)


def _resolve_path(rel: str) -> str:
    return os.path.normpath(os.path.join(_WS_ROOT, "src", "cuttofo_xcore", rel))


def load_config() -> Dict[str, Any]:
    config_path = os.environ.get("CUTTOFO_CONFIG", "") or _resolve_path("config/cuttofo_config.yaml")
    with open(config_path, "r") as f:
        return yaml.safe_load(f)


def get_arm_config(arm_side: str | None = None) -> Dict[str, Any]:
    config = load_config()
    side = arm_side or os.environ.get("CUTTOFO_ACTIVE_ARM", "") or config.get("active_arm", "right")
    if side not in ("left", "right"):
        raise ValueError(f"Invalid arm_side: {side}, expected 'left' or 'right'")
    arm = dict(config.get("arms", {}).get(side, {}))
    arm["side"] = side
    arm["config"] = config
    return arm


def get_urdf_path(arm_config: Dict[str, Any]) -> str:
    rel = arm_config["urdf"]["path"]
    return os.path.normpath(resolve_urdf_rel_path(rel))


_LEFT_MIRROR = np.diag([1.0, -1.0, -1.0])


def mirror_pos(pos: np.ndarray) -> np.ndarray:
    return _LEFT_MIRROR @ np.asarray(pos, dtype=float)


def mirror_rotmat(R: np.ndarray) -> np.ndarray:
    return _LEFT_MIRROR @ np.asarray(R, dtype=float)


def mirror_quat(quat: np.ndarray) -> np.ndarray:
    from scipy.spatial.transform import Rotation
    R_left = Rotation.from_quat(np.asarray(quat, dtype=float)).as_matrix()
    R_right = _LEFT_MIRROR @ R_left
    return Rotation.from_matrix(R_right).as_quat()


def mirror_corners(corners: np.ndarray) -> np.ndarray:
    return np.asarray(corners, dtype=float) @ _LEFT_MIRROR
