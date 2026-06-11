from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Iterable, List, Optional, Sequence, Tuple

import numpy as np
import yaml
from scipy.spatial.transform import Rotation as R

from cuttofo_skill_tofu_second_cross_cut.tofu_second_cross_cut_config import (
    left_flange_pose_candidates_file_path,
)


@dataclass(frozen=True)
class LeftFlangePoseCandidate:
    label: str
    flange_pos_base: Optional[np.ndarray]
    flange_quat_xyzw: List[float]
    left_target_tcp_base: Optional[np.ndarray] = None
    left_actual_tcp_base: Optional[np.ndarray] = None
    right_tcp_in_right_base: Optional[np.ndarray] = None
    right_flange_quat_xyzw: Optional[List[float]] = None
    derived_right_flange_target_offset: Optional[np.ndarray] = None


@dataclass(frozen=True)
class LeftHandoffSelection:
    tcp_target: np.ndarray
    flange_target: np.ndarray
    flange_quat_xyzw: List[float]
    candidate: LeftFlangePoseCandidate
    diag: str


def _vec3_or_none(raw: Sequence[float] | None) -> Optional[np.ndarray]:
    if raw is None or len(raw) < 3:
        return None
    return np.array([float(raw[0]), float(raw[1]), float(raw[2])], dtype=float)


def _normalize_quat(raw: Sequence[float]) -> List[float]:
    vals = [float(v) for v in raw]
    if len(vals) != 4:
        raise ValueError(f"flange_quat_xyzw must have 4 elements, got {len(vals)}")
    return vals


def _normalize_quat_or_none(raw: Sequence[float] | None) -> Optional[List[float]]:
    if raw is None:
        return None
    vals = [float(v) for v in raw]
    if len(vals) != 4:
        return None
    return vals


def _parse_candidate_items(raw_list: list) -> List[LeftFlangePoseCandidate]:
    out: List[LeftFlangePoseCandidate] = []
    for idx, item in enumerate(raw_list):
        if not isinstance(item, dict):
            continue
        quat_raw = item.get("flange_quat_xyzw")
        if quat_raw is None or len(quat_raw) != 4:
            continue
        label = str(item.get("label", f"candidate_{idx}")).strip() or f"candidate_{idx}"
        out.append(
            LeftFlangePoseCandidate(
                label=label,
                flange_pos_base=_vec3_or_none(item.get("flange_pos_base")),
                flange_quat_xyzw=_normalize_quat(quat_raw),
                left_target_tcp_base=_vec3_or_none(item.get("left_target_tcp_base")),
                left_actual_tcp_base=_vec3_or_none(item.get("left_actual_tcp_base")),
                right_tcp_in_right_base=_vec3_or_none(item.get("right_tcp_in_right_base")),
                right_flange_quat_xyzw=_normalize_quat_or_none(item.get("right_flange_quat_xyzw")),
                derived_right_flange_target_offset=_vec3_or_none(
                    item.get("derived_right_flange_target_offset")
                ),
            )
        )
    return out


def _load_external_candidate_list(left_handoff_cfg: dict) -> list:
    override = str(left_handoff_cfg.get("flange_pose_candidates_file", "")).strip()
    path = override if override else left_flange_pose_candidates_file_path()
    if not os.path.isfile(path):
        return []
    with open(path, "r", encoding="utf-8") as fh:
        data = yaml.safe_load(fh) or {}
    if isinstance(data, list):
        return data
    raw = data.get("flange_pose_candidates")
    return raw if isinstance(raw, list) else []


def parse_left_flange_pose_candidates(left_handoff_cfg: dict) -> List[LeftFlangePoseCandidate]:
    raw_list = left_handoff_cfg.get("flange_pose_candidates")
    if not isinstance(raw_list, list) or not raw_list:
        raw_list = _load_external_candidate_list(left_handoff_cfg)
    if not isinstance(raw_list, list) or not raw_list:
        return []
    return _parse_candidate_items(raw_list)


def _candidate_flange_target(
    tcp_target: np.ndarray,
    tcp_offset: np.ndarray,
    flange_quat_xyzw: Sequence[float],
) -> np.ndarray:
    rot = R.from_quat(np.asarray(flange_quat_xyzw, dtype=float).reshape(4)).as_matrix()
    return np.asarray(tcp_target, dtype=float).reshape(3) - rot @ np.asarray(tcp_offset, dtype=float).reshape(3)


def _distance_to_target(candidate: LeftFlangePoseCandidate, flange_target: np.ndarray) -> float:
    if candidate.flange_pos_base is None:
        return float("inf")
    return float(np.linalg.norm(candidate.flange_pos_base - flange_target))


def select_left_handoff_flange_pose(
    executor,
    tcp_target: Sequence[float],
    tcp_offset: Sequence[float],
    candidates: Iterable[LeftFlangePoseCandidate],
    *,
    label_prefix: str = "left_handoff",
) -> Tuple[Optional[LeftHandoffSelection], str]:
    tcp_arr = np.asarray(tcp_target, dtype=float).reshape(3)
    tcp_offset_arr = np.asarray(tcp_offset, dtype=float).reshape(3)
    tried: List[str] = []
    valid: List[Tuple[LeftFlangePoseCandidate, np.ndarray, str]] = []
    log = getattr(executor, "_log", None)

    for cand in candidates:
        if log is not None:
            log.info(f"[left_handoff] IK precheck candidate {cand.label!r} ...")
        ik_ok, ik_diag = executor.precheck_tcp_fixed_orientation(
            float(tcp_arr[0]),
            float(tcp_arr[1]),
            float(tcp_arr[2]),
            cand.flange_quat_xyzw,
            label=f"{label_prefix}:{cand.label}",
        )
        if not ik_ok:
            if log is not None:
                log.info(f"[left_handoff] IK fail: {cand.label!r} - {ik_diag}")
            tried.append(f"{cand.label}: {ik_diag}")
            continue
        flange_target = _candidate_flange_target(tcp_arr, tcp_offset_arr, cand.flange_quat_xyzw)
        if log is not None:
            log.info(
                "[left_handoff] IK ok: %r flange_target=(%.4f, %.4f, %.4f)"
                % (
                    cand.label,
                    float(flange_target[0]),
                    float(flange_target[1]),
                    float(flange_target[2]),
                )
            )
        valid.append((cand, flange_target, ik_diag))

    if not valid:
        detail = (
            "left_handoff target unreachable for all flange pose candidates\n"
            f"  tcp_target=[{tcp_arr[0]:.4f},{tcp_arr[1]:.4f},{tcp_arr[2]:.4f}]\n"
            f"  candidates_tried={len(tried)}\n"
            + "\n".join(f"  - {line}" for line in tried[:8])
        )
        if len(tried) > 8:
            detail += f"\n  ... and {len(tried) - 8} more"
        return None, detail

    chosen, flange_target, diag = min(
        valid,
        key=lambda item: _distance_to_target(item[0], item[1]),
    )
    return (
        LeftHandoffSelection(
            tcp_target=tcp_arr,
            flange_target=np.asarray(flange_target, dtype=float).reshape(3),
            flange_quat_xyzw=list(chosen.flange_quat_xyzw),
            candidate=chosen,
            diag=diag,
        ),
        diag,
    )
