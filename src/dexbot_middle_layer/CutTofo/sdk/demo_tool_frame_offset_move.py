#!/usr/bin/env python3
"""
设置工具坐标系 + 基于工具坐标系位移 + 读取法兰坐标（右臂示例）
"""

import argparse
import math
import os
import sys
import time
from pathlib import Path


def _setup_lbot_python_path() -> None:
    """确保可导入 lbot Python API。"""
    candidates = []

    env_override = os.environ.get("LBOT_PYTHON_API_DIR", "").strip()
    if env_override:
        candidates.append(Path(env_override))

    here = Path(__file__).resolve()
    src_root = here.parents[2]
    candidates.append(
        src_root
        / "dexbot_bottom_layer"
        / "dexbot_bottom_layer"
        / "lbot_catch"
        / "arm_api"
        / "Python"
    )

    for c in candidates:
        if c.is_dir():
            p = str(c)
            if p not in sys.path:
                sys.path.insert(0, p)
            return

    raise RuntimeError(
        "未找到 lbot Python API 路径，请设置环境变量 LBOT_PYTHON_API_DIR"
    )


_setup_lbot_python_path()
from lbot.lbot_robot import LbotArm, LbotEuler, LbotPosition, LbotRobot  # noqa: E402


def rpy_to_rot(roll: float, pitch: float, yaw: float) -> list[list[float]]:
    """欧拉角(xyz) -> 旋转矩阵 Rz(yaw)*Ry(pitch)*Rx(roll)。"""
    cr, sr = math.cos(roll), math.sin(roll)
    cp, sp = math.cos(pitch), math.sin(pitch)
    cy, sy = math.cos(yaw), math.sin(yaw)
    return [
        [cy * cp, cy * sp * sr - sy * cr, cy * sp * cr + sy * sr],
        [sy * cp, sy * sp * sr + cy * cr, sy * sp * cr - cy * sr],
        [-sp, cp * sr, cp * cr],
    ]


def mat_vec_mul(r: list[list[float]], v: list[float]) -> list[float]:
    return [
        r[0][0] * v[0] + r[0][1] * v[1] + r[0][2] * v[2],
        r[1][0] * v[0] + r[1][1] * v[1] + r[1][2] * v[2],
        r[2][0] * v[0] + r[2][1] * v[1] + r[2][2] * v[2],
    ]


def set_tool_frame(
    robot: LbotRobot,
    arm: LbotArm,
    tool_name: str,
    tx: float,
    ty: float,
    tz: float,
    r: float,
    p: float,
    y: float,
) -> bool:
    """设置并切换到指定工具坐标系。"""
    tool_pos = LbotPosition(tx, ty, tz)
    tool_eul = LbotEuler(r, p, y)

    ok = robot.set_tool_frame(arm, tool_name, tool_pos, tool_eul)
    if not ok:
        print(f"set_tool_frame failed: {robot.get_last_error()}")
        return False

    ok = robot.change_tool_frame(arm, tool_name)
    if not ok:
        print(f"change_tool_frame failed: {robot.get_last_error()}")
        return False

    print(
        f"tool frame active: {tool_name}, "
        f"offset=({tx:.4f}, {ty:.4f}, {tz:.4f}) m, "
        f"euler=({r:.4f}, {p:.4f}, {y:.4f}) rad"
    )
    return True


def get_flange_pose(robot: LbotRobot, arm: LbotArm):
    """读取法兰坐标（位置+欧拉角）。

    说明：
    - 在该 API 中通常通过 get_cartesian_pose 获取末端位姿。
    - 当工具坐标系与法兰重合（偏移为0）时，即可视作法兰位姿。
    """
    pose = robot.get_cartesian_pose(arm)
    if not pose:
        print("get_flange_pose failed")
        return None
    pos, eul = pose
    print(
        f"flange pose: pos=({pos.x:.4f}, {pos.y:.4f}, {pos.z:.4f}) m, "
        f"euler=({eul.x:.4f}, {eul.y:.4f}, {eul.z:.4f}) rad"
    )
    return pose


