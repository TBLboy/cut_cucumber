#!/usr/bin/env python3
"""
Process raw flange motion into a spatial-only trajectory.

Semantic goal:
  Raw capture = time-series (fast/slow/pause encoded in sample density).
  Processed output = geometry only (like ink on paper), with uniform
  arc-length spacing. Replay timing is decided later by RT speed params.

Pipeline:
  1. Strip timestamps
  2. Remove spatial outliers
  3. Collapse consecutive duplicate poses (pause / dwell compression)
  4. Smooth along spatial path order
  5. Uniform arc-length resample
  6. SE(3) delta extraction (no time)

Usage:
    python3 process_flange_motion.py INPUT_YAML [--output OUTPUT_DIR]
"""

from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path
from typing import List, Tuple

import numpy as np
import yaml
from scipy.spatial.transform import Rotation as R, Slerp

TRAJECTORY_SEMANTIC = "spatial_only"

# ---------------------------------------------------------------------------
# SE(3) helpers
# ---------------------------------------------------------------------------


def rpy_to_rot(rx: float, ry: float, rz: float) -> np.ndarray:
    cx, sx = math.cos(rx), math.sin(rx)
    cy, sy = math.cos(ry), math.sin(ry)
    cz, sz = math.cos(rz), math.sin(rz)
    rz_m = np.array([[cz, -sz, 0.0], [sz, cz, 0.0], [0.0, 0.0, 1.0]])
    ry_m = np.array([[cy, 0.0, sy], [0.0, 1.0, 0.0], [-sy, 0.0, cy]])
    rx_m = np.array([[1.0, 0.0, 0.0], [0.0, cx, -sx], [0.0, sx, cx]])
    return rz_m @ ry_m @ rx_m


def rot_to_rpy(rot: np.ndarray) -> np.ndarray:
    return R.from_matrix(rot).as_euler("xyz")


def pose6_to_matrix(pose6: List[float]) -> np.ndarray:
    x, y, z, rx, ry, rz = pose6
    mat = np.eye(4)
    mat[:3, :3] = rpy_to_rot(rx, ry, rz)
    mat[:3, 3] = [x, y, z]
    return mat


def matrix_to_pose6(mat: np.ndarray) -> np.ndarray:
    pos = mat[:3, 3]
    rpy = rot_to_rpy(mat[:3, :3])
    return np.concatenate([pos, rpy])


def sample_pose6(sample: dict) -> List[float]:
    pose = sample.get("pose6")
    if pose is None or len(pose) < 6:
        raise ValueError("Each sample must contain pose6 with 6 values")
    return [float(v) for v in pose[:6]]


def as_spatial_samples(samples: List[dict]) -> List[dict]:
    """Drop capture timestamps; keep ordered pose6 only."""
    return [{"pose6": sample_pose6(s)} for s in samples]


def path_arc_length_m(samples: List[dict]) -> float:
    if len(samples) < 2:
        return 0.0
    poses = np.array([sample_pose6(s) for s in samples], dtype=float)
    return float(np.sum(np.linalg.norm(poses[1:, :3] - poses[:-1, :3], axis=1)))


# ---------------------------------------------------------------------------
# Spatial processing
# ---------------------------------------------------------------------------


def remove_outliers(samples: List[dict], threshold_m: float = 0.05) -> Tuple[List[dict], int]:
    if len(samples) < 3:
        return samples, 0

    positions = np.array([sample_pose6(s) for s in samples], dtype=float)[:, :3]
    outlier_indices = set()
    for i in range(1, len(positions) - 1):
        d_prev = np.linalg.norm(positions[i] - positions[i - 1])
        d_next = np.linalg.norm(positions[i + 1] - positions[i])
        if d_prev > threshold_m or d_next > threshold_m:
            outlier_indices.add(i)

    kept = [s for i, s in enumerate(samples) if i not in outlier_indices]
    return kept, len(outlier_indices)


def remove_duplicates(
    samples: List[dict],
    position_threshold: float = 1e-4,
    rotation_threshold: float = 1e-3,
) -> Tuple[List[dict], int]:
    """Collapse consecutive near-duplicate poses (pause / dwell compression)."""
    if len(samples) < 2:
        return samples, 0

    kept = [samples[0]]
    removed_count = 0
    for sample in samples[1:]:
        curr = np.array(sample_pose6(sample), dtype=float)
        last = np.array(sample_pose6(kept[-1]), dtype=float)
        pos_delta = np.linalg.norm(curr[:3] - last[:3])
        rot_delta = np.linalg.norm(curr[3:] - last[3:])
        if pos_delta > position_threshold or rot_delta > rotation_threshold:
            kept.append(sample)
        else:
            removed_count += 1
    return kept, removed_count


