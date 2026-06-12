#!/usr/bin/env python3
"""
端到端法兰动作编辑器 - 采集 + 处理一体化

一键启动：
1. Enter 启动拖动采集
2. 输入 q 停止采集
3. 自动处理数据并生成可用动作文件

最终输出：
  - recordings/
    ├── MOTION_NAME_YYYYMMDD_HHMMSS_raw.yaml     (原始采样)
    ├── MOTION_NAME_YYYYMMDD_HHMMSS_processed.yaml  (平滑后)
    └── MOTION_NAME_YYYYMMDD_HHMMSS_delta.yaml   (可直接回放的增量轨迹 ✓)

Usage:
    python3 motion_editor_demo.py --name my_motion [--hz 80] [--output ./recordings]
"""

import argparse
import math
import sys
import threading
import time
from pathlib import Path
from typing import List

import numpy as np
import yaml
from scipy.spatial.transform import Rotation as R

_SCRIPT_DIR = Path(__file__).resolve().parent
_CUTTOFO_ROOT = _SCRIPT_DIR.parent.parent
sys.path.insert(0, str(_CUTTOFO_ROOT))

_HIGH_LAYER_ROOT = Path(
    "/home/tbl/Project/cucumber/dexbot_ros2_ws/src/dexbot_high_layer"
)
sys.path.insert(0, str(_HIGH_LAYER_ROOT))

from dexbot_high_layer.slice_cucumber.sdk_support import (
    connect_robot,
    DEFAULT_ROBOT_IP,
    DEFAULT_LOCAL_IP,
    xCoreSDK_python,
)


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


def open_drag(robot, ec: dict) -> bool:
    """Enable drag mode."""
    robot.setMotionControlMode(xCoreSDK_python.MotionControlMode.NrtCommandMode, ec)
    robot.setOperateMode(xCoreSDK_python.OperateMode.manual, ec)
    robot.setPowerState(False, ec)
    rc = robot.moveReset(ec)
    print(f"    moveReset rc={rc}")
    time.sleep(0.5)

    candidates = [
        (xCoreSDK_python.DragParameterSpace.cartesianSpace, xCoreSDK_python.DragParameterType.freely, True),
        (xCoreSDK_python.DragParameterSpace.cartesianSpace, xCoreSDK_python.DragParameterType.freely, False),
        (xCoreSDK_python.DragParameterSpace.jointSpace, xCoreSDK_python.DragParameterType.freely, True),
        (xCoreSDK_python.DragParameterSpace.jointSpace, xCoreSDK_python.DragParameterType.freely, False),
    ]
    for space, drag_type, enable_btn in candidates:
        tmp_ec = {}
        robot.enableDrag(space, drag_type, tmp_ec, enable_btn)
        print(f"    enableDrag(space={space}, type={drag_type}, btn={enable_btn}) -> ec={tmp_ec.get('ec', -1)}")
        if tmp_ec.get("ec", -1) == 0:
            ec.clear()
            ec.update(tmp_ec)
            return True
    return False


def close_drag(robot, ec) -> None:
    robot.disableDrag(ec)


def sample_loop(
    robot,
    ec,
    CoordinateType,
    hz: float,
    stop_event: threading.Event,
    out: list,
    lock: threading.Lock,
    lost_count: list,
):
    """High-frequency flange pose sampling."""
    interval = 1.0 / hz
    while not stop_event.is_set():
        t_start = time.perf_counter()
        try:
            pose6 = robot.posture(CoordinateType.flangeInBase, ec)
            ts = time.time()
            with lock:
                out.append({"ts": ts, "pose6": list(pose6)})
        except Exception as e:
            lost_count[0] += 1
        elapsed = time.perf_counter() - t_start
        if elapsed < interval:
            time.sleep(interval - elapsed)


def remove_outliers(samples: List[dict], threshold_m: float = 0.05) -> tuple:
    """Remove outlier samples."""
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
    """Smooth positions."""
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
    """Smooth orientations."""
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


def remove_duplicates(samples: List[dict], position_threshold: float = 1e-4, rotation_threshold: float = 1e-3) -> tuple:
    """Remove consecutive identical poses (compress time axis, keep spatial trajectory)."""
    if len(samples) < 2:
        return samples, 0

    kept = [samples[0]]
    removed_count = 0

    for i in range(1, len(samples)):
        curr_pose6 = np.array(samples[i]["pose6"], dtype=float)
        last_pose6 = np.array(kept[-1]["pose6"], dtype=float)

        pos_delta = np.linalg.norm(curr_pose6[:3] - last_pose6[:3])
        rot_delta = np.linalg.norm(curr_pose6[3:] - last_pose6[3:])

        if pos_delta > position_threshold or rot_delta > rotation_threshold:
            kept.append(samples[i])
        else:
            removed_count += 1

    return kept, removed_count


def spatial_resample(samples: List[dict], arc_length_step: float = 0.01) -> List[dict]:
    """Spatially resample trajectory."""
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
    n_samples = max(2, int(total_dist / (arc_length_step + 0.3 * 0.05)))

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

        resampled.append({"ts": samples[idx]["ts"], "pose6": interp_pose6.tolist()})

    return resampled


def compute_delta_trajectory(samples: List[dict]) -> List[dict]:
    """Compute SE(3) delta trajectory."""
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
    print(f"    ✓ {filepath.name}")


