"""
RT demo: move robot only along base Z axis (one-way).

用途：
- 只做基坐标系 Z 方向运动，不叠加 X/Y/姿态变化。
- 默认执行单程：anchor_z -> anchor_z + move_z_mm，然后在目标点保持。

运行示例：
python3.10 demo_move_base_z_only.py \
  --robot-ip 192.168.2.84 \
  --local-ip 192.168.2.100 \
  --move-z-mm -20 \
  --move-duration-s 2.0 \
  --end-hold-s 0.5 \
  --mode p
"""

from __future__ import annotations

import argparse
import glob
import importlib.util
import math
import platform
import sys
import time
from datetime import timedelta
from pathlib import Path

import setup_path


def _import_xcore_sdk():
    here = Path(__file__).resolve()
    rel = here.parent.parent / "Release"
    sysname = platform.system()
    if sysname == "Linux":
        patt = str(rel / "linux" / "xCoreSDK_python*.so")
    elif sysname == "Windows":
        patt = str(rel / "windows" / "xCoreSDK_python*.pyd")
    else:
        raise ImportError("Unsupported operating system")

    cands = sorted(glob.glob(patt))
    if not cands:
        raise ImportError(f"找不到 xCoreSDK_python 扩展模块: glob={patt}")
    so_path = cands[0]

    if "cpython-310" in so_path and not (
        sys.version_info.major == 3 and sys.version_info.minor == 10
    ):
        raise ImportError(
            "检测到 SDK 扩展为 CPython 3.10（文件名包含 cpython-310），但当前解释器为 "
            f"{sys.version_info.major}.{sys.version_info.minor}。请改用 python3.10 运行。"
        )

    spec = importlib.util.spec_from_file_location("xCoreSDK_python", so_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"无法加载扩展模块 spec: {so_path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)  # type: ignore[attr-defined]
    return mod


xCoreSDK_python = _import_xcore_sdk()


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
            [
                a[i][0] * b[0][j] + a[i][1] * b[1][j] + a[i][2] * b[2][j]
                for j in range(3)
            ]
            for i in range(3)
        ]

    return mm(mm(rz_m, ry_m), rx_m)


def pose6_to_matrix16(pose6: list[float]) -> list[float]:
    x, y, z, rx, ry, rz = pose6
    r = rpy_to_rot(rx, ry, rz)
    return [
        r[0][0],
        r[0][1],
        r[0][2],
        x,
        r[1][0],
        r[1][1],
        r[1][2],
        y,
        r[2][0],
        r[2][1],
        r[2][2],
        z,
        0.0,
        0.0,
        0.0,
        1.0,
    ]


