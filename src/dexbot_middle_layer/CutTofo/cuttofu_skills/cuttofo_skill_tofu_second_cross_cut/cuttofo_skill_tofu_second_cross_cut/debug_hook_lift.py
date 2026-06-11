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


DEBUG_CONFIG = {
    "arm_side": "right",
    "mode": "tilt_then_translate",
    "hook_dx_m": 0.0,
    "hook_dy_m": 0.03,
    "lift_dz_m": 0.0,
    "hook_target_plane_angle_deg": 170.0,
    "orientation_waypoint_count": 3,
    "lift_waypoint_count": 2,
    "pre_lift_neg_base_x_enabled": False,
    "pre_lift_neg_base_x_distance_m": 0.03,
    "pre_lift_neg_base_x_waypoint_count": 2,
    "duration_s": 0.0,
    "speed_scale": 1.0,
    "max_linear_velocity": 0.03,
    "max_acceleration": 0.2,
    "max_angular_velocity": 0.35,
    "use_impedance": False,
    "stiffness": [3000.0, 3000.0, 3000.0, 300.0, 300.0, 300.0],
    "rt_settle_delay_s": 1.0,
    "service_timeout_s": 120.0,
    "dry_run": False,
}


def _parse_args(argv: list[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Standalone right-arm hook-lift debug entrypoint for tofu strip pickup"
    )
    parser.add_argument("--arm-side", default=DEBUG_CONFIG["arm_side"], choices=["right", "left"])
    parser.add_argument(
        "--mode",
        default=DEBUG_CONFIG["mode"],
        choices=["translate_only", "translate_plus_tilt", "tilt_then_translate"],
    )
    parser.add_argument("--hook-dx-m", type=float, default=DEBUG_CONFIG["hook_dx_m"])
    parser.add_argument("--hook-dy-m", type=float, default=DEBUG_CONFIG["hook_dy_m"])
    parser.add_argument("--lift-dz-m", type=float, default=DEBUG_CONFIG["lift_dz_m"])
    parser.add_argument(
        "--hook-target-plane-angle-deg",
        type=float,
        default=DEBUG_CONFIG["hook_target_plane_angle_deg"],
        help="Absolute plane angle using the same semantics as tofu_prepare.plane_angle_deg",
    )
    parser.add_argument(
        "--orientation-waypoint-count",
        type=int,
        default=DEBUG_CONFIG["orientation_waypoint_count"],
    )
    parser.add_argument("--lift-waypoint-count", type=int, default=DEBUG_CONFIG["lift_waypoint_count"])
    parser.add_argument(
        "--pre-lift-neg-base-x-enabled",
        action="store_true",
        default=DEBUG_CONFIG["pre_lift_neg_base_x_enabled"],
        help="After orient, sidestep along right-arm base -X before vertical lift",
    )
    parser.add_argument(
        "--pre-lift-neg-base-x-distance-m",
        type=float,
        default=DEBUG_CONFIG["pre_lift_neg_base_x_distance_m"],
        help="Total sidestep distance along right-arm base -X (meters)",
    )
    parser.add_argument(
        "--pre-lift-neg-base-x-waypoint-count",
        type=int,
        default=DEBUG_CONFIG["pre_lift_neg_base_x_waypoint_count"],
        help="Interpolation waypoint count for the pre-lift sidestep segment",
    )
    parser.add_argument("--duration-s", type=float, default=DEBUG_CONFIG["duration_s"])
    parser.add_argument("--speed-scale", type=float, default=DEBUG_CONFIG["speed_scale"])
    parser.add_argument("--max-linear-velocity", type=float, default=DEBUG_CONFIG["max_linear_velocity"])
    parser.add_argument("--max-acceleration", type=float, default=DEBUG_CONFIG["max_acceleration"])
    parser.add_argument("--max-angular-velocity", type=float, default=DEBUG_CONFIG["max_angular_velocity"])
    parser.add_argument("--use-impedance", action="store_true", default=DEBUG_CONFIG["use_impedance"])
    parser.add_argument("--stiffness", default=",".join(str(v) for v in DEBUG_CONFIG["stiffness"]))
    parser.add_argument("--rt-settle-delay-s", type=float, default=DEBUG_CONFIG["rt_settle_delay_s"])
    parser.add_argument("--service-timeout-s", type=float, default=DEBUG_CONFIG["service_timeout_s"])
    parser.add_argument("--dry-run", action="store_true", default=DEBUG_CONFIG["dry_run"])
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


def _build_pose_waypoint(
    flange_pos: np.ndarray,
    plane_angle_deg: float,
    edge_dir: np.ndarray,
) -> tuple[object, dict[str, float]]:
    rot = build_rotation_with_edge_dir(plane_angle_deg, edge_dir)
    euler = rotation_to_euler(rot)
    pose6 = [
        float(flange_pos[0]),
        float(flange_pos[1]),
        float(flange_pos[2]),
        float(euler[0]),
        float(euler[1]),
        float(euler[2]),
    ]
    return (
        matrix16_to_pose(pose6_to_matrix16(pose6)),
        {
            "x": pose6[0],
            "y": pose6[1],
            "z": pose6[2],
            "rx_deg": math.degrees(pose6[3]),
            "ry_deg": math.degrees(pose6[4]),
            "rz_deg": math.degrees(pose6[5]),
            "plane_angle_deg": plane_angle_deg,
        },
    )


def _build_hook_lift_waypoints(anchor_mat: list[float], args: argparse.Namespace) -> tuple[list, list[dict[str, float]], float, float]:
    orient_count = max(1, int(args.orientation_waypoint_count))
    lift_count = max(1, int(args.lift_waypoint_count))
    arm_cfg = get_arm_config(getattr(args, "arm_side", None))
    tcp_offset = np.array(arm_cfg.get("tcp_offset", [0.0, 0.0, 0.0]), dtype=float)
    start_flange_pos = np.array([float(anchor_mat[3]), float(anchor_mat[7]), float(anchor_mat[11])], dtype=float)
    start_rot = np.array([
        [float(anchor_mat[0]), float(anchor_mat[1]), float(anchor_mat[2])],
        [float(anchor_mat[4]), float(anchor_mat[5]), float(anchor_mat[6])],
        [float(anchor_mat[8]), float(anchor_mat[9]), float(anchor_mat[10])],
    ], dtype=float)
    start_tcp_pos = start_flange_pos + start_rot @ tcp_offset
    edge_dir = _current_edge_dir(anchor_mat)
    start_plane_angle_deg = _plane_angle_from_anchor(anchor_mat, edge_dir)
    target_plane_angle_deg = float(args.hook_target_plane_angle_deg)

    def _flange_pos_for_tcp(tcp_pos: np.ndarray, plane_angle_deg: float) -> np.ndarray:
        target_rot = build_rotation_with_edge_dir(plane_angle_deg, edge_dir)
        return tcp_pos - target_rot @ tcp_offset

    waypoints = []
    waypoint_logs: list[dict[str, float]] = []

    if args.mode == "translate_only":
        for idx in range(1, lift_count + 1):
            frac = idx / lift_count
            tcp_pos = start_tcp_pos.copy()
            tcp_pos[0] += float(args.hook_dx_m) * frac
            tcp_pos[1] += float(args.hook_dy_m) * frac
            tcp_pos[2] += float(args.lift_dz_m) * frac
            flange_pos = _flange_pos_for_tcp(tcp_pos, start_plane_angle_deg)
            waypoint, waypoint_log = _build_pose_waypoint(flange_pos, start_plane_angle_deg, edge_dir)
            waypoint_log["tcp_x"] = float(tcp_pos[0])
            waypoint_log["tcp_y"] = float(tcp_pos[1])
            waypoint_log["tcp_z"] = float(tcp_pos[2])
            waypoints.append(waypoint)
            waypoint_log["phase"] = "lift"
            waypoint_logs.append(waypoint_log)
        return waypoints, waypoint_logs, start_plane_angle_deg, target_plane_angle_deg

    for idx in range(1, orient_count + 1):
        frac = idx / orient_count
        plane_angle_deg = start_plane_angle_deg + (target_plane_angle_deg - start_plane_angle_deg) * frac
        flange_pos = _flange_pos_for_tcp(start_tcp_pos, plane_angle_deg)
        waypoint, waypoint_log = _build_pose_waypoint(flange_pos, plane_angle_deg, edge_dir)
        waypoint_log["tcp_x"] = float(start_tcp_pos[0])
        waypoint_log["tcp_y"] = float(start_tcp_pos[1])
        waypoint_log["tcp_z"] = float(start_tcp_pos[2])
        waypoints.append(waypoint)
        waypoint_log["phase"] = "orient"
        waypoint_logs.append(waypoint_log)

    orient_end_flange = _flange_pos_for_tcp(start_tcp_pos, target_plane_angle_deg)
    lift_start_flange = orient_end_flange.copy()
    pre_lift_enabled = bool(getattr(args, "pre_lift_neg_base_x_enabled", False))
    pre_lift_distance_m = float(getattr(args, "pre_lift_neg_base_x_distance_m", 0.0))
    pre_lift_count = max(1, int(getattr(args, "pre_lift_neg_base_x_waypoint_count", 2)))

    if pre_lift_enabled:
        if pre_lift_distance_m <= 0.0:
            raise ValueError(
                "pre_lift_neg_base_x enabled but distance_m <= 0; set a positive distance or disable the branch"
            )
        for idx in range(1, pre_lift_count + 1):
            frac = idx / pre_lift_count
            flange_pos = orient_end_flange + np.array([-pre_lift_distance_m * frac, 0.0, 0.0], dtype=float)
            waypoint, waypoint_log = _build_pose_waypoint(flange_pos, target_plane_angle_deg, edge_dir)
            tcp_pos = flange_pos + build_rotation_with_edge_dir(target_plane_angle_deg, edge_dir) @ tcp_offset
            waypoint_log["tcp_x"] = float(tcp_pos[0])
            waypoint_log["tcp_y"] = float(tcp_pos[1])
            waypoint_log["tcp_z"] = float(tcp_pos[2])
            waypoints.append(waypoint)
            waypoint_log["phase"] = "pre_lift_sidestep"
            waypoint_logs.append(waypoint_log)
            lift_start_flange = flange_pos

    target_rot = build_rotation_with_edge_dir(target_plane_angle_deg, edge_dir)
    lift_start_tcp = lift_start_flange + target_rot @ tcp_offset
    for idx in range(1, lift_count + 1):
        frac = idx / lift_count
        tcp_pos = lift_start_tcp.copy()
        tcp_pos[0] += float(args.hook_dx_m) * frac
        tcp_pos[1] += float(args.hook_dy_m) * frac
        tcp_pos[2] += float(args.lift_dz_m) * frac
        flange_pos = _flange_pos_for_tcp(tcp_pos, target_plane_angle_deg)
        waypoint, waypoint_log = _build_pose_waypoint(flange_pos, target_plane_angle_deg, edge_dir)
        waypoint_log["tcp_x"] = float(tcp_pos[0])
        waypoint_log["tcp_y"] = float(tcp_pos[1])
        waypoint_log["tcp_z"] = float(tcp_pos[2])
        waypoints.append(waypoint)
        waypoint_log["phase"] = "lift"
        waypoint_logs.append(waypoint_log)

    return waypoints, waypoint_logs, start_plane_angle_deg, target_plane_angle_deg


class DebugHookLiftNode(Node):
    def __init__(self, args: argparse.Namespace):
        super().__init__("debug_hook_lift")
        self._args = args

    def run(self) -> int:
        arm_cfg = get_arm_config(self._args.arm_side)
        arm = XcoreArmAdapter(self, namespace=arm_cfg["namespace"], arm_side=arm_cfg["side"])

        self.get_logger().info(
            "hook_lift start mode=%s dx=%.4f dy=%.4f dz=%.4f target_plane_angle_deg=%.2f "
            "orient_count=%d lift_count=%d pre_lift_neg_base_x=%s distance_m=%.4f count=%d"
            % (
                self._args.mode,
                self._args.hook_dx_m,
                self._args.hook_dy_m,
                self._args.lift_dz_m,
                self._args.hook_target_plane_angle_deg,
                self._args.orientation_waypoint_count,
                self._args.lift_waypoint_count,
                self._args.pre_lift_neg_base_x_enabled,
                self._args.pre_lift_neg_base_x_distance_m,
                self._args.pre_lift_neg_base_x_waypoint_count,
            )
        )

        if not arm.connect():
            self.get_logger().error("Failed to connect to xCore services")
            return 1
        if not self._args.dry_run and not arm.enable_arm(True):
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
            "hook_lift plane_angle current=%.2f target=%.2f mode=%s orient_count=%d lift_count=%d"
            % (
                start_plane_angle_deg,
                target_plane_angle_deg,
                self._args.mode,
                self._args.orientation_waypoint_count,
                self._args.lift_waypoint_count,
            )
        )
        for idx, waypoint_log in enumerate(waypoint_logs, start=1):
            self.get_logger().info(
                "hook_lift waypoint[%d/%d] phase=%s flange=(%.4f, %.4f, %.4f) tcp=(%.4f, %.4f, %.4f) rpy_deg=(%.2f, %.2f, %.2f) plane_angle_deg=%.2f"
                % (
                    idx,
                    len(waypoint_logs),
                    waypoint_log["phase"],
                    waypoint_log["x"],
                    waypoint_log["y"],
                    waypoint_log["z"],
                    waypoint_log["tcp_x"],
                    waypoint_log["tcp_y"],
                    waypoint_log["tcp_z"],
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
