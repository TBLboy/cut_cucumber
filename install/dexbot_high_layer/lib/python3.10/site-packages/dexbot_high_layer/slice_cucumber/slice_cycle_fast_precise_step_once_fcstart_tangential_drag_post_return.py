"""
Fast + precise continuous slicing cycles with optional step (single RT session),
with a small tangential drag during the cut segment.

本脚本用于满足你描述的循环顺序：
- cut-move-mm 与 cut-drag-x-mm 仍按原脚本在 cut 段做复合运动（X+Y 同步）
- return 段只负责回到 anchor（复合位移一起回）
- return 完成后，再执行 step（例如 step-z-mm），与 return 在时间上严格解耦

其余 RT 流程、闭环修正、watchdog、`finally` 清理与原脚本保持一致。
"""

from __future__ import annotations

import argparse
import glob
import importlib.util
import math
import os
import platform
import socket
import subprocess
import sys
import time
from datetime import timedelta
from pathlib import Path

try:
    # 包内运行（推荐）：python -m dexbot_high_layer.slice_cucumber.xxx
    from . import setup_path  # noqa: F401
except ImportError:
    # 兼容直跑脚本：python xxx.py
    import setup_path  # type: ignore # noqa: F401


DEFAULT_ROBOT_IP = os.environ.get("DEXBOT_ROBOT_IP", "192.168.2.84")
DEFAULT_LOCAL_IP = os.environ.get("DEXBOT_LOCAL_IP", "")


def _import_xcore_sdk():
    """按扩展模块路径强制加载，避免导入到 .pyi/namespace package 导致缺类。"""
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


def _drag_x_profile(
    *,
    x0: float,
    x1: float,
    t: float,
    mode: str,
    osc_amp_m: float,
    osc_cycles: int,
) -> float:
    """
    X 切向拖拽轨迹：
    - linear: 与 Y 一样做线性插补（更稳）
    - saw:    线性前进 + 小幅正弦摆动（更像“锯切/拖刀”），摆动在 t=0/1 为 0
    """
    tt = max(0.0, min(1.0, float(t)))
    if mode == "linear" or osc_amp_m <= 0.0 or osc_cycles <= 0:
        return lerp(x0, x1, tt)
    base = lerp(x0, x1, tt)
    return base + float(osc_amp_m) * math.sin(2.0 * math.pi * float(osc_cycles) * tt)


def _guess_local_ipv4_for_remote(remote_ip: str) -> str:
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect((remote_ip, 7))
        out = s.getsockname()[0]
    finally:
        s.close()
    if not out or out == "0.0.0.0":
        raise RuntimeError("无法得到有效本机 IPv4")
    return out


def _resolve_local_ip_for_rt(robot_ip: str, user_local: str) -> str:
    u = user_local.strip()
    if u:
        return u
    g = _guess_local_ipv4_for_remote(robot_ip)
    print(f"[net] --local-ip 未指定，自动探测本机源地址（供 RT/UDP）: {g}")
    return g


def _print_network_connect_help(robot_ip: str, local_ip: str) -> None:
    print("\n=== SDK「网络连接错误」排查（ping 通仍可能失败）===")
    print("- SDK 使用独立 TCP/控制通道，与 ICMP ping 无关。")
    print(f"- 控制器 IP: {robot_ip}；当前 --local-ip: {local_ip!r}")
    print("- 实时模式还需绑定 UDP：请使用与 `ip route get <控制器IP>` 中 src 一致的本机 IPv4。")
    try:
        r = subprocess.run(
            ["ip", "route", "get", robot_ip],
            capture_output=True,
            text=True,
            timeout=2,
        )
        if r.stdout.strip():
            print("- 路由:", r.stdout.strip().replace("\n", " "))
    except Exception:
        pass


def create_robot(robot_cls, robot_ip: str, local_ip: str):
    lip = local_ip.strip()
    if not lip:
        raise RuntimeError("local_ip 为空（RT/UDP 必须可绑定）")

    def _one(l: str):
        return robot_cls(robot_ip, l)

    try:
        return _one(lip)
    except Exception as e1:
        print(f"[net] 连接失败 local_ip={lip!r}: {e1}")
        try:
            g = _guess_local_ipv4_for_remote(robot_ip)
            if g != lip:
                print(f"[net] 尝试使用自动探测的本机地址: {g!r}")
                return _one(g)
        except Exception:
            pass
        _print_network_connect_help(robot_ip, lip)
        raise


def rpy_to_rot(rx: float, ry: float, rz: float) -> list[list[float]]:
    cx, sx = math.cos(rx), math.sin(rx)
    cy, sy = math.cos(ry), math.sin(ry)
    cz, sz = math.cos(rz), math.sin(rz)

    Rz = [[cz, -sz, 0.0], [sz, cz, 0.0], [0.0, 0.0, 1.0]]
    Ry = [[cy, 0.0, sy], [0.0, 1.0, 0.0], [-sy, 0.0, cy]]
    Rx = [[1.0, 0.0, 0.0], [0.0, cx, -sx], [0.0, sx, cx]]

    def mm(a: list[list[float]], b: list[list[float]]) -> list[list[float]]:
        return [
            [
                a[i][0] * b[0][j] + a[i][1] * b[1][j] + a[i][2] * b[2][j]
                for j in range(3)
            ]
            for i in range(3)
        ]

    return mm(mm(Rz, Ry), Rx)


