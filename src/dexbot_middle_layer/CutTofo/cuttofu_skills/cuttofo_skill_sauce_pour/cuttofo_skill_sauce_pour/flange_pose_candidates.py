"""Flange pose candidate selection for sauce pouring (SDK IK precheck)."""

from __future__ import annotations

import os
from dataclasses import dataclass
from typing import TYPE_CHECKING, Iterable, List, Optional, Sequence, Tuple

import numpy as np
import yaml

from cuttofo_skill_sauce_pour.sauce_pour_config import flange_pose_candidates_file_path

if TYPE_CHECKING:
    from cuttofo_skill_common.arm.xcore_direct_executor import XcoreDirectExecutor


@dataclass(frozen=True)
class FlangePoseCandidate:
    label: str
    flange_pos_base: Optional[np.ndarray]
    flange_quat_xyzw: List[float]


def _vec3_or_none(raw: Sequence[float] | None) -> Optional[np.ndarray]:
    if raw is None or len(raw) < 3:
        return None
    return np.array([float(raw[0]), float(raw[1]), float(raw[2])], dtype=float)


def _normalize_quat(raw: Sequence[float]) -> List[float]:
    vals = [float(v) for v in raw]
    if len(vals) != 4:
        raise ValueError(f"flange_quat_xyzw must have 4 elements, got {len(vals)}")
    return vals


def _parse_candidate_items(raw_list: list) -> List[FlangePoseCandidate]:
    out: List[FlangePoseCandidate] = []
    for idx, item in enumerate(raw_list):
        if not isinstance(item, dict):
            continue
        quat_raw = item.get("flange_quat_xyzw")
        if quat_raw is None or len(quat_raw) != 4:
            continue
        label = str(item.get("label", f"candidate_{idx}")).strip() or f"candidate_{idx}"
        out.append(
            FlangePoseCandidate(
                label=label,
                flange_pos_base=_vec3_or_none(item.get("flange_pos_base")),
                flange_quat_xyzw=_normalize_quat(quat_raw),
            )
        )
    return out


def _load_external_candidate_list(phase_b_b: dict) -> list:
    override = str(phase_b_b.get("flange_pose_candidates_file", "")).strip()
    path = override if override else flange_pose_candidates_file_path()
    if not os.path.isfile(path):
        return []
    with open(path, "r", encoding="utf-8") as fh:
        data = yaml.safe_load(fh) or {}
    if isinstance(data, list):
        return data
    raw = data.get("flange_pose_candidates")
    return raw if isinstance(raw, list) else []


def parse_flange_pose_candidates(phase_b_b: dict) -> List[FlangePoseCandidate]:
    """Load flange pose candidates from phase_b_b or flange_pose_candidates.yaml."""
    raw_list = phase_b_b.get("flange_pose_candidates")
    if not isinstance(raw_list, list) or not raw_list:
        raw_list = _load_external_candidate_list(phase_b_b)

    if isinstance(raw_list, list) and raw_list:
        parsed = _parse_candidate_items(raw_list)
        if parsed:
            return parsed

    legacy = phase_b_b.get("target_flange_quat_xyzw")
    if legacy is not None and len(legacy) == 4:
        return [
            FlangePoseCandidate(
                label="legacy_target_flange_quat_xyzw",
                flange_pos_base=None,
                flange_quat_xyzw=_normalize_quat(legacy),
            )
        ]
    return []


def _distance_to_target(candidate: FlangePoseCandidate, target: np.ndarray) -> float:
    if candidate.flange_pos_base is None:
        return float("inf")
    return float(np.linalg.norm(candidate.flange_pos_base - target))


def select_pour_flange_pose(
    executor: XcoreDirectExecutor,
    tcp_target: Sequence[float],
    candidates: Iterable[FlangePoseCandidate],
    *,
    label_prefix: str = "pour_left",
) -> Tuple[Optional[List[float]], str, Optional[FlangePoseCandidate]]:
    """Try SDK IK for each candidate; pick the reachable one closest to target."""
    tcp_arr = np.asarray(tcp_target, dtype=float).reshape(3)
    tried: List[str] = []
    valid: List[Tuple[FlangePoseCandidate, str]] = []
    log = getattr(executor, "_log", None)

    for cand in candidates:
        if log is not None:
            log.info(f"[B-b] IK precheck candidate {cand.label!r} …")
        ik_ok, ik_diag = executor.precheck_tcp_fixed_orientation(
            float(tcp_arr[0]),
            float(tcp_arr[1]),
            float(tcp_arr[2]),
            cand.flange_quat_xyzw,
            label=f"{label_prefix}:{cand.label}",
        )
        if ik_ok:
            if log is not None:
                log.info(f"[B-b] IK ok: {cand.label!r}")
            valid.append((cand, ik_diag))
        else:
            if log is not None:
                log.info(f"[B-b] IK fail: {cand.label!r} — {ik_diag}")
            tried.append(f"{cand.label}: {ik_diag}")

    if not valid:
        detail = (
            "浇汁目标在所有法兰姿态候选下均不可达 (IK 求解失败)\n"
            f"  tcp_target=[{tcp_arr[0]:.4f},{tcp_arr[1]:.4f},{tcp_arr[2]:.4f}]\n"
            f"  candidates_tried={len(tried)}\n"
            + "\n".join(f"  - {line}" for line in tried[:8])
        )
        if len(tried) > 8:
            detail += f"\n  ... and {len(tried) - 8} more"
        return None, detail, None

    if len(valid) == 1:
        chosen, diag = valid[0]
        return list(chosen.flange_quat_xyzw), diag, chosen

    chosen, diag = min(valid, key=lambda item: _distance_to_target(item[0], tcp_arr))
    return list(chosen.flange_quat_xyzw), diag, chosen
