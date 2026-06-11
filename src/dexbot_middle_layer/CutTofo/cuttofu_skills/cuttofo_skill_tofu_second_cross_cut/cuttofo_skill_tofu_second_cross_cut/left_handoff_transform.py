from __future__ import annotations

import os
from typing import Sequence

import numpy as np
import yaml

_DEFAULT_TRANSLATION = np.array([0.0, 0.0, -0.20], dtype=float)
_DEFAULT_ROTATION = np.diag([1.0, -1.0, -1.0])


def _load_left_base_from_right(calib_path: str) -> np.ndarray:
    if not calib_path or not os.path.isfile(calib_path):
        raise FileNotFoundError(f"left calibration file not found: {calib_path}")
    with open(calib_path, "r", encoding="utf-8") as fh:
        data = yaml.safe_load(fh) or {}
    info = data.get("calibration_info", {})
    derivation = info.get("derivation", {})
    trans = derivation.get("translation_m")
    t = _DEFAULT_TRANSLATION.copy()
    if trans is not None and len(trans) >= 3:
        t = np.array([float(trans[0]), float(trans[1]), float(trans[2])], dtype=float)
    T = np.eye(4, dtype=float)
    T[:3, :3] = _DEFAULT_ROTATION
    T[:3, 3] = t
    return T


def left_base_from_right(calib_path: str) -> np.ndarray:
    return _load_left_base_from_right(calib_path)


def right_base_point_to_left(
    point_right: Sequence[float],
    *,
    calib_path: str,
) -> np.ndarray:
    T = _load_left_base_from_right(calib_path)
    p = np.array([float(point_right[0]), float(point_right[1]), float(point_right[2]), 1.0], dtype=float)
    out = T @ p
    return out[:3]


def left_base_point_to_right(
    point_left: Sequence[float],
    *,
    calib_path: str,
) -> np.ndarray:
    T = _load_left_base_from_right(calib_path)
    p = np.array([float(point_left[0]), float(point_left[1]), float(point_left[2]), 1.0], dtype=float)
    out = np.linalg.inv(T) @ p
    return out[:3]


def right_base_vector_to_left(
    vec_right: Sequence[float],
    *,
    calib_path: str,
) -> np.ndarray:
    T = _load_left_base_from_right(calib_path)
    return T[:3, :3] @ np.asarray(vec_right, dtype=float).reshape(3)


def left_base_vector_to_right(
    vec_left: Sequence[float],
    *,
    calib_path: str,
) -> np.ndarray:
    T = _load_left_base_from_right(calib_path)
    return T[:3, :3].T @ np.asarray(vec_left, dtype=float).reshape(3)
