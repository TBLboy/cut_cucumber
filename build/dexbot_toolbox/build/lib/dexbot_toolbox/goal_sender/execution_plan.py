#!/usr/bin/env python3
"""Execution plan helpers for goal sender."""

from typing import Iterable, List, Sequence, Tuple


def build_motion_sequence(
    init_curr: Sequence[float],
    init_xyz: Sequence[float],
    prep_height: float,
    point3: Sequence[float],
    point4: Sequence[float],
    point5: Sequence[float],
    point6: Sequence[float],
    visual_pick_only: bool,
) -> List[Tuple[float, float, float]]:
    """Build motion sequence for fixed mode or visual-pick-only mode."""
    x_curr, y_curr, z_curr = float(init_curr[0]), float(init_curr[1]), float(init_curr[2])
    x, y, z = float(init_xyz[0]), float(init_xyz[1]), float(init_xyz[2])
    sequence: List[Tuple[float, float, float]] = [
        (x_curr+0.10, y_curr-0.10, z_curr+0.10),
        # (x_curr+0.1, y_curr, z_curr),
        # (x, y, z + float(prep_height)),
        # (x, y, z),
    ]

    if visual_pick_only:
        return sequence

    for p in (point3, point4, point5, point6):
        sequence.append((float(p[0]), float(p[1]), float(p[2])))
    return sequence
