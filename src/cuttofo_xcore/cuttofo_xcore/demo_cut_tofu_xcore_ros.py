#!/usr/bin/env python3
"""xCore tofu cutting demo via ROS services.

This script talks to ``xcore_controller_node`` through ROS2 services instead of
instantiating the low-level controller directly.

Motion pattern per cycle:
1. Move along a configurable flange axis by a configurable signed distance.
2. Move back along the same axis.
3. Shift in base frame for the next cut.
"""

from __future__ import annotations

import argparse
import math
import time
from typing import Tuple

import numpy as np
import rclpy
from geometry_msgs.msg import Pose
from rclpy.node import Node
from scipy.spatial.transform import Rotation as R

from dexbot_interfaces_low.srv import GetRobotState, MoveRtCartesianSegment


DEFAULT_NAMESPACE = "/arm_r"
DEFAULT_AXIS = "z"
DEFAULT_DISTANCE = -0.017
DEFAULT_CYCLES = 6
DEFAULT_SHIFT_AXIS = "y"
DEFAULT_SHIFT_DISTANCE = 0.015
DEFAULT_SPEED_SCALE = 0.12
DEFAULT_SETTLE_S = 0.0
DEFAULT_MAX_LINEAR_VELOCITY = 0.08
DEFAULT_MAX_ANGULAR_VELOCITY = 0.8


def axis_to_local_vector(axis: str, distance: float) -> Tuple[float, float, float]:
    axis = axis.strip().lower()
    if axis == "x":
        return distance, 0.0, 0.0
    if axis == "y":
        return 0.0, distance, 0.0
    if axis == "z":
        return 0.0, 0.0, distance
    raise ValueError(f"unsupported flange axis: {axis}")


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


def transform_local_to_base(
    local_dx: float,
    local_dy: float,
    local_dz: float,
    rot: np.ndarray,
) -> Tuple[float, float, float]:
    base_delta = rot @ np.array([local_dx, local_dy, local_dz], dtype=float)
    return float(base_delta[0]), float(base_delta[1]), float(base_delta[2])


def pose_to_xyz_rpy(pose: Pose) -> Tuple[np.ndarray, np.ndarray]:
    quat = [
        float(pose.orientation.x),
        float(pose.orientation.y),
        float(pose.orientation.z),
        float(pose.orientation.w),
    ]
    pos = np.array(
        [
            float(pose.position.x),
            float(pose.position.y),
            float(pose.position.z),
        ],
        dtype=float,
    )
    ori = np.array(R.from_quat(quat).as_euler("xyz"), dtype=float)
    return pos, ori


def xyz_rpy_to_pose(position: Tuple[float, float, float], orientation: Tuple[float, float, float]) -> Pose:
    pose = Pose()
    pose.position.x = float(position[0])
    pose.position.y = float(position[1])
    pose.position.z = float(position[2])
    quat = R.from_euler("xyz", orientation).as_quat()
    pose.orientation.x = float(quat[0])
    pose.orientation.y = float(quat[1])
    pose.orientation.z = float(quat[2])
    pose.orientation.w = float(quat[3])
    return pose


