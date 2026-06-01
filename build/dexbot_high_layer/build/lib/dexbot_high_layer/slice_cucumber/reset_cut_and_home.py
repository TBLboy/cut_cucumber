"""
Interactive reset helper for cut workflow (keyframes JSON).

Usage:
  - Load `left_cut_trajectory_r.json` (recorded by drag_hybrid_record.py / record_joint_pose.py)
  - Connect robot
  - Type commands:
      h : MoveAbsJ to FIRST keyframe (start posture)
      c : MoveAbsJ to LAST keyframe  (cut/ready posture)
      o : MoveAbsJ to HOME (home_q in json)
      q : quit

During motion you can also type:
      p + Enter : soft-ESTOP (robot.stop() + moveReset()), then returns to prompt
"""

from __future__ import annotations

import argparse
import json
import select
import sys
import time

from . import setup_path  # noqa: F401
from .sdk_support import DEFAULT_LOCAL_IP, DEFAULT_ROBOT_IP, connect_robot, xCoreSDK_python


def wait_robot(robot, timeout_s: float = 120.0, *, allow_estop: bool = True) -> bool:
    ec: dict = {}
    t0 = time.time()
    while True:
        if allow_estop:
            try:
                ready, _, _ = select.select([sys.stdin], [], [], 0)
                if ready:
                    line = sys.stdin.readline().strip().lower()
                    if line == "p":
                        print("[ESTOP] received 'p' -> robot.stop() + moveReset()")
                        try:
                            robot.stop(ec)
                        except Exception as e:
                            print(f"[ESTOP] stop exception: {e}")
                        try:
                            robot.moveReset(ec)
                        except Exception as e:
                            print(f"[ESTOP] moveReset exception: {e}")
                        return False
            except Exception:
                pass

        st = robot.operationState(ec)
        if ec.get("ec", 0) == 0:
            if str(st).lower().endswith("idle") or int(st) == int(xCoreSDK_python.OperationState.idle):
                return True
        if time.time() - t0 > timeout_s:
            raise RuntimeError("wait_robot timeout")
        time.sleep(0.05)


def _load_points(in_path: str) -> tuple[list[float], list[float], list[float], str]:
    with open(in_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    schema = data.get("schema")
    if schema not in ("left_cut_hybrid_v1", "left_cut_hybrid_v2"):
        raise RuntimeError(f"unsupported schema: {schema}")

    home_q = data.get("home_q")
    if not isinstance(home_q, list) or len(home_q) < 7:
        raise RuntimeError("missing/invalid home_q in json")
    home_q7 = [float(x) for x in home_q[:7]]

    kfs = data.get("keyframes", [])
    if not kfs:
        raise RuntimeError("no keyframes in json")
    qs: list[list[float]] = []
    for i, item in enumerate(kfs):
        q = item.get("q")
        if not isinstance(q, list) or len(q) < 7:
            raise RuntimeError(f"bad keyframe #{i+1}: {item}")
        qs.append([float(x) for x in q[:7]])

    first_q = qs[0]
    last_q = qs[-1]
    return home_q7, first_q, last_q, str(schema)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--robot-ip", default=DEFAULT_ROBOT_IP)
    ap.add_argument("--local-ip", default=DEFAULT_LOCAL_IP)
    ap.add_argument(
        "--robot-class",
        default="xMateErProRobot",
        choices=["xMateErProRobot", "xMateRobot", "xMateCr5Robot"],
    )
    ap.add_argument("--in", dest="in_path", default="left_cut_trajectory_r.json")
    ap.add_argument("--speed", type=float, default=5.0, help="MoveAbsJ speed percent (0-100)")
    ap.add_argument("--timeout-s", type=float, default=120.0)
    ap.add_argument("--disable-drag", action="store_true", default=True)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    home_q7, first_q, last_q, schema = _load_points(args.in_path)
    print(f"loaded schema={schema} from {args.in_path}")
    print(f"HOME q7:  {home_q7}")
    print(f"FIRST q7: {first_q}")
    print(f"LAST q7:  {last_q}")

    if args.dry_run:
        print("dry-run: not connecting robot")
        return 0

    robot = connect_robot(args.robot_ip, args.local_ip, args.robot_class)
    ec: dict = {}

    def move_absj(q_target: list[float], label: str) -> int:
        print(f"[reset] {label} MoveAbsJ -> {q_target}")
        cmd = xCoreSDK_python.MoveAbsJCommand(q_target, float(args.speed))
        cmd_id = xCoreSDK_python.PyString()
        robot.moveAppend([cmd], cmd_id, ec)
        if ec.get("ec", 0) != 0:
            raise RuntimeError(ec.get("message", f"moveAppend({label}) failed"))
        robot.moveStart(ec)
        if ec.get("ec", 0) != 0:
            raise RuntimeError(ec.get("message", f"moveStart({label}) failed"))
        time.sleep(0.15)
        ok = wait_robot(robot, timeout_s=float(args.timeout_s), allow_estop=True)
        return 0 if ok else 3

    try:
        robot.setMotionControlMode(xCoreSDK_python.MotionControlMode.NrtCommandMode, ec)
        if ec.get("ec", 0) != 0:
            raise RuntimeError(ec.get("message", "setMotionControlMode failed"))
        robot.setOperateMode(xCoreSDK_python.OperateMode.automatic, ec)
        if ec.get("ec", 0) != 0:
            raise RuntimeError(ec.get("message", "setOperateMode failed"))
        robot.setPowerState(True, ec)
        if ec.get("ec", 0) != 0:
            raise RuntimeError(ec.get("message", "setPowerState(True) failed"))
        if args.disable_drag:
            try:
                robot.disableDrag(ec)
            except Exception:
                pass
        robot.moveReset(ec)
        if ec.get("ec", 0) != 0:
            raise RuntimeError(ec.get("message", "moveReset failed"))

        print("commands: h(first keyframe)  c(last keyframe)  o(home)  q(quit)")
        print("soft-ESTOP: motion期间输入 'p' 回车 -> stop+reset 并返回命令行")

        while True:
            try:
                cmd = input("> ").strip().lower()
            except KeyboardInterrupt:
                cmd = "q"

            if cmd in ("q", "quit", "exit"):
                return 0
            if cmd == "h":
                rc = move_absj(first_q, "FIRST_KF")
                if rc != 0:
                    print("[reset] motion interrupted (estop/timeout)")
            elif cmd == "c":
                rc = move_absj(last_q, "LAST_KF")
                if rc != 0:
                    print("[reset] motion interrupted (estop/timeout)")
            elif cmd == "o":
                rc = move_absj(home_q7, "HOME")
                if rc != 0:
                    print("[reset] motion interrupted (estop/timeout)")
            elif cmd == "":
                continue
            else:
                print("unknown command. use: h / c / o / q")
    finally:
        try:
            robot.setMotionControlMode(xCoreSDK_python.MotionControlMode.NrtCommandMode, ec)
        except Exception:
            pass


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as e:
        print(e)
        sys.exit(1)