def _dist3(a: list[float], b: list[float]) -> float:
    return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2)


def get_stable_pose(
    robot: LbotRobot,
    arm: LbotArm,
    samples: int = 3,
    interval_s: float = 0.03,
) -> tuple[LbotPosition, LbotEuler] | None:
    """短时间多次采样，取稳定的最新位姿，降低状态延迟抖动。"""
    last = None
    for _ in range(max(1, samples)):
        pose = robot.get_cartesian_pose(arm)
        if pose:
            last = pose
        time.sleep(max(0.0, interval_s))
    return last


def move_by_tool_delta(
    robot: LbotRobot,
    arm: LbotArm,
    dx: float,
    dy: float,
    dz: float,
    speed: float,
    accel: float,
    block: bool,
    linear: bool,
    min_delta_m: float,
) -> bool:
    """按工具坐标系位移（dx,dy,dz）进行运动。

    为降低“先抽一下”现象，默认采用两段式：
    1) 预对齐小步（1mm）：speed=0.01, accel=0.005
    2) 正式主段（剩余位移）：speed=0.03, accel=0.02
    """
    current = get_stable_pose(robot, arm)
    if not current:
        print("get current pose failed")
        return False
    pos, eul = current

    cmd_delta_norm = math.sqrt(dx * dx + dy * dy + dz * dz)
    if cmd_delta_norm < min_delta_m:
        print(
            f"skip move: tool delta too small ({cmd_delta_norm:.6f} m < {min_delta_m:.6f} m)"
        )
        return True

    rot = rpy_to_rot(eul.x, eul.y, eul.z)
    delta_base = mat_vec_mul(rot, [dx, dy, dz])

    target_pos = LbotPosition(
        pos.x + delta_base[0],
        pos.y + delta_base[1],
        pos.z + delta_base[2],
    )
    target_eul = LbotEuler(eul.x, eul.y, eul.z)

    now_xyz = [pos.x, pos.y, pos.z]
    tgt_xyz = [target_pos.x, target_pos.y, target_pos.z]
    err = _dist3(now_xyz, tgt_xyz)
    print(
        f"current_base=({pos.x:.4f}, {pos.y:.4f}, {pos.z:.4f}) "
        f"target_base=({target_pos.x:.4f}, {target_pos.y:.4f}, {target_pos.z:.4f}) "
        f"err={err:.6f} m"
    )
    if err < min_delta_m:
        print(f"skip move: target too close (< {min_delta_m:.6f} m)")
        return True

    # 预对齐小步 + 正式直线段（用户指定参数）
    pre_step = 0.001  # 1mm
    pre_speed = 0.01
    pre_accel = 0.005
    main_speed = 0.03
    main_accel = 0.02

    def _send(target_p: LbotPosition, target_o: LbotEuler, s: float, a: float) -> bool:
        if linear:
            return robot.linear_move_to_pose(
                arm, target_p, target_o, speed=s, accel=a, block=block
            )
        return robot.move_to_pose_target(
            arm, target_p, target_o, speed=s, accel=a, block=block
        )

    # 段1：预对齐（沿同方向的小步）
    if cmd_delta_norm > pre_step + min_delta_m:
        scale = pre_step / cmd_delta_norm
        p1 = LbotPosition(
            pos.x + delta_base[0] * scale,
            pos.y + delta_base[1] * scale,
            pos.z + delta_base[2] * scale,
        )
        e1 = target_eul
        ok = _send(p1, e1, pre_speed, pre_accel)
        if not ok:
            print(f"pre-align failed: {robot.get_last_error()}")
            return False
        time.sleep(0.12)

        # 刷新当前位姿，避免用旧状态直接拼第二段
        current2 = get_stable_pose(robot, arm)
        if not current2:
            print("get pose after pre-align failed")
            return False
        pos2, eul2 = current2
        rot2 = rpy_to_rot(eul2.x, eul2.y, eul2.z)
        rem_tool = [dx * (1.0 - scale), dy * (1.0 - scale), dz * (1.0 - scale)]
        rem_base = mat_vec_mul(rot2, rem_tool)
        p2 = LbotPosition(pos2.x + rem_base[0], pos2.y + rem_base[1], pos2.z + rem_base[2])
        e2 = LbotEuler(eul2.x, eul2.y, eul2.z)
        ok = _send(p2, e2, main_speed, main_accel)
        if not ok:
            print(f"main-line failed: {robot.get_last_error()}")
            return False
    else:
        # 位移很小，直接一段
        ok = _send(target_pos, target_eul, main_speed, main_accel)
        if not ok:
            print(f"move_by_tool_delta failed: {robot.get_last_error()}")
            return False

    print(
        f"tool-delta move ok: d_tool=({dx:.4f}, {dy:.4f}, {dz:.4f}) m, "
        f"target_base=({target_pos.x:.4f}, {target_pos.y:.4f}, {target_pos.z:.4f})"
    )
    return True