class TofuCutRosClient(Node):
    def __init__(self, namespace: str):
        super().__init__("demo_cut_tofu_xcore_ros")
        base_ns = namespace.rstrip("/")
        self._get_state_name = f"{base_ns}/robot/get_state"
        self._move_segment_name = f"{base_ns}/robot/move_rt_cartesian_segment"

        self._get_state_cli = self.create_client(GetRobotState, self._get_state_name)
        self._move_segment_cli = self.create_client(
            MoveRtCartesianSegment, self._move_segment_name
        )

    def wait_for_services(self, timeout_sec: float) -> None:
        if not self._get_state_cli.wait_for_service(timeout_sec=timeout_sec):
            raise RuntimeError(f"service unavailable: {self._get_state_name}")
        if not self._move_segment_cli.wait_for_service(timeout_sec=timeout_sec):
            raise RuntimeError(f"service unavailable: {self._move_segment_name}")

    def get_pose(self) -> Tuple[np.ndarray, np.ndarray]:
        req = GetRobotState.Request()
        future = self._get_state_cli.call_async(req)
        rclpy.spin_until_future_complete(self, future)
        resp = future.result()
        if resp is None:
            raise RuntimeError("get_state returned no response")
        if not resp.success:
            raise RuntimeError(f"get_state failed: {resp.message}")
        return pose_to_xyz_rpy(resp.cartesian_pose)

    def move_segment(
        self,
        target_pos: Tuple[float, float, float],
        target_ori: Tuple[float, float, float],
        speed_scale: float,
        max_linear_velocity: float,
        max_angular_velocity: float,
        label: str,
    ) -> None:
        req = MoveRtCartesianSegment.Request()
        req.target_pose = xyz_rpy_to_pose(target_pos, target_ori)
        req.duration_s = 0.0
        req.speed_scale = float(speed_scale)
        req.max_linear_velocity = float(max_linear_velocity)
        req.max_angular_velocity = float(max_angular_velocity)
        req.use_impedance = False
        req.stiffness = []

        self.get_logger().info(
            f"[{label}] target=({target_pos[0]:.4f}, {target_pos[1]:.4f}, {target_pos[2]:.4f}) "
            f"rpy=({target_ori[0]:.4f}, {target_ori[1]:.4f}, {target_ori[2]:.4f})"
        )

        future = self._move_segment_cli.call_async(req)
        rclpy.spin_until_future_complete(self, future)
        resp = future.result()
        if resp is None:
            raise RuntimeError(f"{label} returned no response")
        if not resp.success:
            raise RuntimeError(f"{label} failed: {resp.message}")

        self.get_logger().info(
            f"[{label}] success steps={resp.executed_steps} elapsed={resp.elapsed_s:.3f}s"
        )


def build_target_pose_along_flange_axis(
    client: TofuCutRosClient,
    axis: str,
    distance: float,
) -> Tuple[Tuple[float, float, float], Tuple[float, float, float]]:
    pos, ori = client.get_pose()
    local_dx, local_dy, local_dz = axis_to_local_vector(axis, distance)
    rot = rpy_to_rot(float(ori[0]), float(ori[1]), float(ori[2]))
    base_dx, base_dy, base_dz = transform_local_to_base(
        local_dx, local_dy, local_dz, rot
    )
    target_pos = (pos[0] + base_dx, pos[1] + base_dy, pos[2] + base_dz)
    target_ori = (ori[0], ori[1], ori[2])
    return target_pos, target_ori


def build_target_pose_in_base(
    client: TofuCutRosClient,
    axis: str,
    distance: float,
) -> Tuple[Tuple[float, float, float], Tuple[float, float, float]]:
    pos, ori = client.get_pose()
    axis = axis.strip().lower()
    dx = distance if axis == "x" else 0.0
    dy = distance if axis == "y" else 0.0
    dz = distance if axis == "z" else 0.0
    if axis not in {"x", "y", "z"}:
        raise ValueError(f"unsupported base axis: {axis}")
    return (pos[0] + dx, pos[1] + dy, pos[2] + dz), (ori[0], ori[1], ori[2])


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="xCore tofu cutting demo using ROS services"
    )
    parser.add_argument(
        "--namespace",
        default=DEFAULT_NAMESPACE,
        help="controller namespace, e.g. /arm_r or /arm_l",
    )
    parser.add_argument(
        "--flange-axis",
        choices=("x", "y", "z"),
        default=DEFAULT_AXIS,
        help="flange axis used for in-and-out cutting motion",
    )
    parser.add_argument(
        "--flange-distance",
        type=float,
        default=DEFAULT_DISTANCE,
        help="signed cutting travel along the flange axis in meters",
    )
    parser.add_argument(
        "--cycles", type=int, default=DEFAULT_CYCLES, help="number of cut cycles"
    )
    parser.add_argument(
        "--shift-axis",
        choices=("x", "y", "z"),
        default=DEFAULT_SHIFT_AXIS,
        help="base-frame axis used between cycles",
    )
    parser.add_argument(
        "--shift-distance",
        type=float,
        default=DEFAULT_SHIFT_DISTANCE,
        help="signed base-frame shift distance between cycles in meters",
    )
    parser.add_argument(
        "--speed-scale",
        type=float,
        default=DEFAULT_SPEED_SCALE,
        help="RT segment speed scale passed to service",
    )
    parser.add_argument(
        "--max-linear-velocity",
        type=float,
        default=DEFAULT_MAX_LINEAR_VELOCITY,
        help="max linear velocity passed to RT segment service",
    )
    parser.add_argument(
        "--max-angular-velocity",
        type=float,
        default=DEFAULT_MAX_ANGULAR_VELOCITY,
        help="max angular velocity passed to RT segment service",
    )
    parser.add_argument(
        "--service-timeout",
        type=float,
        default=10.0,
        help="seconds to wait for ROS services",
    )
    parser.add_argument(
        "--settle-s",
        type=float,
        default=DEFAULT_SETTLE_S,
        help="optional sleep between phases in seconds",
    )
    return parser.parse_args()


