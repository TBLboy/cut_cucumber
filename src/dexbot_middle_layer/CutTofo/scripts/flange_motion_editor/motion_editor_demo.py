#!/usr/bin/env python3
"""
端到端法兰动作编辑器 - 采集 + 处理一体化（直连 xCore SDK）

使用前请先关闭对应臂的 xcore 控制节点，避免 SDK 连接冲突。

一键启动：
1. Enter 启动拖动采集
2. 输入 q 停止采集
3. 自动处理数据并生成可用动作文件

Usage:
    python3 motion_editor_demo.py --name my_motion [--hz 80] [--output ./recordings]
"""

from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

_SCRIPT_DIR = Path(__file__).resolve().parent
if str(_SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPT_DIR))

from capture_session import run_capture_session
from process_flange_motion import build_motion_outputs, process_motion_samples, save_yaml
from sdk_robot import DEFAULT_LOCAL_IP, DEFAULT_ROBOT_IP, connect_robot_for_capture


def main() -> int:
    parser = argparse.ArgumentParser(description="End-to-end flange motion capture and process (SDK)")
    parser.add_argument("--name", default="motion", help="Motion name")
    parser.add_argument("--hz", type=float, default=80.0, help="Sampling rate")
    parser.add_argument("--output", default=None, help="Output directory")
    parser.add_argument("--robot-ip", default=None, help="Robot IP")
    parser.add_argument("--local-ip", default=None, help="Local IP (empty = auto-detect)")
    parser.add_argument(
        "--robot-class",
        default="xMateErProRobot",
        choices=["xMateErProRobot", "xMateRobot", "xMateCr5Robot"],
        help="Robot class name",
    )
    parser.add_argument("--buffer-s", type=float, default=1.0, help="Pre-record buffer after drag enable")
    parser.add_argument("--arc-length-step", type=float, default=0.01, help="Spatial resample step (m)")
    parser.add_argument("--smooth-window", type=int, default=5, help="Spatial smooth window")
    args = parser.parse_args()

    robot_ip = args.robot_ip or DEFAULT_ROBOT_IP
    local_ip = args.local_ip or DEFAULT_LOCAL_IP
    output_dir = Path(args.output) if args.output else _SCRIPT_DIR / "recordings"

    print("=" * 70)
    print("法兰动作编辑器 - 端到端采集与处理 (SDK)")
    print("=" * 70)
    print("  提示: 运行前请先关闭对应臂的 xcore 控制节点")
    print(f"  动作名称: {args.name}")
    print(f"  采样率: {args.hz} Hz")
    print(f"  机器人IP: {robot_ip}")
    print(f"  输出目录: {output_dir}")
    print()

    print("[1/4] 连接机器人...")
    robot = connect_robot_for_capture(robot_ip, local_ip, args.robot_class)
    print("    ✓ 已连接")

    print()
    print("[2/4] 采集数据")
    capture = run_capture_session(
        robot,
        sample_hz=args.hz,
        buffer_s=args.buffer_s,
        verbose=True,
    )

    if capture.error and not capture.samples:
        print(f"    ERROR: {capture.error}")
        return 1
    if len(capture.samples) < 2:
        print("    ERROR: 采样帧数不足 (至少需要 2 帧)")
        return 1

    init_pose6 = capture.init_pose6 or capture.samples[0]["pose6"]
    ts_str = time.strftime("%Y%m%d_%H%M%S")

    print()
    print("[3/4] 处理数据 (spatial-only)...")
    raw_data = {
        "motion_name": args.name,
        "timestamp": ts_str,
        "sample_rate_hz": args.hz,
        "coordinate_system": "flangeInBase",
        "initial_pose6": init_pose6,
        "sample_count": len(capture.samples),
        "lost_frames": capture.lost_frames,
        "waypoints": capture.samples,
    }
    raw_path = output_dir / f"{args.name}_{ts_str}_raw.yaml"
    save_yaml(raw_path, raw_data)

    try:
        processed_samples, deltas, stats = process_motion_samples(
            capture.samples,
            smooth_window=args.smooth_window,
            arc_length_step=args.arc_length_step,
        )
    except ValueError as exc:
        print(f"    ERROR: {exc}")
        return 1

    print(f"    原始帧数: {stats.get('raw_sample_count', len(capture.samples))}")
    print(f"    异常点移除: {stats.get('outliers_removed', 0)}")
    print(f"    冗余点移除: {stats.get('duplicates_removed', 0)} (含停留/慢速密集点)")
    print(f"    空间路点: {stats.get('waypoint_count', len(processed_samples))}")
    print(f"    轨迹弧长: {stats.get('total_arc_length_m', 0.0):.4f} m")

    processed_data, delta_data = build_motion_outputs(
        args.name,
        processed_samples,
        deltas,
        arc_length_step_m=args.arc_length_step,
        total_arc_length_m=float(stats.get("total_arc_length_m", 0.0)),
        initial_pose6=init_pose6,
        processing_stats=stats,
    )
    processed_path = output_dir / f"{args.name}_{ts_str}_processed.yaml"
    delta_path = output_dir / f"{args.name}_{ts_str}_delta.yaml"
    save_yaml(processed_path, processed_data)
    save_yaml(delta_path, delta_data)

    print()
    print("[4/4] 输出文件")
    print(f"    原始: {raw_path.name}")
    print(f"    处理: {processed_path.name}")
    print(f"    增量: {delta_path.name} ← 直接用于回放")

    print()
    print("=" * 70)
    print("✓ 动作编辑完成！")
    print(f"  可用命令: python3 test_replay_motion.py {delta_path}")
    print("=" * 70)
    return 0


if __name__ == "__main__":
    sys.exit(main())
