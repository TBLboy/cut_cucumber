#!/usr/bin/env python3
"""
回放测试脚本 - 加载动作文件并测试回放

直接加载保存的增量轨迹文件 (delta.yaml)，使用 RT 控制模式回放动作。

Usage:
    python3 test_replay_motion.py MOTION_FILE.yaml [--speed 0.5] [--test-only]

Example:
    python3 test_replay_motion.py recordings/pick_tofu_20260611_183000_delta.yaml
"""

import argparse
import math
import sys
from pathlib import Path
from typing import List

import numpy as np
import yaml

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
    from scipy.spatial.transform import Rotation as R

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


def apply_delta_trajectory(
    current_flange_pose6: List[float],
    deltas: List[dict],
) -> List[List[float]]:
    """Apply delta trajectory from current pose."""
    T_current = pose6_to_matrix(current_flange_pose6)

    waypoints = []
    for delta_entry in deltas:
        delta_pose6 = delta_entry["delta"]
        Delta_i = pose6_to_matrix(delta_pose6)
        T_i = T_current @ Delta_i
        pose6_i = matrix_to_pose6(T_i)
        waypoints.append(pose6_i.tolist())

    return waypoints


def print_pose6_list(poses: List[List[float]], max_display: int = 5):
    """Print pose6 list with nice formatting."""
    for i, pose in enumerate(poses):
        if i >= max_display and i < len(poses) - 1:
            print(f"    ... (共 {len(poses) - max_display - 1} 个中间点省略)")
            continue
        elif i >= max_display and i < len(poses):
            print(f"    [{i}] (最后一点) {[f'{v:.4f}' for v in pose]}")
        else:
            print(f"    [{i}] {[f'{v:.4f}' for v in pose]}")


def main():
    parser = argparse.ArgumentParser(description="Test replay flange motion from delta file")
    parser.add_argument("motion_file", help="Delta trajectory YAML file")
    parser.add_argument("--speed", type=float, default=0.5, help="Speed scale [0, 1]")
    parser.add_argument("--duration", type=float, default=0.0, help="Duration (s), 0=auto")
    parser.add_argument(
        "--max-linear-vel", type=float, default=0.03, help="Max linear velocity (m/s)"
    )
    parser.add_argument(
        "--max-angular-vel", type=float, default=0.35, help="Max angular velocity (rad/s)"
    )
    parser.add_argument(
        "--max-accel", type=float, default=0.2, help="Max acceleration (m/s²)"
    )
    parser.add_argument("--test-only", action="store_true", help="Only print waypoints, don't execute")
    parser.add_argument("--robot-ip", default=None, help=f"Robot IP (default: {DEFAULT_ROBOT_IP})")
    parser.add_argument("--local-ip", default=None, help=f"Local IP (default: {DEFAULT_LOCAL_IP})")
    parser.add_argument(
        "--robot-class",
        default="xMateErProRobot",
        choices=["xMateErProRobot", "xMateRobot", "xMateCr5Robot"],
        help="Robot class name",
    )
    args = parser.parse_args()

    motion_path = Path(args.motion_file)
    if not motion_path.exists():
        print(f"❌ 动作文件不存在: {motion_path}")
        return 1

    robot_ip = args.robot_ip or DEFAULT_ROBOT_IP
    local_ip = args.local_ip or DEFAULT_LOCAL_IP

    # Load motion file
    print("=" * 70)
    print("法兰动作回放测试")
    print("=" * 70)
    print(f"  动作文件: {motion_path.name}")
    print(f"  速度缩放: {args.speed}")
    print(f"  最大线速: {args.max_linear_vel} m/s")
    print(f"  最大角速: {args.max_angular_vel} rad/s")
    print()

    print("[1/4] 加载动作文件...")
    with open(motion_path) as f:
        motion_data = yaml.safe_load(f)

    motion_name = motion_data.get("motion_name", "motion")
    deltas = motion_data.get("deltas", [])
    print(f"    ✓ 动作名: {motion_name}")
    print(f"    ✓ 路径点数: {len(deltas)}")
    print()

    # Connect robot
    print("[2/4] 连接机器人...")
    print(f"    机器人IP: {robot_ip}")
    print(f"    本机IP: {local_ip}")

    ec: dict = {}
    robot = connect_robot(robot_ip, local_ip, args.robot_class)
    print("    ✓ 已连接")
    print()

    # Get current pose and compute waypoints
    print("[3/4] 生成回放轨迹...")
    current_pose6 = list(robot.posture(xCoreSDK_python.CoordinateType.flangeInBase, ec))
    print(f"    当前法兰位姿:")
    print(f"      位置: [{', '.join(f'{v:.4f}' for v in current_pose6[:3])}]")
    print(f"      旋转: [{', '.join(f'{v:.4f}' for v in current_pose6[3:])}]")
    print()

    waypoints = apply_delta_trajectory(current_pose6, deltas)
    print(f"    ✓ 生成 {len(waypoints)} 个绝对位姿点")
    print()
    print("    路径点预览:")
    print_pose6_list(waypoints, max_display=3)
    print()

    # Test only mode
    if args.test_only:
        print("[4/4] 测试模式 - 仅显示轨迹，不执行")
        print("    ✓ 轨迹验证完成")
        print()
        print("=" * 70)
        print("✓ 可以移除 --test-only 参数进行实际回放")
        print("=" * 70)
        return 0

    # Execute motion
    print("[4/4] 执行 RT 笛卡尔路径...")
    print(f"    速度: {args.speed}")
    print(f"    最大线速: {args.max_linear_vel} m/s")
    print(f"    最大角速: {args.max_angular_vel} rad/s")
    print(f"    坐标系: flangeInBase")
    print()

    try:
        print("    正在执行动作... (请勿打断)")
        success = robot.move_rt_cartesian_path(
            waypoints_pose6=waypoints,
            duration_s=args.duration,
            speed_scale=args.speed,
            max_linear_velocity=args.max_linear_vel,
            max_acceleration=args.max_accel,
            max_angular_velocity=args.max_angular_vel,
            use_impedance=False,
            stiffness=[3000.0, 3000.0, 3000.0, 300.0, 300.0, 300.0],
            timeout_s=120.0,
            min_duration_s=0.1,
        )

        if success:
            print("    ✓ 动作执行成功")
            final_pose6 = list(
                robot.posture(xCoreSDK_python.CoordinateType.flangeInBase, ec)
            )
            print()
            print("    最终法兰位姿:")
            print(f"      位置: [{', '.join(f'{v:.4f}' for v in final_pose6[:3])}]")
            print(f"      旋转: [{', '.join(f'{v:.4f}' for v in final_pose6[3:])}]")
            print()
            print("=" * 70)
            print("✓ 回放测试完成")
            print("=" * 70)
            return 0
        else:
            print("    ❌ 动作执行失败或超时")
            return 1

    except Exception as e:
        print(f"    ❌ 执行异常: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
