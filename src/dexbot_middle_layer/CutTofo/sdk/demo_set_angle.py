#!/usr/bin/env python3
"""
仅设置法兰法向与地面的夹角（与 demo_set_angle_and_distance 相同的姿态约束），
不改变 TCP 位置：目标位姿为当前 (x,y,z) + 解算后的锁定欧拉角。

- TARGET_FLANGE_GROUND_ANGLE_DEG：目标法向-地面角（度）；None 表示不动作
- PREALIGN_TOOL_X_PARALLEL_BASE_X：与预对刀 demo 一致，可选 tool X ∥ base X

通过多 seed IK + 位置强约束优选关节解，尽量保持末端位置不变。
"""

import math
import os
import sys
from pathlib import Path
from typing import Optional

os.environ.setdefault("DEXBOT_ARM_BACKEND", "lbot")


def _setup_path():
    candidates = []
    env_override = os.environ.get("LBOT_PYTHON_API_DIR", "").strip()
    if env_override:
        candidates.append(Path(env_override))
    here = Path(__file__).resolve()
    src_root = here.parents[2]
    api_root = (
        src_root
        / "dexbot_bottom_layer"
        / "dexbot_bottom_layer"
        / "lbot_catch"
        / "arm_api"
        / "Python"
    )
    lbot_catch_root = src_root / "dexbot_bottom_layer" / "dexbot_bottom_layer" / "lbot_catch"
    candidates.extend([api_root, lbot_catch_root])
    for c in candidates:
        if c.is_dir():
            p = str(c)
            if p not in sys.path:
                sys.path.insert(0, p)
    if not api_root.is_dir():
        raise RuntimeError("未找到 lbot Python API 路径")


_setup_path()
from lbot.lbot_robot import LbotArm, LbotEuler, LbotPosition, LbotRobot

# -------------------- 连接 --------------------
ROBOT_IP = "192.168.10.21"
ARM_SIDE = "right"

MOVE_SPEED = 0.15
MOVE_ACCEL = 0.075

JERK_PERCENT = 0.01
ACC_PERCENT = 0.06

TARGET_FLANGE_GROUND_ANGLE_DEG: Optional[float] = 60.0
PREALIGN_TOOL_X_PARALLEL_BASE_X = True

# 角度已足够接近则跳过运动（度）
ANGLE_SKIP_TOL_DEG = 0.15

# IK 评分：位置偏差权重大，且仅姿态任务下位置容差更严（m）
POSE_ERR_TOL_M = 0.0005
POSE_ERR_WEIGHT = 10000.0

IK_SEED_J7_SCAN_DEG = (
    0,
    20,
    -20,
    40,
    -40,
    60,
    -60,
    90,
    -90,
    120,
    -120,
    150,
    -150,
    180,
    -180,
)

LOCK_JOINT_IDS = (1, 6, 7)
LOCK_JOINT_WEIGHT = 20.0
NORMAL_JOINT_WEIGHT = 1.0


def set_jerk_control(robot, acc_percent=ACC_PERCENT, jerk_percent=JERK_PERCENT):
    try:
        if hasattr(robot, "adjust_acceleration"):
            return bool(robot.adjust_acceleration(acc_percent, jerk_percent))
    except Exception as e:
        print(f"[Jerk] 异常: {e}")
    return False


def restore_default_jerk(robot):
    try:
        if hasattr(robot, "adjust_acceleration"):
            robot.adjust_acceleration(1.0, 1.0)
    except Exception:
        pass


def rpy_to_rot(r, p, y):
    cr, sr = math.cos(r), math.sin(r)
    cp, sp = math.cos(p), math.sin(p)
    cy, sy = math.cos(y), math.sin(y)
    return [
        [cy * cp, cy * sp * sr - sy * cr, cy * sp * cr + sy * sr],
        [sy * cp, sy * sp * sr + cy * cr, sy * sp * cr - cy * sr],
        [-sp, cp * sr, cp * cr],
    ]


def flange_normal_in_base_from_euler(eul: LbotEuler, use_flange_plus_z_as_normal: bool = True):
    rot = rpy_to_rot(eul.x, eul.y, eul.z)
    sx, sy, sz = rot[0][2], rot[1][2], rot[2][2]
    if not use_flange_plus_z_as_normal:
        sx, sy, sz = -sx, -sy, -sz
    ln = math.sqrt(sx * sx + sy * sy + sz * sz)
    if ln < 1e-12:
        return 0.0, 0.0, 1.0
    return sx / ln, sy / ln, sz / ln


def angle_line_to_plane_deg(nx, ny, nz, px, py, pz):
    pl = math.sqrt(px * px + py * py + pz * pz)
    if pl < 1e-12:
        return float("nan")
    px, py, pz = px / pl, py / pl, pz / pl
    c = abs(nx * px + ny * py + nz * pz)
    c = max(0.0, min(1.0, c))
    return math.degrees(math.asin(c))


