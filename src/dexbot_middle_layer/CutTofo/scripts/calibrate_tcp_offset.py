#!/usr/bin/env python3

from __future__ import annotations

import argparse
import math
import os
import sys
import time
from dataclasses import dataclass
from pathlib import Path

import numpy as np


def _setup_lbot_python_path() -> None:
    candidates: list[Path] = []

    env_override = os.environ.get("LBOT_PYTHON_API_DIR", "").strip()
    if env_override:
        candidates.append(Path(env_override))

    here = Path(__file__).resolve()
    ws_src_root = here.parents[3]
    candidates.append(
        ws_src_root
        / "dexbot_bottom_layer"
        / "dexbot_bottom_layer"
        / "lbot_catch"
        / "arm_api"
        / "Python"
    )

    for candidate in candidates:
        if candidate.is_dir():
            candidate_str = str(candidate)
            if candidate_str not in sys.path:
                sys.path.insert(0, candidate_str)
            return

    raise RuntimeError("未找到 lbot Python API 路径，请设置环境变量 LBOT_PYTHON_API_DIR")


_setup_lbot_python_path()
from lbot.lbot_robot import LbotArm, LbotRobot  # noqa: E402


def rpy_to_rot(roll: float, pitch: float, yaw: float) -> np.ndarray:
    cr, sr = math.cos(roll), math.sin(roll)
    cp, sp = math.cos(pitch), math.sin(pitch)
    cy, sy = math.cos(yaw), math.sin(yaw)
    return np.array(
        [
            [cy * cp, cy * sp * sr - sy * cr, cy * sp * cr + sy * sr],
            [sy * cp, sy * sp * sr + cy * cr, sy * sp * cr - cy * sr],
            [-sp, cp * sr, cp * cr],
        ],
        dtype=float,
    )


def rotation_angle_deg(r_a: np.ndarray, r_b: np.ndarray) -> float:
    r_rel = r_a.T @ r_b
    cos_theta = (np.trace(r_rel) - 1.0) / 2.0
    cos_theta = float(np.clip(cos_theta, -1.0, 1.0))
    return math.degrees(math.acos(cos_theta))


@dataclass
class Sample:
    flange_pos: np.ndarray
    flange_rpy: np.ndarray
    flange_rot: np.ndarray
    joints: np.ndarray | None
    pos_std_m: np.ndarray
    rpy_std_rad: np.ndarray
    capture_count: int


def arm_from_side(side: str) -> LbotArm:
    return LbotArm.LEFT_ARM if side.strip().lower() == "left" else LbotArm.RIGHT_ARM


def read_sample(robot: LbotRobot, arm: LbotArm) -> Sample:
    pose = robot.get_cartesian_pose(arm)
    if not pose:
        raise RuntimeError(f"读取法兰位姿失败: {robot.get_last_error()}")
    pos, eul = pose
    flange_pos = np.array([float(pos.x), float(pos.y), float(pos.z)], dtype=float)
    flange_rpy = np.array([float(eul.x), float(eul.y), float(eul.z)], dtype=float)
    joints_raw = robot.get_joint_positions(arm)
    joints = None
    if joints_raw and len(joints_raw) >= 7:
        joints = np.array(list(map(float, joints_raw[:7])), dtype=float)
    return Sample(
        flange_pos=flange_pos,
        flange_rpy=flange_rpy,
        flange_rot=rpy_to_rot(*flange_rpy),
        joints=joints,
        pos_std_m=np.zeros(3, dtype=float),
        rpy_std_rad=np.zeros(3, dtype=float),
        capture_count=1,
    )


def average_rpy(rpys: np.ndarray) -> np.ndarray:
    sin_mean = np.mean(np.sin(rpys), axis=0)
    cos_mean = np.mean(np.cos(rpys), axis=0)
    return np.arctan2(sin_mean, cos_mean)


