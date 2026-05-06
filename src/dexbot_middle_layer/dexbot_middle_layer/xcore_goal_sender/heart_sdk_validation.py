#!/usr/bin/env python3
"""
Heart-shape trajectory validation for xCore SDK backend.

This node sends 12 Cartesian targets shaped as a small heart and records:
- target point
- actual reached point from /robot/get_state
- absolute position error (mm)

It is intended to validate whether the new SDK path can consistently reach
planned points in reachable workspace.
"""

import csv
import math
import os
import time
from datetime import datetime
from typing import Dict, List, Optional, Tuple

import rclpy
from geometry_msgs.msg import Pose
from rclpy.node import Node

from dexbot_interfaces_low.srv import GetRobotState, MoveCartesian


class HeartSdkValidationNode(Node):
    """Validate SDK motion accuracy with a 12-point heart trajectory."""

    def __init__(self):
        super().__init__("heart_sdk_validation")

        self.declare_parameter("point_count", 12)
        self.declare_parameter("center_x", 0.42)
        self.declare_parameter("center_y", -0.18)
        self.declare_parameter("center_z", 0.30)
        self.declare_parameter("heart_radius_m", 0.035)
        self.declare_parameter("speed", 0.12)
        self.declare_parameter("service_wait_timeout_sec", 20.0)
        self.declare_parameter("move_timeout_sec", 90.0)
        self.declare_parameter("state_timeout_sec", 5.0)
        self.declare_parameter("settle_time_sec", 0.35)
        self.declare_parameter("z_floor", 0.10)
        self.declare_parameter("skip_validation", False)
        self.declare_parameter("use_orientation", False)
        self.declare_parameter("orientation_qx", 0.0)
        self.declare_parameter("orientation_qy", 0.0)
        self.declare_parameter("orientation_qz", 0.0)
        self.declare_parameter("orientation_qw", 1.0)
        self.declare_parameter("position_tolerance_mm", 8.0)
        self.declare_parameter("continue_on_failure", True)
        self.declare_parameter("move_to_start_above", True)
        self.declare_parameter("approach_lift_m", 0.03)
        self.declare_parameter("report_csv", "")

        self.point_count = max(3, int(self.get_parameter("point_count").value))
        self.center_x = float(self.get_parameter("center_x").value)
        self.center_y = float(self.get_parameter("center_y").value)
        self.center_z = float(self.get_parameter("center_z").value)
        self.heart_radius_m = float(self.get_parameter("heart_radius_m").value)
        self.speed = float(self.get_parameter("speed").value)
        self.service_wait_timeout_sec = float(
            self.get_parameter("service_wait_timeout_sec").value
        )
        self.move_timeout_sec = float(self.get_parameter("move_timeout_sec").value)
        self.state_timeout_sec = float(self.get_parameter("state_timeout_sec").value)
        self.settle_time_sec = float(self.get_parameter("settle_time_sec").value)
        self.z_floor = float(self.get_parameter("z_floor").value)
        self.skip_validation = bool(self.get_parameter("skip_validation").value)
        self.use_orientation = bool(self.get_parameter("use_orientation").value)
        self.orientation_qx = float(self.get_parameter("orientation_qx").value)
        self.orientation_qy = float(self.get_parameter("orientation_qy").value)
        self.orientation_qz = float(self.get_parameter("orientation_qz").value)
        self.orientation_qw = float(self.get_parameter("orientation_qw").value)
        self.position_tolerance_mm = float(
            self.get_parameter("position_tolerance_mm").value
        )
        self.continue_on_failure = bool(
            self.get_parameter("continue_on_failure").value
        )
        self.move_to_start_above = bool(
            self.get_parameter("move_to_start_above").value
        )
        self.approach_lift_m = float(self.get_parameter("approach_lift_m").value)
        self.report_csv = str(self.get_parameter("report_csv").value).strip()

        self.move_client = self.create_client(MoveCartesian, "/robot/move_cartesian")
        self.state_client = self.create_client(GetRobotState, "/robot/get_state")

    def run_validation(self) -> int:
        if not self._wait_services():
            return 2

        points = self._build_heart_points()
        self._log_target_points(points)

        if self.move_to_start_above:
            start = points[0]
            pre_start = (start[0], start[1], start[2] + self.approach_lift_m)
            ok, msg = self._call_move(pre_start, label="heart_prepare")
            self.get_logger().info(
                f"[PREP] move_to_start_above: {'OK' if ok else 'FAIL'} ({msg})"
            )

        results: List[Dict[str, object]] = []
        self._log_table_header()

        for idx, target in enumerate(points, start=1):
            move_ok, move_msg = self._call_move(target, label=f"heart_p{idx:02d}")
            time.sleep(max(0.0, self.settle_time_sec))
            state_ok, actual, state_msg = self._call_get_state()

            err_mm = None
            reach_ok = False
            if state_ok and actual is not None:
                err_mm = self._distance_mm(target, actual)
                reach_ok = err_mm <= self.position_tolerance_mm

            row = {
                "index": idx,
                "target": target,
                "actual": actual,
                "error_mm": err_mm,
                "move_ok": move_ok,
                "reach_ok": reach_ok,
                "move_msg": move_msg,
                "state_msg": state_msg,
            }
            results.append(row)
            self.get_logger().info(self._format_row(row))

            if (not move_ok) and (not self.continue_on_failure):
                self.get_logger().error(
                    "Move failed and continue_on_failure=False, stop early."
                )
                break

        self._log_summary(results)
        report_path = self._write_csv_report(results)
        self.get_logger().info(f"Validation report saved: {report_path}")
        return 0

    def _wait_services(self) -> bool:
        ok_move = self.move_client.wait_for_service(
            timeout_sec=self.service_wait_timeout_sec
        )
        ok_state = self.state_client.wait_for_service(
            timeout_sec=self.service_wait_timeout_sec
        )
        if not ok_move:
            self.get_logger().error("/robot/move_cartesian service unavailable.")
        if not ok_state:
            self.get_logger().error("/robot/get_state service unavailable.")
        return ok_move and ok_state

    def _build_heart_points(self) -> List[Tuple[float, float, float]]:
        raw: List[Tuple[float, float]] = []
        for i in range(self.point_count):
            t = 2.0 * math.pi * float(i) / float(self.point_count)
            x = 16.0 * (math.sin(t) ** 3)
            y = (
                13.0 * math.cos(t)
                - 5.0 * math.cos(2.0 * t)
                - 2.0 * math.cos(3.0 * t)
                - math.cos(4.0 * t)
            )
            raw.append((x, y))

        xs = [p[0] for p in raw]
        ys = [p[1] for p in raw]
        x_mid = 0.5 * (min(xs) + max(xs))
        y_mid = 0.5 * (min(ys) + max(ys))
        x_span = max(xs) - min(xs)
        y_span = max(ys) - min(ys)
        x_scale = (2.0 * self.heart_radius_m / x_span) if x_span > 1e-9 else 0.0
        y_scale = (2.0 * self.heart_radius_m / y_span) if y_span > 1e-9 else 0.0

        points: List[Tuple[float, float, float]] = []
        for x_raw, y_raw in raw:
            x = self.center_x + (x_raw - x_mid) * x_scale
            y = self.center_y + (y_raw - y_mid) * y_scale
            z = self.center_z
            points.append((x, y, z))
        return points

    def _build_pose(self, xyz: Tuple[float, float, float]) -> Pose:
        pose = Pose()
        pose.position.x = float(xyz[0])
        pose.position.y = float(xyz[1])
        pose.position.z = float(xyz[2])
        pose.orientation.x = self.orientation_qx
        pose.orientation.y = self.orientation_qy
        pose.orientation.z = self.orientation_qz
        pose.orientation.w = self.orientation_qw
        return pose

    def _call_move(self, target: Tuple[float, float, float], label: str) -> Tuple[bool, str]:
        req = MoveCartesian.Request()
        req.target_pose = self._build_pose(target)
        req.use_orientation = self.use_orientation
        req.speed = float(self.speed)
        req.label = str(label)
        req.z_floor = float(self.z_floor)
        req.skip_validation = bool(self.skip_validation)

        future = self.move_client.call_async(req)
        rclpy.spin_until_future_complete(self, future, timeout_sec=self.move_timeout_sec)
        if not future.done():
            return False, "timeout"

        resp = future.result()
        if resp is None:
            return False, "no response"
        return bool(resp.success), str(resp.message)

    def _call_get_state(
        self,
    ) -> Tuple[bool, Optional[Tuple[float, float, float]], str]:
        req = GetRobotState.Request()
        future = self.state_client.call_async(req)
        rclpy.spin_until_future_complete(self, future, timeout_sec=self.state_timeout_sec)
        if not future.done():
            return False, None, "timeout"

        resp = future.result()
        if resp is None:
            return False, None, "no response"
        if not resp.success:
            return False, None, str(resp.message)

        p = resp.cartesian_pose.position
        return True, (float(p.x), float(p.y), float(p.z)), str(resp.message)

    @staticmethod
    def _distance_mm(
        target: Tuple[float, float, float], actual: Tuple[float, float, float]
    ) -> float:
        dx = actual[0] - target[0]
        dy = actual[1] - target[1]
        dz = actual[2] - target[2]
        return math.sqrt(dx * dx + dy * dy + dz * dz) * 1000.0

    def _log_target_points(self, points: List[Tuple[float, float, float]]) -> None:
        self.get_logger().info(
            "Heart target set: "
            f"count={len(points)}, center=({self.center_x:.4f}, {self.center_y:.4f}, {self.center_z:.4f}), "
            f"radius={self.heart_radius_m:.4f} m"
        )
        for idx, pt in enumerate(points, start=1):
            self.get_logger().info(
                f"target[{idx:02d}] = ({pt[0]:.4f}, {pt[1]:.4f}, {pt[2]:.4f})"
            )

    def _log_table_header(self) -> None:
        self.get_logger().info(
            "idx | target(x,y,z)         | actual(x,y,z)         | err_mm | move | reach"
        )
        self.get_logger().info(
            "----+-----------------------+-----------------------+--------+------+------"
        )

    def _format_row(self, row: Dict[str, object]) -> str:
        idx = int(row["index"])
        target = row["target"]
        actual = row["actual"]
        err_mm = row["error_mm"]
        move_ok = bool(row["move_ok"])
        reach_ok = bool(row["reach_ok"])

        target_txt = self._format_xyz(target)  # type: ignore[arg-type]
        actual_txt = self._format_xyz(actual) if actual is not None else "(N/A,N/A,N/A)"
        err_txt = f"{err_mm:6.2f}" if err_mm is not None else "  N/A "
        move_txt = "OK" if move_ok else "FAIL"
        reach_txt = "OK" if reach_ok else "FAIL"
        return (
            f"{idx:02d}  | {target_txt:<21} | {actual_txt:<21} | "
            f"{err_txt:>6} | {move_txt:^4} | {reach_txt:^4}"
        )

    @staticmethod
    def _format_xyz(xyz: Tuple[float, float, float]) -> str:
        return f"({xyz[0]:.4f},{xyz[1]:.4f},{xyz[2]:.4f})"

    def _log_summary(self, rows: List[Dict[str, object]]) -> None:
        total = len(rows)
        move_ok = sum(1 for r in rows if bool(r["move_ok"]))
        reach_ok = sum(1 for r in rows if bool(r["reach_ok"]))
        errors = [float(r["error_mm"]) for r in rows if r["error_mm"] is not None]

        avg_err = sum(errors) / len(errors) if errors else float("nan")
        max_err = max(errors) if errors else float("nan")

        self.get_logger().info(
            "Summary: "
            f"points={total}, move_ok={move_ok}, reach_ok={reach_ok}, "
            f"avg_err_mm={avg_err:.2f}, max_err_mm={max_err:.2f}, "
            f"tol_mm={self.position_tolerance_mm:.2f}"
        )

    def _write_csv_report(self, rows: List[Dict[str, object]]) -> str:
        if self.report_csv:
            path = os.path.expanduser(self.report_csv)
        else:
            stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            path = os.path.expanduser(
                f"~/dexrob/logs/heart_sdk_validation_{stamp}.csv"
            )
        folder = os.path.dirname(path)
        if folder:
            os.makedirs(folder, exist_ok=True)

        with open(path, "w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(
                [
                    "index",
                    "target_x",
                    "target_y",
                    "target_z",
                    "actual_x",
                    "actual_y",
                    "actual_z",
                    "error_mm",
                    "move_ok",
                    "reach_ok",
                    "move_message",
                    "state_message",
                ]
            )
            for row in rows:
                target = row["target"]
                actual = row["actual"]
                err_mm = row["error_mm"]
                writer.writerow(
                    [
                        row["index"],
                        target[0],
                        target[1],
                        target[2],
                        actual[0] if actual is not None else "",
                        actual[1] if actual is not None else "",
                        actual[2] if actual is not None else "",
                        f"{err_mm:.3f}" if err_mm is not None else "",
                        row["move_ok"],
                        row["reach_ok"],
                        row["move_msg"],
                        row["state_msg"],
                    ]
                )
        return path


def main(args=None):
    rclpy.init(args=args)
    node = HeartSdkValidationNode()
    code = 0
    try:
        code = node.run_validation()
    except KeyboardInterrupt:
        node.get_logger().info("Interrupted by user.")
    except Exception as e:
        node.get_logger().error(f"Validation crashed: {e}")
        code = 3
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
    return code


if __name__ == "__main__":
    main()
