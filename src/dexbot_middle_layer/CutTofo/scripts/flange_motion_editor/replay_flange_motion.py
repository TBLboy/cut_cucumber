#!/usr/bin/env python3
"""
Replay spatial delta trajectory from current flange pose (direct xCore SDK).

Timing comes only from RT speed parameters — not from capture timestamps.

Prerequisite: stop the xcore controller node before running.

Usage:
    python3 replay_flange_motion.py DELTA_YAML [--speed SPEED]
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

_SCRIPT_DIR = Path(__file__).resolve().parent
if str(_SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPT_DIR))

from process_flange_motion import TRAJECTORY_SEMANTIC
from sdk_robot import (
    DEFAULT_LOCAL_IP,
    DEFAULT_ROBOT_IP,
    connect_lbot_for_motion,
    move_rt_cartesian_path,
    read_flange_pose6,
)
from spatial_replay import (
    apply_delta_trajectory,
    load_delta_yaml,
    summarize_absolute_path,
    validate_spatial_delta,
)


def execute_spatial_replay(
    robot,
    delta_path: Path,
    *,
    speed_scale: float,
    duration_s: float = 0.0,
    max_linear_vel: float = 0.03,
    max_angular_vel: float = 0.35,
    max_accel: float = 0.2,
) -> dict:
    delta_data = load_delta_yaml(delta_path)
    deltas, motion_name = validate_spatial_delta(delta_data)

    current_pose6 = read_flange_pose6(robot)
    waypoints = apply_delta_trajectory(current_pose6, deltas)
    summary = summarize_absolute_path(waypoints)

    success = move_rt_cartesian_path(
        robot,
        waypoints,
        duration_s=float(duration_s),
        speed_scale=float(speed_scale),
        max_linear_velocity=float(max_linear_vel),
        max_acceleration=float(max_accel),
        max_angular_velocity=float(max_angular_vel),
    )

    result = {
        "motion_name": motion_name,
        "success": bool(success),
        "trajectory_semantic": TRAJECTORY_SEMANTIC,
        "start_pose6": current_pose6,
        **summary,
    }
    if success:
        result["final_pose6"] = read_flange_pose6(robot)
    return result


def execute_spatial_replay_connect(
    robot_ip: str,
    local_ip: str,
    robot_class: str,
    delta_path: Path,
    **kwargs,
) -> dict:
    robot = connect_lbot_for_motion(robot_ip, local_ip, robot_class)
    return execute_spatial_replay(robot, delta_path, **kwargs)


def main() -> int:
    parser = argparse.ArgumentParser(description="Replay spatial delta trajectory (SDK)")
    parser.add_argument("delta_yaml", help="Delta trajectory YAML file")
    parser.add_argument(
        "--speed",
        type=float,
        default=0.5,
        help="Uniform RT speed scale [0, 1] (timing unrelated to capture)",
    )
    parser.add_argument(
        "--duration",
        type=float,
        default=0.0,
        help="Total duration (s); 0 = SDK auto from path length and speed",
    )
    parser.add_argument("--max-linear-vel", type=float, default=0.03)
    parser.add_argument("--max-angular-vel", type=float, default=0.35)
    parser.add_argument("--max-accel", type=float, default=0.2)
    parser.add_argument("--robot-ip", default=None)
    parser.add_argument("--local-ip", default=None)
    parser.add_argument(
        "--robot-class",
        default="xMateErProRobot",
        choices=["xMateErProRobot", "xMateRobot", "xMateCr5Robot"],
    )
    args = parser.parse_args()

    delta_path = Path(args.delta_yaml)
    if not delta_path.exists():
        print(f"ERROR: Delta file not found: {delta_path}")
        return 1

    robot_ip = args.robot_ip or DEFAULT_ROBOT_IP
    local_ip = args.local_ip or DEFAULT_LOCAL_IP

    print("=" * 60)
    print("Flange Motion Replay (spatial-only, SDK)")
    print("=" * 60)
    print("  NOTE: Stop xcore controller node before replay.")
    print(f"  Delta YAML: {delta_path}")
    print(f"  Speed scale: {args.speed} (uniform along spatial path)")
    print(f"  Duration: {'auto' if args.duration <= 0 else args.duration}s")
    print()

    delta_data = load_delta_yaml(delta_path)
    _, motion_name = validate_spatial_delta(delta_data)
    print(f"  Motion: {motion_name}")
    print(f"  Semantic: {delta_data.get('trajectory_semantic', TRAJECTORY_SEMANTIC)}")
    print(f"  Stored arc length: {delta_data.get('total_arc_length_m', 'n/a')} m")

    print("\nConnecting to robot (LbotRobot for RT path)...")
    robot = connect_lbot_for_motion(robot_ip, local_ip, args.robot_class)
    print("  Connected.")

    result = execute_spatial_replay(
        robot,
        delta_path,
        speed_scale=args.speed,
        duration_s=args.duration,
        max_linear_vel=args.max_linear_vel,
        max_angular_vel=args.max_angular_vel,
        max_accel=args.max_accel,
    )

    print(f"\nReplay waypoints: {result['waypoint_count']}")
    print(f"Absolute path length: {result['total_arc_length_m']:.4f} m")

    if not result["success"]:
        print("  ERROR: Motion failed or timed out.")
        return 1

    final = result.get("final_pose6")
    if final is not None:
        print(f"  Final pose: [{', '.join(f'{v:.4f}' for v in final)}]")
    print("\nDone.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
