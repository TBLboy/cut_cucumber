#!/usr/bin/env python3
"""Execution plan helpers for goal sender."""

import bisect
import math
from typing import List, Sequence, Tuple


def build_motion_sequence(
    init_xyz: Sequence[float],
    prep_height: float,
    point3: Sequence[float],
    point4: Sequence[float],
    point5: Sequence[float],
    point6: Sequence[float],
    visual_pick_only: bool,
) -> List[Tuple[float, float, float]]:
    """Build motion sequence for fixed mode or visual-pick-only mode."""
    x, y, z = float(init_xyz[0]), float(init_xyz[1]), float(init_xyz[2])
    sequence: List[Tuple[float, float, float]] = [
        (x, y, z + float(prep_height)),
        (x, y, z),
    ]

    if visual_pick_only:
        return sequence

    for p in (point3, point4, point5, point6):
        sequence.append((float(p[0]), float(p[1]), float(p[2])))
    return sequence


def _build_rounded_heart_xz(theta: float) -> Tuple[float, float]:
    """Return a fuller, softer heart contour in the XZ plane."""
    heart_x = 16.0 * (math.sin(theta) ** 3)
    heart_z = (
        13.0 * math.cos(theta)
        - 5.0 * math.cos(2.0 * theta)
        - 2.0 * math.cos(3.0 * theta)
        - math.cos(4.0 * theta)
    )

    # Blend the classic heart with an oval to make the shoulders fuller
    # and the top/bottom less pointy.
    oval_blend = 0.35
    oval_x = 16.0 * math.sin(theta)
    oval_z = 11.0 * math.cos(theta) - 2.2
    x = (1.0 - oval_blend) * heart_x + oval_blend * oval_x
    z = (1.0 - oval_blend) * heart_z + oval_blend * oval_z
    return x, z


def _sample_closed_curve_evenly(
    raw_points: Sequence[Tuple[float, float]],
    point_count: int,
) -> List[Tuple[float, float]]:
    """Resample a closed curve by arc length so adjacent placements stay even."""
    if not raw_points:
        return []
    if len(raw_points) == 1:
        return [raw_points[0]] * max(1, int(point_count))

    cumulative_lengths = [0.0]
    for i in range(1, len(raw_points)):
        x0, z0 = raw_points[i - 1]
        x1, z1 = raw_points[i]
        cumulative_lengths.append(
            cumulative_lengths[-1] + math.hypot(x1 - x0, z1 - z0)
        )

    total_length = cumulative_lengths[-1]
    if total_length <= 1e-9:
        return [raw_points[0]] * max(1, int(point_count))

    sampled: List[Tuple[float, float]] = []
    for i in range(max(1, int(point_count))):
        target_length = total_length * float(i) / float(point_count)
        idx = bisect.bisect_left(cumulative_lengths, target_length)
        idx = min(max(1, idx), len(raw_points) - 1)

        left_length = cumulative_lengths[idx - 1]
        right_length = cumulative_lengths[idx]
        segment_length = right_length - left_length
        ratio = (
            0.0
            if segment_length <= 1e-9
            else (target_length - left_length) / segment_length
        )
        x0, z0 = raw_points[idx - 1]
        x1, z1 = raw_points[idx]
        sampled.append((x0 + (x1 - x0) * ratio, z0 + (z1 - z0) * ratio))
    return sampled


def build_heart_place_points_xz(
    point_count: int,
    center_x: float,
    plane_y: float,
    center_z: float,
    heart_radius_m: float,
) -> List[Tuple[float, float, float]]:
    """Build a heart-shaped placement trajectory on the XZ plane."""
    count = max(3, int(point_count))
    dense_count = max(360, count * 40)
    dense_curve = [
        _build_rounded_heart_xz(2.0 * math.pi * float(i) / float(dense_count))
        for i in range(dense_count + 1)
    ]
    raw = _sample_closed_curve_evenly(dense_curve, count)

    xs = [p[0] for p in raw]
    zs = [p[1] for p in raw]
    x_mid = 0.5 * (min(xs) + max(xs))
    z_mid = 0.5 * (min(zs) + max(zs))
    x_span = max(xs) - min(xs)
    z_span = max(zs) - min(zs)
    x_scale = (2.0 * float(heart_radius_m) / x_span) if x_span > 1e-9 else 0.0
    z_scale = (2.0 * float(heart_radius_m) / z_span) if z_span > 1e-9 else 0.0

    points: List[Tuple[float, float, float]] = []
    for x_raw, z_raw in raw:
        x = float(center_x) + (x_raw - x_mid) * x_scale
        z = float(center_z) + (z_raw - z_mid) * z_scale
        points.append((x, float(plane_y), z))
    return points
