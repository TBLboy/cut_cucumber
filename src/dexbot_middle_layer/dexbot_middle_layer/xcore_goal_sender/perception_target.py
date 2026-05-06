#!/usr/bin/env python3
"""Perception target helpers used by dexrob_goal_sender."""

import math
from typing import Dict, Iterable, List, Optional, Tuple


def _class_matches(obj_class: str, target_class: str) -> bool:
    """宽松类别匹配：支持大小写无关与包含关系。"""
    obj_norm = (obj_class or "").strip().lower()
    target_norm = (target_class or "").strip().lower()

    # 空目标类别或 any：接受任意类别
    if not target_norm or target_norm == "any":
        return True
    if not obj_norm:
        return False

    return (
        obj_norm == target_norm
        or target_norm in obj_norm
        or obj_norm in target_norm
    )


def _extract_bbox_area(obj) -> float:
    """Read 2D bbox area from geometric_features [x, y, w, h, ...]."""
    feats = list(getattr(obj, "geometric_features", []) or [])
    if len(feats) < 4:
        return 0.0
    width = float(feats[2])
    height = float(feats[3])
    if (not math.isfinite(width)) or (not math.isfinite(height)):
        return 0.0
    return max(0.0, width) * max(0.0, height)


def _extract_mask_area(obj) -> float:
    """Read mask area in pixels.

    Preferred source:
    1. geometric_features[4] written by sam3_detector_node
    2. count non-zero bytes from mask_image if present
    """
    feats = list(getattr(obj, "geometric_features", []) or [])
    if len(feats) >= 5:
        area = float(feats[4])
        if math.isfinite(area) and area > 0.0:
            return area

    mask_msg = getattr(obj, "mask_image", None)
    data = getattr(mask_msg, "data", None)
    if not data:
        return 0.0
    return float(sum(1 for value in data if int(value) > 0))


def extract_target_candidates(
    objects: Iterable,
    target_class: str,
    min_confidence: float,
) -> List[Dict[str, float]]:
    """Extract valid candidates and attach 2D area metadata."""
    candidates = []
    for obj in objects:
        obj_class = str(getattr(obj, "class_id", ""))
        if not _class_matches(obj_class, target_class):
            continue

        confidence = float(getattr(obj, "confidence", 0.0))
        if (not math.isfinite(confidence)) or (confidence < float(min_confidence)):
            continue

        pose = getattr(obj, "pose", None)
        pos = getattr(pose, "position", None)
        if pos is None:
            continue

        x = float(getattr(pos, "x", float("nan")))
        y = float(getattr(pos, "y", float("nan")))
        z = float(getattr(pos, "z", float("nan")))
        if not (math.isfinite(x) and math.isfinite(y) and math.isfinite(z)):
            continue

        mask_area = _extract_mask_area(obj)
        bbox_area = _extract_bbox_area(obj)
        selection_area = mask_area if mask_area > 0.0 else bbox_area
        candidates.append(
            {
                "x": x,
                "y": y,
                "z": z,
                "confidence": confidence,
                "mask_area": mask_area,
                "bbox_area": bbox_area,
                "selection_area": selection_area,
            }
        )
    return candidates


def select_best_candidate(
    candidates: Iterable[Dict[str, float]],
    excluded_xyz_list: Optional[Iterable[Tuple[float, float, float]]] = None,
    exclusion_radius_m: float = 0.0,
) -> Optional[Dict[str, float]]:
    """Exclude placed regions first, then choose the largest-area candidate."""
    excluded = list(excluded_xyz_list or [])
    best = None
    best_rank = None
    radius = max(0.0, float(exclusion_radius_m))

    for cand in candidates:
        x = float(cand["x"])
        y = float(cand["y"])
        z = float(cand["z"])

        blocked = False
        for ex in excluded:
            dx = x - float(ex[0])
            dy = y - float(ex[1])
            dz = z - float(ex[2])
            dist = (dx * dx + dy * dy + dz * dz) ** 0.5
            if dist <= radius:
                blocked = True
                break
        if blocked:
            continue

        rank = (
            float(cand.get("selection_area", 0.0)),
            float(cand.get("mask_area", 0.0)),
            float(cand.get("confidence", 0.0)),
        )
        if (best is None) or (rank > best_rank):
            best = cand
            best_rank = rank

    return best


def select_best_target_from_objects(
    objects: Iterable,
    target_class: str,
    min_confidence: float,
    excluded_xyz_list: Optional[Iterable[Tuple[float, float, float]]] = None,
    exclusion_radius_m: float = 0.0,
) -> Optional[Tuple[float, float, float, float]]:
    """Return best target as (x, y, z, confidence) or None."""
    candidates = extract_target_candidates(objects, target_class, min_confidence)
    best = select_best_candidate(
        candidates,
        excluded_xyz_list=excluded_xyz_list,
        exclusion_radius_m=exclusion_radius_m,
    )
    if best is None:
        return None
    return (
        float(best["x"]),
        float(best["y"]),
        float(best["z"]),
        float(best["confidence"]),
    )
