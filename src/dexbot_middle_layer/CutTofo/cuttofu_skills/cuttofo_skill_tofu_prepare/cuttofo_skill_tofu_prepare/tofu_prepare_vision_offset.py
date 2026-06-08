"""Prepare-only target shifts from vision geometry (not shared with perception publishers)."""

from __future__ import annotations

from typing import TYPE_CHECKING

import numpy as np

if TYPE_CHECKING:
    from cuttofo_skill_common.perception.prepare_vision_state import PrepareVisionState
    from rclpy.node import Node


def _vec3(raw, default: tuple[float, float, float] = (0.0, 0.0, 0.0)) -> np.ndarray:
    if raw is None:
        return np.array(default, dtype=float)
    seq = list(raw)
    if len(seq) < 3:
        return np.array(default, dtype=float)
    return np.array([float(seq[0]), float(seq[1]), float(seq[2])], dtype=float)


def _principal_axis_unit(axis: np.ndarray) -> np.ndarray:
    vec = np.asarray(axis, dtype=np.float64).reshape(3)
    norm = float(np.linalg.norm(vec))
    if norm < 1e-6:
        vec = np.array([1.0, 0.0, 0.0], dtype=np.float64)
    else:
        vec = vec / norm
    if vec[0] < 0.0:
        vec = -vec
    return vec


def _along_axis_offset_m(axis: np.ndarray, length_m: float, fraction: float) -> np.ndarray:
    """fraction * (length/2) along normalized principal axis."""
    frac = float(fraction)
    if abs(frac) < 1e-9:
        return np.zeros(3, dtype=np.float64)
    half_len = max(0.02, float(length_m)) * 0.5
    return _principal_axis_unit(axis) * (frac * half_len)


def apply_tofu_prepare_target_offsets(
    target_pos: np.ndarray,
    profile: dict,
    node: Node,
) -> np.ndarray:
    """Apply fixed profile offsets on right-arm base TCP target for tofu prepare."""
    pos = np.asarray(target_pos, dtype=float).reshape(3)
    base = pos.copy()
    manual = _vec3(profile.get("target_offset_m"))
    if float(np.linalg.norm(manual)) > 1e-9:
        pos = pos + manual
    if not np.allclose(pos, base):
        node.get_logger().info(
            "tofu prepare target offset: "
            f"base=[{base[0]:.4f},{base[1]:.4f},{base[2]:.4f}] "
            f"target_offset_m={manual.tolist()} "
            f"final=[{pos[0]:.4f},{pos[1]:.4f},{pos[2]:.4f}]"
        )
    return pos


def apply_cucumber_prepare_target_offsets(
    target_pos: np.ndarray,
    vision_state: PrepareVisionState | None,
    profile: dict,
    node: Node,
) -> np.ndarray:
    """Apply profile offsets on right-arm base TCP target (after corner geometry)."""
    pos = np.asarray(target_pos, dtype=float).reshape(3)
    base = pos.copy()
    frac = float(profile.get("hold_along_axis_fraction", 0.0))
    if abs(frac) > 1e-9 and vision_state is not None:
        axis = np.array(
            [
                float(vision_state.principal_axis.x),
                float(vision_state.principal_axis.y),
                float(vision_state.principal_axis.z),
            ],
            dtype=float,
        )
        length_m = float(getattr(vision_state, "length_m", 0.0) or 0.0)
        pos = pos + _along_axis_offset_m(axis, length_m, frac)
    manual = _vec3(profile.get("target_offset_m"))
    if float(np.linalg.norm(manual)) > 1e-9:
        pos = pos + manual
    if not np.allclose(pos, base):
        node.get_logger().info(
            "cucumber prepare target offset: "
            f"base=[{base[0]:.4f},{base[1]:.4f},{base[2]:.4f}] "
            f"hold_along_axis_fraction={frac} "
            f"target_offset_m={manual.tolist()} "
            f"final=[{pos[0]:.4f},{pos[1]:.4f},{pos[2]:.4f}]"
        )
    return pos
