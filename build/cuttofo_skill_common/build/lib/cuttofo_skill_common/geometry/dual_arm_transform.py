from __future__ import annotations

import os
from typing import Sequence

import numpy as np
import yaml

from cuttofo_skill_common.config.paths import cuttofo_root, find_ws_root

_LEFT_CALIB_FILENAME = "calibration_result_left.yaml"
_DEFAULT_T_LR_TRANSLATION = np.array([0.0, 0.0, -0.35], dtype=float)
_DEFAULT_R_LR = np.diag([1.0, -1.0, -1.0])


def _load_derivation_translation(calib_path: str) -> np.ndarray | None:
    if not os.path.isfile(calib_path):
        return None
    with open(calib_path, "r", encoding="utf-8") as fh:
        data = yaml.safe_load(fh) or {}
    info = data.get("calibration_info", {})
    derivation = info.get("derivation", {})
    trans = derivation.get("translation_m")
    if trans is None or len(trans) < 3:
        return None
    return np.array([float(trans[0]), float(trans[1]), float(trans[2])], dtype=float)


def T_base_left_right(calib_path: str | None = None) -> np.ndarray:
    """4x4 transform: point in right base -> point in left base (p_L = T @ p_R)."""
    path = calib_path or os.path.join(cuttofo_root(find_ws_root()), "config", _LEFT_CALIB_FILENAME)
    t = _load_derivation_translation(path)
    if t is None:
        t = _DEFAULT_T_LR_TRANSLATION.copy()
    T = np.eye(4, dtype=float)
    T[:3, :3] = _DEFAULT_R_LR
    T[:3, 3] = t
    return T


def right_base_point_to_left(
    point_right: Sequence[float],
    *,
    calib_path: str | None = None,
) -> np.ndarray:
    p = np.array([float(point_right[0]), float(point_right[1]), float(point_right[2]), 1.0])
    out = T_base_left_right(calib_path) @ p
    return out[:3]
