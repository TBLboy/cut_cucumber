"""
Direct RT step shell (single-axis translation) — no cutting loop.

交互命令尽量简化（单位 mm）：
  x <mm>   y <mm>   z <mm>
  dur <sec>         设置单步时长
  pose              打印当前 pose6 (flangeInBase)
  q                 退出

说明：
  - 本脚本会进入 RtCommandMode，并通过 1ms RT 回调发送笛卡尔位置命令。
  - 只做“单步平移”，不包含切割循环逻辑。
"""

from __future__ import annotations

import argparse
import math
import time
from datetime import timedelta

from . import setup_path  # noqa: F401
from .sdk_support import (
    DEFAULT_ROBOT_IP,
    create_robot,
    print_network_connect_help,
    resolve_local_ip_for_rt,
    xCoreSDK_python,
)


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def rpy_to_rot(rx: float, ry: float, rz: float) -> list[list[float]]:
    cx, sx = math.cos(rx), math.sin(rx)
    cy, sy = math.cos(ry), math.sin(ry)
    cz, sz = math.cos(rz), math.sin(rz)

    rz_m = [[cz, -sz, 0.0], [sz, cz, 0.0], [0.0, 0.0, 1.0]]
    ry_m = [[cy, 0.0, sy], [0.0, 1.0, 0.0], [-sy, 0.0, cy]]
    rx_m = [[1.0, 0.0, 0.0], [0.0, cx, -sx], [0.0, sx, cx]]

    def mm(a: list[list[float]], b: list[list[float]]) -> list[list[float]]:
        return [
            [a[i][0] * b[0][j] + a[i][1] * b[1][j] + a[i][2] * b[2][j] for j in range(3)]
            for i in range(3)
        ]

    return mm(mm(rz_m, ry_m), rx_m)


def pose6_to_matrix16(pose6: list[float]) -> list[float]:
    x, y, z, rx, ry, rz = [float(v) for v in pose6[:6]]
    rot = rpy_to_rot(rx, ry, rz)
    return [
        rot[0][0], rot[0][1], rot[0][2], x,
        rot[1][0], rot[1][1], rot[1][2], y,
        rot[2][0], rot[2][1], rot[2][2], z,
        0.0, 0.0, 0.0, 1.0,
    ]


def rt_start_move_with_fcstart_fallback(rt, mode, label: str) -> None:
    imp = xCoreSDK_python.RtControllerMode.cartesianImpedance
    pos = xCoreSDK_python.RtControllerMode.cartesianPosition
    try:
        rt.startMove(mode)
    except RuntimeError as e:
        msg = str(e)
        if ("FcStart" in msg or "fcstart" in msg.lower()) and mode == imp:
            print(f"[seg] {label}: startMove(阻抗) 被 FcStart 拒绝；自动改用 {pos}。")
            rt.startMove(pos)
        else:
            raise


def run_cartesian_segment(rt, *, start_mat: list[float], target_mat: list[float], duration_s: float, mode, label: str) -> None:
    idx = 0
    t0 = time.time()

    def cb():
        nonlocal idx
        idx += 1
        t = min(1.0, (time.time() - t0) / max(1e-3, float(duration_s)))
        mat = list(start_mat)
        mat[3] = lerp(start_mat[3], target_mat[3], t)
        mat[7] = lerp(start_mat[7], target_mat[7], t)
        mat[11] = lerp(start_mat[11], target_mat[11], t)
        cmd = xCoreSDK_python.CartesianPosition(mat)
        if t >= 1.0:
            cmd.setFinished()
        return cmd

    try:
        rt.stopMove()
    except Exception:
        pass
    try:
        rt.stopLoop()
    except Exception:
        pass

    try:
        rec_ec = {}
        rt.reconnectNetwork(rec_ec)
        if rec_ec.get("ec", 0) != 0:
            print(f"[seg] {label}: reconnectNetwork ec={rec_ec}")
    except Exception:
        pass

    rt.setControlLoopCar(cb, priority=0, useStateDataInLoop=False)
    print(f"[seg] {label}: startMove={mode}, duration={duration_s}s")
    time.sleep(0.05)
    rt_start_move_with_fcstart_fallback(rt, mode, label)
    rt.startLoop(False)

    while True:
        if (time.time() - t0) >= float(duration_s):
            break
        if time.time() - t0 > float(duration_s) + 8.0:
            raise RuntimeError(f"segment timeout: {label}")
        time.sleep(0.01)

    try:
        rt.stopMove()
    except Exception:
        pass
    try:
        rt.stopLoop()
    except Exception:
        pass


