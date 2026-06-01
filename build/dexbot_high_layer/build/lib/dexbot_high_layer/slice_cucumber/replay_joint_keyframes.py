"""
Replay: HOME -> controller continuous path -> keyframes.

Input file is recorded by drag_hybrid_record.py / record_joint_pose.py.
Supported schemas:
  - left_cut_hybrid_v1 (HOME + controller replayPath + keyframes)
  - left_cut_hybrid_v2 (HOME + highfreq reduced keyframes)
This script replays:
  1) MoveAbsJ to HOME
  2) (optional) replayPath(controller_path.name)  (v1 only)
  3) MoveAbsJ through keyframes to reach ready-to-cut posture

Cutting is NOT triggered here (user will invoke slice script manually).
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
                        print("[ESTOP] received 'p' -> robot.stop() + moveReset(), exiting replay")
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


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--robot-ip", default=DEFAULT_ROBOT_IP)
    p.add_argument("--local-ip", default=DEFAULT_LOCAL_IP)
    p.add_argument(
        "--robot-class",
        default="xMateErProRobot",
        choices=["xMateErProRobot", "xMateRobot", "xMateCr5Robot"],
    )
    p.add_argument("--in", dest="in_path", default="left_cut_trajectory.jason")
    p.add_argument("--speed", type=float, default=5.0, help="MoveAbsJ speed percent (0-100)，默认更慢更安全")
    p.add_argument("--timeout-s", type=float, default=120.0)
    p.add_argument("--skip-controller-path", action="store_true", help="跳过 replayPath（仅 v1 有效），仅回放 HOME+关键点")
    p.add_argument(
        "--reverse",
        action="store_true",
        help="倒放：按 keyframes 逆序回放，并最终回到 HOME（用于把刀具放回刀架）",
    )
    p.add_argument(
        "--assume-at-start",
        action="store_true",
        help="倒放时不先 MoveAbsJ 到起点关键帧（假设你已经在最后一个关键点姿态）",
    )
    p.add_argument(
        "--disable-drag",
        action="store_true",
        default=True,
        help="回放前尝试 disableDrag（防止拖动模式残留影响回放）",
    )
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args()

    with open(args.in_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    schema = data.get("schema")
    if schema not in ("left_cut_hybrid_v1", "left_cut_hybrid_v2"):
        raise RuntimeError(f"unsupported schema: {schema} (expected left_cut_hybrid_v1 or left_cut_hybrid_v2)")

    home_q = data.get("home_q")
    if not isinstance(home_q, list) or len(home_q) < 7:
        raise RuntimeError("missing/invalid home_q in json")
    home_q7 = [float(x) for x in home_q[:7]]

    path_name = None
    if schema == "left_cut_hybrid_v1":
        ctrl = data.get("controller_path", {}) or {}
        path_name = ctrl.get("name")
        if not isinstance(path_name, str) or not path_name:
            raise RuntimeError("missing controller_path.name in json")

    kfs = data.get("keyframes", [])
    if not kfs:
        raise RuntimeError("no keyframes in json")
    qs: list[list[float]] = []
    for i, item in enumerate(kfs):
        q = item.get("q")
        if not isinstance(q, list) or len(q) < 7:
            raise RuntimeError(f"bad keyframe #{i+1}: {item}")
        qs.append([float(x) for x in q[:7]])

    if schema == "left_cut_hybrid_v1":
        print(f"loaded HOME + controller path + {len(qs)} keyframes from {args.in_path}")
    else:
        print(f"loaded HOME + {len(qs)} keyframes (highfreq reduced) from {args.in_path}")

    if args.dry_run:
        print("dry-run: not connecting robot")
        return 0

    robot = connect_robot(args.robot_ip, args.local_ip, args.robot_class)
    ec: dict = {}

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

        print("soft-ESTOP: 运动开始后，随时输入 'p' 回车 -> stop+reset 并退出。")

        def move_absj(q_target: list[float], label: str) -> int:
            print(f"[replay] {label} MoveAbsJ -> {q_target}")
            cmd = xCoreSDK_python.MoveAbsJCommand(q_target, float(args.speed))
            cmd_id = xCoreSDK_python.PyString()
            robot.moveAppend([cmd], cmd_id, ec)
            if ec.get("ec", 0) != 0:
                raise RuntimeError(ec.get("message", f"moveAppend({label}) failed"))
            robot.moveStart(ec)
            if ec.get("ec", 0) != 0:
                raise RuntimeError(ec.get("message", f"moveStart({label}) failed"))
            time.sleep(0.15)
            ok = wait_robot(robot, timeout_s=args.timeout_s, allow_estop=True)
            return 0 if ok else 3

        if args.reverse:
            if schema == "left_cut_hybrid_v1" and (not args.skip_controller_path):
                print("[warn] --reverse 不支持 controller replayPath 倒放：已自动跳过 controller path。")
                args.skip_controller_path = True

            start_q = qs[-1]
            if not args.assume_at_start:
                rc = move_absj(start_q, "REV_START(last_keyframe)")
                if rc != 0:
                    return rc

            for idx, q in enumerate(reversed(qs), start=1):
                rc = move_absj(q, f"REV_KF {idx}/{len(qs)}")
                if rc != 0:
                    return rc
            rc = move_absj(home_q7, "REV_HOME")
            if rc != 0:
                return rc
            print("[done] reverse replay complete (returned to HOME)")
            return 0

        rc = move_absj(home_q7, "HOME")
        if rc != 0:
            return rc

        if schema == "left_cut_hybrid_v1" and (not args.skip_controller_path):
            assert path_name is not None
            print(f"[replay] replayPath -> {path_name!r}")
            robot.replayPath(path_name, 1, ec)
            if ec.get("ec", 0) != 0:
                raise RuntimeError(ec.get("message", "replayPath failed"))
            robot.moveStart(ec)
            if ec.get("ec", 0) != 0:
                raise RuntimeError(ec.get("message", "moveStart(replayPath) failed"))
            time.sleep(0.15)
            ok = wait_robot(robot, timeout_s=args.timeout_s, allow_estop=True)
            if not ok:
                return 3

        for idx, q in enumerate(qs, start=1):
            rc = move_absj(q, f"KF {idx}/{len(qs)}")
            if rc != 0:
                return rc

        print("[done] replay complete (ready-to-cut posture reached)")
        return 0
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