def main() -> int:
    parser = argparse.ArgumentParser(
        description="设置工具坐标系并按工具坐标系位移（右臂）"
    )
    parser.add_argument("--ip", default="192.168.10.21", help="机器人控制器IP")
    parser.add_argument("--tool-name", default="flange_tool", help="工具坐标系名称")
    parser.add_argument("--tx", type=float, default=0.0, help="工具x偏移(m)")
    parser.add_argument("--ty", type=float, default=0.0, help="工具y偏移(m)")
    parser.add_argument("--tz", type=float, default=0.0, help="工具z偏移(m)")
    parser.add_argument("--roll", type=float, default=0.0, help="工具roll偏移(rad)")
    parser.add_argument("--pitch", type=float, default=0.0, help="工具pitch偏移(rad)")
    parser.add_argument("--yaw", type=float, default=0.0, help="工具yaw偏移(rad)")
    parser.add_argument("--dx", type=float, default=0.02, help="工具系X位移(m)")
    parser.add_argument("--dy", type=float, default=0.0, help="工具系Y位移(m)")
    parser.add_argument("--dz", type=float, default=0.0, help="工具系Z位移(m)")
    parser.add_argument("--speed", type=float, default=0.15, help="运动速度")
    parser.add_argument("--accel", type=float, default=0.08, help="运动加速度")
    parser.add_argument(
        "--mode",
        choices=("linear", "pose"),
        default="linear",
        help="运动模式：linear=直线(默认), pose=关节插值",
    )
    parser.add_argument(
        "--min-delta",
        type=float,
        default=0.002,
        help="最小位移阈值(m)，低于该值跳过运动，默认2mm",
    )
    parser.add_argument("--non-block", action="store_true", help="非阻塞执行")
    args = parser.parse_args()

    robot = LbotRobot(args.ip)
    try:
        if not robot.connect():
            print(f"connect failed: {robot.get_last_error()}")
            return 1

        arm = LbotArm.RIGHT_ARM
        try:
            robot.enable_arm(arm, True)
        except Exception:
            pass

        if not set_tool_frame(
            robot,
            arm,
            args.tool_name,
            args.tx,
            args.ty,
            args.tz,
            args.roll,
            args.pitch,
            args.yaw,
        ):
            return 2

        get_flange_pose(robot, arm)

        if not move_by_tool_delta(
            robot,
            arm,
            args.dx,
            args.dy,
            args.dz,
            speed=args.speed,
            accel=args.accel,
            block=(not args.non_block),
            linear=(args.mode == "linear"),
            min_delta_m=max(0.0, args.min_delta),
        ):
            return 3

        get_flange_pose(robot, arm)
        return 0
    finally:
        robot.disconnect()


if __name__ == "__main__":
    raise SystemExit(main())
