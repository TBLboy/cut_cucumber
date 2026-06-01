#!/usr/bin/env python3
"""hand_test.py - 验证 /hand/* ROS 服务链路。"""

import argparse
import sys
from typing import Iterable, List, Optional, Sequence, Tuple

import rclpy
from rclpy.node import Node

from dexbot_interfaces_low.srv import (
    HandExecuteAction,
    HandGetSnapshot,
    HandListActions,
    HandSetEffort,
    HandSetPosition,
    HandSetVelocity,
)


def _parse_csv_values(text: str) -> List[float]:
    values: List[float] = []
    for part in text.split(","):
        token = part.strip()
        if not token:
            continue
        values.append(float(token))
    return values


def _make_values(
    csv_text: Optional[str], default_value: float, joint_count: int
) -> List[float]:
    if csv_text:
        return _parse_csv_values(csv_text)
    return [float(default_value)] * int(joint_count)


class HandServiceTester(Node):
    """通过 ROS2 service 调用验证 hand bridge。"""

    def __init__(self, wait_timeout: float, call_timeout: float):
        super().__init__("hand_test")
        self.wait_timeout = float(wait_timeout)
        self.call_timeout = float(call_timeout)

        self.cli_list = self.create_client(HandListActions, "/hand/list_actions")
        self.cli_exec = self.create_client(HandExecuteAction, "/hand/execute_action")
        self.cli_pos = self.create_client(HandSetPosition, "/hand/set_position")
        self.cli_vel = self.create_client(HandSetVelocity, "/hand/set_velocity")
        self.cli_eff = self.create_client(HandSetEffort, "/hand/set_effort")
        self.cli_snap = self.create_client(HandGetSnapshot, "/hand/get_snapshot")

    def _wait_client(self, client, service_name: str) -> bool:
        ok = client.wait_for_service(timeout_sec=self.wait_timeout)
        if not ok:
            self.get_logger().error(
                f"Service not available within {self.wait_timeout:.1f}s: {service_name}"
            )
        return ok

    def _call(self, client, request, label: str):
        future = client.call_async(request)
        rclpy.spin_until_future_complete(self, future, timeout_sec=self.call_timeout)
        if not future.done():
            self.get_logger().error(
                f"{label}: call timeout ({self.call_timeout:.1f}s)"
            )
            return None
        exc = future.exception()
        if exc is not None:
            self.get_logger().error(f"{label}: exception: {exc}")
            return None
        return future.result()

    @staticmethod
    def _print_result(step: str, ok: bool, msg: str):
        status = "OK" if ok else "FAIL"
        print(f"[{status}] {step}: {msg}")

    def run(self, args) -> int:
        clients: Sequence[Tuple[str, object]] = (
            ("/hand/list_actions", self.cli_list),
            ("/hand/execute_action", self.cli_exec),
            ("/hand/set_position", self.cli_pos),
            ("/hand/set_velocity", self.cli_vel),
            ("/hand/set_effort", self.cli_eff),
            ("/hand/get_snapshot", self.cli_snap),
        )
        for service_name, client in clients:
            if not self._wait_client(client, service_name):
                return 2

        failures = 0

        # 1) list_actions
        list_req = HandListActions.Request()
        list_resp = self._call(self.cli_list, list_req, "list_actions")
        if list_resp is None:
            return 3
        self._print_result(
            "list_actions", bool(list_resp.success), f"{list_resp.message} {list_resp.actions}"
        )
        if not list_resp.success:
            failures += 1

        action_name = str(args.action or "").strip()
        if not action_name and list_resp.success and len(list_resp.actions) > 0:
            action_name = str(list_resp.actions[0]).strip()

        # 2) execute_action
        if action_name:
            exec_req = HandExecuteAction.Request()
            exec_req.action_name = action_name
            exec_resp = self._call(self.cli_exec, exec_req, "execute_action")
            if exec_resp is None:
                return 4
            self._print_result(
                "execute_action",
                bool(exec_resp.success),
                exec_resp.message,
            )
            if not exec_resp.success:
                failures += 1
            elif args.sleep_after_action > 0:
                import time as _time
                _time.sleep(float(args.sleep_after_action))
        else:
            print("[SKIP] execute_action: no action provided and no predefined action available")

        if args.skip_direct:
            print("[SKIP] direct control checks: --skip-direct enabled")
        else:
            # 3) set_effort (先给力矩，避免位置命令看起来“没动作”)
            eff_values = _make_values(args.effort_values, args.effort, args.joint_count)
            eff_req = HandSetEffort.Request()
            eff_req.values = eff_values
            eff_resp = self._call(self.cli_eff, eff_req, "set_effort")
            if eff_resp is None:
                return 7
            self._print_result("set_effort", bool(eff_resp.success), eff_resp.message)
            if not eff_resp.success:
                failures += 1

            # 4) set_velocity
            vel_values = _make_values(args.velocity_values, args.velocity, args.joint_count)
            vel_req = HandSetVelocity.Request()
            vel_req.values = vel_values
            vel_resp = self._call(self.cli_vel, vel_req, "set_velocity")
            if vel_resp is None:
                return 6
            self._print_result("set_velocity", bool(vel_resp.success), vel_resp.message)
            if not vel_resp.success:
                failures += 1

            # 5) set_position
            pos_values = _make_values(args.position_values, args.position, args.joint_count)
            pos_req = HandSetPosition.Request()
            pos_req.values = pos_values
            pos_resp = self._call(self.cli_pos, pos_req, "set_position")
            if pos_resp is None:
                return 5
            self._print_result("set_position", bool(pos_resp.success), pos_resp.message)
            if not pos_resp.success:
                failures += 1

        # 6) get_snapshot
        snap_req = HandGetSnapshot.Request()
        snap_resp = self._call(self.cli_snap, snap_req, "get_snapshot")
        if snap_resp is None:
            return 8
        self._print_result("get_snapshot", bool(snap_resp.success), snap_resp.message)
        if not snap_resp.success:
            failures += 1
        else:
            print(
                "snapshot:"
                f" model={snap_resp.model}, side={snap_resp.side}, ts={snap_resp.timestamp:.3f},"
                f" angle={list(snap_resp.angle_pct)},"
                f" speed_len={len(snap_resp.speed_pct)},"
                f" torque_len={len(snap_resp.torque_pct)},"
                f" force_shape=({snap_resp.force_rows}, {snap_resp.force_cols}),"
                f" force_thumb_len={len(snap_resp.force_thumb_u8)}"
            )

        if failures == 0:
            print("hand_test completed: all checks passed")
            return 0
        print(f"hand_test completed: {failures} check(s) failed")
        return 1


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Verify /hand/* services")
    parser.add_argument(
        "--joint-count",
        type=int,
        default=6,
        help="Values count for set_position/velocity/effort (O6=6, L20lite=10)",
    )
    parser.add_argument(
        "--action",
        type=str,
        default="",
        help="Action name for /hand/execute_action (default: first listed action)",
    )
    parser.add_argument(
        "--position",
        type=float,
        default=70.0,
        help="Default scalar position when --position-values is not set",
    )
    parser.add_argument(
        "--velocity",
        type=float,
        default=50.0,
        help="Default scalar velocity when --velocity-values is not set",
    )
    parser.add_argument(
        "--effort",
        type=float,
        default=30.0,
        help="Default scalar effort when --effort-values is not set",
    )
    parser.add_argument(
        "--position-values",
        type=str,
        default="",
        help="Comma-separated position values, e.g. 70,50,70,70,70,70",
    )
    parser.add_argument(
        "--velocity-values",
        type=str,
        default="",
        help="Comma-separated velocity values",
    )
    parser.add_argument(
        "--effort-values",
        type=str,
        default="",
        help="Comma-separated effort values",
    )
    parser.add_argument(
        "--wait-timeout",
        type=float,
        default=3.0,
        help="Service wait timeout seconds",
    )
    parser.add_argument(
        "--call-timeout",
        type=float,
        default=5.0,
        help="Single service call timeout seconds",
    )
    parser.add_argument(
        "--skip-direct",
        action="store_true",
        help="Skip set_effort/set_velocity/set_position and only test action+snapshot",
    )
    parser.add_argument(
        "--sleep-after-action",
        type=float,
        default=1.5,
        help="Seconds to wait after execute_action for visible movement",
    )
    return parser


def main(argv: Optional[Iterable[str]] = None):
    parser = build_arg_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)

    rclpy.init()
    node = HandServiceTester(
        wait_timeout=args.wait_timeout,
        call_timeout=args.call_timeout,
    )
    try:
        code = node.run(args)
    finally:
        node.destroy_node()
        rclpy.shutdown()
    sys.exit(code)


if __name__ == "__main__":
    main()
