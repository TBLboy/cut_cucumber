#!/usr/bin/env python3
"""O6 torque control helper script.

Examples:
  python o6_torque_control.py
  python o6_torque_control.py --side left --interface can0
  python o6_torque_control.py --torque 36,36,54,54,54,54
  python o6_torque_control.py --ma 600,600,900,900,900,900
"""

from __future__ import annotations

import argparse
from time import sleep

from linkerbot import O6
from linkerbot.exceptions import CANError, TimeoutError
from linkerbot.hand.o6 import O6Torque

_DEFAULT_MA = [600.0, 600.0, 900.0, 900.0, 900.0, 900.0]
_JOINT_COUNT = 6


def _parse_six_floats(raw: str, field_name: str) -> list[float]:
    parts = [p.strip() for p in raw.split(",") if p.strip()]
    if len(parts) != _JOINT_COUNT:
        raise ValueError(
            f"{field_name} must have {_JOINT_COUNT} comma-separated values, got {len(parts)}"
        )
    return [float(p) for p in parts]


def _build_target(args: argparse.Namespace) -> O6Torque:
    if args.torque:
        values = _parse_six_floats(args.torque, "--torque")
        return O6Torque.from_list(values)
    if args.ma:
        values = _parse_six_floats(args.ma, "--ma")
        return O6Torque.from_milliamps(values)
    return O6Torque.from_milliamps(_DEFAULT_MA)


def main() -> int:
    parser = argparse.ArgumentParser(description="Set and read back O6 torque.")
    parser.add_argument(
        "--side",
        choices=("left", "right"),
        default="right",
        help="hand side (default: right)",
    )
    parser.add_argument(
        "--interface",
        default="can0",
        help="CAN interface name (default: can0)",
    )
    parser.add_argument(
        "--torque",
        help="6 comma-separated normalized torque values in range 0-100",
    )
    parser.add_argument(
        "--ma",
        help="6 comma-separated torque values in mA (0-1657.5)",
    )
    parser.add_argument(
        "--timeout-ms",
        type=float,
        default=1000.0,
        help="readback timeout in milliseconds (default: 1000)",
    )
    parser.add_argument(
        "--settle-ms",
        type=float,
        default=100.0,
        help="wait time after set command before readback (default: 100)",
    )
    args = parser.parse_args()

    if args.torque and args.ma:
        parser.error("use only one of --torque or --ma")

    try:
        target = _build_target(args)
    except ValueError as exc:
        parser.error(str(exc))

    try:
        with O6(side=args.side, interface_name=args.interface) as hand:
            hand.torque.set_torques(target)
            sleep(max(0.0, args.settle_ms) / 1000.0)
            feedback = hand.torque.get_blocking(timeout_ms=args.timeout_ms)
    except TimeoutError as exc:
        print(f"read timeout: {exc}")
        return 2
    except CANError as exc:
        print(f"CAN error: {exc}")
        return 3

    print("target (0-100):", [round(v, 2) for v in target.to_list()])
    print("target (mA):", [round(v, 1) for v in target.to_milliamps()])
    print("feedback (0-100):", [round(v, 2) for v in feedback.torques.to_list()])
    print("feedback (mA):", [round(v, 1) for v in feedback.torques.to_milliamps()])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