def main() -> int:
    p = argparse.ArgumentParser(description="Only move along base Z axis in RT mode.")
    p.add_argument("--robot-ip", default="192.168.2.84")
    p.add_argument("--local-ip", default="192.168.2.100")
    p.add_argument(
        "--robot-class",
        default="xMateErProRobot",
        choices=["xMateErProRobot", "xMateRobot", "xMateCr5Robot"],
    )
    p.add_argument("--move-z-mm", type=float, default=-20.0, help="沿 base Z 位移（mm）")
    p.add_argument("--move-duration-s", type=float, default=2.0, help="单程运动时长（秒）")
    p.add_argument("--end-hold-s", type=float, default=0.5, help="到达目标后保持时长（秒）")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument(
        "--mode",
        choices=["i", "p"],
        default="p",
        help="i=cartesianImpedance, p=cartesianPosition",
    )
    p.add_argument("--kx", type=float, default=3000.0)
    p.add_argument("--ky", type=float, default=3000.0)
    p.add_argument("--kz", type=float, default=3000.0)
    p.add_argument("--krx", type=float, default=300.0)
    p.add_argument("--kry", type=float, default=300.0)
    p.add_argument("--krz", type=float, default=300.0)
    args = p.parse_args()

    if args.move_duration_s <= 0:
        raise ValueError("--move-duration-s must be > 0")
    if args.end_hold_s < 0:
        raise ValueError("--end-hold-s must be >= 0")

    ec: dict = {}
    robot_cls = getattr(xCoreSDK_python, args.robot_class, None)
    if robot_cls is None:
        raise RuntimeError(f"SDK 中无 robot class: {args.robot_class}")
    robot = robot_cls(args.robot_ip, args.local_ip)

    anchor_pose6 = robot.posture(xCoreSDK_python.CoordinateType.flangeInBase, ec)
    if ec.get("ec", 0) != 0:
        raise RuntimeError(ec.get("message", "posture(flangeInBase) failed"))
    anchor_mat = pose6_to_matrix16(anchor_pose6)
    target_mat = list(anchor_mat)
    target_mat[11] = anchor_mat[11] + args.move_z_mm / 1000.0

    print(f"[anchor] xyz(m)=({anchor_mat[3]:+.6f}, {anchor_mat[7]:+.6f}, {anchor_mat[11]:+.6f})")
    print(f"[target] xyz(m)=({target_mat[3]:+.6f}, {target_mat[7]:+.6f}, {target_mat[11]:+.6f})")
    print(f"[plan] only base Z move: {args.move_z_mm:+.3f} mm")

    if args.dry_run:
        print("dry-run: skip power/rt loop")
        return 0

    rt = None
    try:
        robot.setOperateMode(xCoreSDK_python.OperateMode.automatic, ec)
        robot.setPowerState(True, ec)
        if ec.get("ec", 0) != 0:
            raise RuntimeError(ec.get("message", "setPowerState(True) failed"))

        robot.setRtNetworkTolerance(20, ec)
        robot.setMotionControlMode(xCoreSDK_python.MotionControlMode.RtCommandMode, ec)
        if ec.get("ec", 0) != 0:
            raise RuntimeError(ec.get("message", "setMotionControlMode(RtCommandMode) failed"))

        robot.startReceiveRobotState(
            timedelta(milliseconds=1), [xCoreSDK_python.RtSupportedFields.jointPos_m]
        )
        rt = robot.getRtMotionController()

        if args.mode == "i":
            rt.setCartesianImpedance(
                [args.kx, args.ky, args.kz, args.krx, args.kry, args.krz], ec
            )
            if ec.get("ec", 0) != 0:
                raise RuntimeError(ec.get("message", "setCartesianImpedance failed"))

        dt = 0.001
        move_steps = max(1, int(math.ceil(args.move_duration_s / dt)))
        hold_steps = max(0, int(math.ceil(args.end_hold_s / dt)))
        total_steps = move_steps + hold_steps
        idx = 0
        t0 = time.time()

        def cb():
            nonlocal idx
            idx += 1
            i = idx - 1

            if i < move_steps:
                t = min(1.0, (i + 1) / move_steps)
                z = lerp(anchor_mat[11], target_mat[11], t)
            else:
                z = target_mat[11]

            mat = list(anchor_mat)
            mat[11] = z  # 只改基座 Z，X/Y/姿态保持 anchor 不变
            cmd = xCoreSDK_python.CartesianPosition(mat)
            if i >= total_steps - 1:
                cmd.setFinished()
            return cmd

        rt.setControlLoopCar(cb, priority=0, useStateDataInLoop=False)
        rt_mode = (
            xCoreSDK_python.RtControllerMode.cartesianImpedance
            if args.mode == "i"
            else xCoreSDK_python.RtControllerMode.cartesianPosition
        )
        print(f"[rt] startMove mode={args.mode} total_steps={total_steps}")
        rt.startMove(rt_mode)
        rt.startLoop(False)

        last = 0.0
        timeout_s = args.move_duration_s + args.end_hold_s + 3.0
        while True:
            elapsed = time.time() - t0
            if elapsed - last >= 0.5:
                print(f"[rt] running idx={idx}/{total_steps}, elapsed={elapsed:.2f}s")
                last = elapsed
            if idx >= total_steps:
                break
            if elapsed > timeout_s:
                raise RuntimeError("RT demo timeout")
            time.sleep(0.01)

        print("[rt] done")
        return 0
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

