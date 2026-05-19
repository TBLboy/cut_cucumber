#!/usr/bin/env python3
"""
流程脚本（每轮）：
1) 沿法兰法向 +1cm，连续 3 次
2) 沿法兰法向反方向 -1cm，连续 3 次
3) 沿基坐标系 Y 方向 +3cm
共执行 5 轮（可通过参数覆盖）。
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


def get_pose(robot: LbotRobot, arm: LbotArm):
    pose = robot.get_cartesian_pose(arm)
    if not pose:
        return None
    pos, eul = pose
    return (
        float(pos.x),
        float(pos.y),
        float(pos.z),
        float(eul.x),
        float(eul.y),
        float(eul.z),
    )


def move_linear(
    robot: LbotRobot,
    arm: LbotArm,
    target_xyz: tuple[float, float, float],
    keep_rpy: tuple[float, float, float],
    speed: float,
    accel: float,
    block: bool,
    tag: str,
) -> bool:
    target_pos = LbotPosition(*target_xyz)
    target_eul = LbotEuler(*keep_rpy)
    ok = robot.linear_move_to_pose(
        arm, target_pos, target_eul, speed=speed, accel=accel, block=block
    )
    print(
        f"{tag}: {'ok' if ok else 'failed'} "
        f"target=({target_xyz[0]:.4f}, {target_xyz[1]:.4f}, {target_xyz[2]:.4f})"
    )
    if not ok:
        print(f"  error: {robot.get_last_error()}")
    return ok


def enforce_joint7_lock(
    robot: LbotRobot,
    arm: LbotArm,
    joint7_ref: float,
    speed: float,
    accel: float,
    block: bool,
    tol_rad: float = 1e-3,
) -> bool:
    """将第7关节回补到参考值，尽量保持 J7 不动。"""
    joints = robot.get_joint_positions(arm)
    if not joints or len(joints) != 7:
        print("failed to read joints for J7 lock")
        return False

    curr_j7 = float(joints[6])
    if abs(curr_j7 - joint7_ref) <= tol_rad:
        return True

    target = [float(v) for v in joints]
    target[6] = float(joint7_ref)
    ok = robot.move_to_joint_target(
        arm, target, speed=max(0.01, speed), accel=max(0.01, accel), block=block
    )
    if not ok:
        print(f"J7 lock correction failed: {robot.get_last_error()}")
        return False
    print(
        f"J7 corrected: {curr_j7:.6f} -> {joint7_ref:.6f} rad "
        f"(delta={curr_j7 - joint7_ref:+.6f})"
    )
    return True


def run_cycle(
    robot: LbotRobot,
    arm: LbotArm,
    flange_step: float,
    base_y_step: float,
    speed: float,
    accel: float,
    block: bool,
    settle_s: float,
    cycle_idx: int,
    joint7_ref: float,
    joint7_lock_tol: float,
) -> bool:
    # Step A: +法向 3 次，每次 1cm（默认）
    for i in range(3):
        pose = get_pose(robot, arm)
        if pose is None:
            print("get pose failed before +normal step")
            return False
        x, y, z, r, p, yw = pose
        rot = rpy_to_rot(r, p, yw)
        nz = (rot[0][2], rot[1][2], rot[2][2])
        t = (x + flange_step * nz[0], y + flange_step * nz[1], z + flange_step * nz[2])
        if not move_linear(
            robot,
            arm,
            target_xyz=t,
            keep_rpy=(r, p, yw),
            speed=speed,
            accel=accel,
            block=block,
            tag=f"[cycle {cycle_idx}] stepA(+normal) #{i + 1}",
        ):
            return False
        if not enforce_joint7_lock(
            robot,
            arm,
            joint7_ref,
            speed=speed,
            accel=accel,
            block=block,
            tol_rad=joint7_lock_tol,
        ):
            return False
        time.sleep(max(0.0, settle_s))

    # Step B: -法向 3 次，每次 1cm（默认）
    for i in range(3):
        pose = get_pose(robot, arm)
        if pose is None:
            print("get pose failed before -normal step")
            return False
        x, y, z, r, p, yw = pose
        rot = rpy_to_rot(r, p, yw)
        nz = (rot[0][2], rot[1][2], rot[2][2])
        t = (x - flange_step * nz[0], y - flange_step * nz[1], z - flange_step * nz[2])
        if not move_linear(
            robot,
            arm,
            target_xyz=t,
            keep_rpy=(r, p, yw),
            speed=speed,
            accel=accel,
            block=block,
            tag=f"[cycle {cycle_idx}] stepB(-normal) #{i + 1}",
        ):
            return False
        if not enforce_joint7_lock(
            robot,
            arm,
            joint7_ref,
            speed=speed,
            accel=accel,
            block=block,
            tol_rad=joint7_lock_tol,
        ):
            return False
        time.sleep(max(0.0, settle_s))

    # Step C: 基坐标系 Y 方向 +3cm（默认）
    pose = get_pose(robot, arm)
    if pose is None:
        print("get pose failed before +baseY step")
        return False
    x, y, z, r, p, yw = pose
    t = (x, y + base_y_step, z)
    if not move_linear(
        robot,
        arm,
        target_xyz=t,
        keep_rpy=(r, p, yw),
        speed=speed,
        accel=accel,
        block=block,
        tag=f"[cycle {cycle_idx}] stepC(+baseY)",
    ):
        return False
    if not enforce_joint7_lock(
        robot,
        arm,
        joint7_ref,
        speed=speed,
        accel=accel,
        block=block,
        tol_rad=joint7_lock_tol,
    ):
        return False
    time.sleep(max(0.0, settle_s))
    return True


def main() -> int:
    parser = argparse.ArgumentParser(
        description="先沿法兰法向，再沿基坐标系 xyz，循环执行（右臂）"
    )
    parser.add_argument("--ip", default="192.168.10.21", help="机器人控制器IP")
    parser.add_argument(
        "--arm",
        choices=("right", "left"),
        default="right",
        help="选择机械臂（默认 right）",
    )
    parser.add_argument(
        "--flange-step",
        type=float,
        default=0.01,
        help="法向单步位移（米），默认 0.01（1cm）",
    )
    parser.add_argument("--base-y-step", type=float, default=0.03, help="每轮基坐标系 Y 位移（米），默认 0.03（3cm）")
    parser.add_argument("--speed", type=float, default=0.03, help="线性运动速度")
    parser.add_argument("--accel", type=float, default=0.02, help="线性运动加速度")
    parser.add_argument("--loops", type=int, default=5, help="循环轮数（>=1），默认 5")
    parser.add_argument(
        "--settle",
        type=float,
        default=0.12,
        help="每步后等待稳定时长（秒）",
    )
    parser.add_argument("--non-block", action="store_true", help="非阻塞执行")
    parser.add_argument(
        "--joint7-lock-tol",
        type=float,
        default=1e-3,
        help="第7轴锁定容差(rad)，默认 1e-3",
    )
    args = parser.parse_args()

    if args.loops < 1:
        print("loops 必须 >= 1")
        return 2

    arm = LbotArm.RIGHT_ARM if args.arm == "right" else LbotArm.LEFT_ARM
    robot = LbotRobot(args.ip)
    try:
        if not robot.connect():
            print(f"connect failed: {robot.get_last_error()}")
            return 1

        try:
            robot.enable_arm(arm, True)
        except Exception:
            pass

        joints0 = robot.get_joint_positions(arm)
        if not joints0 or len(joints0) != 7:
            print("failed to read initial joints")
            return 4
        joint7_ref = float(joints0[6])
        print(f"J7 lock enabled, reference={joint7_ref:.6f} rad")

        for i in range(1, args.loops + 1):
            ok = run_cycle(
                robot=robot,
                arm=arm,
                flange_step=args.flange_step,
                base_y_step=args.base_y_step,
                speed=args.speed,
                accel=args.accel,
                block=(not args.non_block),
                settle_s=args.settle,
                cycle_idx=i,
                joint7_ref=joint7_ref,
                joint7_lock_tol=args.joint7_lock_tol,
            )
            if not ok:
                return 3

        print("all cycles done")
        return 0
    finally:
        robot.disconnect()


if __name__ == "__main__":
    raise SystemExit(main())
