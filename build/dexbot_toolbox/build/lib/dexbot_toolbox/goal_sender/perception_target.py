#!/usr/bin/env python3
"""Perception target helpers used by dexrob_goal_sender."""

import math
from typing import Iterable, Optional, Tuple


def select_best_target_from_objects(
    objects: Iterable,
    target_class: str,
    min_confidence: float,
) -> Optional[Tuple[float, float, float, float]]:
    """Return best target as (x, y, z, confidence) or None."""
    best = None
    for obj in objects:
        if str(getattr(obj, "class_id", "")) != target_class:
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

        if (best is None) or (confidence > best[3]):
            best = (x, y, z, confidence)

    return best