def read_averaged_sample(
    robot: LbotRobot,
    arm: LbotArm,
    *,
    capture_count: int,
    settle_sec: float,
    capture_interval_sec: float,
) -> Sample:
    if settle_sec > 0.0:
        time.sleep(settle_sec)

    positions = []
    rpys = []
    joints = []
    for idx in range(capture_count):
        sample = read_sample(robot, arm)
        positions.append(sample.flange_pos)
        rpys.append(sample.flange_rpy)
        if sample.joints is not None:
            joints.append(sample.joints)
        if idx + 1 < capture_count and capture_interval_sec > 0.0:
            time.sleep(capture_interval_sec)

    pos_arr = np.asarray(positions, dtype=float)
    rpy_arr = np.asarray(rpys, dtype=float)
    flange_pos = np.mean(pos_arr, axis=0)
    flange_rpy = average_rpy(rpy_arr)
    pos_std_m = np.std(pos_arr, axis=0)
    rpy_std_rad = np.std(rpy_arr, axis=0)
    mean_joints = None
    if joints:
        mean_joints = np.mean(np.asarray(joints, dtype=float), axis=0)

    return Sample(
        flange_pos=flange_pos,
        flange_rpy=flange_rpy,
        flange_rot=rpy_to_rot(*flange_rpy),
        joints=mean_joints,
        pos_std_m=pos_std_m,
        rpy_std_rad=rpy_std_rad,
        capture_count=capture_count,
    )


def solve_tcp_offset(samples: list[Sample]) -> dict[str, object]:
    if len(samples) < 4:
        raise ValueError("至少需要 4 组样本才可计算，建议 8-12 组")

    a_rows: list[np.ndarray] = []
    b_rows: list[np.ndarray] = []
    for sample in samples:
        a_rows.append(np.hstack([sample.flange_rot, -np.eye(3, dtype=float)]))
        b_rows.append(-sample.flange_pos.reshape(3, 1))

    a = np.vstack(a_rows)
    b = np.vstack(b_rows).reshape(-1)
    solution, _, _, singular_values = np.linalg.lstsq(a, b, rcond=None)
    tcp_offset = solution[:3]
    pivot_point = solution[3:6]

    residual_vectors = []
    predicted_points = []
    for sample in samples:
        predicted = sample.flange_pos + sample.flange_rot @ tcp_offset
        predicted_points.append(predicted)
        residual_vectors.append(predicted - pivot_point)
    predicted_points_arr = np.asarray(predicted_points, dtype=float)
    residuals = np.asarray(residual_vectors, dtype=float)
    residual_norms_m = np.linalg.norm(residuals, axis=1)

    if len(samples) >= 6:
        median = float(np.median(residual_norms_m))
        mad = float(np.median(np.abs(residual_norms_m - median)))
        if mad > 1e-9:
            threshold = median + 3.5 * 1.4826 * mad
            keep_mask = residual_norms_m <= threshold
            min_keep = max(4, int(math.ceil(len(samples) * 0.7)))
            if int(np.sum(keep_mask)) < min_keep:
                keep_mask = np.zeros(len(samples), dtype=bool)
                keep_mask[np.argsort(residual_norms_m)[:min_keep]] = True
            if not np.all(keep_mask):
                filtered_samples = [sample for sample, keep in zip(samples, keep_mask) if keep]
                refined = solve_tcp_offset(filtered_samples)
                refined["dropped_indices"] = [i + 1 for i, keep in enumerate(keep_mask) if not keep]
                refined["initial_rmse_mm"] = float(np.sqrt(np.mean(residual_norms_m**2)) * 1000.0)
                return refined

    angles = []
    for i in range(len(samples)):
        for j in range(i + 1, len(samples)):
            angles.append(rotation_angle_deg(samples[i].flange_rot, samples[j].flange_rot))
    max_angle_deg = max(angles) if angles else 0.0
    min_angle_deg = min(angles) if angles else 0.0

    singular_values = np.asarray(singular_values, dtype=float)
    if singular_values.size >= 2 and float(np.min(np.abs(singular_values))) > 1e-12:
        condition_number = float(np.max(np.abs(singular_values)) / np.min(np.abs(singular_values)))
    else:
        condition_number = float("inf")

    predicted_spread_m = np.ptp(predicted_points_arr, axis=0)

    return {
        "tcp_offset": tcp_offset,
        "pivot_point": pivot_point,
        "residual_vectors": residuals,
        "residual_norms_m": residual_norms_m,
        "rmse_mm": float(np.sqrt(np.mean(residual_norms_m**2)) * 1000.0),
        "mean_mm": float(np.mean(residual_norms_m) * 1000.0),
        "max_mm": float(np.max(residual_norms_m) * 1000.0),
        "min_angle_deg": float(min_angle_deg),
        "max_angle_deg": float(max_angle_deg),
        "condition_number": condition_number,
        "min_singular_value": float(np.min(np.abs(singular_values))) if singular_values.size else 0.0,
        "predicted_spread_mm": predicted_spread_m * 1000.0,
        "used_samples": len(samples),
        "dropped_indices": [],
    }


