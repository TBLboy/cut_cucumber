#!/usr/bin/env python3
"""
回放测试 - 加载 spatial-only delta 并 RT 执行（直连 xCore SDK）

回放速度仅由 --speed 等 RT 参数决定，与采集时的快慢/停留无关。

Usage:
    python3 test_replay_motion.py MOTION_FILE.yaml [--speed 0.5] [--test-only]
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import List

_SCRIPT_DIR = Path(__file__).resolve().parent
if str(_SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPT_DIR))

from process_flange_motion import TRAJECTORY_SEMANTIC
from replay_flange_motion import execute_spatial_replay
from sdk_robot import DEFAULT_LOCAL_IP, DEFAULT_ROBOT_IP, connect_lbot_for_motion
from spatial_replay import (
    apply_delta_trajectory,
    load_delta_yaml,
    summarize_absolute_path,
    validate_spatial_delta,
)


def print_pose6_list(poses: List[List[float]], max_display: int = 5) -> None:
    for i, pose in enumerate(poses):
        if i >= max_display and i < len(poses) - 1:
            print(f"    ... ({len(poses) - max_display - 1} points omitted)")
            continue
        if i >= max_display and i < len(poses):
            print(f"    [{i}] (last) {[f'{v:.4f}' for v in pose]}")
        else:
            print(f"    [{i}] {[f'{v:.4f}' for v in pose]}")


def preview_spatial_replay(delta_path: Path) -> dict:
    delta_data = load_delta_yaml(delta_path)
    deltas, motion_name = validate_spatial_delta(delta_data)
    # Preview with identity anchor (delta applied to origin semantics for shape check)
    zero_anchor = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
    rel_poses = apply_delta_trajectory(zero_anchor, deltas)
    summary = summarize_absolute_path(rel_poses)
    return {
        "motion_name": motion_name,
        "trajectory_semantic": delta_data.get("trajectory_semantic", TRAJECTORY_SEMANTIC),
        "stored_arc_length_m": delta_data.get("total_arc_length_m"),
        "preview_poses": rel_poses,
        **summary,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Test replay spatial delta (SDK)")
    parser.add_argument("motion_file", help="Delta trajectory YAML file")
    parser.add_argument("--speed", type=float, default=0.5, help="Uniform RT speed scale")
    parser.add_argument("--duration", type=float, default=0.0, help="0 = auto from path + speed")
    parser.add_argument("--max-linear-vel", type=float, default=0.03)
    parser.add_argument("--max-angular-vel", type=float, default=0.35)
    parser.add_argument("--max-accel", type=float, default=0.2)
    parser.add_argument("--test-only", action="store_true", help="Preview only, no robot motion")
    parser.add_argument("--robot-ip", default=None)
    parser.add_argument("--local-ip", default=None)
    parser.add_argument(
        "--robot-class",
        default="xMateErProRobot",
        choices=["xMateErProRobot", "xMateRobot", "xMateCr5Robot"],
    )
    args = parser.parse_args()

    motion_path = Path(args.motion_file)
    if not motion_path.exists():
        print(f"❌ 动作文件不存在: {motion_path}")
        return 1

    print("=" * 70)
    print("法兰动作回放测试 (spatial-only, SDK)")
    print("=" * 70)
    print("  提示: 运行前请先关闭对应臂的 xcore 控制节点")
    print(f"  动作文件: {motion_path.name}")
    print(f"  速度缩放: {args.speed}")
    print()

    try:
        preview = preview_spatial_replay(motion_path)
    except ValueError as exc:
        print(f"❌ {exc}")
        return 1

    print(f"  动作名: {preview['motion_name']}")
    print(f"  语义: {preview['trajectory_semantic']}")
    print(f"  路径点数: {preview['waypoint_count']}")
    print(f"  存储弧长: {preview.get('stored_arc_length_m', 'n/a')} m")
    print(f"  预览弧长: {preview['total_arc_length_m']:.4f} m")
    print("\n  路径点预览 (相对 T₀ 展开):")
    print_pose6_list(preview["preview_poses"], max_display=3)

    if args.test_only:
        print("\n✓ 测试模式完成（未连接机器人）")
        return 0

    print("\n连接机器人并执行 (LbotRobot RT)...")
    robot = connect_lbot_for_motion(
        args.robot_ip or DEFAULT_ROBOT_IP,
        args.local_ip or DEFAULT_LOCAL_IP,
        args.robot_class,
    )

    try:
        result = execute_spatial_replay(
            robot,
            motion_path,
            speed_scale=args.speed,
            duration_s=args.duration,
            max_linear_vel=args.max_linear_vel,
            max_angular_vel=args.max_angular_vel,
            max_accel=args.max_accel,
        )
    except RuntimeError as exc:
        print(f"❌ {exc}")
        return 1

    if not result["success"]:
        print("❌ 回放失败或超时")
        return 1

    final = result.get("final_pose6")
    if final is not None:
        print(f"✓ 回放完成，最终位姿: [{', '.join(f'{v:.4f}' for v in final)}]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
