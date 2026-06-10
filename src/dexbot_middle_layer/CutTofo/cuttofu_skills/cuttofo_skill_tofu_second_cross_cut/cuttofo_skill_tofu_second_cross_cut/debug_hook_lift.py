from __future__ import annotations

import argparse
import math
import threading
import time

import numpy as np
import rclpy
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node

from cuttofo_skill_common.arm.xcore_arm_adapter import XcoreArmAdapter
from cuttofo_skill_common.config.loader import get_arm_config
from cuttofo_skill_common.geometry.tofu_geometry import build_rotation_with_edge_dir, rotation_to_euler
from cuttofo_skill_common.trajectory.cut_round_path import flange_matrix_from_arm
from cuttofo_skill_common.trajectory.cut_trajectory import matrix16_to_pose, pose6_to_matrix16


def _parse_args(argv: list[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Standalone right-arm hook-lift debug entrypoint for tofu strip pickup"
    )
    parser.add_argument("--arm-side", default="right", choices=["right", "left"])
    parser.add_argument(
        "--mode",
        default="translate_plus_tilt",
        choices=["translate_only", "translate_plus_tilt"],
    )
    parser.add_argument("--hook-dx-m", type=float, default=0.0)
    parser.add_argument("--hook-dy-m", type=float, default=0.03)
    parser.add_argument("--lift-dz-m", type=float, default=0.0)
    parser.add_argument(
        "--hook-target-plane-angle-deg",
        type=float,
        default=150.0,
        help="Absolute plane angle using the same semantics as tofu_prepare.plane_angle_deg",
    )
    parser.add_argument("--hook-waypoint-count", type=int, default=2)
    parser.add_argument("--duration-s", type=float, default=0.0)
    parser.add_argument("--speed-scale", type=float, default=1.0)
    parser.add_argument("--max-linear-velocity", type=float, default=0.03)
    parser.add_argument("--max-acceleration", type=float, default=0.2)
    parser.add_argument("--max-angular-velocity", type=float, default=0.35)
    parser.add_argument("--use-impedance", action="store_true")
    parser.add_argument("--stiffness", default="3000,3000,3000,300,300,300")
    parser.add_argument("--rt-settle-delay-s", type=float, default=1.0)
    parser.add_argument("--service-timeout-s", type=float, default=120.0)
    parser.add_argument("--dry-run", action="store_true")
    return parser.parse_args(argv)


def _parse_stiffness(csv_text: str) -> list[float]:
    parts = [chunk.strip() for chunk in csv_text.split(",") if chunk.strip()]
    values = [float(chunk) for chunk in parts]
    if len(values) != 6:
        raise ValueError(f"stiffness expects 6 values, got {len(values)}")
    return values


def _current_edge_dir(anchor_mat: list[float]) -> np.ndarray:
    edge_dir = np.array([float(anchor_mat[1]), 0.0, float(anchor_mat[9])], dtype=float)
    norm = np.linalg.norm(edge_dir)
    if norm < 1e-9:
        return np.array([1.0, 0.0, 0.0], dtype=float)
    edge_dir /= norm
    if edge_dir[0] < 0.0:
        edge_dir = -edge_dir
    return edge_dir


def _plane_angle_from_anchor(anchor_mat: list[float], edge_dir: np.ndarray) -> float:
    z_axis = np.array([float(anchor_mat[2]), float(anchor_mat[6]), float(anchor_mat[10])], dtype=float)
    z_axis /= max(np.linalg.norm(z_axis), 1e-9)
    y_up = np.array([0.0, 1.0, 0.0], dtype=float)
    n = np.cross(edge_dir, y_up)
    n /= max(np.linalg.norm(n), 1e-9)
    sin_alpha = float(np.clip(-z_axis[1], -1.0, 1.0))
    cos_alpha = float(np.clip(np.dot(z_axis, n), -1.0, 1.0))
    return math.degrees(math.atan2(sin_alpha, cos_alpha))


def _build_hook_lift_waypoints(anchor_mat: list[float], args: argparse.Namespace) -> tuple[list, list[dict[str, float]], float, float]:
    count = max(1, int(args.hook_waypoint_count))
    start_pos = np.array([float(anchor_mat[3]), float(anchor_mat[7]), float(anchor_mat[11])], dtype=float)
    edge_dir = _current_edge_dir(anchor_mat)
    start_plane_angle_deg = _plane_angle_from_anchor(anchor_mat, edge_dir)
    target_plane_angle_deg = float(args.hook_target_plane_angle_deg)

    waypoints = []
    waypoint_logs: list[dict[str, float]] = []
    for idx in range(1, count + 1):
        frac = idx / count
        pos = start_pos.copy()
        pos[0] += float(args.hook_dx_m) * frac
        pos[1] += float(args.hook_dy_m) * frac
        pos[2] += float(args.lift_dz_m) * frac

        plane_angle_deg = start_plane_angle_deg
        if args.mode == "translate_plus_tilt":
            plane_angle_deg = start_plane_angle_deg + (target_plane_angle_deg - start_plane_angle_deg) * frac

        rot = build_rotation_with_edge_dir(plane_angle_deg, edge_dir)
        euler = rotation_to_euler(rot)
        pose6 = [
            float(pos[0]),
            float(pos[1]),
            float(pos[2]),
            float(euler[0]),
            float(euler[1]),
            float(euler[2]),
        ]
        waypoints.append(matrix16_to_pose(pose6_to_matrix16(pose6)))
        waypoint_logs.append(
            {
                "x": pose6[0],
                "y": pose6[1],
                "z": pose6[2],
                "rx_deg": math.degrees(pose6[3]),
                "ry_deg": math.degrees(pose6[4]),
                "rz_deg": math.degrees(pose6[5]),
                "plane_angle_deg": plane_angle_deg,
            }
        )

    return waypoints, waypoint_logs, start_plane_angle_deg, target_plane_angle_deg


class DebugHookLiftNode(Node):
    def __init__(self, args: argparse.Namespace):
        super().__init__("debug_hook_lift")
        self._args = args

    def run(self) -> int:
        arm_cfg = get_arm_config(self._args.arm_side)
        arm = XcoreArmAdapter(self, namespace=arm_cfg["namespace"], arm_side=arm_cfg["side"])

        self.get_logger().info(
            "hook_lift start mode=%s dx=%.4f dy=%.4f dz=%.4f target_plane_angle_deg=%.2f count=%d"
            % (
                self._args.mode,
                self._args.hook_dx_m,
                self._args.hook_dy_m,
                self._args.lift_dz_m,
                self._args.hook_target_plane_angle_deg,
                self._args.hook_waypoint_count,
            )
        )

        if not arm.connect():
            self.get_logger().error("Failed to connect to xCore services")
            return 1
        if not arm.enable_arm(True):
            self.get_logger().error("Failed to enable arm")
            return 1
        if self._args.rt_settle_delay_s > 0:
            time.sleep(float(self._args.rt_settle_delay_s))

        anchor = flange_matrix_from_arm(arm)
        if anchor is None:
            self.get_logger().error("Failed to read current flange pose")
            return 1

        waypoints, waypoint_logs, start_plane_angle_deg, target_plane_angle_deg = _build_hook_lift_waypoints(anchor, self._args)
        self.get_logger().info(
            "hook_lift plane_angle current=%.2f target=%.2f mode=%s"
            % (start_plane_angle_deg, target_plane_angle_deg, self._args.mode)
        )
        for idx, waypoint_log in enumerate(waypoint_logs, start=1):
            self.get_logger().info(
                "hook_lift waypoint[%d/%d] pos=(%.4f, %.4f, %.4f) rpy_deg=(%.2f, %.2f, %.2f) plane_angle_deg=%.2f"
                % (
                    idx,
                    len(waypoint_logs),
                    waypoint_log["x"],
                    waypoint_log["y"],
                    waypoint_log["z"],
                    waypoint_log["rx_deg"],
                    waypoint_log["ry_deg"],
                    waypoint_log["rz_deg"],
                    waypoint_log["plane_angle_deg"],
                )
            )

        if self._args.dry_run:
            self.get_logger().info("Dry run enabled; skipping motion execution")
            return 0

        try:
            stiffness = _parse_stiffness(self._args.stiffness)
        except ValueError as exc:
            self.get_logger().error(str(exc))
            return 1

        resp = arm.move_rt_cartesian_path(
            waypoints,
            duration_s=float(self._args.duration_s),
            speed_scale=float(self._args.speed_scale),
            max_linear_velocity=float(self._args.max_linear_velocity),
            max_acceleration=float(self._args.max_acceleration),
            max_angular_velocity=float(self._args.max_angular_velocity),
            use_impedance=bool(self._args.use_impedance),
            stiffness=stiffness,
            timeout_s=float(self._args.service_timeout_s),
        )
        if resp is None or not resp.success:
            self.get_logger().error(
                f"hook_lift execution failed: {resp.message if resp is not None else 'timeout'}"
            )
            return 1

        self.get_logger().info(
            f"hook_lift execution complete executed_steps={int(resp.executed_steps)}"
        )
        return 0


def main(args=None):
    cli_args = _parse_args(args)
    rclpy.init(args=args)
    node = DebugHookLiftNode(cli_args)
    executor = MultiThreadedExecutor()
    executor.add_node(node)
    spin_thread = threading.Thread(target=executor.spin, daemon=True)
    spin_thread.start()
    try:
        exit_code = node.run()
    finally:
        executor.shutdown()
        spin_thread.join(timeout=2.0)
        executor.remove_node(node)
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
    raise SystemExit(exit_code)
