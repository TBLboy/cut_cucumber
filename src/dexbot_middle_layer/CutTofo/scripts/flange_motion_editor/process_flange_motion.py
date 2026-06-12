#!/usr/bin/env python3
"""
Process raw flange motion into delta trajectory.

Raw poses may contain noise and jitter. This script:
1. Removes outliers
2. Smooths positions (moving average)
3. Smooths orientations (rotation interpolation)
4. Spatially resamples (uniform arc length)
5. Computes SE(3) delta trajectory: Delta_i = inv(T_0) @ T_i
6. Saves processed + delta YAMLs

Usage:
    python3 process_flange_motion.py INPUT_YAML [--output OUTPUT_DIR]
"""

import argparse
import math
import sys
from pathlib import Path
from typing import List, Tuple

import numpy as np
import yaml
from scipy.spatial.transform import Rotation as R


def rpy_to_rot(rx: float, ry: float, rz: float) -> np.ndarray:
    """Euler angles (XYZ) to 3x3 rotation matrix."""
    cx, sx = math.cos(rx), math.sin(rx)
    cy, sy = math.cos(ry), math.sin(ry)
    cz, sz = math.cos(rz), math.sin(rz)

    rz_m = np.array([[cz, -sz, 0.0], [sz, cz, 0.0], [0.0, 0.0, 1.0]])
    ry_m = np.array([[cy, 0.0, sy], [0.0, 1.0, 0.0], [-sy, 0.0, cy]])
    rx_m = np.array([[1.0, 0.0, 0.0], [0.0, cx, -sx], [0.0, sx, cx]])

    return rz_m @ ry_m @ rx_m


def rot_to_rpy(rot: np.ndarray) -> np.ndarray:
    """3x3 rotation matrix to Euler angles (XYZ)."""
    r = R.from_matrix(rot)
    return r.as_euler("xyz")


def pose6_to_matrix(pose6: List[float]) -> np.ndarray:
    """[x,y,z,rx,ry,rz] -> 4x4 homogeneous transform."""
    x, y, z, rx, ry, rz = pose6
    rot = rpy_to_rot(rx, ry, rz)
    mat = np.eye(4)
    mat[:3, :3] = rot
    mat[:3, 3] = [x, y, z]
    return mat


def matrix_to_pose6(mat: np.ndarray) -> np.ndarray:
    """4x4 homogeneous transform -> [x,y,z,rx,ry,rz]."""
    pos = mat[:3, 3]
    rpy = rot_to_rpy(mat[:3, :3])
    return np.concatenate([pos, rpy])


def remove_outliers(samples: List[dict], threshold_m: float = 0.05) -> Tuple[List[dict], int]:
    """Remove samples with large jumps in position."""
    if len(samples) < 3:
        return samples, 0

    poses = np.array([s["pose6"] for s in samples])
    positions = poses[:, :3]

    outlier_indices = set()

    for i in range(1, len(positions) - 1):
        d_prev = np.linalg.norm(positions[i] - positions[i - 1])
        d_next = np.linalg.norm(positions[i + 1] - positions[i])
        if d_prev > threshold_m or d_next > threshold_m:
            outlier_indices.add(i)

    removed = [s for i, s in enumerate(samples) if i not in outlier_indices]
    return removed, len(outlier_indices)