def print_sample(index: int, sample: Sample) -> None:
    pos = sample.flange_pos
    rpy_deg = np.rad2deg(sample.flange_rpy)
    pos_std_mm = sample.pos_std_m * 1000.0
    rpy_std_deg = np.rad2deg(sample.rpy_std_rad)
    print(
        f"[{index:02d}] flange_xyz=({pos[0]:.5f}, {pos[1]:.5f}, {pos[2]:.5f}) m  "
        f"rpy=({rpy_deg[0]:.2f}, {rpy_deg[1]:.2f}, {rpy_deg[2]:.2f}) deg"
    )
    print(
        f"     avg_of={sample.capture_count}  pos_std_mm="
        f"({pos_std_mm[0]:.3f}, {pos_std_mm[1]:.3f}, {pos_std_mm[2]:.3f})  "
        f"rpy_std_deg=({rpy_std_deg[0]:.3f}, {rpy_std_deg[1]:.3f}, {rpy_std_deg[2]:.3f})"
    )


def print_result(result: dict[str, object], sample_count: int) -> None:
    tcp_offset = np.asarray(result["tcp_offset"], dtype=float)
    pivot_point = np.asarray(result["pivot_point"], dtype=float)
    residual_vectors = np.asarray(result["residual_vectors"], dtype=float)
    residual_norms_m = np.asarray(result["residual_norms_m"], dtype=float)
    predicted_spread_mm = np.asarray(result["predicted_spread_mm"], dtype=float)
    dropped_indices = list(result.get("dropped_indices", []))

    print("\n=== 标定结果 ===")
    print(f"总样本数: {sample_count}")
    print(f"有效样本数: {int(result['used_samples'])}")
    if dropped_indices:
        print(f"剔除样本: {dropped_indices}")
        initial_rmse_mm = result.get("initial_rmse_mm")
        if initial_rmse_mm is not None:
            print(f"初次拟合 RMSE: {float(initial_rmse_mm):.3f} mm")

    print(
        "tcp_offset: "
        f"[{tcp_offset[0]:.5f}, {tcp_offset[1]:.5f}, {tcp_offset[2]:.5f}]"
    )
    print(
        "公共接触点: "
        f"[{pivot_point[0]:.5f}, {pivot_point[1]:.5f}, {pivot_point[2]:.5f}]"
    )
    print(
        f"残差统计: rmse={float(result['rmse_mm']):.3f} mm, "
        f"mean={float(result['mean_mm']):.3f} mm, max={float(result['max_mm']):.3f} mm"
    )
    print(
        f"姿态覆盖: min={float(result['min_angle_deg']):.2f} deg, "
        f"max={float(result['max_angle_deg']):.2f} deg"
    )
    print(
        f"数值条件: cond={float(result['condition_number']):.3e}, "
        f"sigma_min={float(result['min_singular_value']):.3e}"
    )
    print(
        "预测 TCP 点云包围盒(mm): "
        f"dx={predicted_spread_mm[0]:.3f}, dy={predicted_spread_mm[1]:.3f}, dz={predicted_spread_mm[2]:.3f}"
    )

    for idx, (vec, norm_m) in enumerate(zip(residual_vectors, residual_norms_m), start=1):
        print(
            f"  sample {idx:02d}: residual_mm="
            f"({vec[0] * 1000.0:+.3f}, {vec[1] * 1000.0:+.3f}, {vec[2] * 1000.0:+.3f})  "
            f"norm={norm_m * 1000.0:.3f}"
        )

    if float(result["max_angle_deg"]) < 10.0:
        print("警告: 姿态覆盖度偏小，解可能病态，建议增加不同朝向的样本")
    if float(result["condition_number"]) > 1.0e4:
        print("警告: 线性系统条件数过大，建议增加姿态激励后重新采样")
    if float(result["rmse_mm"]) > 2.0:
        print("警告: 残差偏大，可能存在误触点、滑刀或样本并未落在同一个空间点")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="标定刀刃中心相对法兰的 tcp_offset")
    parser.add_argument("--ip", default=os.environ.get("DEXBOT_ROBOT_IP", "192.168.2.161"))
    parser.add_argument("--arm-side", default="right", choices=["right", "left"])
    parser.add_argument("--skip-enable-arm", action="store_true")
    parser.add_argument("--capture-count", type=int, default=15, help="每次回车采样时内部连续读取的帧数")
    parser.add_argument("--settle-sec", type=float, default=0.8, help="按回车后开始采样前的静止等待时间")
    parser.add_argument("--capture-interval-sec", type=float, default=0.03, help="单次采样内部相邻读取间隔")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    arm = arm_from_side(args.arm_side)
    robot = LbotRobot(args.ip)

    print(f"连接机器人: {args.ip} arm={args.arm_side}")
    if not robot.connect():
        print(f"连接失败: {robot.get_last_error()}")
        return 1

    try:
        if not args.skip_enable_arm:
            try:
                robot.enable_arm(arm, True)
            except Exception:
                pass

        print("\n操作说明:")
        print("- 用你自己的 GUI 拖动机械臂，让刀刃中心触碰同一个空间点")
        print(
            f"- 每次回车后会先等待 {args.settle_sec:.2f}s，再连续读取 {args.capture_count} 帧做平均"
        )
        print("- 在本终端直接按回车: 采集当前样本")
        print("- 输入 c: 计算并退出")
        print("- 输入 u: 删除最后一个样本")
        print("- 输入 q: 不计算直接退出")

        samples: list[Sample] = []
        while True:
            raw = input("\n[Enter]=采样  c=计算  u=撤销  q=退出 > ").strip().lower()
            if raw == "q":
                print("退出，未计算")
                return 0
            if raw == "u":
                if samples:
                    samples.pop()
                    print(f"已删除最后一个样本，剩余 {len(samples)} 个")
                else:
                    print("当前没有可删除的样本")
                continue
            if raw == "c":
                try:
                    result = solve_tcp_offset(samples)
                except ValueError as exc:
                    print(str(exc))
                    continue
                print_result(result, len(samples))
                return 0
            if raw != "":
                print("无效输入，请直接回车采样，或输入 c/u/q")
                continue

            try:
                sample = read_averaged_sample(
                    robot,
                    arm,
                    capture_count=max(1, int(args.capture_count)),
                    settle_sec=max(0.0, float(args.settle_sec)),
                    capture_interval_sec=max(0.0, float(args.capture_interval_sec)),
                )
            except RuntimeError as exc:
                print(str(exc))
                continue

            samples.append(sample)
            print_sample(len(samples), sample)

    finally:
        robot.disconnect()


if __name__ == "__main__":
    raise SystemExit(main())