def main():
    parser = argparse.ArgumentParser(description="End-to-end flange motion capture and process")
    parser.add_argument("--name", default="motion", help="Motion name")
    parser.add_argument("--hz", type=float, default=80.0, help="Sampling rate")
    parser.add_argument("--output", default=None, help="Output directory")
    parser.add_argument("--robot-ip", default=None, help="Robot IP")
    parser.add_argument("--local-ip", default=None, help="Local IP")
    parser.add_argument(
        "--robot-class",
        default="xMateErProRobot",
        choices=["xMateErProRobot", "xMateRobot", "xMateCr5Robot"],
        help="Robot class name",
    )
    args = parser.parse_args()

    robot_ip = args.robot_ip or DEFAULT_ROBOT_IP
    local_ip = args.local_ip or DEFAULT_LOCAL_IP
    output_dir = Path(args.output) if args.output else _SCRIPT_DIR / "recordings"

    print("=" * 70)
    print("法兰动作编辑器 - 端到端采集与处理")
    print("=" * 70)
    print(f"  动作名称: {args.name}")
    print(f"  采样率: {args.hz} Hz")
    print(f"  机器人IP: {robot_ip}")
    print(f"  输出目录: {output_dir}")
    print()

    print("[1/4] 连接机器人...")
    ec: dict = {}
    robot = connect_robot(robot_ip, local_ip, args.robot_class)
    print("    ✓ 已连接")

    samples = []
    lock = threading.Lock()
    stop_event = threading.Event()
    lost_count = [0]
    sample_thread = None

    try:
        # Read initial pose
        init_pose6 = list(robot.posture(xCoreSDK_python.CoordinateType.flangeInBase, ec))
        print(f"    初始法兰位姿: [{', '.join(f'{v:.4f}' for v in init_pose6)}]")

        print()
        print("[2/4] 采集数据")
        print("    按 Enter 启动拖动...")
        input()

        print("    启动拖动模式...")
        if not open_drag(robot, ec):
            print("    ERROR: 拖动启动失败")
            return 1

        print("    缓冲 1 秒...")
        time.sleep(1.0)

        print(f"    开始采样 (按 'q' + Enter 停止)...")
        sample_thread = threading.Thread(
            target=sample_loop,
            args=(
                robot,
                ec,
                xCoreSDK_python.CoordinateType,
                args.hz,
                stop_event,
                samples,
                lock,
                lost_count,
            ),
            daemon=True,
        )
        sample_thread.start()

        while True:
            cmd = input()
            if cmd.strip().lower() == "q":
                break

        stop_event.set()
        sample_thread.join(timeout=2.0)
        close_drag(robot, ec)
        print(f"    ✓ 采样完成: {len(samples)} 帧")
        if lost_count[0] > 0:
            print(f"    (丢帧数: {lost_count[0]})")

    finally:
        close_drag(robot, ec)

    # Processing
    print()
    print("[3/4] 处理数据...")
    ts_str = time.strftime("%Y%m%d_%H%M%S")

    # Save raw
    raw_data = {
        "motion_name": args.name,
        "timestamp": ts_str,
        "sample_rate_hz": args.hz,
        "coordinate_system": "flangeInBase",
        "initial_pose6": init_pose6,
        "sample_count": len(samples),
        "lost_frames": lost_count[0],
        "waypoints": samples,
    }
    raw_path = output_dir / f"{args.name}_{ts_str}_raw.yaml"
    save_yaml(raw_path, raw_data)

    # Process
    processed_samples, outliers_removed = remove_outliers(samples)
    print(f"    异常点移除: {outliers_removed}")

    processed_samples = smooth_positions(processed_samples, window=5)
    print(f"    位置平滑 (窗口=5)")

    processed_samples = smooth_orientations(processed_samples, window=5)
    print(f"    姿态平滑")

    processed_samples, duplicates_removed = remove_duplicates(processed_samples, position_threshold=1e-4, rotation_threshold=1e-3)
    print(f"    冗余点移除: {duplicates_removed}")

    processed_samples = spatial_resample(processed_samples, arc_length_step=0.01)
    print(f"    空间重采样: {len(processed_samples)} 个路径点")

    # Save processed
    processed_data = {
        "motion_name": args.name,
        "coordinate_system": "flangeInBase",
        "initial_pose6": init_pose6,
        "waypoint_count": len(processed_samples),
        "waypoints": processed_samples,
    }
    processed_path = output_dir / f"{args.name}_{ts_str}_processed.yaml"
    save_yaml(processed_path, processed_data)

    # Compute and save delta
    deltas = compute_delta_trajectory(processed_samples)
    delta_data = {
        "motion_name": args.name,
        "coordinate_system": "flangeInBase",
        "waypoint_count": len(deltas),
        "deltas": deltas,
    }
    delta_path = output_dir / f"{args.name}_{ts_str}_delta.yaml"
    save_yaml(delta_path, delta_data)

    print()
    print("[4/4] 输出文件")
    print(f"    原始: {raw_path.name}")
    print(f"    处理: {processed_path.name}")
    print(f"    增量: {delta_path.name} ← 直接用于回放")

    print()
    print("=" * 70)
    print(f"✓ 动作编辑完成！")
    print(f"  可用命令: python3 test_replay_motion.py {delta_path.name}")
    print("=" * 70)

    return 0


if __name__ == "__main__":
    sys.exit(main())