def smooth_positions(samples: List[dict], window: int = 5) -> List[dict]:
    """Smooth positions using moving average."""
    if len(samples) < window:
        return samples

    poses = np.array([s["pose6"] for s in samples])
    positions = poses[:, :3]
    orientations = poses[:, 3:]

    smoothed_pos = np.zeros_like(positions)
    for i in range(len(positions)):
        start = max(0, i - window // 2)
        end = min(len(positions), i + window // 2 + 1)
        smoothed_pos[i] = np.mean(positions[start:end], axis=0)

    result = []
    for i, s in enumerate(samples):
        new_pose6 = np.concatenate([smoothed_pos[i], orientations[i]])
        result.append({"ts": s["ts"], "pose6": new_pose6.tolist()})
    return result


def smooth_orientations(samples: List[dict], window: int = 5) -> List[dict]:
    """Smooth orientations using rotation averaging."""
    if len(samples) < window:
        return samples

    poses = np.array([s["pose6"] for s in samples])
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

        avg_rot = R.from_matrix(corrected)
        smoothed_rot.append(avg_rot)

    result = []
    for i, s in enumerate(samples):
        rpy = smoothed_rot[i].as_euler("xyz")
        new_pose6 = np.concatenate([positions[i], rpy])
        result.append({"ts": s["ts"], "pose6": new_pose6.tolist()})
    return result


def spatial_resample(
    samples: List[dict],
    arc_length_step: float = 0.01,
    angle_step: float = 0.05,
) -> List[dict]:
    """Spatially resample trajectory at uniform intervals."""
    if len(samples) < 2:
        return samples

    poses = np.array([s["pose6"] for s in samples])
    positions = poses[:, :3]
    orientations = poses[:, 3:]

    arc_lengths = np.zeros(len(positions))
    angle_sums = np.zeros(len(orientations))

    for i in range(1, len(positions)):
        arc_lengths[i] = arc_lengths[i - 1] + np.linalg.norm(
            positions[i] - positions[i - 1]
        )

    rotations = [R.from_euler("xyz", ori) for ori in orientations]
    for i in range(1, len(rotations)):
        rel_rot = rotations[i - 1].inv() * rotations[i]
        angle = np.linalg.norm(rel_rot.as_rotvec())
        angle_sums[i] = angle_sums[i - 1] + angle

    combined_distance = arc_lengths + 0.3 * angle_sums

    total_dist = combined_distance[-1]
    n_samples = max(2, int(total_dist / (arc_length_step + 0.3 * angle_step)))

    resampled = []
    for j in range(n_samples):
        target_dist = (j / (n_samples - 1)) * total_dist if n_samples > 1 else 0

        idx = np.searchsorted(combined_distance, target_dist)
        idx = max(0, min(idx, len(samples) - 1))

        if idx > 0 and idx < len(samples):
            d0, d1 = combined_distance[idx - 1], combined_distance[idx]
            if d1 > d0:
                t = (target_dist - d0) / (d1 - d0)
                t = np.clip(t, 0, 1)

                interp_pos = positions[idx - 1] + t * (positions[idx] - positions[idx - 1])
                interp_rot = rotations[idx - 1].slerp(rotations[idx], t)
                interp_rpy = interp_rot.as_euler("xyz")
                interp_pose6 = np.concatenate([interp_pos, interp_rpy])
            else:
                interp_pose6 = poses[idx]
        else:
            interp_pose6 = poses[idx]

        resampled.append(
            {"ts": samples[idx]["ts"], "pose6": interp_pose6.tolist()}
        )

    return resampled


def compute_delta_trajectory(samples: List[dict]) -> List[dict]:
    """Compute SE(3) delta: Delta_i = inv(T_0) @ T_i."""
    if not samples:
        return []

    T0 = pose6_to_matrix(samples[0]["pose6"])
    T0_inv = np.linalg.inv(T0)

    deltas = []
    for i, sample in enumerate(samples):
        Ti = pose6_to_matrix(sample["pose6"])
        Delta_i = T0_inv @ Ti

        delta_pose6 = matrix_to_pose6(Delta_i)
        deltas.append({"index": i, "delta": delta_pose6.tolist()})

    return deltas


def save_yaml(filepath: Path, data: dict) -> None:
    filepath.parent.mkdir(parents=True, exist_ok=True)
    with open(filepath, "w") as f:
        yaml.dump(data, f, default_flow_style=False, allow_unicode=True, sort_keys=False)
    print(f"  Saved: {filepath}")


def main():
    parser = argparse.ArgumentParser(description="Process raw flange motion to delta trajectory")
    parser.add_argument("input", help="Input raw YAML file")
    parser.add_argument("--output", default=None, help="Output directory")
    parser.add_argument("--no-outlier-removal", action="store_true", help="Skip outlier removal")
    parser.add_argument(
        "--smooth-window", type=int, default=5, help="Smoothing window size"
    )
    parser.add_argument(
        "--arc-length-step", type=float, default=0.01, help="Arc length resampling step (m)"
    )
    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        print(f"ERROR: Input file not found: {input_path}")
        return 1

    output_dir = Path(args.output) if args.output else input_path.parent

    # Load raw data
    print(f"Loading: {input_path}")
    with open(input_path) as f:
        raw_data = yaml.safe_load(f)

    motion_name = raw_data.get("motion_name", "motion")
    raw_samples = raw_data.get("waypoints", [])
    print(f"  Samples: {len(raw_samples)}")

    # Process
    print("\nProcessing...")

    if not args.no_outlier_removal:
        raw_samples, removed = remove_outliers(raw_samples)
        print(f"  Outliers removed: {removed}")

    samples = smooth_positions(raw_samples, window=args.smooth_window)
    print(f"  Positions smoothed (window={args.smooth_window})")

    samples = smooth_orientations(samples, window=args.smooth_window)
    print(f"  Orientations smoothed")

    samples = spatial_resample(samples, arc_length_step=args.arc_length_step)
    print(f"  Spatially resampled: {len(samples)} waypoints")

    # Compute delta
    deltas = compute_delta_trajectory(samples)

    # Save processed
    ts_str = raw_data.get("timestamp", "")
    processed_filename = f"{motion_name}_{ts_str}_processed.yaml"
    processed_data = {
        "motion_name": motion_name,
        "coordinate_system": "flangeInBase",
        "initial_pose6": raw_data.get("initial_pose6"),
        "waypoint_count": len(samples),
        "waypoints": samples,
    }
    save_yaml(output_dir / processed_filename, processed_data)

    # Save delta
    delta_filename = f"{motion_name}_{ts_str}_delta.yaml"
    delta_data = {
        "motion_name": motion_name,
        "coordinate_system": "flangeInBase",
        "waypoint_count": len(deltas),
        "deltas": deltas,
    }
    save_yaml(output_dir / delta_filename, delta_data)

    print("\nDone.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