def pose6_to_matrix16(pose6: list[float]) -> list[float]:
    x, y, z, rx, ry, rz = pose6
    R = rpy_to_rot(rx, ry, rz)
    return [
        R[0][0],
        R[0][1],
        R[0][2],
        x,
        R[1][0],
        R[1][1],
        R[1][2],
        y,
        R[2][0],
        R[2][1],
        R[2][2],
        z,
        0.0,
        0.0,
        0.0,
        1.0,
    ]


def _mat_xyz(mat16: list[float]) -> tuple[float, float, float]:
    return (float(mat16[3]), float(mat16[7]), float(mat16[11]))


def sample_tcp_pose16(robot) -> list[float] | None:
    """主线程内读取 tcpPose_m（避免后台线程与 SDK 并发导致原生崩溃）。"""
    try:
        robot.updateRobotState(timedelta(milliseconds=0))
        v = xCoreSDK_python.PyTypeVectorDouble()
        robot.getStateData(xCoreSDK_python.RtSupportedFields.tcpPose_m, v, 16)
        mat = list(v.content())
        if len(mat) == 16:
            return mat
    except Exception:
        pass
    return None


def rt_start_move_with_fcstart_fallback(rt, mode, label: str, *, robot=None) -> None:
    imp = xCoreSDK_python.RtControllerMode.cartesianImpedance
    pos = xCoreSDK_python.RtControllerMode.cartesianPosition
    try:
        rt.startMove(mode)
    except RuntimeError as e:
        msg = str(e)
        low = msg.lower()
        if mode == imp and ("fcstart" in low or "switchimpedancemode" in low):
            print(f"[rt] {label}: startMove(阻抗) 被控制器拒绝（{msg}）；自动回退到 {pos}。")
            try:
                rt.startMove(pos)
            except RuntimeError as e2:
                msg2 = str(e2)
                if robot is not None:
                    show_state(robot, f"{label}: startMove refused")
                    dump_controller_errors(robot, n=15)
                raise RuntimeError(
                    f"{label}: 阻抗与位置 startMove 均被拒绝。\n"
                    f"- impedance 错误: {msg}\n"
                    f"- position  错误: {msg2}\n"
                    "这通常意味着控制器仍处于 rtControlling/安全状态/上一次 RT 未释放，"
                    "需要执行 moveReset + 切回 Nrt/Idle 后重试。"
                ) from e2
        else:
            raise


def rt_recover_after_startmove_refused(robot, rt, *, fc_started: bool) -> None:
    if fc_started:
        try:
            ec_fc: dict = {}
            robot.forceControl().fcStop(ec_fc)
            print(f"[rt-recover] fcStop ec={ec_fc}")
        except Exception as e:
            print(f"[rt-recover] fcStop exception: {e}")
    for name, fn in (("stopMove", lambda: rt.stopMove()), ("stopLoop", lambda: rt.stopLoop())):
        try:
            fn()
        except Exception as e:
            print(f"[rt-recover] {name} exception: {e}")
    ec_idle: dict = {}
    try:
        robot.setMotionControlMode(xCoreSDK_python.MotionControlMode.Idle, ec_idle)
        print(f"[rt-recover] setMotionControlMode(Idle) ec={ec_idle}")
    except Exception as e:
        print(f"[rt-recover] Idle exception: {e}")
    ec_mr: dict = {}
    try:
        robot.moveReset(ec_mr)
        print(f"[rt-recover] moveReset ec={ec_mr}")
    except Exception as e:
        print(f"[rt-recover] moveReset exception: {e}")
    time.sleep(0.25)


def show_state(robot, tag: str) -> None:
    ec1: dict = {}
    ec2: dict = {}
    try:
        op = robot.operationState(ec1)
    except Exception as e:
        op = f"<operationState exception: {e}>"
    try:
        ps = robot.powerState(ec2)
    except Exception as e:
        ps = f"<powerState exception: {e}>"
    print(f"[{tag}] operationState={op}, powerState={ps}, op_ec={ec1}, ps_ec={ec2}")


