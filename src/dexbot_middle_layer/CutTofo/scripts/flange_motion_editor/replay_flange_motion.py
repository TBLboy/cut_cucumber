#!/usr/bin/env python3
"""
Replay delta trajectory from current flange pose.

Workflow:
1. Read delta YAML
2. Get current flange pose
3. Compute absolute waypoints: T_i = T_current @ Delta_i
4. Execute via RT cartesian path

Usage:
    python3 replay_flange_motion.py DELTA_YAML [--speed SPEED]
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
    """
    Apply delta trajectory from current pose.

    Returns list of absolute pose6 waypoints.
    """
    T_current = pose6_to_matrix(current_flange_pose6)

    waypoints = []
    for delta_entry in deltas:
        delta_pose6 = delta_entry["delta"]
        Delta_i = pose6_to_matrix(delta_pose6)
        T_i = T_current @ Delta_i
        pose6_i = matrix_to_pose6(T_i)
        waypoints.append(pose6_i.tolist())

    return waypoints


def main():
    parser = argparse.ArgumentParser(description="Replay delta trajectory")
    parser.add_argument("delta_yaml", help="Delta trajectory YAML file")
    parser.add_argument("--speed", type=float, default=0.5, help="Speed scale [0, 1]")
    parser.add_argument("--duration", type=float, default=0.0, help="Duration (s), 0=auto")
    parser.add_argument("--max-linear-vel", type=float, default=0.03, help="Max linear velocity (m/s)")
    parser.add_argument("--max-angular-vel", type=float, default=0.35, help="Max angular velocity (rad/s)")
    parser.add_argument("--robot-ip", default=None, help=f"Robot IP (default: {DEFAULT_ROBOT_IP})")
    parser.add_argument("--local-ip", default=None, help=f"Local IP (default: {DEFAULT_LOCAL_IP})")
    parser.add_argument(
        "--robot-class",
        default="xMateErProRobot",
        choices=["xMateErProRobot", "xMateRobot", "xMateCr5Robot"],
        help="Robot class name",
    )
    args = parser.parse_args()

    delta_path = Path(args.delta_yaml)
    if not delta_path.exists():
        print(f"ERROR: Delta file not found: {delta_path}")
        return 1

    robot_ip = args.robot_ip or DEFAULT_ROBOT_IP
    local_ip = args.local_ip or DEFAULT_LOCAL_IP

    # Load delta data
    print("=" * 60)
    print("Flange Motion Replay")
    print("=" * 60)
    print(f"  Delta YAML: {delta_path}")
    print(f"  Speed scale: {args.speed}")
    print(f"  Robot IP : {robot_ip}")
    print(f"  Local IP : {local_ip}")
    print()

    with open(delta_path) as f:
        delta_data = yaml.safe_load(f)

    motion_name = delta_data.get("motion_name", "motion")
    deltas = delta_data.get("deltas", [])
    print(f"Loading delta trajectory: {motion_name}")
    print(f"  Waypoints: {len(deltas)}")

    # Connect
    print("\nConnecting to robot...")
    ec: dict = {}
    robot = connect_robot(robot_ip, local_ip, args.robot_class)
    print("  Connected.")

    try:
        # Get current flange pose
        current_pose6 = list(
            robot.posture(xCoreSDK_python.CoordinateType.flangeInBase, ec)
        )
        print(f"\nCurrent flange pose: [{', '.join(f'{v:.4f}' for v in current_pose6)}]")

        # Compute absolute waypoints
        print(f"\nComputing absolute waypoints from delta trajectory...")
        waypoints = apply_delta_trajectory(current_pose6, deltas)
        print(f"  Generated {len(waypoints)} waypoints")

        # Print preview
        print("\nWaypoint preview (first 3, last 1):")
        for i, wp in enumerate(waypoints[:3] + waypoints[-1:]):
            print(f"  [{i}] {[f'{v:.4f}' for v in wp]}")

        # Execute RT motion
        print(f"\nExecuting RT cartesian path...")
        print(f"  Speed scale: {args.speed}")
        print(f"  Max linear velocity: {args.max_linear_vel} m/s")
        print(f"  Max angular velocity: {args.max_angular_vel} rad/s")

        success = robot.move_rt_cartesian_path(
            waypoints_pose6=waypoints,
            duration_s=args.duration,
            speed_scale=args.speed,
            max_linear_velocity=args.max_linear_vel,
            max_acceleration=0.2,
            max_angular_velocity=args.max_angular_vel,
            use_impedance=False,
            stiffness=[3000.0, 3000.0, 3000.0, 300.0, 300.0, 300.0],
            timeout_s=120.0,
            min_duration_s=0.1,
        )

        if success:
            print("  Motion completed successfully.")
            final_pose6 = list(
                robot.posture(xCoreSDK_python.CoordinateType.flangeInBase, ec)
            )
            print(f"\nFinal flange pose: [{', '.join(f'{v:.4f}' for v in final_pose6)}]")
        else:
            print("  ERROR: Motion failed or timed out.")
            return 1

    finally:
        pass

    print("\nDone.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
