#!/usr/bin/env python3
"""
切前初始位姿设定（从 demo_cut_smooth_up.py 抽出）

功能：
- 按环境模型将 TCP 高度调到：地面 + 台面 + 工件 + 安全间隙
- 法兰法向（+Z）与基座 XY 平面（地面）夹角锁定到 TARGET_FLANGE_GROUND_ANGLE_DEG
- 可选：工具坐标系 X 轴平行基坐标系 X 轴（PREALIGN_TOOL_X_PARALLEL_BASE_X）
- 使用多 seed IK + 关节权重优选解，经 move_to_joint_target 到位

不包含：下切、回刀、平移、深度闭环、轨迹缓存等。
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
ARM_SIDE = "right"  # "right" / "left"

MOVE_SPEED = 0.15
MOVE_ACCEL = 0.075

JERK_PERCENT = 0.01
ACC_PERCENT = 0.06

# 法兰法向与地面夹角（度）；None 表示保持当前姿态角并只做高度
TARGET_FLANGE_GROUND_ANGLE_DEG: Optional[float] = 60.0
PREALIGN_TOOL_X_PARALLEL_BASE_X = True

# 预对刀高度模型（m）
BASE_GROUND_Z = -1.2437
CUT_TABLE_HEIGHT = 0.655
WORKPIECE_HEIGHT = 0.06
CLEARANCE_ABOVE_WORKPIECE = 0.145

PREALIGN_Z_TOL = 0.0005
PREALIGN_LIFT_STEP = 0.03
# 仅姿态校正：与目标姿态欧拉差超过此值再发一次 IK
PREALIGN_EUL_TOL_RAD = 0.02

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
POSE_ERR_WEIGHT = 10000.0
POSE_ERR_TOL_M = 0.0015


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
        f"[预对刀约束] toolX∥baseX=True, target={target:.3f}°, solved={got:.3f}°, "
        f"toolX=({tool_x[0]:.4f},{tool_x[1]:.4f},{tool_x[2]:.4f})"
    )
    return solved


def compute_prealign_target_z() -> float:
    return (
        BASE_GROUND_Z
        + CUT_TABLE_HEIGHT
        + WORKPIECE_HEIGHT
        + CLEARANCE_ABOVE_WORKPIECE
    )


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


def _eul_diff_norm(a: LbotEuler, b: LbotEuler) -> float:
    return math.sqrt(
        (a.x - b.x) ** 2 + (a.y - b.y) ** 2 + (a.z - b.z) ** 2
    )


def prealign_height_and_angle(robot, arm, pos_now, eul_now, seed_joints):
    fixed_eul = solve_prealign_eul(eul_now, TARGET_FLANGE_GROUND_ANGLE_DEG)
    target_z = compute_prealign_target_z()
    target_pos = LbotPosition(pos_now.x, pos_now.y, target_z)

    print(
        f"[预对刀] ground_z={BASE_GROUND_Z:.4f}, table_h={CUT_TABLE_HEIGHT:.4f}, "
        f"work_h={WORKPIECE_HEIGHT:.4f}, clearance={CLEARANCE_ABOVE_WORKPIECE:.4f}"
    )
    print(
        f"[预对刀] 目标TCP=({target_pos.x:.4f}, {target_pos.y:.4f}, {target_pos.z:.4f}), "
        f"锁定角={calc_ground_angle_from_eul(fixed_eul):.3f}°"
    )

    need_move = abs(pos_now.z - target_pos.z) > PREALIGN_Z_TOL
    if need_move:
        z_mid = pos_now.z + PREALIGN_LIFT_STEP if target_pos.z < pos_now.z else target_pos.z
        if abs(z_mid - pos_now.z) > PREALIGN_Z_TOL:
            mid_pos = LbotPosition(pos_now.x, pos_now.y, z_mid)
            ok, seed_joints = move_to_cartesian_via_ik(
                robot,
                arm,
                mid_pos,
                eul_now,
                MOVE_SPEED,
                MOVE_ACCEL,
                "预对刀-抬升",
                seed_joints,
            )
            if not ok:
                return False, fixed_eul, pos_now, seed_joints

        ok, seed_joints = move_to_cartesian_via_ik(
            robot,
            arm,
            target_pos,
            fixed_eul,
            MOVE_SPEED,
            MOVE_ACCEL,
            "预对刀-到位",
            seed_joints,
        )
        if not ok:
            print("[预对刀] WARN: 一步到位失败，尝试分解动作")
            ok_h, seed_joints = move_to_cartesian_via_ik(
                robot,
                arm,
                target_pos,
                eul_now,
                MOVE_SPEED,
                MOVE_ACCEL,
                "预对刀-仅高度",
                seed_joints,
            )
            if not ok_h:
                return False, fixed_eul, pos_now, seed_joints
            ok_r, seed_joints = move_to_cartesian_via_ik(
                robot,
                arm,
                target_pos,
                fixed_eul,
                MOVE_SPEED,
                MOVE_ACCEL,
                "预对刀-仅姿态",
                seed_joints,
            )
            if not ok_r:
                return False, fixed_eul, pos_now, seed_joints
    else:
        print("[预对刀] 当前高度已在容差内，跳过高度移动")

    pose_after = robot.get_cartesian_pose(arm)
    if not pose_after:
        print("[预对刀] ERROR: get_cartesian_pose failed")
        return False, fixed_eul, pos_now, seed_joints
    pos_after, eul_after = pose_after

    # 高度已到位但姿态可能未对齐时，补一次仅姿态 IK（与 smooth_up 原逻辑互补）
    if _eul_diff_norm(eul_after, fixed_eul) > PREALIGN_EUL_TOL_RAD:
        print("[预对刀] 补姿态对齐")
        ok_a, seed_joints = move_to_cartesian_via_ik(
            robot,
            arm,
            LbotPosition(pos_after.x, pos_after.y, pos_after.z),
            fixed_eul,
            MOVE_SPEED,
            MOVE_ACCEL,
            "预对刀-姿态对齐",
            seed_joints,
        )
        if not ok_a:
            return False, fixed_eul, pos_after, seed_joints
        pose_after = robot.get_cartesian_pose(arm)
        if not pose_after:
            return False, fixed_eul, pos_after, seed_joints
        pos_after, _ = pose_after

    return True, fixed_eul, pos_after, seed_joints


def main():
    arm = LbotArm.RIGHT_ARM if ARM_SIDE == "right" else LbotArm.LEFT_ARM
    robot = LbotRobot(ROBOT_IP)
    if not robot.connect():
        print(f"[ERROR] connect failed: {robot.get_last_error()}")
        raise SystemExit(1)

    try:
        print("=" * 60)
        print("demo_set_angle_and_distance：切前初始位姿（高度 + 法向角 + 可选 toolX∥baseX）")
        print("=" * 60)

        pose = robot.get_cartesian_pose(arm)
        if not pose:
            print("[ERROR] get_cartesian_pose failed")
            raise SystemExit(1)
        pos0, eul0 = pose
        print(
            f"[起点] pos=({pos0.x:.4f}, {pos0.y:.4f}, {pos0.z:.4f}) "
            f"eul=({eul0.x:.4f}, {eul0.y:.4f}, {eul0.z:.4f})"
        )
        print(
            f"[配置] TARGET_FLANGE_GROUND_ANGLE_DEG={TARGET_FLANGE_GROUND_ANGLE_DEG}, "
            f"PREALIGN_TOOL_X_PARALLEL_BASE_X={PREALIGN_TOOL_X_PARALLEL_BASE_X}"
        )
        print(f"[配置] 目标 TCP Z = {compute_prealign_target_z():.4f} m")

        set_jerk_control(robot, ACC_PERCENT, JERK_PERCENT)

        current_joints = robot.get_joint_positions(arm)
        if not current_joints:
            print("[ERROR] get_joint_positions failed")
            raise SystemExit(1)

        ok_pre, fixed_eul, pos_after, _ = prealign_height_and_angle(
            robot, arm, pos0, eul0, current_joints
        )
        if not ok_pre:
            raise SystemExit(1)

        locked_angle = calc_ground_angle_from_eul(fixed_eul)
        print(
            f"[结果] 锁定法向-地面角≈{locked_angle:.3f}° "
            f"(目标={TARGET_FLANGE_GROUND_ANGLE_DEG})"
        )
        print(
            f"[结果] TCP=({pos_after.x:.4f}, {pos_after.y:.4f}, {pos_after.z:.4f}) "
            f"eul=({fixed_eul.x:.4f}, {fixed_eul.y:.4f}, {fixed_eul.z:.4f})"
        )

        live = robot.get_joint_positions(arm)
        if live:
            fk = robot.compute_forward_kinematics(arm, live)
            if fk:
                _p, eul_live = fk
                ang = calc_ground_angle_from_eul(eul_live)
                print(f"[校验 FK] 法兰法向-地面角={ang:.3f}°")

        print("[完成] 初始位姿设定结束，可继续运行切割 demo。")
    finally:
        restore_default_jerk(robot)
        robot.disconnect()
        print("[断开] 已断开连接")


if __name__ == "__main__":
    main()