def smooth_positions(samples: List[dict], window: int = 5) -> List[dict]:
    if len(samples) < window:
        return samples

    poses = np.array([sample_pose6(s) for s in samples], dtype=float)
    positions = poses[:, :3]
    orientations = poses[:, 3:]
    smoothed_pos = np.zeros_like(positions)

    for i in range(len(positions)):
        start = max(0, i - window // 2)
        end = min(len(positions), i + window // 2 + 1)
        smoothed_pos[i] = np.mean(positions[start:end], axis=0)

    return [{"pose6": np.concatenate([smoothed_pos[i], orientations[i]]).tolist()} for i in range(len(samples))]


def smooth_orientations(samples: List[dict], window: int = 5) -> List[dict]:
    if len(samples) < window:
        return samples

    poses = np.array([sample_pose6(s) for s in samples], dtype=float)
    positions = poses[:, :3]
    orientations = poses[:, 3:]
    rotations = [R.from_euler("xyz", ori) for ori in orientations]

    smoothed_rot = []
    for i in range(len(rotations)):
        start = max(0, i - window // 2)
        end = min(len(rotations), i + window // 2 + 1)
        window_rots = rotations[start:end]
        matrices = np.array([r.as_matrix() for r in window_rots])
        mean_mat = np.mean(matrices, axis=0)
        u, _, vt = np.linalg.svd(mean_mat)
        corrected = u @ vt
        if np.linalg.det(corrected) < 0:
            vt[-1, :] *= -1
            corrected = u @ vt
        smoothed_rot.append(R.from_matrix(corrected))

    return [
        {"pose6": np.concatenate([positions[i], smoothed_rot[i].as_euler("xyz")]).tolist()}
        for i in range(len(samples))
    ]


def spatial_resample(
    samples: List[dict],
    arc_length_step: float = 0.01,
    angle_step: float = 0.05,
) -> Tuple[List[dict], float]:
    """Uniform resample along combined translation + rotation arc length."""
    if len(samples) < 2:
        arc = path_arc_length_m(samples)
        return [{"index": 0, "s": 0.0, "pose6": sample_pose6(samples[0])}], arc

    poses = np.array([sample_pose6(s) for s in samples], dtype=float)
    positions = poses[:, :3]
    rotations = [R.from_euler("xyz", ori) for ori in poses[:, 3:]]

    arc_lengths = np.zeros(len(positions))
    angle_sums = np.zeros(len(rotations))
    for i in range(1, len(positions)):
        arc_lengths[i] = arc_lengths[i - 1] + np.linalg.norm(positions[i] - positions[i - 1])
    for i in range(1, len(rotations)):
        rel_rot = rotations[i - 1].inv() * rotations[i]
        angle_sums[i] = angle_sums[i - 1] + np.linalg.norm(rel_rot.as_rotvec())

    combined = arc_lengths + 0.3 * angle_sums
    total_dist = float(combined[-1])
    step = max(1e-6, float(arc_length_step) + 0.3 * float(angle_step))
    n_samples = max(2, int(total_dist / step) + 1)

    resampled: List[dict] = []
    for j in range(n_samples):
        target = (j / (n_samples - 1)) * total_dist if n_samples > 1 else 0.0
        idx = int(np.searchsorted(combined, target))
        idx = max(0, min(idx, len(samples) - 1))

        if idx > 0 and idx < len(samples) and combined[idx] > combined[idx - 1]:
            t = (target - combined[idx - 1]) / (combined[idx] - combined[idx - 1])
            t = float(np.clip(t, 0.0, 1.0))
            interp_pos = positions[idx - 1] + t * (positions[idx] - positions[idx - 1])
            key_rots = R.from_quat(
                [rotations[idx - 1].as_quat(), rotations[idx].as_quat()]
            )
            interp_rot = Slerp([0.0, 1.0], key_rots)(t)
            pose6 = np.concatenate([interp_pos, interp_rot.as_euler("xyz")]).tolist()
        else:
            pose6 = poses[idx].tolist()

        s_norm = (target / total_dist) if total_dist > 1e-12 else 0.0
        resampled.append({"index": j, "s": float(s_norm), "pose6": pose6})

    return resampled, total_dist


def compute_delta_trajectory(samples: List[dict]) -> List[dict]:
    if not samples:
        return []

    T0 = pose6_to_matrix(sample_pose6(samples[0]))
    T0_inv = np.linalg.inv(T0)
    deltas = []
    for i, sample in enumerate(samples):
        Ti = pose6_to_matrix(sample_pose6(sample))
        delta_pose6 = matrix_to_pose6(T0_inv @ Ti)
        deltas.append({"index": i, "delta": delta_pose6.tolist()})
    return deltas


def build_motion_outputs(
    motion_name: str,
    spatial_waypoints: List[dict],
    deltas: List[dict],
    *,
    arc_length_step_m: float,
    total_arc_length_m: float,
    initial_pose6: List[float] | None,
    processing_stats: dict,
) -> Tuple[dict, dict]:
    processed = {
        "motion_name": motion_name,
        "trajectory_semantic": TRAJECTORY_SEMANTIC,
        "coordinate_system": "flangeInBase",
        "initial_pose6": initial_pose6,
        "arc_length_step_m": arc_length_step_m,
        "total_arc_length_m": total_arc_length_m,
        "waypoint_count": len(spatial_waypoints),
        "processing": processing_stats,
        "waypoints": spatial_waypoints,
    }
    delta = {
        "motion_name": motion_name,
        "trajectory_semantic": TRAJECTORY_SEMANTIC,
        "coordinate_system": "flangeInBase",
        "arc_length_step_m": arc_length_step_m,
        "total_arc_length_m": total_arc_length_m,
        "waypoint_count": len(deltas),
        "waypoints": deltas,
        "deltas": deltas,
    }
    return processed, delta


def process_motion_samples(
    samples: List[dict],
    *,
    smooth_window: int = 5,
    arc_length_step: float = 0.01,
    angle_step: float = 0.05,
    remove_outlier: bool = True,
    outlier_threshold_m: float = 0.05,
    dedup_position_threshold: float = 1e-4,
    dedup_rotation_threshold: float = 1e-3,
) -> Tuple[List[dict], List[dict], dict]:
    """Return (spatial_waypoints, deltas, stats). No timestamps in output."""
    stats: dict = {"trajectory_semantic": TRAJECTORY_SEMANTIC}
    working = as_spatial_samples(samples)
    stats["raw_sample_count"] = len(working)

    if remove_outlier:
        working, stats["outliers_removed"] = remove_outliers(working, threshold_m=outlier_threshold_m)
    else:
        stats["outliers_removed"] = 0

    # Dedup before smoothing: pause/dwell and speed-induced density vanish here.
    working, stats["duplicates_removed"] = remove_duplicates(
        working,
        position_threshold=dedup_position_threshold,
        rotation_threshold=dedup_rotation_threshold,
    )
    stats["after_dedup_count"] = len(working)
    if len(working) < 2:
        raise ValueError("After deduplication fewer than 2 spatial points remain")

    working = smooth_positions(working, window=smooth_window)
    working = smooth_orientations(working, window=smooth_window)

    working, total_arc = spatial_resample(
        working,
        arc_length_step=arc_length_step,
        angle_step=angle_step,
    )
    stats["waypoint_count"] = len(working)
    stats["total_arc_length_m"] = total_arc
    stats["arc_length_step_m"] = arc_length_step

    deltas = compute_delta_trajectory(working)
    return working, deltas, stats


def save_yaml(filepath: Path, data: dict) -> None:
    filepath.parent.mkdir(parents=True, exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        yaml.dump(data, f, default_flow_style=False, allow_unicode=True, sort_keys=False)
    print(f"  Saved: {filepath}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Process raw flange motion to spatial delta trajectory")
    parser.add_argument("input", help="Input raw YAML file")
    parser.add_argument("--output", default=None, help="Output directory")
    parser.add_argument("--no-outlier-removal", action="store_true")
    parser.add_argument("--smooth-window", type=int, default=5)
    parser.add_argument("--arc-length-step", type=float, default=0.01)
    parser.add_argument("--angle-step", type=float, default=0.05)
    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        print(f"ERROR: Input file not found: {input_path}")
        return 1

    output_dir = Path(args.output) if args.output else input_path.parent
    with open(input_path, encoding="utf-8") as f:
        raw_data = yaml.safe_load(f)

    motion_name = raw_data.get("motion_name", "motion")
    raw_samples = raw_data.get("waypoints", [])
    print(f"Loading: {input_path.name} ({len(raw_samples)} raw samples)")

    try:
        spatial, deltas, stats = process_motion_samples(
            raw_samples,
            smooth_window=args.smooth_window,
            arc_length_step=args.arc_length_step,
            angle_step=args.angle_step,
            remove_outlier=not args.no_outlier_removal,
        )
    except ValueError as exc:
        print(f"ERROR: {exc}")
        return 1

    print(f"  Duplicates removed: {stats.get('duplicates_removed', 0)}")
    print(f"  Spatial waypoints: {stats.get('waypoint_count', len(spatial))}")
    print(f"  Total arc length: {stats.get('total_arc_length_m', 0.0):.4f} m")

    ts_str = raw_data.get("timestamp", "")
    processed_data, delta_data = build_motion_outputs(
        motion_name,
        spatial,
        deltas,
        arc_length_step_m=args.arc_length_step,
        total_arc_length_m=float(stats.get("total_arc_length_m", 0.0)),
        initial_pose6=raw_data.get("initial_pose6"),
        processing_stats=stats,
    )

    save_yaml(output_dir / f"{motion_name}_{ts_str}_processed.yaml", processed_data)
    save_yaml(output_dir / f"{motion_name}_{ts_str}_delta.yaml", delta_data)
    print("Done.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