def dump_controller_errors(robot, n: int = 10) -> None:
    try:
        log_ec: dict = {}
        logs = robot.queryControllerLog(n, {xCoreSDK_python.LogInfoLevel.error}, log_ec)
        print(f"[queryControllerLog ec] {log_ec}")
        for li in logs:
            try:
                print(
                    f"[controller error] id={li.id} ts={li.timestamp} content={li.content} repair={li.repair}"
                )
            except Exception as e:
                print(f"[controller error] <print failed: {e}> obj={li}")
    except Exception as e:
        print(f"[queryControllerLog] exception: {e}")


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--robot-ip", default=DEFAULT_ROBOT_IP)
    p.add_argument(
        "--local-ip",
        default=DEFAULT_LOCAL_IP,
        help="本机与控制器同网段 IPv4（RT/UDP 必须可绑定）。留空则自动探测",
    )
    p.add_argument(
        "--robot-class",
        default="xMateErProRobot",
        choices=["xMateErProRobot", "xMateRobot", "xMateCr5Robot"],
    )

    p.add_argument("--cycles", type=int, default=10)
    p.add_argument(
        "--between-s",
        type=float,
        default=0.0,
        help="每圈在 step 结束之后、下一圈 cut 开始之前的驻留（秒）。",
    )
    p.add_argument(
        "--return-to-step-between-s",
        type=float,
        default=0.0,
        help="每圈在 return 段(及可选 corr)完成后、step 开始前的驻留（秒）。0 表示无。",
    )
    p.add_argument("--end-hold-s", type=float, default=0.5)
    p.add_argument("--pre-poweroff-samples", type=int, default=0)
    p.add_argument("--pre-poweroff-interval-s", type=float, default=0.02)

    # Cut (base Y) + tangential drag (base X) during cut (same as original logic)
    p.add_argument("--cut-move-mm", type=float, default=60.0)
    p.add_argument(
        "--cut-drag-x-mm",
        type=float,
        default=2.0,
        help="切向拖拽：cut 段叠加在 base X 的平移（mm）。",
    )
    p.add_argument(
        "--cut-drag-mode",
        choices=["linear", "saw"],
        default="saw",
        help="cut 段 X 拖拽形状：linear=直线；saw=直线前进+小幅摆动。",
    )
    p.add_argument("--cut-drag-osc-mm", type=float, default=1.0)
    p.add_argument("--cut-drag-osc-cycles", type=int, default=2)
    p.add_argument("--cut-duration-s", type=float, default=2.0)

    # Return
    p.add_argument("--return-duration-s", type=float, default=2.0)

    # Step (mutually exclusive axis), applied to anchor per cycle
    p.add_argument("--step-x-mm", type=float, default=0.0)
    p.add_argument("--step-y-mm", type=float, default=0.0)
    p.add_argument("--step-z-mm", type=float, default=0.0)
    p.add_argument("--step-duration-s", type=float, default=1.5)
    p.add_argument("--step-z-duration-s", type=float, default=None)

    # Impedance stiffness
    p.add_argument("--kx", type=float, default=3000.0)
    p.add_argument("--ky", type=float, default=3000.0)
    p.add_argument("--kz", type=float, default=1500.0)
    p.add_argument("--krot", type=float, default=200.0)
    p.add_argument("--krx", type=float, default=None)
    p.add_argument("--kry", type=float, default=None)
    p.add_argument("--krz", type=float, default=None)
    p.add_argument("--cut-force-n", type=float, default=0.0)

    # Correction after return
    p.add_argument("--corr-enable", action="store_true")
    p.add_argument("--corr-axis", choices=["z", "xyz"], default="z")
    p.add_argument("--corr-settle-s", type=float, default=0.06)
    p.add_argument("--corr-duration-s", type=float, default=0.10)
    p.add_argument("--corr-hold-s", type=float, default=0.02)
    p.add_argument("--corr-thresh-mm", type=float, default=0.1)
    p.add_argument("--corr-max-mm", type=float, default=2.0)

    # RT mode & fcStart
    p.add_argument(
        "--rt-start-move-mode",
        choices=["cartesianImpedance", "cartesianPosition"],
        default="cartesianImpedance",
    )
    p.add_argument("--mode", choices=["i", "p"], default=None)
    p.add_argument("--fc-start-once", action="store_true")
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args()

    if args.mode is not None:
        args.rt_start_move_mode = "cartesianImpedance" if args.mode == "i" else "cartesianPosition"
    if args.cycles <= 0:
        raise ValueError("--cycles must be >= 1")
    if args.cut_duration_s <= 0 or args.return_duration_s <= 0:
        raise ValueError("cut/return duration must be > 0")
    if args.step_duration_s <= 0:
        raise ValueError("--step-duration-s must be > 0")
    if args.end_hold_s < 0:
        raise ValueError("--end-hold-s must be >= 0")
    if args.between_s < 0:
        raise ValueError("--between-s must be >= 0")
    if args.return_to_step_between_s < 0:
        raise ValueError("--return-to-step-between-s must be >= 0")
    if args.pre_poweroff_samples < 0:
        raise ValueError("--pre-poweroff-samples must be >= 0")
    if args.pre_poweroff_interval_s <= 0:
        raise ValueError("--pre-poweroff-interval-s must be > 0")
    if abs(args.cut_force_n) > 60:
        raise ValueError("--cut-force-n 超出 RT 期望力允许范围（±60N）")

    if args.krx is None:
        args.krx = args.krot
    if args.kry is None:
        args.kry = args.krot
    if args.krz is None:
        args.krz = args.krot

    eps = 1e-9
    has_x = abs(args.step_x_mm) > eps
    has_y = abs(args.step_y_mm) > eps
    has_z = abs(args.step_z_mm) > eps
    if sum(1 for h in (has_x, has_y, has_z) if h) > 1:
        raise ValueError("步进方向互斥：--step-x-mm/--step-y-mm/--step-z-mm 至多一个非零")
    has_step = has_x or has_y or has_z

    step_z_duration_s = args.step_duration_s if args.step_z_duration_s is None else args.step_z_duration_s
    step_seg_s = (step_z_duration_s if has_z else args.step_duration_s) if has_step else 0.0

    args.local_ip = _resolve_local_ip_for_rt(args.robot_ip, args.local_ip)
    robot_cls = getattr(xCoreSDK_python, args.robot_class, None)
    if robot_cls is None:
        raise RuntimeError(f"SDK 中无 robot class: {args.robot_class}")
    robot = create_robot(robot_cls, args.robot_ip, args.local_ip)

    ec: dict = {}
    anchor_pose6 = robot.posture(xCoreSDK_python.CoordinateType.flangeInBase, ec)
    if ec.get("ec", 0) != 0:
        raise RuntimeError(ec.get("message", "posture failed"))
    print("[anchor0] pose6(flangeInBase):", anchor_pose6)

    if args.dry_run:
        return 0

    rt = None
    fc_started = False

    dt = 0.001
    cut_steps = max(1, int(math.ceil(args.cut_duration_s / dt)))
    ret_steps = max(1, int(math.ceil(args.return_duration_s / dt)))
    step_steps = max(1, int(math.ceil(step_seg_s / dt))) if has_step else 0
    between_steps = max(0, int(math.ceil(max(0.0, args.between_s) / dt)))
    return_to_step_between_steps = (
        max(0, int(math.ceil(max(0.0, args.return_to_step_between_s) / dt))) if has_step else 0
    )
    end_hold_steps = max(0, int(math.ceil(max(0.0, args.end_hold_s) / dt)))

    corr_settle_steps = max(0, int(math.ceil(max(0.0, args.corr_settle_s) / dt))) if args.corr_enable else 0
    corr_steps = max(1, int(math.ceil(max(0.02, args.corr_duration_s) / dt))) if args.corr_enable else 0
    corr_hold_steps = max(0, int(math.ceil(max(0.0, args.corr_hold_s) / dt))) if args.corr_enable else 0

    steps_per_cycle = (
        cut_steps
        + ret_steps
        + corr_settle_steps
        + (corr_steps if args.corr_enable else 0)
        + corr_hold_steps
        + return_to_step_between_steps
        + step_steps
        + between_steps
    )
    total_steps_cycles = args.cycles * steps_per_cycle
    total_steps_all = total_steps_cycles + end_hold_steps

    anchor_mat0 = pose6_to_matrix16(anchor_pose6)
    anchor_xyz0 = _mat_xyz(anchor_mat0)
    base_rot = list(anchor_mat0)
    base_rot[3] = 0.0
    base_rot[7] = 0.0
    base_rot[11] = 0.0

    delta = [0.0, 0.0, 0.0]
    if has_x:
        delta[0] = args.step_x_mm / 1000.0
    elif has_y:
        delta[1] = args.step_y_mm / 1000.0
    elif has_z:
        delta[2] = args.step_z_mm / 1000.0

    last_ci_plan = int(args.cycles - 1)
    anchor_last_xyz_plan = (
        anchor_xyz0[0] + last_ci_plan * delta[0],
        anchor_xyz0[1] + last_ci_plan * delta[1],
        anchor_xyz0[2] + last_ci_plan * delta[2],
    )
    step_axis = "none"
    if has_x:
        step_axis = "base X"
    elif has_y:
        step_axis = "base Y"
    elif has_z:
        step_axis = "base Z"
    print(
        f"[plan] step_axis={step_axis}, delta_per_cycle(m)=({delta[0]:+.6f},{delta[1]:+.6f},{delta[2]:+.6f}), "
        f"cycles={args.cycles} => anchor_last=anchor0+(cycles-1)*delta"
    )
    print(f"[anchor0 xyz] (m): {anchor_xyz0}")
    print(f"[anchorN xyz] (m): {anchor_last_xyz_plan}  (N=cycles-1={last_ci_plan})")
    print(
        f"[plan] cut: dY={args.cut_move_mm:+.3f}mm, tangential dX={args.cut_drag_x_mm:+.3f}mm, "
        f"cut_duration={args.cut_duration_s:.3f}s return_duration={args.return_duration_s:.3f}s"
    )
    if has_step:
        print(
            f"[plan] return-to-step between={args.return_to_step_between_s:.3f}s, "
            f"end-of-cycle between={args.between_s:.3f}s"
        )

    corr_ready = False
    corr_cycle_i = -1
    corr_xyz = (0.0, 0.0, 0.0)

    idx = 0
    t0 = time.time()
    last_report = 0.0

    def _anchor_mat_for_cycle(ci: int) -> list[float]:
        m = list(base_rot)
        m[3] = anchor_xyz0[0] + ci * delta[0]
        m[7] = anchor_xyz0[1] + ci * delta[1]
        m[11] = anchor_xyz0[2] + ci * delta[2]
        return m

    def _cut_target_mat(anchor_i: list[float]) -> list[float]:
        m = list(anchor_i)
        m[7] = m[7] + (args.cut_move_mm / 1000.0)
        m[3] = m[3] + (args.cut_drag_x_mm / 1000.0)
        return m

    try:
        try:
            robot.stopReceiveRobotState()
        except Exception:
            pass
        # 额外清理：即使本脚本未调用 fcStart，上位机/上一次任务也可能让控制器残留在力控相关状态。
        try:
            ec_fc_cleanup: dict = {}
            robot.forceControl().fcStop(ec_fc_cleanup)
            if ec_fc_cleanup.get("ec", 0) != 0:
                print(f"[pre-cleanup] fcStop ec={ec_fc_cleanup}")
        except Exception as e:
            print(f"[pre-cleanup] fcStop exception: {e}")
        cleanup_ec: dict = {}
        try:
            robot.setMotionControlMode(xCoreSDK_python.MotionControlMode.Idle, cleanup_ec)
        except Exception:
            pass
        try:
            robot.setMotionControlMode(xCoreSDK_python.MotionControlMode.NrtCommandMode, cleanup_ec)
        except Exception:
            pass
        try:
            robot.moveReset(cleanup_ec)
        except Exception:
            pass
        if cleanup_ec:
            print(f"[pre-cleanup] ec={cleanup_ec}")

        robot.setOperateMode(xCoreSDK_python.OperateMode.automatic, ec)
        show_state(robot, "before setPowerState(True)")
        robot.setPowerState(True, ec)
        if ec.get("ec", 0) != 0:
            show_state(robot, "after setPowerState(True) failed")
            dump_controller_errors(robot)
            raise RuntimeError(ec.get("message", "setPowerState(True) failed"))

        try:
            t_wait = time.time()
            while time.time() - t_wait < 5.0:
                ps_ec: dict = {}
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
            dump_controller_errors(robot)
            raise RuntimeError(ec.get("message", "setMotionControlMode(RtCommandMode) failed"))

        fields = [xCoreSDK_python.RtSupportedFields.jointPos_m]
        if args.corr_enable or args.pre_poweroff_samples > 0:
            fields = [
                xCoreSDK_python.RtSupportedFields.tcpPose_m,
                xCoreSDK_python.RtSupportedFields.jointPos_m,
            ]
        robot.startReceiveRobotState(timedelta(milliseconds=1), fields)
        rt = robot.getRtMotionController()

        actual_start_xyz = None
        try:
            time.sleep(0.05)
            for _ in range(5):
                m0 = sample_tcp_pose16(robot)
                if m0 is not None and len(m0) == 16:
                    actual_start_xyz = _mat_xyz(m0)
                time.sleep(0.02)
        except Exception:
            pass
        if actual_start_xyz is not None:
            print(f"[actual anchor0 xyz] tcpPose_m (m): {actual_start_xyz}")

        if args.fc_start_once and args.rt_start_move_mode == "cartesianImpedance":
            ec_fc: dict = {}
            fctrl = robot.forceControl()
            fctrl.fcInit(xCoreSDK_python.FrameType.world, ec_fc)
            if ec_fc.get("ec", 0) != 0:
                raise RuntimeError(ec_fc.get("message", "fcInit failed"))
            fctrl.setControlType(1, ec_fc)
            if ec_fc.get("ec", 0) != 0:
                raise RuntimeError(ec_fc.get("message", "setControlType failed"))
            fctrl.setCartesianStiffness([args.kx, args.ky, args.kz, args.krx, args.kry, args.krz], ec_fc)
            if ec_fc.get("ec", 0) != 0:
                raise RuntimeError(ec_fc.get("message", "setCartesianStiffness(fc) failed"))
            fctrl.fcStart(ec_fc)
            if ec_fc.get("ec", 0) != 0:
                raise RuntimeError(ec_fc.get("message", "fcStart failed"))
            fc_started = True
            print("[fc] fcStart 已执行一次（后续循环不再调用 fcStart）")
            time.sleep(0.2)

        if args.rt_start_move_mode == "cartesianImpedance":
            fc_ec = {}
            identity16 = [
                1.0, 0.0, 0.0, 0.0,
                0.0, 1.0, 0.0, 0.0,
                0.0, 0.0, 1.0, 0.0,
                0.0, 0.0, 0.0, 1.0,
            ]
            rt.setFcCoor(identity16, xCoreSDK_python.FrameType.world, fc_ec)
            if fc_ec.get("ec", 0) != 0:
                raise RuntimeError(fc_ec.get("message", "setFcCoor(world) failed"))
            rt.setCartesianImpedance([args.kx, args.ky, args.kz, args.krx, args.kry, args.krz], ec)
            if ec.get("ec", 0) != 0:
                raise RuntimeError(ec.get("message", "setCartesianImpedance failed"))
            rt.setCartesianImpedanceDesiredTorque([0.0, abs(args.cut_force_n), 0.0, 0.0, 0.0, 0.0], ec)
            if ec.get("ec", 0) != 0:
                raise RuntimeError(ec.get("message", "setCartesianImpedanceDesiredTorque failed"))
        else:
            print("[rt] cartesianPosition：跳过 setFcCoor / setCartesianImpedance / setCartesianImpedanceDesiredTorque")

        def cb():
            nonlocal idx
            idx += 1
            ii = idx - 1

            if ii >= total_steps_cycles:
                last_ci = int(args.cycles - 1)
                anchor_last = _anchor_mat_for_cycle(last_ci)
                if args.corr_enable and corr_ready and corr_cycle_i == last_ci:
                    cx, cy, cz = corr_xyz
                else:
                    cx, cy, cz = (0.0, 0.0, 0.0)
                mat = list(anchor_last)
                mat[3] += cx
                mat[7] += cy
                mat[11] += cz
                cmd = xCoreSDK_python.CartesianPosition(mat)
                if ii >= total_steps_all - 1:
                    cmd.setFinished()
                return cmd

            ci = int(ii // steps_per_cycle)
            r = int(ii % steps_per_cycle)

            anchor_i = _anchor_mat_for_cycle(ci)
            cut_t = _cut_target_mat(anchor_i)
            next_anchor = _anchor_mat_for_cycle(ci + 1) if (ci + 1) < args.cycles else list(anchor_i)

            a = 0
            b_cut = a + cut_steps
            b_ret = b_cut + ret_steps
            b_settle = b_ret + corr_settle_steps
            b_corr = b_settle + (corr_steps if args.corr_enable else 0)
            b_hold = b_corr + corr_hold_steps
            b_pre_step = b_hold + return_to_step_between_steps
            b_step = b_pre_step + step_steps
            b_between = b_step + between_steps

            if r < b_cut:
                t = min(1.0, (r + 1) / cut_steps)
                mat = list(anchor_i)
                mat[3] = _drag_x_profile(
                    x0=float(anchor_i[3]),
                    x1=float(cut_t[3]),
                    t=float(t),
                    mode=str(args.cut_drag_mode),
                    osc_amp_m=float(args.cut_drag_osc_mm) / 1000.0,
                    osc_cycles=int(args.cut_drag_osc_cycles),
                )
                mat[7] = lerp(anchor_i[7], cut_t[7], t)
                mat[11] = lerp(anchor_i[11], cut_t[11], t)
            elif r < b_ret:
                j = r - b_cut + 1
                t = min(1.0, j / ret_steps)
                mat = list(cut_t)
                mat[3] = lerp(cut_t[3], anchor_i[3], t)
                mat[7] = lerp(cut_t[7], anchor_i[7], t)
                mat[11] = lerp(cut_t[11], anchor_i[11], t)
            elif args.corr_enable and r < b_settle:
                mat = list(anchor_i)
            elif args.corr_enable and r < b_corr:
                if corr_ready and corr_cycle_i == ci:
                    cx, cy, cz = corr_xyz
                else:
                    cx, cy, cz = (0.0, 0.0, 0.0)
                target = list(anchor_i)
                target[3] += cx
                target[7] += cy
                target[11] += cz
                j = r - b_settle + 1
                t = min(1.0, j / corr_steps)
                mat = list(anchor_i)
                mat[3] = lerp(anchor_i[3], target[3], t)
                mat[7] = lerp(anchor_i[7], target[7], t)
                mat[11] = lerp(anchor_i[11], target[11], t)
            elif args.corr_enable and r < b_hold:
                if corr_ready and corr_cycle_i == ci:
                    cx, cy, cz = corr_xyz
                else:
                    cx, cy, cz = (0.0, 0.0, 0.0)
                mat = list(anchor_i)
                mat[3] += cx
                mat[7] += cy
                mat[11] += cz
            elif has_step and b_hold <= r < b_pre_step:
                if args.corr_enable and corr_ready and corr_cycle_i == ci:
                    cx, cy, cz = corr_xyz
                else:
                    cx, cy, cz = (0.0, 0.0, 0.0)
                mat = list(anchor_i)
                mat[3] += cx
                mat[7] += cy
                mat[11] += cz
            elif has_step and r < b_step:
                if args.corr_enable and corr_ready and corr_cycle_i == ci:
                    cx, cy, cz = corr_xyz
                else:
                    cx, cy, cz = (0.0, 0.0, 0.0)
                start = list(anchor_i)
                start[3] += cx
                start[7] += cy
                start[11] += cz
                j = r - b_pre_step + 1
                t = min(1.0, j / step_steps) if step_steps > 0 else 1.0
                mat = list(start)
                mat[3] = lerp(start[3], next_anchor[3], t)
                mat[7] = lerp(start[7], next_anchor[7], t)
                mat[11] = lerp(start[11], next_anchor[11], t)
            elif r < b_between:
                if has_step and (ci + 1) < args.cycles:
                    mat = list(next_anchor)
                else:
                    if args.corr_enable and corr_ready and corr_cycle_i == ci:
                        cx, cy, cz = corr_xyz
                    else:
                        cx, cy, cz = (0.0, 0.0, 0.0)
                    mat = list(anchor_i)
                    mat[3] += cx
                    mat[7] += cy
                    mat[11] += cz
            else:
                mat = list(next_anchor if has_step and (ci + 1) < args.cycles else anchor_i)

            cmd = xCoreSDK_python.CartesianPosition(mat)
            if ii >= total_steps_all - 1:
                cmd.setFinished()
            return cmd

        rt.setControlLoopCar(cb, priority=0, useStateDataInLoop=False)

        rt_move_mode = (
            xCoreSDK_python.RtControllerMode.cartesianImpedance
            if args.rt_start_move_mode == "cartesianImpedance"
            else xCoreSDK_python.RtControllerMode.cartesianPosition
        )

        try:
            rec_ec = {}
            rt.reconnectNetwork(rec_ec)
        except Exception:
            pass

        print(
            f"[rt] continuous cycles={args.cycles} steps_per_cycle={steps_per_cycle} total_steps={total_steps_all} "
            f"cut={args.cut_duration_s}s return={args.return_duration_s}s "
            f"return_to_step={args.return_to_step_between_s if has_step else 0.0}s "
            f"step={step_seg_s if has_step else 0.0}s between={args.between_s}s end_hold={args.end_hold_s}s "
            f"mode={rt_move_mode} corr={'on' if args.corr_enable else 'off'}"
        )
        print(
            f"[rt] cut composite: dY={args.cut_move_mm:+.3f}mm, dX={args.cut_drag_x_mm:+.3f}mm (base frame)"
        )

        time.sleep(0.05)
        try:
            rt_start_move_with_fcstart_fallback(
                rt, rt_move_mode, label="post_return_drag", robot=robot
            )
        except RuntimeError:
            show_state(robot, "startMove failed (first attempt)")
            dump_controller_errors(robot, n=12)
            rt_recover_after_startmove_refused(robot, rt, fc_started=fc_started)
            fc_started = False
            ec_rt: dict = {}
            robot.setMotionControlMode(xCoreSDK_python.MotionControlMode.RtCommandMode, ec_rt)
            if ec_rt.get("ec", 0) != 0:
                raise RuntimeError(ec_rt.get("message", "setMotionControlMode(RtCommandMode) retry failed"))
            retry_mode = (
                xCoreSDK_python.RtControllerMode.cartesianPosition
                if rt_move_mode == xCoreSDK_python.RtControllerMode.cartesianImpedance
                else rt_move_mode
            )
            print(f"[rt] startMove 第二次尝试: {retry_mode}（已 fcStop + moveReset）")
            rt_start_move_with_fcstart_fallback(
                rt, retry_mode, label="post_return_drag(retry)", robot=robot
            )
            rt_move_mode = retry_mode

        rt.startLoop(False)

        applied_for_cycle = -1
        thresh_m = args.corr_thresh_mm / 1000.0
        max_m = args.corr_max_mm / 1000.0
        printed_pre_poweroff = False
        actual_end_xyz = None
        last_idx = idx
        last_idx_ts = time.time()

        while True:
            now = time.time()
            elapsed = now - t0
            if elapsed - last_report >= 0.5:
                print(f"[rt] idx={idx}/{total_steps_all} elapsed={elapsed:.2f}s")
                last_report = elapsed
            if idx >= total_steps_all:
                break

            if idx != last_idx:
                last_idx = idx
                last_idx_ts = now
            elif (now - last_idx_ts) >= 1.5 and idx <= 2:
                show_state(robot, "idx stalled (rt loop not progressing)")
                dump_controller_errors(robot, n=20)
                raise RuntimeError(
                    f"RT idx stalled at {idx} for {(now - last_idx_ts):.2f}s; "
                    "controller likely refused/aborted RT loop. See controller errors above."
                )

            if args.pre_poweroff_samples > 0 and not printed_pre_poweroff and idx >= total_steps_cycles:
                printed_pre_poweroff = True
                last_ci = int(args.cycles - 1)
                target = _anchor_mat_for_cycle(last_ci)
                if args.corr_enable and corr_ready and corr_cycle_i == last_ci:
                    cx, cy, cz = corr_xyz
                else:
                    cx, cy, cz = (0.0, 0.0, 0.0)
                target_xyz = (target[3] + cx, target[7] + cy, target[11] + cz)
                print(
                    f"[pre-poweroff] target_xyz={target_xyz} (m), samples={args.pre_poweroff_samples}, interval={args.pre_poweroff_interval_s}s"
                )
                for k in range(int(args.pre_poweroff_samples)):
                    meas = sample_tcp_pose16(robot)
                    if meas is None or len(meas) != 16:
                        print(f"[pre-poweroff] {k+1}/{args.pre_poweroff_samples}: <no tcpPose_m>")
                    else:
                        mx, my, mz = _mat_xyz(meas)
                        ex, ey, ez = (target_xyz[0] - mx, target_xyz[1] - my, target_xyz[2] - mz)
                        print(
                            f"[pre-poweroff] {k+1}/{args.pre_poweroff_samples}: "
                            f"meas=({mx:.6f},{my:.6f},{mz:.6f}) "
                            f"err(mm)=({ex*1000.0:+.3f},{ey*1000.0:+.3f},{ez*1000.0:+.3f})"
                        )
                    time.sleep(float(args.pre_poweroff_interval_s))

            if args.corr_enable and idx < total_steps_cycles:
                ii = max(0, idx - 1)
                ci = int(ii // steps_per_cycle)
                r = int(ii % steps_per_cycle)
                settle_start = cut_steps + ret_steps
                settle_end = settle_start + corr_settle_steps
                if corr_settle_steps > 0 and settle_start <= r < settle_end and ci != applied_for_cycle:
                    if r >= max(settle_start, settle_end - int(0.02 / dt)):
                        desired_anchor = _anchor_mat_for_cycle(ci)
                        dx_d, dy_d, dz_d = _mat_xyz(desired_anchor)
                        meas = sample_tcp_pose16(robot)
                        if meas is not None and len(meas) == 16:
                            mx, my, mz = _mat_xyz(meas)
                            ex, ey, ez = (dx_d - mx, dy_d - my, dz_d - mz)
                            if args.corr_axis == "z":
                                ex, ey = (0.0, 0.0)
                            err_norm = max(abs(ex), abs(ey), abs(ez))
                            if err_norm >= thresh_m:
                                cx = max(-max_m, min(max_m, ex))
                                cy = max(-max_m, min(max_m, ey))
                                cz = max(-max_m, min(max_m, ez))
                                corr_xyz = (cx, cy, cz)
                            else:
                                corr_xyz = (0.0, 0.0, 0.0)
                            corr_cycle_i = ci
                            corr_ready = True
                        else:
                            corr_xyz = (0.0, 0.0, 0.0)
                            corr_cycle_i = ci
                            corr_ready = True
                        applied_for_cycle = ci

            if elapsed > (
                args.cycles
                * (
                    args.cut_duration_s
                    + args.return_duration_s
                    + (args.return_to_step_between_s if has_step else 0.0)
                    + (step_seg_s if has_step else 0.0)
                    + args.between_s
                    + args.corr_settle_s
                    + args.corr_duration_s
                    + args.corr_hold_s
                )
                + args.end_hold_s
                + 20.0
            ):
                raise RuntimeError("RT loop 超时：回调未按预期完成")
            time.sleep(0.01)

        try:
            time.sleep(0.05)
            for _ in range(5):
                m1 = sample_tcp_pose16(robot)
                if m1 is not None and len(m1) == 16:
                    actual_end_xyz = _mat_xyz(m1)
                time.sleep(0.02)
        except Exception:
            pass
        if actual_end_xyz is not None:
            last_ci = int(args.cycles - 1)
            anchor_last = _anchor_mat_for_cycle(last_ci)
            if args.corr_enable and corr_ready and corr_cycle_i == last_ci:
                cx, cy, cz = corr_xyz
            else:
                cx, cy, cz = (0.0, 0.0, 0.0)
            planned_end_xyz = (anchor_last[3] + cx, anchor_last[7] + cy, anchor_last[11] + cz)
            ex, ey, ez = (
                planned_end_xyz[0] - actual_end_xyz[0],
                planned_end_xyz[1] - actual_end_xyz[1],
                planned_end_xyz[2] - actual_end_xyz[2],
            )
            print(f"[actual anchorN xyz] tcpPose_m (m): {actual_end_xyz}")
            print(f"[planned end_hold target xyz] (m): {planned_end_xyz}")
            print(f"[end_hold tracking err] (mm): ({ex*1000.0:+.3f},{ey*1000.0:+.3f},{ez*1000.0:+.3f})")

        print("done.")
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
        if fc_started:
            try:
                ec_fc = {}
                robot.forceControl().fcStop(ec_fc)
                if ec_fc.get("ec", 0) != 0:
                    print(f"[fc] fcStop ec={ec_fc}")
            except Exception as e:
                print(f"[fc] fcStop exception: {e}")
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

