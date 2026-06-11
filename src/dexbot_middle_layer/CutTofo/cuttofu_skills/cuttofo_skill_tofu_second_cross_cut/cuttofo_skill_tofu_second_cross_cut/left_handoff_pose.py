from __future__ import annotations

from typing import Sequence

import numpy as np

from cuttofo_skill_tofu_second_cross_cut.left_flange_pose_candidates import (
    LeftHandoffSelection,
    parse_left_flange_pose_candidates,
    select_left_handoff_flange_pose,
)
from cuttofo_skill_tofu_second_cross_cut.left_handoff_transform import (
    left_base_point_to_right,
    left_base_vector_to_right,
    right_base_point_to_left,
)


def compute_left_handoff_tcp_target(
    right_tcp_in_right_base: np.ndarray,
    right_flange_rot: np.ndarray,
    left_handoff_cfg: dict,
) -> tuple[np.ndarray, np.ndarray]:
    right_flange_offset = np.asarray(
        left_handoff_cfg.get("right_flange_target_offset", [0.0, 0.0, 0.0]),
        dtype=float,
    )
    left_calib_path = str(left_handoff_cfg.get("left_calibration_file", "")).strip()
    if not left_calib_path:
        raise ValueError("left_handoff.left_calibration_file is empty")
    handoff_point_in_right_base = (
        np.asarray(right_tcp_in_right_base, dtype=float)
        + np.asarray(right_flange_rot, dtype=float).reshape(3, 3) @ right_flange_offset
    )
    target_tcp_in_left_base = right_base_point_to_left(
        handoff_point_in_right_base,
        calib_path=left_calib_path,
    )
    return handoff_point_in_right_base, target_tcp_in_left_base


def derive_right_flange_target_offset_absolute(
    right_flange_rot: np.ndarray,
    right_tcp_in_right_base: np.ndarray,
    left_actual_tcp_base: np.ndarray,
    left_handoff_cfg: dict,
) -> np.ndarray:
    """Absolute offset in right flange frame: right_tcp + R_flange @ offset -> left_actual after T_lr."""
    left_calib_path = str(left_handoff_cfg.get("left_calibration_file", "")).strip()
    if not left_calib_path:
        raise ValueError("left_handoff.left_calibration_file is empty")
    handoff_point_in_right_base = left_base_point_to_right(
        np.asarray(left_actual_tcp_base, dtype=float).reshape(3),
        calib_path=left_calib_path,
    )
    delta_right = np.asarray(handoff_point_in_right_base, dtype=float).reshape(3) - np.asarray(
        right_tcp_in_right_base, dtype=float
    ).reshape(3)
    return np.asarray(right_flange_rot, dtype=float).reshape(3, 3).T @ delta_right


def derive_right_flange_target_offset_sample(
    right_flange_rot: np.ndarray,
    left_target_tcp_base: np.ndarray,
    left_actual_tcp_base: np.ndarray,
    left_handoff_cfg: dict,
) -> np.ndarray:
    """Deprecated residual form; kept for compatibility. Prefer derive_right_flange_target_offset_absolute."""
    left_calib_path = str(left_handoff_cfg.get("left_calibration_file", "")).strip()
    if not left_calib_path:
        raise ValueError("left_handoff.left_calibration_file is empty")
    delta_left = np.asarray(left_actual_tcp_base, dtype=float).reshape(3) - np.asarray(
        left_target_tcp_base, dtype=float
    ).reshape(3)
    delta_right_base = left_base_vector_to_right(delta_left, calib_path=left_calib_path)
    return np.asarray(right_flange_rot, dtype=float).reshape(3, 3).T @ delta_right_base


def select_left_handoff_target(
    executor,
    right_tcp_in_right_base: np.ndarray,
    right_flange_rot: np.ndarray,
    left_handoff_cfg: dict,
    *,
    label_prefix: str = "left_handoff",
) -> tuple[np.ndarray, LeftHandoffSelection]:
    handoff_point_in_right_base, target_tcp_in_left_base = compute_left_handoff_tcp_target(
        right_tcp_in_right_base,
        right_flange_rot,
        left_handoff_cfg,
    )
    candidates = parse_left_flange_pose_candidates(left_handoff_cfg)
    if not candidates:
        raise ValueError("left_handoff flange pose candidates are empty")
    selection, detail = select_left_handoff_flange_pose(
        executor=executor,
        tcp_target=target_tcp_in_left_base,
        tcp_offset=left_handoff_cfg.get("tcp_offset", [0.0, 0.0, 0.0]),
        candidates=candidates,
        label_prefix=label_prefix,
    )
    if selection is None:
        raise ValueError(detail)
    return handoff_point_in_right_base, selection


FLANGE_MOVE_LABEL_PREFIX = "FLANGE::"


def left_handoff_tcp_to_flange_pose6(
    tcp_target: np.ndarray,
    flange_quat_xyzw: Sequence[float],
    tcp_offset: Sequence[float],
) -> list[float]:
    """Skill TCP goal -> flangeInBase pose6 using skill-local tcp_offset only."""
    from scipy.spatial.transform import Rotation as R

    rot = R.from_quat(np.asarray(flange_quat_xyzw, dtype=float).reshape(4))
    flange_pos = np.asarray(tcp_target, dtype=float).reshape(3) - rot.apply(
        np.asarray(tcp_offset, dtype=float).reshape(3)
    )
    eul = rot.as_euler("xyz")
    return [
        float(flange_pos[0]),
        float(flange_pos[1]),
        float(flange_pos[2]),
        float(eul[0]),
        float(eul[1]),
        float(eul[2]),
    ]


def left_handoff_ros_move_pose_from_selection(
    selection: LeftHandoffSelection,
    left_handoff_cfg: dict,
) -> list[float]:
    """Map skill left TCP goal to flangeInBase pose6 for move_cartesian (FLANGE:: label)."""
    return left_handoff_tcp_to_flange_pose6(
        selection.tcp_target,
        selection.flange_quat_xyzw,
        left_handoff_cfg.get("tcp_offset", [0.0, 0.0, 0.0]),
    )
