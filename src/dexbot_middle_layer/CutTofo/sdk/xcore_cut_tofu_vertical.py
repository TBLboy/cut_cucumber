"""
豆腐切削 demo（单 RT 会话 + 可选步进）：基于 `slice_cycle_fast_precise_step_once_fcstart_tangential_drag.py`。

与母版差异：
- **下切 / 回刀**：沿法兰坐标系 +Z 在基座中的方向（齐次矩阵第 3 列）平移，即沿工具法向进刀与退刀。
- **主切削方向可切换**：默认沿 **base Y**，也可通过 `--cut-direction flange_z` 改为沿法兰 +Z 在基座中的方向。
- **切向拖拽**：保持与原 demo 一致，在基坐标系下沿 **base X** 叠加平移。

其余 RT 流程、阻抗、闭环修正、watchdog、`finally` 清理与母版一致。

**改默认运行参数**：编辑文件中「DEMO_DEFAULT_*」常量即可；命令行同名选项仍会覆盖。
运行命令
cd /home/wang2025248085/Desktop/jy_dexrob_P/cut_workspace/src/xcoresdk_python/sdk_bundle/example

竖着
cd /home/wang2025248085/Desktop/jy_dexrob_P/cut_workspace/src/xcoresdk_python/sdk_bundle/example

python3.10 xcore_cut_tofu_vertical.py \
  --robot-ip 192.168.2.161 \
  --local-ip 192.168.2.110 \
  --cycles 2 \
  --cut-direction base_y \
  --press-normal-mm 0 \
  --cut-move-mm -12 \
  --cut-drag-x-mm 0 \
  --cut-duration-s 3.0 \
  --return-duration-s 3.0 \
  --step-z-mm -5 \
  --step-z-duration-s 1.0 \
  --between-s 0.3 \
  --end-hold-s 0.5 \
  --little-back-mm 18 \
  --step-z-addition-mm 8 \
  --mode p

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
from bisect import bisect_right
from datetime import timedelta
from pathlib import Path

# ---------------------------------------------------------------------------
# 现场默认参数（原 shell 一行命令中的取值）；直接改此处即可。
# 命令行传入同名选项时仍会覆盖这里的 default。
# ---------------------------------------------------------------------------
# 常用现场参数：后续用户优先改这里，不必翻到 argparse 区域。
# ---------------------------------------------------------------------------
DEMO_DEFAULT_ROBOT_IP = "192.168.2.161"  # 控制器 IPv4 地址（右臂）
DEMO_DEFAULT_LOCAL_IP = "192.168.2.110"  # 本机直连网卡 IPv4 地址
DEMO_DEFAULT_CYCLES = 1  # 总切削刀数 / 循环次数

# 主切削：当前默认沿法兰 +Z 在基坐标系中的方向做主切削。
# 可选值：
# - "base_y"   : 沿基座 +Y 切 (正切)
# - "flange_z" : 沿法兰 +Z（在基座中的投影方向）切 （斜切）
DEMO_DEFAULT_CUT_DIRECTION = "base_y"  # 主切削方向：base_y 或 flange_z
DEMO_DEFAULT_CUT_MOVE_MM = -30.0  # 单刀主切削位移，单位 mm
DEMO_DEFAULT_CUT_DURATION_S = 0.90  # 单刀主切削时长，单位 s

# 切向拖拽：始终叠加在 base X。
DEMO_DEFAULT_CUT_DRAG_X_MM = 2.0  # 切向拖拽位移，沿 base X，单位 mm
DEMO_DEFAULT_CUT_DRAG_MODE = "saw"  # 拖拽形状：linear 或 saw
DEMO_DEFAULT_CUT_DRAG_OSC_MM = 1.0  # saw 模式摆动幅值，单位 mm
DEMO_DEFAULT_CUT_DRAG_OSC_CYCLES = 2  # saw 模式一个切削段内的摆动次数

# 法向进刀 / 回刀：沿法兰 +Z。
DEMO_DEFAULT_PRESS_NORMAL_MM = 8.0  # 法向进刀位移，沿法兰 +Z，单位 mm
DEMO_DEFAULT_PRESS_NORMAL_DURATION_S = 0.90  # 法向进刀时长，单位 s
DEMO_DEFAULT_RETRACT_NORMAL_DURATION_S = 0.90  # 法向回刀时长，单位 s

# 回刀结束后的返回与循环间停顿。
DEMO_DEFAULT_RETURN_DURATION_S = 0.90  # 每刀结束后返回当前 anchor 的时长，单位 s
DEMO_DEFAULT_BETWEEN_S = 0.0  # 每刀之间额外停顿时间，单位 s
DEMO_DEFAULT_END_HOLD_S = 2.0  # 最后一刀完成后保持末端姿态的时间，单位 s

# 多刀步进：三轴互斥，只允许一个非零。
# 当前默认：每切完一刀，下一刀沿基座 -Z 平移 3 mm。
DEMO_DEFAULT_STEP_X_MM = 0.0  # 刀与刀之间沿 base X 的步进，单位 mm
DEMO_DEFAULT_STEP_Y_MM = 0.0  # 刀与刀之间沿 base Y 的步进，单位 mm
DEMO_DEFAULT_STEP_Z_MM = -5.0  # 刀与刀之间沿 base Z 的步进，单位 mm；当前默认沿 base -Z
DEMO_DEFAULT_STEP_DURATION_S = 1.5  # X/Y 步进时长，或 Z 步进未单独指定时的默认时长，单位 s
DEMO_DEFAULT_STEP_Z_DURATION_S = None  # Z 步进专用时长，None 表示沿用 DEMO_DEFAULT_STEP_DURATION_S
DEMO_DEFAULT_LITTLE_BACK = 15.0  # 前半段结束时，先回刀的小距离，单位 mm
DEMO_DEFAULT_STEP_Z_ADDITION_MM = 5.0  # 半段间附加小位移，即推豆腐，沿 base Z，单位 mm

# 笛卡尔阻抗刚度。
DEMO_DEFAULT_KX = 3000.0  # 笛卡尔平移刚度 X
DEMO_DEFAULT_KY = 3000.0  # 笛卡尔平移刚度 Y
DEMO_DEFAULT_KZ = 3000.0  # 笛卡尔平移刚度 Z
DEMO_DEFAULT_KRX = 300.0  # 笛卡尔转动刚度 RX
DEMO_DEFAULT_KRY = 300.0  # 笛卡尔转动刚度 RY
DEMO_DEFAULT_KRZ = 300.0  # 笛卡尔转动刚度 RZ

# i=笛卡尔阻抗, p=笛卡尔位置（与 --mode 一致）
DEMO_DEFAULT_MODE = "i"  # 默认控制模式：i=笛卡尔阻抗，p=笛卡尔位置


def _import_xcore_sdk():
    """按扩展模块路径强制加载，避免导入到 .pyi/namespace package 导致缺类。"""
    here = Path(__file__).resolve()
    release_roots: list[Path] = []
    env_root = os.environ.get("DEXBOT_XCORE_SDK_ROOT", "").strip()
    if env_root:
        release_roots.append(Path(env_root) / "Release")
    release_roots.append(here.parent.parent / "Release")
    release_roots.append(
        here.parents[3]
        / "dexbot_bottom_layer"
        / "dexbot_bottom_layer"
        / "xcoresdk_python-v0.5.1.ar_12"
        / "Release"
    )

    sysname = platform.system()
    if sysname == "Linux":
        sub, ext = "linux", "xCoreSDK_python*.so"
    elif sysname == "Windows":
        sub, ext = "windows", "xCoreSDK_python*.pyd"
    else:
        raise ImportError("Unsupported operating system")

    cands: list[str] = []
    tried: list[str] = []
    for rel in release_roots:
        patt = str(rel / sub / ext)
        tried.append(patt)
        cands = sorted(glob.glob(patt))
        if cands:
            break

    if not cands:
        raise ImportError(
            "找不到 xCoreSDK_python 扩展模块，已尝试: " + "; ".join(tried)
        )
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
    X 切向拖拽轨迹（在 cut 段内部）：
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


def _flange_z_unit_in_base(mat16: list[float]) -> tuple[float, float, float]:
    """法兰 +Z 轴在基坐标系中的单位向量（行优先 4x4 旋转块第三列），用作法向进/退刀。"""
    zx, zy, zz = float(mat16[2]), float(mat16[6]), float(mat16[10])
    ln = math.sqrt(zx * zx + zy * zy + zz * zz)
    if ln < 1e-12:
        return (0.0, 0.0, 1.0)
    return (zx / ln, zy / ln, zz / ln)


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
        # 控制器常见门控拒绝：FcStart / SwitchImpedanceMode
        if mode == imp and ("fcstart" in low or "switchimpedancemode" in low):
            print(
                f"[rt] {label}: startMove(阻抗) 被控制器拒绝（{msg}）；自动回退到 {pos}。"
            )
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
    """
    startMove 双失败时，把控制器从「FC 半开 / rtControlling 门控」里尽量拉出来。
    典型诱因：forceControl.fcStart() 在控制器侧失败，但 Python ec 仍为成功。
    """
    if fc_started:
        try:
            ec_fc: dict = {}
            robot.forceControl().fcStop(ec_fc)
            print(f"[rt-recover] fcStop ec={ec_fc}")
        except Exception as e:
            print(f"[rt-recover] fcStop exception: {e}")
    for name, fn in (
        ("stopMove", lambda: rt.stopMove()),
        ("stopLoop", lambda: rt.stopLoop()),
    ):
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
    p.add_argument("--robot-ip", default=DEMO_DEFAULT_ROBOT_IP)
    p.add_argument(
        "--local-ip",
        default=DEMO_DEFAULT_LOCAL_IP,
        help="本机与控制器同网段 IPv4（RT/UDP 必须可绑定）。留空则自动探测",
    )
    p.add_argument(
        "--robot-class",
        default="xMateErProRobot",
        choices=["xMateErProRobot", "xMateRobot", "xMateCr5Robot"],
    )

    p.add_argument("--cycles", type=int, default=DEMO_DEFAULT_CYCLES)
    p.add_argument("--between-s", type=float, default=DEMO_DEFAULT_BETWEEN_S)
    p.add_argument(
        "--end-hold-s",
        type=float,
        default=DEMO_DEFAULT_END_HOLD_S,
        help="全部循环结束后在最后 anchor 处保持的时间（秒）",
    )
    p.add_argument(
        "--pre-poweroff-samples",
        type=int,
        default=0,
        help="在 end_hold 段开始后，采样并打印 tcpPose_m 相对最终目标的误差次数（0=不打印）",
    )
    p.add_argument(
        "--pre-poweroff-interval-s",
        type=float,
        default=0.02,
        help="pre-poweroff 误差采样间隔（秒）",
    )

    # Cut (base Y or flange Z in base) + optional tangential drag (base X)
    p.add_argument(
        "--cut-direction",
        choices=["base_y", "flange_z"],
        default=DEMO_DEFAULT_CUT_DIRECTION,
        help="主切削方向：base_y=沿基座 +Y；flange_z=沿法兰 +Z 在基座中的方向。",
    )
    p.add_argument(
        "--cut-move-mm",
        type=float,
        default=DEMO_DEFAULT_CUT_MOVE_MM,
        help="主切削段位移（mm）；方向由 --cut-direction 决定。",
    )
    p.add_argument(
        "--cut-drag-x-mm",
        type=float,
        default=DEMO_DEFAULT_CUT_DRAG_X_MM,
        help="切向拖拽：cut 段叠加在 base X 的平移（mm），建议远小于 --cut-move-mm。",
    )
    p.add_argument(
        "--cut-drag-mode",
        choices=["linear", "saw"],
        default=DEMO_DEFAULT_CUT_DRAG_MODE,
        help="cut 段 X 拖拽形状：linear=直线；saw=直线前进+小幅摆动（更像人手锯切）。",
    )
    p.add_argument(
        "--cut-drag-osc-mm",
        type=float,
        default=DEMO_DEFAULT_CUT_DRAG_OSC_MM,
        help="cut-drag-mode=saw 时的摆动幅值（mm，建议 0.5~2）。",
    )
    p.add_argument(
        "--cut-drag-osc-cycles",
        type=int,
        default=DEMO_DEFAULT_CUT_DRAG_OSC_CYCLES,
        help="cut-drag-mode=saw 时在一个 cut 段内摆动次数（整数，建议 1~3）。",
    )
    p.add_argument("--cut-duration-s", type=float, default=DEMO_DEFAULT_CUT_DURATION_S)

    # Along flange normal (+Z in base): engage before slice, retract after slice
    p.add_argument(
        "--press-normal-mm",
        type=float,
        default=DEMO_DEFAULT_PRESS_NORMAL_MM,
        help="沿法兰 +Z（法向）进刀量（mm）；符号与现场刀具指向一致。为 0 则无法向段，退化为平面切削。",
    )
    p.add_argument(
        "--press-normal-duration-s",
        type=float,
        default=DEMO_DEFAULT_PRESS_NORMAL_DURATION_S,
        help="法向进刀段时长（秒）。--press-normal-mm 非零时须 >0。",
    )
    p.add_argument(
        "--retract-normal-duration-s",
        type=float,
        default=DEMO_DEFAULT_RETRACT_NORMAL_DURATION_S,
        help="法向回刀段时长（秒）。--press-normal-mm 非零时须 >0。",
    )

    # Return (base XY back to cycle anchor, after normal retract)
    p.add_argument("--return-duration-s", type=float, default=DEMO_DEFAULT_RETURN_DURATION_S)

    # Step (mutually exclusive axis), applied to anchor per cycle
    p.add_argument("--step-x-mm", type=float, default=DEMO_DEFAULT_STEP_X_MM)
    p.add_argument("--step-y-mm", type=float, default=DEMO_DEFAULT_STEP_Y_MM)
    p.add_argument("--step-z-mm", type=float, default=DEMO_DEFAULT_STEP_Z_MM)
    p.add_argument("--step-duration-s", type=float, default=DEMO_DEFAULT_STEP_DURATION_S)
    p.add_argument("--step-z-duration-s", type=float, default=DEMO_DEFAULT_STEP_Z_DURATION_S)
    p.add_argument(
        "--little-back-mm",
        type=float,
        default=DEMO_DEFAULT_LITTLE_BACK,
        help="前半段结束后先回刀的小距离（mm），必须在 [0, cut_move_mm]。",
    )
    p.add_argument(
        "--step-z-addition-mm",
        type=float,
        default=DEMO_DEFAULT_STEP_Z_ADDITION_MM,
        help="半段插入动作的小位移（mm，沿 base Z；末段动作自动取反向）。",
    )

    # Impedance stiffness
    p.add_argument("--kx", type=float, default=DEMO_DEFAULT_KX)
    p.add_argument("--ky", type=float, default=DEMO_DEFAULT_KY)
    p.add_argument("--kz", type=float, default=DEMO_DEFAULT_KZ)
    p.add_argument(
        "--krot",
        type=float,
        default=DEMO_DEFAULT_KRX,
        help="姿态刚度默认值：未单独指定 --krx/--kry/--krz 时三轴均取该值",
    )
    p.add_argument("--krx", type=float, default=DEMO_DEFAULT_KRX)
    p.add_argument("--kry", type=float, default=DEMO_DEFAULT_KRY)
    p.add_argument("--krz", type=float, default=DEMO_DEFAULT_KRZ)
    p.add_argument(
        "--cut-force-n",
        type=float,
        default=0.0,
        help="期望力（N），默认沿 base +Y（与仓库示例一致）；不需要恒力则为 0",
    )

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
        help="首选 startMove 模式；阻抗若被 FcStart 拒绝会自动回退 cartesianPosition",
    )
    p.add_argument(
        "--mode",
        choices=["i", "p"],
        default=DEMO_DEFAULT_MODE,
        help="快捷：i=cartesianImpedance, p=cartesianPosition（优先于 --rt-start-move-mode）；默认见 DEMO_DEFAULT_MODE",
    )
    p.add_argument(
        "--fc-start-once",
        action="store_true",
        help=(
            "进入 RT 前额外调用一次 forceControl.fcStart（可选）。"
            "多数切割场景只用 RT setCartesianImpedance 即可，不必开 fcStart；"
            "若控制器报 FcStart failed / 关节限位不满足力控，请去掉本参数。"
        ),
    )

    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args()

    eps = 1e-9

    if args.mode is not None:
        args.rt_start_move_mode = (
            "cartesianImpedance" if args.mode == "i" else "cartesianPosition"
        )
    if args.cycles <= 0:
        raise ValueError("--cycles must be >= 1")
    if args.cut_duration_s <= 0 or args.return_duration_s <= 0:
        raise ValueError("cut/return duration must be > 0")
    if args.little_back_mm < 0:
        raise ValueError("--little-back-mm must be >= 0")
    if args.little_back_mm - abs(args.cut_move_mm) > eps:
        raise ValueError("--little-back-mm 必须 <= abs(--cut-move-mm)")
    if args.press_normal_duration_s < 0 or args.retract_normal_duration_s < 0:
        raise ValueError("press/retract normal duration must be >= 0")
    if abs(args.press_normal_mm) > eps:
        if args.press_normal_duration_s <= 0 or args.retract_normal_duration_s <= 0:
            raise ValueError(
                "--press-normal-mm 非零时，--press-normal-duration-s 与 --retract-normal-duration-s 必须 > 0"
            )
    if args.step_duration_s <= 0:
        raise ValueError("--step-duration-s must be > 0")
    if args.end_hold_s < 0:
        raise ValueError("--end-hold-s must be >= 0")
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

    has_x = abs(args.step_x_mm) > eps
    has_y = abs(args.step_y_mm) > eps
    has_z = abs(args.step_z_mm) > eps
    if sum(1 for h in (has_x, has_y, has_z) if h) > 1:
        raise ValueError("步进方向互斥：--step-x-mm/--step-y-mm/--step-z-mm 至多一个非零")
    has_step = has_x or has_y or has_z

    step_z_duration_s = (
        args.step_duration_s if args.step_z_duration_s is None else args.step_z_duration_s
    )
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

    # 1ms planning
    dt = 0.001
    has_normal_press = abs(args.press_normal_mm) > eps
    press_normal_steps = (
        max(1, int(math.ceil(args.press_normal_duration_s / dt))) if has_normal_press else 0
    )
    retract_normal_steps = (
        max(1, int(math.ceil(args.retract_normal_duration_s / dt))) if has_normal_press else 0
    )
    cut_steps = max(1, int(math.ceil(args.cut_duration_s / dt)))
    ret_steps = max(1, int(math.ceil(args.return_duration_s / dt)))
    step_steps = max(1, int(math.ceil(step_seg_s / dt))) if has_step else 0
    between_steps = max(0, int(math.ceil(max(0.0, args.between_s) / dt)))
    end_hold_steps = max(0, int(math.ceil(max(0.0, args.end_hold_s) / dt)))
    addition_seg_s = step_z_duration_s if step_z_duration_s is not None else args.step_duration_s
    addition_steps = max(1, int(math.ceil(max(0.001, addition_seg_s) / dt)))
    leg_steps = ret_steps
    back_finish_steps = ret_steps

    corr_settle_steps = (
        max(0, int(math.ceil(max(0.0, args.corr_settle_s) / dt)))
        if args.corr_enable
        else 0
    )
    corr_steps = (
        max(1, int(math.ceil(max(0.02, args.corr_duration_s) / dt)))
        if args.corr_enable
        else 0
    )
    corr_hold_steps = (
        max(0, int(math.ceil(max(0.0, args.corr_hold_s) / dt)))
        if args.corr_enable
        else 0
    )

    steps_per_cycle_base = (
        press_normal_steps
        + cut_steps
        + retract_normal_steps
        + ret_steps
        + corr_settle_steps
        + (corr_steps if args.corr_enable else 0)
        + corr_hold_steps
        + step_steps
        + between_steps
    )
    front_half_cycles = int((args.cycles + 1) // 2)
    front_last_ci = int(front_half_cycles - 1)
    last_ci_global = int(args.cycles - 1)
    front_insert_extra_steps = back_finish_steps + 2 * addition_steps
    tail_insert_extra_steps = 2 * leg_steps + 2 * addition_steps + addition_steps
    cycle_steps_list: list[int] = []
    for ci in range(int(args.cycles)):
        extra = 0
        if ci == front_last_ci:
            extra += front_insert_extra_steps
        if ci == last_ci_global:
            extra += tail_insert_extra_steps
        cycle_steps_list.append(steps_per_cycle_base + extra)
    cycle_step_offsets = [0]
    for n in cycle_steps_list:
        cycle_step_offsets.append(cycle_step_offsets[-1] + n)
    total_steps_cycles = cycle_step_offsets[-1]
    total_steps_all = total_steps_cycles + end_hold_steps

    # Anchor rotation fixed for all cycles (strict pose orientation)
    anchor_mat0 = pose6_to_matrix16(anchor_pose6)
    anchor_xyz0 = _mat_xyz(anchor_mat0)
    base_rot = list(anchor_mat0)
    base_rot[3] = 0.0
    base_rot[7] = 0.0
    base_rot[11] = 0.0

    # Step delta per cycle (meters)
    delta = [0.0, 0.0, 0.0]
    if has_x:
        delta[0] = args.step_x_mm / 1000.0
    elif has_y:
        delta[1] = args.step_y_mm / 1000.0
    elif has_z:
        delta[2] = args.step_z_mm / 1000.0

    # Print planned anchors (command targets) for sanity check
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
        f"[plan] flange normal: d={args.press_normal_mm:+.3f}mm, "
        f"press_t={args.press_normal_duration_s:.3f}s retract_t={args.retract_normal_duration_s:.3f}s"
    )
    if args.cut_direction == "flange_z":
        cut_nx, cut_ny, cut_nz = _flange_z_unit_in_base(anchor_mat0)
        print(
            f"[plan] slice direction=flange_z, flange_z_unit(base)=({cut_nx:+.4f},{cut_ny:+.4f},{cut_nz:+.4f}), "
            f"d={args.cut_move_mm:+.3f}mm, tangential dX={args.cut_drag_x_mm:+.3f}mm, "
            f"cut_duration={args.cut_duration_s:.3f}s"
        )
    else:
        print(
            f"[plan] slice direction=base_y, dY={args.cut_move_mm:+.3f}mm, tangential dX={args.cut_drag_x_mm:+.3f}mm, "
            f"cut_duration={args.cut_duration_s:.3f}s"
        )
    print(
        f"[plan] drag_profile: mode={args.cut_drag_mode} osc={args.cut_drag_osc_mm:+.3f}mm "
        f"cycles={int(args.cut_drag_osc_cycles)}"
    )
    print(
        f"[plan] half-split: front={front_half_cycles}, back={args.cycles - front_half_cycles}, "
        f"little_back={args.little_back_mm:+.3f}mm, step_z_add={args.step_z_addition_mm:+.3f}mm (base Z), "
        f"tail_base_y_delta={-(max(0.0, abs(args.cut_move_mm) - args.little_back_mm)):+.3f}mm "
        f"(after front-end: -(|cut_move|-|little_back|) along base +Y axis)"
    )

    # Shared correction applied for current cycle (translation only)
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
        cut_move_m = args.cut_move_mm / 1000.0
        if args.cut_direction == "flange_z":
            nx, ny, nz = _flange_z_unit_in_base(anchor_i)
            m[3] = m[3] + nx * cut_move_m
            m[7] = m[7] + ny * cut_move_m
            m[11] = m[11] + nz * cut_move_m
        else:
            m[7] = m[7] + cut_move_m
        m[3] = m[3] + (args.cut_drag_x_mm / 1000.0)
        return m

    cut_move_abs_m = max(1e-9, abs(args.cut_move_mm) / 1000.0)
    little_back_m = max(0.0, args.little_back_mm / 1000.0)
    little_ratio = max(0.0, min(1.0, little_back_m / cut_move_abs_m))
    remain_back_m = max(0.0, (abs(args.cut_move_mm) - args.little_back_mm) / 1000.0)
    add_z_m = args.step_z_addition_mm / 1000.0

    try:
        # 预清理：若上一次 RT 会话未完全释放，控制器可能拒绝 SwitchImpedanceMode / SwitchPositionMode
        try:
            robot.stopReceiveRobotState()
        except Exception:
            pass
        cleanup_ec: dict = {}
        try:
            robot.setMotionControlMode(xCoreSDK_python.MotionControlMode.Idle, cleanup_ec)
        except Exception:
            pass
        try:
            robot.setMotionControlMode(
                xCoreSDK_python.MotionControlMode.NrtCommandMode, cleanup_ec
            )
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

        # 等待上电状态真正生效（部分控制器 setPowerState 返回成功但状态滞后）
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

        # tcpPose_m is required for correction and sampled diagnostics; otherwise keep the state stream minimal.
        need_tcp_pose = args.corr_enable or args.pre_poweroff_samples > 0
        fields = [xCoreSDK_python.RtSupportedFields.jointPos_m]
        if need_tcp_pose:
            fields = [
                xCoreSDK_python.RtSupportedFields.tcpPose_m,
                xCoreSDK_python.RtSupportedFields.jointPos_m,
            ]
        robot.startReceiveRobotState(timedelta(milliseconds=1), fields)

        rt = robot.getRtMotionController()

        # Sample actual starting tcpPose_m once only when that field is subscribed.
        actual_start_xyz = None
        if need_tcp_pose:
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

        # Optional fcStart once (before RT stream)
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
                [args.kx, args.ky, args.kz, args.krx, args.kry, args.krz], ec_fc
            )
            if ec_fc.get("ec", 0) != 0:
                raise RuntimeError(ec_fc.get("message", "setCartesianStiffness(fc) failed"))
            fctrl.fcStart(ec_fc)
            if ec_fc.get("ec", 0) != 0:
                raise RuntimeError(ec_fc.get("message", "fcStart failed"))
            fc_started = True
            print("[fc] fcStart 已执行一次（后续循环不再调用 fcStart）")
            # fcStart 在部分固件上异步落状态：给控制器一点时间，降低紧随其后的 startMove 门控失败概率
            time.sleep(0.2)

        # Impedance setup only when using impedance
        if args.rt_start_move_mode == "cartesianImpedance":
            fc_ec = {}
            identity16 = [
                1.0,
                0.0,
                0.0,
                0.0,
                0.0,
                1.0,
                0.0,
                0.0,
                0.0,
                0.0,
                1.0,
                0.0,
                0.0,
                0.0,
                0.0,
                1.0,
            ]
            rt.setFcCoor(identity16, xCoreSDK_python.FrameType.world, fc_ec)
            if fc_ec.get("ec", 0) != 0:
                raise RuntimeError(fc_ec.get("message", "setFcCoor(world) failed"))
            rt.setCartesianImpedance(
                [args.kx, args.ky, args.kz, args.krx, args.kry, args.krz], ec
            )
            if ec.get("ec", 0) != 0:
                raise RuntimeError(ec.get("message", "setCartesianImpedance failed"))
            rt.setCartesianImpedanceDesiredTorque(
                [0.0, abs(args.cut_force_n), 0.0, 0.0, 0.0, 0.0], ec
            )
            if ec.get("ec", 0) != 0:
                raise RuntimeError(ec.get("message", "setCartesianImpedanceDesiredTorque failed"))
        else:
            print("[rt] cartesianPosition：跳过 setFcCoor / setCartesianImpedance / setCartesianImpedanceDesiredTorque")

        def cb():
            nonlocal idx
            idx += 1
            ii = idx - 1

            # Tail hold at last anchor (plus correction if any)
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

            ci = int(bisect_right(cycle_step_offsets, ii) - 1)
            if ci < 0:
                ci = 0
            if ci >= int(args.cycles):
                ci = int(args.cycles - 1)
            r = int(ii - cycle_step_offsets[ci])

            anchor_i = _anchor_mat_for_cycle(ci)
            cut_t = _cut_target_mat(anchor_i)
            next_anchor = (
                _anchor_mat_for_cycle(ci + 1) if (ci + 1) < args.cycles else list(anchor_i)
            )
            is_front_boundary_cycle = ci == front_last_ci
            is_last_cycle = ci == last_ci_global

            press_depth_m = args.press_normal_mm / 1000.0
            engaged_mat = list(anchor_i)
            if has_normal_press:
                nx0, ny0, nz0 = _flange_z_unit_in_base(anchor_i)
                engaged_mat[3] = anchor_i[3] + nx0 * press_depth_m
                engaged_mat[7] = anchor_i[7] + ny0 * press_depth_m
                engaged_mat[11] = anchor_i[11] + nz0 * press_depth_m

            slice_end_mat = list(engaged_mat)
            slice_end_mat[3] = engaged_mat[3] + (cut_t[3] - anchor_i[3])
            slice_end_mat[7] = engaged_mat[7] + (cut_t[7] - anchor_i[7])
            slice_end_mat[11] = engaged_mat[11] + (cut_t[11] - anchor_i[11])

            after_retract_mat = list(slice_end_mat)
            if has_normal_press:
                nx1, ny1, nz1 = _flange_z_unit_in_base(anchor_i)
                after_retract_mat[3] = slice_end_mat[3] - nx1 * press_depth_m
                after_retract_mat[7] = slice_end_mat[7] - ny1 * press_depth_m
                after_retract_mat[11] = slice_end_mat[11] - nz1 * press_depth_m

            partial_back_mat = list(after_retract_mat)
            partial_back_mat[3] = lerp(after_retract_mat[3], anchor_i[3], little_ratio)
            partial_back_mat[7] = lerp(after_retract_mat[7], anchor_i[7], little_ratio)
            partial_back_mat[11] = lerp(after_retract_mat[11], anchor_i[11], little_ratio)

            front_add_mat = list(partial_back_mat)
            front_add_mat[11] = front_add_mat[11] + add_z_m

            anchor_front_end = _anchor_mat_for_cycle(front_last_ci)
            tail_p0 = list(anchor_i)
            tail_p1 = list(anchor_front_end)
            tail_p2 = list(tail_p1)
            # After reaching front-half end (tail_p1): move along base Y by
            # -(|cut_move| - little_back) = negate (DEMO_DEFAULT_CUT_MOVE_MM - DEMO_DEFAULT_LITTLE_BACK) in meters.
            tail_p2[7] = tail_p2[7] - remain_back_m
            tail_p3 = list(tail_p2)
            tail_p3[11] = tail_p3[11] - add_z_m

            # phase boundaries: press normal -> slice base Y/X -> retract normal -> return XY to anchor
            a = 0
            b_press = a + press_normal_steps
            b_slice = b_press + cut_steps
            b_retract = b_slice + retract_normal_steps
            b_ret = b_retract + ret_steps
            b_front_add_1 = b_ret + (addition_steps if is_front_boundary_cycle else 0)
            b_front_add_2 = b_front_add_1 + (addition_steps if is_front_boundary_cycle else 0)
            b_front_ret_2 = b_front_add_2 + (back_finish_steps if is_front_boundary_cycle else 0)
            b_settle = b_front_ret_2 + corr_settle_steps
            b_corr = b_settle + (corr_steps if args.corr_enable else 0)
            b_hold = b_corr + corr_hold_steps
            b_step = b_hold + step_steps
            b_between = b_step + between_steps
            b_tail_1 = b_between + (leg_steps if is_last_cycle else 0)
            b_tail_2 = b_tail_1 + (addition_steps if is_last_cycle else 0)
            b_tail_3 = b_tail_2 + (addition_steps if is_last_cycle else 0)
            b_tail_4 = b_tail_3 + (addition_steps if is_last_cycle else 0)
            b_tail_5 = b_tail_4 + (leg_steps if is_last_cycle else 0)

            if r < b_press:
                psn = max(1, press_normal_steps)
                t = min(1.0, (r - a + 1) / psn)
                mat = list(anchor_i)
                mat[3] = lerp(anchor_i[3], engaged_mat[3], t)
                mat[7] = lerp(anchor_i[7], engaged_mat[7], t)
                mat[11] = lerp(anchor_i[11], engaged_mat[11], t)
            elif r < b_slice:
                t = min(1.0, (r - b_press + 1) / cut_steps)
                mat = list(engaged_mat)
                mat[3] = _drag_x_profile(
                    x0=float(engaged_mat[3]),
                    x1=float(slice_end_mat[3]),
                    t=float(t),
                    mode=str(args.cut_drag_mode),
                    osc_amp_m=float(args.cut_drag_osc_mm) / 1000.0,
                    osc_cycles=int(args.cut_drag_osc_cycles),
                )
                mat[7] = lerp(engaged_mat[7], slice_end_mat[7], t)
                mat[11] = lerp(engaged_mat[11], slice_end_mat[11], t)
            elif r < b_retract:
                rsn = max(1, retract_normal_steps)
                j = r - b_slice + 1
                t = min(1.0, j / rsn)
                mat = list(slice_end_mat)
                mat[3] = lerp(slice_end_mat[3], after_retract_mat[3], t)
                mat[7] = lerp(slice_end_mat[7], after_retract_mat[7], t)
                mat[11] = lerp(slice_end_mat[11], after_retract_mat[11], t)
            elif r < b_ret:
                j = r - b_retract + 1
                t = min(1.0, j / ret_steps)
                if is_front_boundary_cycle:
                    mat = list(after_retract_mat)
                    mat[3] = lerp(after_retract_mat[3], partial_back_mat[3], t)
                    mat[7] = lerp(after_retract_mat[7], partial_back_mat[7], t)
                    mat[11] = lerp(after_retract_mat[11], partial_back_mat[11], t)
                else:
                    mat = list(after_retract_mat)
                    mat[3] = lerp(after_retract_mat[3], anchor_i[3], t)
                    mat[7] = lerp(after_retract_mat[7], anchor_i[7], t)
                    mat[11] = lerp(after_retract_mat[11], anchor_i[11], t)
            elif is_front_boundary_cycle and r < b_front_add_1:
                j = r - b_ret + 1
                t = min(1.0, j / addition_steps)
                mat = list(partial_back_mat)
                mat[11] = lerp(partial_back_mat[11], front_add_mat[11], t)
            elif is_front_boundary_cycle and r < b_front_add_2:
                j = r - b_front_add_1 + 1
                t = min(1.0, j / addition_steps)
                mat = list(front_add_mat)
                mat[11] = lerp(front_add_mat[11], partial_back_mat[11], t)
            elif is_front_boundary_cycle and r < b_front_ret_2:
                j = r - b_front_add_2 + 1
                t = min(1.0, j / back_finish_steps)
                mat = list(partial_back_mat)
                mat[3] = lerp(partial_back_mat[3], anchor_i[3], t)
                mat[7] = lerp(partial_back_mat[7], anchor_i[7], t)
                mat[11] = lerp(partial_back_mat[11], anchor_i[11], t)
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
            elif has_step and r < b_step:
                # step: from (corrected) anchor_i to next_anchor
                if args.corr_enable and corr_ready and corr_cycle_i == ci:
                    cx, cy, cz = corr_xyz
                else:
                    cx, cy, cz = (0.0, 0.0, 0.0)
                start = list(anchor_i)
                start[3] += cx
                start[7] += cy
                start[11] += cz
                j = r - b_hold + 1
                t = min(1.0, j / step_steps) if step_steps > 0 else 1.0
                mat = list(start)
                mat[3] = lerp(start[3], next_anchor[3], t)
                mat[7] = lerp(start[7], next_anchor[7], t)
                mat[11] = lerp(start[11], next_anchor[11], t)
            elif r < b_between:
                # hold end-of-cycle pose: if stepped -> next_anchor, else corrected anchor_i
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
            elif is_last_cycle and r < b_tail_1:
                j = r - b_between + 1
                t = min(1.0, j / leg_steps)
                mat = list(tail_p0)
                mat[3] = lerp(tail_p0[3], tail_p1[3], t)
                mat[7] = lerp(tail_p0[7], tail_p1[7], t)
                mat[11] = lerp(tail_p0[11], tail_p1[11], t)
            elif is_last_cycle and r < b_tail_2:
                j = r - b_tail_1 + 1
                t = min(1.0, j / addition_steps)
                mat = list(tail_p1)
                mat[7] = lerp(tail_p1[7], tail_p2[7], t)
            elif is_last_cycle and r < b_tail_3:
                j = r - b_tail_2 + 1
                t = min(1.0, j / addition_steps)
                mat = list(tail_p2)
                mat[11] = lerp(tail_p2[11], tail_p3[11], t)
            elif is_last_cycle and r < b_tail_4:
                j = r - b_tail_3 + 1
                t = min(1.0, j / addition_steps)
                mat = list(tail_p3)
                mat[3] = lerp(tail_p3[3], tail_p1[3], t)
                mat[7] = lerp(tail_p3[7], tail_p1[7], t)
                mat[11] = lerp(tail_p3[11], tail_p1[11], t)
            elif is_last_cycle and r < b_tail_5:
                j = r - b_tail_4 + 1
                t = min(1.0, j / leg_steps)
                mat = list(tail_p1)
                mat[3] = lerp(tail_p1[3], tail_p0[3], t)
                mat[7] = lerp(tail_p1[7], tail_p0[7], t)
                mat[11] = lerp(tail_p1[11], tail_p0[11], t)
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

        press_rt_s = args.press_normal_duration_s if has_normal_press else 0.0
        retr_rt_s = args.retract_normal_duration_s if has_normal_press else 0.0
        print(
            f"[rt] demo_cut_tofu cycles={args.cycles} steps_per_cycle(base)={steps_per_cycle_base} total_steps={total_steps_all} "
            f"normal_press={press_rt_s}s slice={args.cut_duration_s}s normal_retract={retr_rt_s}s "
            f"return_xy={args.return_duration_s}s step={step_seg_s if has_step else 0.0}s "
            f"between={args.between_s}s end_hold={args.end_hold_s}s mode={rt_move_mode} corr={'on' if args.corr_enable else 'off'}"
        )
        if args.cut_direction == "flange_z":
            print(
                f"[rt] motion: flange normal d={args.press_normal_mm:+.3f}mm; "
                f"slice dZ_flange={args.cut_move_mm:+.3f}mm, drag dX_base={args.cut_drag_x_mm:+.3f}mm"
            )
        else:
            print(
                f"[rt] motion: flange normal d={args.press_normal_mm:+.3f}mm; "
                f"slice dY_base={args.cut_move_mm:+.3f}mm, drag dX_base={args.cut_drag_x_mm:+.3f}mm"
            )
        if args.rt_start_move_mode == "cartesianImpedance":
            print(
                f"[stiff] K=[{args.kx}, {args.ky}, {args.kz}, {args.krx}, {args.kry}, {args.krz}] forceY={abs(args.cut_force_n)}N"
            )

        time.sleep(0.05)
        try:
            rt_start_move_with_fcstart_fallback(
                rt,
                rt_move_mode,
                label="demo_cut_tofu",
                robot=robot,
            )
        except RuntimeError:
            show_state(robot, "startMove failed (first attempt)")
            dump_controller_errors(robot, n=12)
            print(
                "[hint] 若日志含 FcStart failed / 力控开启失败：请去掉 --fc-start-once，"
                "或按提示检查负载/力传感器零点/关节软限位。"
            )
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
                rt,
                retry_mode,
                label="demo_cut_tofu(retry)",
                robot=robot,
            )
            rt_move_mode = retry_mode
        rt.startLoop(False)

        applied_for_cycle = -1
        thresh_m = args.corr_thresh_mm / 1000.0
        max_m = args.corr_max_mm / 1000.0
        front_insert_extra_s = front_insert_extra_steps * dt
        tail_insert_extra_s = tail_insert_extra_steps * dt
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

            # The controller can silently stop invoking the RT callback; surface that early.
            if idx != last_idx:
                last_idx = idx
                last_idx_ts = now
            elif (now - last_idx_ts) >= 1.5:
                show_state(robot, "idx stalled (rt loop not progressing)")
                dump_controller_errors(robot, n=20)
                raise RuntimeError(
                    f"RT idx stalled at {idx} for {(now - last_idx_ts):.2f}s; "
                    "controller likely refused/aborted RT loop. See controller errors above."
                )

            # 在 end_hold 段开始后采样 tcpPose_m 误差，判断断电前是否已贴近目标
            if (
                args.pre_poweroff_samples > 0
                and not printed_pre_poweroff
                and idx >= total_steps_cycles
            ):
                printed_pre_poweroff = True
                last_ci = int(args.cycles - 1)
                target = _anchor_mat_for_cycle(last_ci)
                # end_hold 的目标与回调一致：最后一圈若做了 corr，则保持修正后的 anchor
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
                        ex, ey, ez = (
                            target_xyz[0] - mx,
                            target_xyz[1] - my,
                            target_xyz[2] - mz,
                        )
                        print(
                            f"[pre-poweroff] {k+1}/{args.pre_poweroff_samples}: "
                            f"meas=({mx:.6f},{my:.6f},{mz:.6f}) "
                            f"err(mm)=({ex*1000.0:+.3f},{ey*1000.0:+.3f},{ez*1000.0:+.3f})"
                        )
                    time.sleep(float(args.pre_poweroff_interval_s))

            if args.corr_enable and idx < total_steps_cycles:
                ii = max(0, idx - 1)
                ci = int(bisect_right(cycle_step_offsets, ii) - 1)
                if ci < 0:
                    ci = 0
                if ci >= int(args.cycles):
                    ci = int(args.cycles - 1)
                r = int(ii - cycle_step_offsets[ci])
                settle_start = press_normal_steps + cut_steps + retract_normal_steps + ret_steps
                if ci == front_last_ci:
                    settle_start += (2 * addition_steps + back_finish_steps)
                settle_end = settle_start + corr_settle_steps
                # once per cycle near settle end
                if (
                    corr_settle_steps > 0
                    and settle_start <= r < settle_end
                    and ci != applied_for_cycle
                ):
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

            # watchdog
            slice_rt_s = (
                (args.press_normal_duration_s if has_normal_press else 0.0)
                + args.cut_duration_s
                + (args.retract_normal_duration_s if has_normal_press else 0.0)
                + args.return_duration_s
            )
            if elapsed > (
                args.cycles
                * (
                    slice_rt_s
                    + (step_seg_s if has_step else 0.0)
                    + args.between_s
                    + args.corr_settle_s
                    + args.corr_duration_s
                    + args.corr_hold_s
                )
                + front_insert_extra_s
                + tail_insert_extra_s
                + args.end_hold_s
                + 20.0
            ):
                raise RuntimeError("RT loop 超时：回调未按预期完成")
            time.sleep(0.01)

        # Sample actual end pose once only when tcpPose_m is subscribed.
        if need_tcp_pose:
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
            # Planned final hold target xyz (same as callback end_hold target, without printing corr separately)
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
