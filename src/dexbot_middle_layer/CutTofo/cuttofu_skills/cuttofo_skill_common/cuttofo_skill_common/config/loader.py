from __future__ import annotations

import os
from typing import Any, Dict

import numpy as np

from cuttofo_skill_common.config.paths import resolve_urdf_rel_path
from cuttofo_skill_common.config.skill_config import load_skill_yaml, resolve_skill_config_path

_ARMS_ENV = "CUTTOFO_ARM_CONFIG"
_ARMS_FILE = "arms.yaml"
_ARMS_PACKAGE = "cuttofo_skill_common"


def arms_config_path() -> str:
    return resolve_skill_config_path(_ARMS_PACKAGE, _ARMS_FILE, env_var=_ARMS_ENV)


def load_arms_config() -> Dict[str, Any]:
    return load_skill_yaml(_ARMS_PACKAGE, _ARMS_FILE, env_var=_ARMS_ENV)


def get_arm_config(arm_side: str | None = None) -> Dict[str, Any]:
    config = load_arms_config()
    side = arm_side or os.environ.get("CUTTOFO_ACTIVE_ARM", "") or config.get("active_arm", "right")
    if side not in ("left", "right"):
        raise ValueError(f"Invalid arm_side: {side}, expected 'left' or 'right'")
    arm = dict(config.get("arms", {}).get(side, {}))
    arm["side"] = side
    return arm


def get_urdf_path(arm_config: Dict[str, Any]) -> str:
    rel = arm_config["urdf"]["path"]
    return os.path.normpath(resolve_urdf_rel_path(rel))


_LEFT_MIRROR = np.diag([1.0, -1.0, -1.0])


def mirror_pos(pos: np.ndarray) -> np.ndarray:
    return _LEFT_MIRROR @ np.asarray(pos, dtype=float)


def mirror_rotmat(rot: np.ndarray) -> np.ndarray:
    return _LEFT_MIRROR @ np.asarray(rot, dtype=float)


def mirror_quat(quat: np.ndarray) -> np.ndarray:
    from scipy.spatial.transform import Rotation

    rot = Rotation.from_quat(np.asarray(quat, dtype=float)).as_matrix()
    return Rotation.from_matrix(_LEFT_MIRROR @ rot).as_quat()


def mirror_corners(corners: np.ndarray) -> np.ndarray:
    return np.asarray(corners, dtype=float) @ _LEFT_MIRROR
