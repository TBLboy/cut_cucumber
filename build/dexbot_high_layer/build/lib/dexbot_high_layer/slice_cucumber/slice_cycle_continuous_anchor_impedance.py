"""
连续 RT 切片循环（global anchor + 可选闭环修正）。

迁移自外部 SDK example，并适配当前仓库：
- 作为独立命令行入口运行，不挂到现有 controller node。
- 直接复用当前工作区可用的 xCoreSDK_python 导入逻辑。
- 默认走单次连续 RT 会话（startMove/startLoop 一次），每圈：
  anchor_i -> cut_target_i -> anchor_i -> (optional correction) -> anchor_{i+1}
"""

from __future__ import annotations

import argparse
import math
import threading
import time
from dataclasses import dataclass
from datetime import timedelta
from typing import Optional

from .sdk_support import (
    DEFAULT_LOCAL_IP,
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
    x, y, z, rx, ry, rz = pose6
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
            print(f"[rt] {label}: startMove(阻抗) 被 FcStart 拒绝；自动回退到 {pos}。")
            rt.startMove(pos)
        else:
            raise


def _mat_xyz(mat16: list[float]) -> tuple[float, float, float]:
    return float(mat16[3]), float(mat16[7]), float(mat16[11])


@dataclass
class SharedRtInfo:
    idx: int = 0
    cycle_i: int = 0
    phase: str = "init"
    phase_step: int = 0
    anchor_xyz: tuple[float, float, float] = (0.0, 0.0, 0.0)


@dataclass
class SharedState:
    tcp_mat16: Optional[list[float]] = None
    last_update_s: float = 0.0
    running: bool = True


@dataclass
class SharedCorrection:
    corr_xyz: tuple[float, float, float] = (0.0, 0.0, 0.0)
    corr_cycle_i: int = -1
    corr_ready: bool = False


def _start_state_reader(robot, fields: list, st: SharedState):
    robot.startReceiveRobotState(timedelta(milliseconds=1), fields)
    try:
        while robot.updateRobotState(timedelta(milliseconds=0)):
            pass
    except Exception:
        pass

    tcp_field = xCoreSDK_python.RtSupportedFields.tcpPose_m

    def _loop():
        while st.running:
            try:
                robot.updateRobotState(timedelta(milliseconds=0))
                v = xCoreSDK_python.PyTypeVectorDouble()
                robot.getStateData(tcp_field, v, 16)
                mat = list(v.content())
                if len(mat) == 16:
                    st.tcp_mat16 = mat
                    st.last_update_s = time.time()
            except Exception:
                pass
            time.sleep(0.01)

    th = threading.Thread(target=_loop, daemon=True)
    th.start()
    return th


def build_arg_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser()
    p.add_argument("--robot-ip", default=DEFAULT_ROBOT_IP)
    p.add_argument("--local-ip", default=DEFAULT_LOCAL_IP, help="本机与控制器同网段的 IPv4；留空则自动探测")
    p.add_argument(
        "--robot-class",
        default="xMateErProRobot",
        choices=["xMateErProRobot", "xMateRobot", "xMateCr5Robot"],
    )
    p.add_argument("--cycles", type=int, default=3)
    p.add_argument("--between-s", type=float, default=0.2, help="每圈结束的停顿（秒）")

    p.add_argument("--cut-move-mm", type=float, default=55.0)
    p.add_argument("--cut-duration-s", type=float, default=10.0)
    p.add_argument("--cut-force-n", type=float, default=0.0)
    p.add_argument("--cut-kx", type=float, default=3000.0)
    p.add_argument("--cut-ky", type=float, default=3000.0)
    p.add_argument("--cut-kz", type=float, default=1500.0)
    p.add_argument("--krot", type=float, default=200.0)
    p.add_argument("--return-duration-s", type=float, default=2.0, help="回程段时长（秒）")

    p.add_argument("--step-x-mm", type=float, default=0.0)
    p.add_argument("--step-y-mm", type=float, default=0.0)
    p.add_argument("--step-z-mm", type=float, default=0.0)
    p.add_argument("--step-duration-s", type=float, default=1.5)
    p.add_argument("--step-z-duration-s", type=float, default=None)

    p.add_argument("--fc-start-once", action="store_true", help="进入轨迹前执行一次 fcStart（默认不执行）")

    p.add_argument("--corr-enable", action="store_true", help="启用回程到 anchor_i 后的阈值检测 + 二次小修正")
    p.add_argument("--corr-axis", choices=["z", "xyz"], default="z")
    p.add_argument("--corr-settle-s", type=float, default=0.2)
    p.add_argument("--corr-duration-s", type=float, default=0.5)
    p.add_argument("--corr-hold-s", type=float, default=0.1)
    p.add_argument("--corr-thresh-mm", type=float, default=0.5)
    p.add_argument("--corr-max-mm", type=float, default=2.0)

    p.add_argument(
        "--rt-start-move-mode",
        choices=["cartesianImpedance", "cartesianPosition"],
        default="cartesianImpedance",
    )
    p.add_argument("--dry-run", action="store_true")
    return p


def main() -> int:
    args = build_arg_parser().parse_args()

    if args.cycles <= 0:
        raise ValueError("--cycles must be >= 1")
    if args.cut_duration_s <= 0:
        raise ValueError("--cut-duration-s must be > 0")

    step_z_duration_s = args.step_duration_s if args.step_z_duration_s is None else args.step_z_duration_s
    eps = 1e-9
    has_x = abs(args.step_x_mm) > eps
    has_y = abs(args.step_y_mm) > eps
    has_z = abs(args.step_z_mm) > eps
    if sum(1 for h in (has_x, has_y, has_z) if h) > 1:
        raise ValueError("步进方向互斥：--step-x-mm / --step-y-mm / --step-z-mm 至多只能有一个非零")

    delta = [0.0, 0.0, 0.0]
    if has_x:
        delta[0] = args.step_x_mm / 1000.0
    elif has_y:
        delta[1] = args.step_y_mm / 1000.0
    elif has_z:
        delta[2] = args.step_z_mm / 1000.0

    args.local_ip = resolve_local_ip_for_rt(args.robot_ip, args.local_ip)
    robot_cls = getattr(xCoreSDK_python, args.robot_class, None)
    if robot_cls is None:
        raise RuntimeError(f"SDK 中无 robot class: {args.robot_class}")
    robot = create_robot(robot_cls, args.robot_ip, args.local_ip)

    ec: dict = {}
    anchor_pose6 = robot.posture(xCoreSDK_python.CoordinateType.flangeInBase, ec)
    if ec.get("ec", 0) != 0:
        raise RuntimeError(ec.get("message", "posture failed"))
    print("[anchor] anchor_pose6 (before first cut):", anchor_pose6)

    if args.dry_run:
        print("dry-run: not entering RT")
        return 0

    rt = None
    fc_started = False
    shared_info = SharedRtInfo()
    shared_state = SharedState()
    shared_corr = SharedCorrection()

    dt = 0.001
    cut_steps = max(1, int(math.ceil(args.cut_duration_s / dt)))
    if args.return_duration_s <= 0:
        raise ValueError("--return-duration-s must be > 0")
    return_duration_s = float(args.return_duration_s)
    ret_steps = max(1, int(math.ceil(return_duration_s / dt)))

    has_step = has_x or has_y or has_z
    step_seg_s = (step_z_duration_s if has_z else args.step_duration_s) if has_step else 0.0
    step_steps = max(1, int(math.ceil(step_seg_s / dt))) if has_step else 0
    between_steps = max(0, int(math.ceil(args.between_s / dt))) if args.between_s > 1e-9 else 0

    corr_settle_steps = max(0, int(math.ceil(max(0.0, args.corr_settle_s) / dt))) if args.corr_enable else 0
    corr_steps = max(1, int(math.ceil(max(0.05, args.corr_duration_s) / dt))) if args.corr_enable else 0
    corr_hold_steps = max(0, int(math.ceil(max(0.0, args.corr_hold_s) / dt))) if args.corr_enable else 0

    steps_per_cycle = cut_steps + ret_steps + corr_settle_steps + (corr_steps if args.corr_enable else 0) + corr_hold_steps + step_steps + between_steps
    total_steps = args.cycles * steps_per_cycle

    anchor_mat0 = pose6_to_matrix16(anchor_pose6)
    anchor_xyz0 = _mat_xyz(anchor_mat0)
    base_rot = list(anchor_mat0)
    base_rot[3] = 0.0
    base_rot[7] = 0.0
    base_rot[11] = 0.0

    def _anchor_mat_for_cycle(ci: int) -> list[float]:
        mat = list(base_rot)
        mat[3] = anchor_xyz0[0] + ci * delta[0]
        mat[7] = anchor_xyz0[1] + ci * delta[1]
        mat[11] = anchor_xyz0[2] + ci * delta[2]
        return mat

    def _cut_target_mat(anchor_mat: list[float]) -> list[float]:
        m = list(anchor_mat)
        m[7] = m[7] + (args.cut_move_mm / 1000.0)
        return m

    state_thread = _start_state_reader(
        robot,
        [xCoreSDK_python.RtSupportedFields.tcpPose_m, xCoreSDK_python.RtSupportedFields.jointPos_m],
        shared_state,
    )

    try:
        robot.setOperateMode(xCoreSDK_python.OperateMode.automatic, ec)
        robot.setPowerState(True, ec)
        if ec.get("ec", 0) != 0:
            raise RuntimeError(ec.get("message", "setPowerState(True) failed"))

        robot.setRtNetworkTolerance(20, ec)
        robot.setMotionControlMode(xCoreSDK_python.MotionControlMode.RtCommandMode, ec)
        if ec.get("ec", 0) != 0:
            raise RuntimeError(ec.get("message", "setMotionControlMode(RtCommandMode) failed"))

        rt = robot.getRtMotionController()

        if args.fc_start_once and args.rt_start_move_mode == "cartesianImpedance":
            ec_fc: dict = {}
            fctrl = robot.forceControl()
            fctrl.fcInit(xCoreSDK_python.FrameType.world, ec_fc)
            if ec_fc.get("ec", 0) != 0:
                raise RuntimeError(ec_fc.get("message", "fcInit failed"))
            fctrl.setControlType(1, ec_fc)
            if ec_fc.get("ec", 0) != 0:
                raise RuntimeError(ec_fc.get("message", "setControlType failed"))
            fctrl.setCartesianStiffness(
                [args.cut_kx, args.cut_ky, args.cut_kz, args.krot, args.krot, args.krot],
                ec_fc,
            )
            if ec_fc.get("ec", 0) != 0:
                raise RuntimeError(ec_fc.get("message", "setCartesianStiffness(fc) failed"))
            fctrl.fcStart(ec_fc)
            if ec_fc.get("ec", 0) != 0:
                raise RuntimeError(ec_fc.get("message", "fcStart failed"))
            fc_started = True
            print("[fc] fcStart 已执行一次")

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

        rt.setCartesianImpedance([args.cut_kx, args.cut_ky, args.cut_kz, args.krot, args.krot, args.krot], ec)
        if ec.get("ec", 0) != 0:
            raise RuntimeError(ec.get("message", "setCartesianImpedance failed"))
        rt.setCartesianImpedanceDesiredTorque([0.0, abs(args.cut_force_n), 0.0, 0.0, 0.0, 0.0], ec)
        if ec.get("ec", 0) != 0:
            raise RuntimeError(ec.get("message", "setCartesianImpedanceDesiredTorque failed"))

        rt_move_mode = (
            xCoreSDK_python.RtControllerMode.cartesianImpedance
            if args.rt_start_move_mode == "cartesianImpedance"
            else xCoreSDK_python.RtControllerMode.cartesianPosition
        )
        t0 = time.time()

        def cb():
            shared_info.idx += 1
            ii = shared_info.idx - 1
            if ii >= total_steps:
                cmd = xCoreSDK_python.CartesianPosition(_anchor_mat_for_cycle(args.cycles - 1))
                cmd.setFinished()
                shared_info.phase = "done"
                return cmd

            ci = ii // steps_per_cycle
            r = ii % steps_per_cycle
            shared_info.cycle_i = int(ci)
            anchor_i = _anchor_mat_for_cycle(int(ci))
            shared_info.anchor_xyz = _mat_xyz(anchor_i)
            cut_t = _cut_target_mat(anchor_i)

            a = 0
            b_cut = a + cut_steps
            b_ret = b_cut + ret_steps
            b_settle = b_ret + corr_settle_steps
            b_corr = b_settle + (corr_steps if args.corr_enable else 0)
            b_hold = b_corr + corr_hold_steps
            b_step = b_hold + step_steps
            b_between = b_step + between_steps

            if r < b_cut:
                shared_info.phase = "cut"
                shared_info.phase_step = r
                t = min(1.0, (r + 1) / cut_steps)
                mat = list(anchor_i)
                mat[3] = lerp(anchor_i[3], cut_t[3], t)
                mat[7] = lerp(anchor_i[7], cut_t[7], t)
                mat[11] = lerp(anchor_i[11], cut_t[11], t)
            elif r < b_ret:
                shared_info.phase = "return"
                shared_info.phase_step = r - b_cut
                j = r - b_cut + 1
                t = min(1.0, j / ret_steps)
                mat = list(cut_t)
                mat[3] = lerp(cut_t[3], anchor_i[3], t)
                mat[7] = lerp(cut_t[7], anchor_i[7], t)
                mat[11] = lerp(cut_t[11], anchor_i[11], t)
            elif args.corr_enable and r < b_settle:
                shared_info.phase = "settle"
                shared_info.phase_step = r - b_ret
                mat = list(anchor_i)
            elif args.corr_enable and r < b_corr:
                shared_info.phase = "corr"
                shared_info.phase_step = r - b_settle
                cx, cy, cz = shared_corr.corr_xyz if (shared_corr.corr_ready and shared_corr.corr_cycle_i == int(ci)) else (0.0, 0.0, 0.0)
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
                shared_info.phase = "hold"
                shared_info.phase_step = r - b_corr
                cx, cy, cz = shared_corr.corr_xyz if (shared_corr.corr_ready and shared_corr.corr_cycle_i == int(ci)) else (0.0, 0.0, 0.0)
                mat = list(anchor_i)
                mat[3] += cx
                mat[7] += cy
                mat[11] += cz
            elif has_step and r < b_step:
                shared_info.phase = "step"
                shared_info.phase_step = r - b_hold
                next_anchor = _anchor_mat_for_cycle(int(ci) + 1) if int(ci) + 1 < args.cycles else list(anchor_i)
                j = r - b_hold + 1
                t = min(1.0, j / step_steps)
                cx, cy, cz = shared_corr.corr_xyz if (args.corr_enable and shared_corr.corr_ready and shared_corr.corr_cycle_i == int(ci)) else (0.0, 0.0, 0.0)
                start = list(anchor_i)
                start[3] += cx
                start[7] += cy
                start[11] += cz
                mat = list(start)
                mat[3] = lerp(start[3], next_anchor[3], t)
                mat[7] = lerp(start[7], next_anchor[7], t)
                mat[11] = lerp(start[11], next_anchor[11], t)
            else:
                shared_info.phase = "between"
                shared_info.phase_step = max(0, r - b_step)
                if has_step and int(ci) + 1 < args.cycles:
                    mat = _anchor_mat_for_cycle(int(ci) + 1)
                else:
                    cx, cy, cz = shared_corr.corr_xyz if (args.corr_enable and shared_corr.corr_ready and shared_corr.corr_cycle_i == int(ci)) else (0.0, 0.0, 0.0)
                    mat = list(anchor_i)
                    mat[3] += cx
                    mat[7] += cy
                    mat[11] += cz

            cmd = xCoreSDK_python.CartesianPosition(mat)
            if ii >= total_steps - 1:
                cmd.setFinished()
            return cmd

        rt.setControlLoopCar(cb, priority=0, useStateDataInLoop=False)
        try:
            rec_ec = {}
            rt.reconnectNetwork(rec_ec)
            if rec_ec.get("ec", 0) not in (0, None):
                print(f"[rt] reconnectNetwork ec={rec_ec}")
        except Exception:
            pass

        print(
            f"[rt] continuous anchor cycles: cycles={args.cycles}, steps_per_cycle={steps_per_cycle}, total_steps={total_steps}, "
            f"mode={rt_move_mode}, corr={'on' if args.corr_enable else 'off'}"
        )
        time.sleep(0.05)
        rt_start_move_with_fcstart_fallback(rt, rt_move_mode, label="continuous_anchor")
        rt.startLoop(False)

        last_report = 0.0
        applied_for_cycle = -1
        thresh_m = args.corr_thresh_mm / 1000.0
        max_m = args.corr_max_mm / 1000.0

        while True:
            now = time.time()
            elapsed = now - t0
            if elapsed - last_report >= 0.5:
                print(
                    f"[rt] idx={shared_info.idx}/{total_steps} cycle={shared_info.cycle_i+1}/{args.cycles} "
                    f"phase={shared_info.phase} elapsed={elapsed:.2f}s"
                )
                last_report = elapsed

            if shared_info.idx >= total_steps or shared_info.phase == "done":
                break

            if args.corr_enable and shared_info.phase == "settle" and shared_info.cycle_i != applied_for_cycle:
                if shared_info.phase_step >= max(0, corr_settle_steps - int(0.05 / dt)):
                    ci = shared_info.cycle_i
                    desired_anchor = _anchor_mat_for_cycle(ci)
                    dx_d, dy_d, dz_d = _mat_xyz(desired_anchor)
                    meas = shared_state.tcp_mat16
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
                            shared_corr.corr_xyz = (cx, cy, cz)
                            shared_corr.corr_cycle_i = ci
                            shared_corr.corr_ready = True
                            print(
                                f"[corr] cycle={ci+1}: err(m) xyz=({ex:+.4f},{ey:+.4f},{ez:+.4f}) "
                                f"-> corr(m) xyz=({cx:+.4f},{cy:+.4f},{cz:+.4f})"
                            )
                        else:
                            shared_corr.corr_xyz = (0.0, 0.0, 0.0)
                            shared_corr.corr_cycle_i = ci
                            shared_corr.corr_ready = True
                            print(f"[corr] cycle={ci+1}: err within threshold (max={err_norm*1000.0:.2f}mm), skip")
                    else:
                        shared_corr.corr_xyz = (0.0, 0.0, 0.0)
                        shared_corr.corr_cycle_i = ci
                        shared_corr.corr_ready = True
                        print(f"[corr] cycle={ci+1}: no tcpPose_m yet, skip")
                    applied_for_cycle = ci

            timeout_guard = args.cycles * (
                args.cut_duration_s + return_duration_s + step_seg_s + args.between_s + args.corr_settle_s + args.corr_duration_s + args.corr_hold_s
            ) + 15.0
            if elapsed > timeout_guard:
                raise RuntimeError("RT loop 超时：回调未按预期完成")
            time.sleep(0.01)

        print("rt loop finished.")
        return 0
    finally:
        try:
            shared_state.running = False
        except Exception:
            pass
        try:
            state_thread.join(timeout=0.5)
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
            robot.stopReceiveRobotState()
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