def main(args=None) -> None:
    cli_args = parse_args()

    if cli_args.cycles < 1:
        raise SystemExit("--cycles must be >= 1")

    rclpy.init(args=args)
    client = TofuCutRosClient(cli_args.namespace)

    try:
        client.wait_for_services(timeout_sec=cli_args.service_timeout)

        print("=" * 72)
        print("xCore tofu cutting demo (ROS service client version)")
        print("=" * 72)
        print(f"namespace            : {cli_args.namespace}")
        print(f"flange_axis          : {cli_args.flange_axis}")
        print(f"flange_distance      : {cli_args.flange_distance * 1000:.2f} mm")
        print(f"shift_axis           : {cli_args.shift_axis}")
        print(f"shift_distance       : {cli_args.shift_distance * 1000:.2f} mm")
        print(f"cycles               : {cli_args.cycles}")
        print(f"speed_scale          : {cli_args.speed_scale}")
        print(f"max_linear_velocity  : {cli_args.max_linear_velocity}")
        print(f"max_angular_velocity : {cli_args.max_angular_velocity}")
        print("=" * 72)

        start_pos, start_ori = client.get_pose()
        print(
            f"[Start] pos=({start_pos[0]:.4f}, {start_pos[1]:.4f}, {start_pos[2]:.4f}) "
            f"rpy=({start_ori[0]:.4f}, {start_ori[1]:.4f}, {start_ori[2]:.4f})"
        )

        for cycle in range(cli_args.cycles):
            cycle_idx = cycle + 1
            print("\n" + "-" * 72)
            print(f"[Cycle {cycle_idx}/{cli_args.cycles}] cut-in phase")
            print("-" * 72)

            down_pos, down_ori = build_target_pose_along_flange_axis(
                client, cli_args.flange_axis, cli_args.flange_distance
            )
            client.move_segment(
                down_pos,
                down_ori,
                cli_args.speed_scale,
                cli_args.max_linear_velocity,
                cli_args.max_angular_velocity,
                f"cut-in {cycle_idx}",
            )

            if cli_args.settle_s > 0.0:
                time.sleep(cli_args.settle_s)

            print(f"[Cycle {cycle_idx}/{cli_args.cycles}] retract phase")
            up_pos, up_ori = build_target_pose_along_flange_axis(
                client, cli_args.flange_axis, -cli_args.flange_distance
            )
            client.move_segment(
                up_pos,
                up_ori,
                cli_args.speed_scale,
                cli_args.max_linear_velocity,
                cli_args.max_angular_velocity,
                f"retract {cycle_idx}",
            )

            if cli_args.settle_s > 0.0:
                time.sleep(cli_args.settle_s)

            if cycle_idx < cli_args.cycles:
                print(f"[Cycle {cycle_idx}/{cli_args.cycles}] shift phase")
                shift_pos, shift_ori = build_target_pose_in_base(
                    client, cli_args.shift_axis, cli_args.shift_distance
                )
                client.move_segment(
                    shift_pos,
                    shift_ori,
                    cli_args.speed_scale,
                    cli_args.max_linear_velocity,
                    cli_args.max_angular_velocity,
                    f"shift {cycle_idx}",
                )

        final_pos, final_ori = client.get_pose()
        print("\n" + "=" * 72)
        print("[Done]")
        print(
            f"[Final] pos=({final_pos[0]:.4f}, {final_pos[1]:.4f}, {final_pos[2]:.4f}) "
            f"rpy=({final_ori[0]:.4f}, {final_ori[1]:.4f}, {final_ori[2]:.4f})"
        )
        print("=" * 72)
    finally:
        client.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