def calc_ground_angle_from_eul(eul: LbotEuler) -> float:
    nx, ny, nz = flange_normal_in_base_from_euler(eul, use_flange_plus_z_as_normal=True)
    return angle_line_to_plane_deg(nx, ny, nz, 0.0, 0.0, 1.0)


def _wrap_to_pi(a: float) -> float:
    return math.atan2(math.sin(a), math.cos(a))


def _ang_dist(a: float, b: float) -> float:
    return abs(_wrap_to_pi(a - b))


def solve_locked_eul_for_target(base_eul: LbotEuler, target_angle_deg: Optional[float]) -> LbotEuler:
    if target_angle_deg is None:
        return LbotEuler(base_eul.x, base_eul.y, base_eul.z)

    target = max(0.0, min(90.0, float(target_angle_deg)))
    r, y = base_eul.x, base_eul.z
    cabs = abs(math.cos(r))
    if cabs < 1e-6:
        print("[角度控制] WARN: roll接近90°，无法稳定反解，退回当前姿态")
        return LbotEuler(base_eul.x, base_eul.y, base_eul.z)

    nz_abs = math.sin(math.radians(target))
    cp_abs = nz_abs / cabs
    if cp_abs > 1.0:
        print("[角度控制] WARN: 目标角超出当前roll可达范围，退回当前姿态")
        return LbotEuler(base_eul.x, base_eul.y, base_eul.z)

    p1 = math.acos(max(0.0, min(1.0, cp_abs)))
    p2 = -p1
    p = p1 if abs(p1 - base_eul.y) <= abs(p2 - base_eul.y) else p2
    solved = LbotEuler(r, p, y)

    got = calc_ground_angle_from_eul(solved)
    print(
        f"[角度控制] target={target:.3f}°, solved={got:.3f}°, "
        f"eul=({solved.x:.4f},{solved.y:.4f},{solved.z:.4f})"
    )
    return solved


def solve_prealign_eul(base_eul: LbotEuler, target_angle_deg: Optional[float]) -> LbotEuler:
    if not PREALIGN_TOOL_X_PARALLEL_BASE_X:
        return solve_locked_eul_for_target(base_eul, target_angle_deg)

    target = (
        calc_ground_angle_from_eul(base_eul)
        if target_angle_deg is None
        else max(0.0, min(90.0, float(target_angle_deg)))
    )
    roll_abs = math.acos(max(0.0, min(1.0, math.sin(math.radians(target)))))
    roll_candidates = [roll_abs, -roll_abs, math.pi - roll_abs, -math.pi + roll_abs]
    roll = min(roll_candidates, key=lambda v: _ang_dist(v, base_eul.x))

    yaw_candidates = [0.0, math.pi, -math.pi]
    yaw = min(yaw_candidates, key=lambda v: _ang_dist(v, base_eul.z))
    solved = LbotEuler(roll, 0.0, yaw)

    rot = rpy_to_rot(solved.x, solved.y, solved.z)
    tool_x = (rot[0][0], rot[1][0], rot[2][0])
    got = calc_ground_angle_from_eul(solved)
    print(
        f"[姿态约束] toolX∥baseX=True, target={target:.3f}°, solved={got:.3f}°, "
        f"toolX=({tool_x[0]:.4f},{tool_x[1]:.4f},{tool_x[2]:.4f})"
    )
    return solved


def score_ik_candidate(robot, arm, prev_joints, candidate_joints, target_pos):
    lock_idxs = {i - 1 for i in LOCK_JOINT_IDS}
    joint_cost = 0.0
    for idx, (a, b) in enumerate(zip(prev_joints, candidate_joints)):
        w = LOCK_JOINT_WEIGHT if idx in lock_idxs else NORMAL_JOINT_WEIGHT
        joint_cost += w * abs(b - a)

    fk = robot.compute_forward_kinematics(arm, candidate_joints)
    if not fk:
        return float("inf")
    pos_fk, _eul_fk = fk
    ex = pos_fk.x - target_pos.x
    ey = pos_fk.y - target_pos.y
    ez = pos_fk.z - target_pos.z
    pose_err = math.sqrt(ex * ex + ey * ey + ez * ez)
    if pose_err > POSE_ERR_TOL_M:
        joint_cost += POSE_ERR_WEIGHT * pose_err
    return joint_cost + POSE_ERR_WEIGHT * pose_err