def show_state(robot, tag: str) -> None:
    st_ec = {}
    ps_ec = {}
    try:
        op = robot.operationState(st_ec)
    except Exception as e:
        op = f"<operationState exception: {e}>"
    try:
        ps = robot.powerState(ps_ec)
    except Exception as e:
        ps = f"<powerState exception: {e}>"
    print(f"[{tag}] operationState={op}, powerState={ps}, op_ec={st_ec}, ps_ec={ps_ec}")


def dump_controller_errors(robot) -> None:
    try:
        log_ec = {}
        logs = robot.queryControllerLog(10, {xCoreSDK_python.LogInfoLevel.error}, log_ec)
        print(f"[queryControllerLog ec] {log_ec}")
        for li in logs:
            try:
                print(f"[controller error] id={li.id} ts={li.timestamp} content={li.content} repair={li.repair}")
            except Exception as e2:
                print(f"[controller error] <print failed: {e2}> obj={li}")
    except Exception as e:
        print(f"[queryControllerLog] exception: {e}")


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--robot-ip", default=DEFAULT_ROBOT_IP)
    p.add_argument("--local-ip", default="", help="本机与控制器同网段 IPv4；留空自动探测")
    p.add_argument(
        "--robot-class",
        default="xMateErProRobot",
        choices=["xMateErProRobot", "xMateRobot", "xMateCr5Robot"],
    )
    p.add_argument("--duration-s", type=float, default=1.5, help="单步时长（秒）")
    p.add_argument(
        "--multi",
        action="store_true",
        help="允许在同一次会话中连续执行多次 x/y/z 步进；默认执行一次后自动下电并退出",
    )
    p.add_argument(
        "--rt-start-move-mode",
        choices=["cartesianPosition", "cartesianImpedance"],
        default="cartesianPosition",
    )
    p.add_argument(
        "--enable-impedance-settings",
        action="store_true",
        help="仅在 rt-start-move-mode=cartesianImpedance 时生效：设置笛卡尔刚度与期望力（默认关闭）",
    )
    p.add_argument("--kx", type=float, default=3000.0, help="阻抗刚度 kx（enable 时）")
    p.add_argument("--ky", type=float, default=3000.0, help="阻抗刚度 ky（enable 时）")
    p.add_argument("--kz", type=float, default=1500.0, help="阻抗刚度 kz（enable 时）")
    p.add_argument("--force-n", type=float, default=0.0, help="期望力 magnitude（enable 时，仍设在 +Y）")
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args()

    robot_cls = getattr(xCoreSDK_python, args.robot_class, None)
    if robot_cls is None:
        raise RuntimeError(f"SDK 中无 robot class: {args.robot_class}")
    args.local_ip = resolve_local_ip_for_rt(args.robot_ip, args.local_ip)
    robot = create_robot(robot_cls, args.robot_ip, args.local_ip)
    ec: dict = {}

    pose0 = robot.posture(xCoreSDK_python.CoordinateType.flangeInBase, ec)
    if ec.get("ec", 0) != 0:
        raise RuntimeError(ec.get("message", "posture failed"))
    print("connected. current_pose6:", pose0)

    if args.dry_run:
        print("dry-run: not entering RT")
        return 0

    rt = None
    try:
        robot.setOperateMode(xCoreSDK_python.OperateMode.automatic, ec)
        if ec.get("ec", 0) != 0:
            raise RuntimeError(ec.get("message", "setOperateMode(automatic) failed"))

        show_state(robot, "before setPowerState(True)")
        robot.setPowerState(True, ec)
        if ec.get("ec", 0) != 0:
            show_state(robot, "after setPowerState(True) failed")
            print(f"[setPowerState(True) ec] {ec}")
            dump_controller_errors(robot)
            raise RuntimeError(ec.get("message", "setPowerState(True) failed"))

        try:
            t0 = time.time()
            while time.time() - t0 < 5.0:
                ps_ec = {}
                ps = robot.powerState(ps_ec)
                if ps_ec.get("ec", 0) == 0 and bool(ps) is True:
                    break
                time.sleep(0.05)
        except Exception:
            pass

        robot.setRtNetworkTolerance(20, ec)
        show_state(robot, "before setMotionControlMode(RtCommandMode)")
        robot.setMotionControlMode(xCoreSDK_python.MotionControlMode.RtCommandMode, ec)
        if ec.get("ec", 0) != 0:
            show_state(robot, "after setMotionControlMode(RtCommandMode) failed")
            print(f"[setMotionControlMode(RtCommandMode) ec] {ec}")
            dump_controller_errors(robot)
            raise RuntimeError(ec.get("message", "setMotionControlMode(RtCommandMode) failed"))

        robot.startReceiveRobotState(
            timedelta(milliseconds=1), [xCoreSDK_python.RtSupportedFields.jointPos_m]
        )
        rt = robot.getRtMotionController()

        identity16 = [
            1.0, 0.0, 0.0, 0.0,
            0.0, 1.0, 0.0, 0.0,
            0.0, 0.0, 1.0, 0.0,
            0.0, 0.0, 0.0, 1.0,
        ]
        fc_ec = {}
        rt.setFcCoor(identity16, xCoreSDK_python.FrameType.world, fc_ec)
        if args.rt_start_move_mode == "cartesianImpedance" and args.enable_impedance_settings:
            rt.setCartesianImpedance([args.kx, args.ky, args.kz, 200.0, 200.0, 200.0], ec)
            rt.setCartesianImpedanceDesiredTorque([0.0, abs(args.force_n), 0.0, 0.0, 0.0, 0.0], ec)

        rt_move_mode = (
            xCoreSDK_python.RtControllerMode.cartesianImpedance
            if args.rt_start_move_mode == "cartesianImpedance"
            else xCoreSDK_python.RtControllerMode.cartesianPosition
        )

        dur_s = float(args.duration_s)
        print("\n=== direct step shell (mm) ===")
        print("input: x <mm> | y <mm> | z <mm> | dur <sec> | pose | q")
        while True:
            try:
                line = input("> ").strip().lower()
            except KeyboardInterrupt:
                line = "q"
            if not line:
                continue
            if line in ("q", "quit", "exit"):
                return 0
            if line == "pose":
                pose6 = robot.posture(xCoreSDK_python.CoordinateType.flangeInBase, ec)
                print("pose6:", pose6, "ec:", ec)
                continue
            if line.startswith("dur "):
                try:
                    dur_s = max(0.2, float(line.split()[1]))
                    print(f"[ok] duration_s={dur_s}")
                except Exception:
                    print("[err] usage: dur <sec>")
                continue

            parts = line.split()
            if len(parts) == 2 and parts[0] in ("x", "y", "z"):
                axis = parts[0]
                try:
                    mm = float(parts[1])
                except Exception:
                    print("[err] mm must be a number")
                    continue
                pose6 = robot.posture(xCoreSDK_python.CoordinateType.flangeInBase, ec)
                if ec.get("ec", 0) != 0:
                    print("[err] posture failed:", ec)
                    continue
                target = list(pose6)
                if axis == "x":
                    target[0] += mm / 1000.0
                elif axis == "y":
                    target[1] += mm / 1000.0
                else:
                    target[2] += mm / 1000.0
                run_cartesian_segment(
                    rt,
                    start_mat=pose6_to_matrix16(pose6),
                    target_mat=pose6_to_matrix16(target),
                    duration_s=dur_s,
                    mode=rt_move_mode,
                    label=f"{axis} {mm}mm",
                )
                if not args.multi:
                    print("[done] one-shot step finished, powering off.")
                    return 0
                continue

            print("[err] unknown. use: x/y/z <mm>, dur <sec>, pose, q")
    finally:
        try:
            robot.stopReceiveRobotState()
        except Exception:
            pass
        if rt is not None:
            try:
                rt.stopMove()
            except Exception:
                pass
            try:
                rt.stopLoop()
            except Exception:
                pass
        try:
            robot.setMotionControlMode(xCoreSDK_python.MotionControlMode.NrtCommandMode, ec)
        except Exception:
            pass
        try:
            robot.setPowerState(False, ec)
        except Exception:
            pass


if __name__ == "__main__":
    raise SystemExit(main())