def solve_ik_with_multi_seeds(robot, arm, target_pos, target_eul, seed_joints, label):
    base = list(seed_joints)
    seed_list = [base]

    for ddeg in IK_SEED_J7_SCAN_DEG:
        cand = list(base)
        cand[6] = base[6] + math.radians(ddeg)
        seed_list.append(cand)

    for ddeg in (10, -10, 20, -20):
        cand = list(base)
        cand[4] = base[4] + math.radians(ddeg)
        cand[5] = base[5] - math.radians(ddeg)
        seed_list.append(cand)

    best = None
    best_score = None

    for i, seed in enumerate(seed_list, start=1):
        solved = robot.compute_inverse_kinematics(
            arm, target_pos, target_eul, initial_joints=seed
        )
        if solved:
            score = score_ik_candidate(robot, arm, seed_joints, solved, target_pos)
            if best is None or score < best_score:
                best = solved
                best_score = score
                if i > 1:
                    print(f"[{label}] IK候选seed#{i} score={score:.4f}")
    return best


def move_to_cartesian_via_ik(robot, arm, target_pos, target_eul, speed, accel, label, seed_joints):
    ik_joints = solve_ik_with_multi_seeds(
        robot, arm, target_pos, target_eul, seed_joints, label
    )
    if not ik_joints:
        print(f"[{label}] ERROR: IK求解失败")
        return False, seed_joints

    ok = robot.move_to_joint_target(arm, ik_joints, speed=speed, accel=accel, block=True)
    if not ok:
        print(f"[{label}] ERROR: move_to_joint_target failed: {robot.get_last_error()}")
        return False, seed_joints

    return True, list(ik_joints)


def main():
    if TARGET_FLANGE_GROUND_ANGLE_DEG is None:
        print("[INFO] TARGET_FLANGE_GROUND_ANGLE_DEG=None，不执行角度设定，退出")
        raise SystemExit(0)

    arm = LbotArm.RIGHT_ARM if ARM_SIDE == "right" else LbotArm.LEFT_ARM
    robot = LbotRobot(ROBOT_IP)
    if not robot.connect():
        print(f"[ERROR] connect failed: {robot.get_last_error()}")
        raise SystemExit(1)

    try:
        print("=" * 60)
        print("demo_set_angle：固定 TCP 位置，仅调整法兰法向-地面角（+ 可选 toolX∥baseX）")
        print("=" * 60)

        pose = robot.get_cartesian_pose(arm)
        if not pose:
            print("[ERROR] get_cartesian_pose failed")
            raise SystemExit(1)
        pos0, eul0 = pose
        # 数值快照，避免 SDK 对象在运动后原地更新导致参考漂移
        hold_pos = LbotPosition(float(pos0.x), float(pos0.y), float(pos0.z))

        ang_before = calc_ground_angle_from_eul(eul0)
        print(
            f"[起点] pos=({hold_pos.x:.6f}, {hold_pos.y:.6f}, {hold_pos.z:.6f}) "
            f"法向-地面角={ang_before:.3f}°"
        )
        print(f"[目标] 法向-地面角={float(TARGET_FLANGE_GROUND_ANGLE_DEG):.3f}°")

        tgt_angle = float(TARGET_FLANGE_GROUND_ANGLE_DEG)
        if abs(ang_before - tgt_angle) <= ANGLE_SKIP_TOL_DEG:
            print(f"[跳过] 当前角与目标差≤{ANGLE_SKIP_TOL_DEG}°，无需运动")
            raise SystemExit(0)

        fixed_eul = solve_prealign_eul(eul0, TARGET_FLANGE_GROUND_ANGLE_DEG)

        set_jerk_control(robot, ACC_PERCENT, JERK_PERCENT)

        seed = robot.get_joint_positions(arm)
        if not seed:
            print("[ERROR] get_joint_positions failed")
            raise SystemExit(1)

        ok, _ = move_to_cartesian_via_ik(
            robot,
            arm,
            hold_pos,
            fixed_eul,
            MOVE_SPEED,
            MOVE_ACCEL,
            "仅姿态-固定位置",
            seed,
        )
        if not ok:
            raise SystemExit(1)

        joints_after = robot.get_joint_positions(arm)
        fk = (
            robot.compute_forward_kinematics(arm, joints_after)
            if joints_after
            else None
        )
        if fk:
            pos_fk, eul_fk = fk
            dx = pos_fk.x - hold_pos.x
            dy = pos_fk.y - hold_pos.y
            dz = pos_fk.z - hold_pos.z
            err = math.sqrt(dx * dx + dy * dy + dz * dz)
            ang_after = calc_ground_angle_from_eul(eul_fk)
            print(
                f"[结果] TCP位置偏差={err * 1000:.3f}mm (dx={dx * 1000:.3f}, dy={dy * 1000:.3f}, dz={dz * 1000:.3f})"
            )
            print(f"[结果] 法向-地面角={ang_after:.3f}° (目标≈{tgt_angle:.3f}°)")

        print("[完成] 角度设定结束。")
    finally:
        restore_default_jerk(robot)
        robot.disconnect()
        print("[断开] 已断开连接")


if __name__ == "__main__":
    main()
