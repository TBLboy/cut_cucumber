#!/usr/bin/env python3
"""
测试脚本：全程平滑控制（角度锁定 + 下/回刀预 IK + 笛卡尔直线）
- 下刀/回刀：法兰步进经基座表达后强制 ΔY_base=0，再锁姿态 linear_move_to_pose（无基座 Y 漂移）
- 每步仍预 IK 校验可达；深度闭环同样禁止基座 Y 分量
"""

import sys
import os
import math
from pathlib import Path
from typing import List, Optional, Tuple
import numpy as np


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
try:
    from lbot_catch.weighted_ik import WeightedIK
    from lbot_catch.stream_executor import StreamExecutor
    from lbot_catch.trajectory_interpolator import Trajectory, TrajectoryPoint
    from lbot_catch.config import StreamConfig
    HAS_STREAM_STACK = True
except Exception:
    HAS_STREAM_STACK = False


# -------------------- 参数区（按需修改） --------------------
ROBOT_IP = "192.168.10.21"
ARM_SIDE = "right"  # "right" / "left"

# 单步下刀位移
STEP_DX = 0.0
STEP_DY = 0.0
STEP_DZ = -0.020

CUT_STEPS = 1
Y_OFFSET = 0.016
NUM_CYCLES = 5

MOVE_SPEED = 0.15
MOVE_ACCEL = 0.075

# 全程平滑参数
JERK_PERCENT = 0.01
ACC_PERCENT = 0.06

# True: STEP_DX/DY/DZ 按法兰坐标系解释
# False: STEP_DX/DY/DZ 按基坐标系解释
USE_FLANGE_COORDINATE = True

# 循环补偿：第 N 轮额外增加 (N-1) * CYCLE_Z_COMP_PER_LOOP 的总下切深度
CYCLE_Z_COMP_PER_LOOP = 0.002  # (m/cycle)

# 每轮下切后的闭环补偿（按起始法兰 -Z 投影深度校验）
ENABLE_DEPTH_CLOSE_LOOP = True
DEPTH_TOLERANCE = 0.0005  # m, 0.5mm
DEPTH_CORR_MAX_ITERS = 3

# 新增：目标法兰法向与地面(XY)线面角（度）
# None: 使用当前姿态角并锁定
TARGET_FLANGE_GROUND_ANGLE_DEG: Optional[float] = 60
PREALIGN_TOOL_X_PARALLEL_BASE_X = True

# 新增：预对刀高度模型（单位 m）
# 说明：
# - BASE_GROUND_Z: 基座坐标系下地面高度
# - CUT_TABLE_HEIGHT: 切割桌面相对地面高度
# - WORKPIECE_HEIGHT: 工件相对桌面高度
# - CLEARANCE_ABOVE_WORKPIECE: TCP 相对工件顶面的安全离物体高度
# 目标预对刀高度 = BASE_GROUND_Z + CUT_TABLE_HEIGHT + WORKPIECE_HEIGHT + CLEARANCE_ABOVE_WORKPIECE
BASE_GROUND_Z = -1.2437    #法兰初始-0.5787m，距地面0.665m
CUT_TABLE_HEIGHT = 0.655     #桌子高度0.58m,海绵垫厚度0.075m
WORKPIECE_HEIGHT = 0.06     #工件厚度0.015m
CLEARANCE_ABOVE_WORKPIECE = 0.145 #增加则往上移，减小则往下移
PREALIGN_XY_TOL = 0.0005
PREALIGN_Z_TOL = 0.0005
PREALIGN_LIFT_STEP = 0.03
IK_SEED_J7_SCAN_DEG = (0, 20, -20, 40, -40, 60, -60, 90, -90, 120, -120, 150, -150, 180, -180)

# IK 关节权重（越大越不希望该关节变化）
# 目标：初始位姿确定后，J1/J6/J7 尽量不动
LOCK_JOINT_IDS = (1, 6, 7)
LOCK_JOINT_WEIGHT = 20.0
NORMAL_JOINT_WEIGHT = 1.0
POSE_ERR_WEIGHT = 10000.0
POSE_ERR_TOL_M = 0.0015

# 参考 demo_cut_move_11_v4_fixed：整段位移做插值IK
ENABLE_WEIGHTED_IK_LINEAR = True
INTERPOLATION_SEGMENTS = 15
EXECUTION_MODE = "stream"  # stream|step
STREAM_DURATION = 2.0
STREAM_CONTROL_HZ = 100
STREAM_EMA_ALPHA = 0.1
STREAM_WARMUP_COUNT = 1
STREAM_FOLLOW_MODE = True
STREAM_ENDPOINT_SETTLE_TIME = 0.5
# ----------------------------------------------------------


def set_jerk_control(robot, acc_percent=ACC_PERCENT, jerk_percent=JERK_PERCENT):
    """设置加速度和加加速度百分比"""
    try:
        success = robot.adjust_acceleration(acc_percent, jerk_percent)
        if success:
            print(
                f"[Jerk控制] 设置加速度={acc_percent * 100:.0f}%, Jerk={jerk_percent * 100:.0f}%"
            )
        else:
            print("[Jerk控制] 设置失败")
        return success
    except Exception as e:
        print(f"[Jerk控制] 异常: {e}")
        return False


def restore_default_jerk(robot):
    """恢复默认Jerk设置"""
    try:
        robot.adjust_acceleration(1.0, 1.0)
        print("[Jerk控制] 恢复默认设置")
    except Exception:
        pass


def rpy_to_rot(r, p, y):
    """欧拉角(roll, pitch, yaw) -> 旋转矩阵 Rz(yaw)*Ry(pitch)*Rx(roll)。"""
    cr, sr = math.cos(r), math.sin(r)
    cp, sp = math.cos(p), math.sin(p)
    cy, sy = math.cos(y), math.sin(y)
    return [
        [cy * cp, cy * sp * sr - sy * cr, cy * sp * cr + sy * sr],
        [sy * cp, sy * sp * sr + cy * cr, sy * sp * cr - cy * sr],
        [-sp, cp * sr, cp * cr],
    ]


def transform_flange_to_base(dx, dy, dz, R_flange):
    """将法兰坐标系下的位移转换到基坐标系。"""
    dx_base = R_flange[0][0] * dx + R_flange[0][1] * dy + R_flange[0][2] * dz
    dy_base = R_flange[1][0] * dx + R_flange[1][1] * dy + R_flange[1][2] * dz
    dz_base = R_flange[2][0] * dx + R_flange[2][1] * dy + R_flange[2][2] * dz
    return dx_base, dy_base, dz_base


def flange_delta_to_base_zero_base_y(
    fdx: float, fdy: float, fdz: float, R_flange: List[List[float]]
) -> Tuple[float, float, float]:
    """
    法兰微位移 -> 基座位移，并将基座 Y 分量置 0（整段切削 TCP 的 Y 保持不变）。
    注：若真实法兰 Z 在基座下有 ny 分量，则与「纯几何沿法兰 Z」略有投影差，但满足「不允许沿基座 Y 运动」。
    """
    bx, _by, bz = transform_flange_to_base(fdx, fdy, fdz, R_flange)
    return bx, 0.0, bz


def euler_to_quaternion(r, p, y):
    """欧拉角(roll, pitch, yaw) -> 四元数 (w, x, y, z)。使用 ZYX 顺序 (yaw-pitch-roll)。"""
    cr, sr = math.cos(r * 0.5), math.sin(r * 0.5)
    cp, sp = math.cos(p * 0.5), math.sin(p * 0.5)
    cy, sy = math.cos(y * 0.5), math.sin(y * 0.5)
    w = cr * cp * cy + sr * sp * sy
    x = sr * cp * cy - cr * sp * sy
    yq = cr * sp * cy + sr * cp * sy
    z = cr * cp * sy - sr * sp * cy
    return (w, x, yq, z)


def quaternion_to_euler(w, x, y, z):
    """四元数 (w, x, y, z) -> 欧拉角 (roll, pitch, yaw)。使用 ZYX 顺序。"""
    roll = math.atan2(2 * (w * x + y * z), 1 - 2 * (x * x + y * y))
    sinp = 2 * (w * y - z * x)
    if abs(sinp) >= 1:
        pitch = math.copysign(math.pi * 0.5, sinp)
    else:
        pitch = math.asin(sinp)
    yaw = math.atan2(2 * (w * z + x * y), 1 - 2 * (y * y + z * z))
    return (roll, pitch, yaw)


def quaternion_slerp(q1, q2, t):
    """球面线性插值两个四元数。q1,q2 为 (w,x,y,z)，t in [0,1]。"""
    w1, x1, y1, z1 = q1
    w2, x2, y2, z2 = q2
    dot = w1 * w2 + x1 * x2 + y1 * y2 + z1 * z2
    if dot < 0:
        w2, x2, y2, z2 = -w2, -x2, -y2, -z2
        dot = -dot
    if dot > 0.9995:
        result_w = w1 + t * (w2 - w1)
        result_x = x1 + t * (x2 - x1)
        result_y = y1 + t * (y2 - y1)
        result_z = z1 + t * (z2 - z1)
        norm = math.sqrt(result_w**2 + result_x**2 + result_y**2 + result_z**2)
        return (result_w / norm, result_x / norm, result_y / norm, result_z / norm)
    angle = math.acos(dot)
    sin_angle = math.sin(angle)
    a = math.sin((1 - t) * angle) / sin_angle
    b = math.sin(t * angle) / sin_angle
    return (
        a * w1 + b * w2,
        a * x1 + b * x2,
        a * y1 + b * y2,
        a * z1 + b * z2,
    )


def get_target_pose(robot, arm, dx, dy, dz, label, use_flange_coord=None):
    """读取当前位姿并生成目标位姿，姿态保持不变（与 demo_cut_move_smooth_full 一致）。"""
    pose = robot.get_cartesian_pose(arm)
    if not pose:
        print(f"[{label}] ERROR: get_cartesian_pose failed")
        return None, None

    pos, eul = pose
    if use_flange_coord is None:
        use_flange_coord = USE_FLANGE_COORDINATE
    if use_flange_coord:
        rot = rpy_to_rot(eul.x, eul.y, eul.z)
        base_dx, base_dy, base_dz = transform_flange_to_base(dx, dy, dz, rot)
        coord_tag = "法兰坐标"
    else:
        base_dx, base_dy, base_dz = dx, dy, dz
        coord_tag = "基坐标"

    target_pos = LbotPosition(pos.x + base_dx, pos.y + base_dy, pos.z + base_dz)

    q = euler_to_quaternion(eul.x, eul.y, eul.z)
    target_q = quaternion_slerp(q, q, 1.0)
    target_rpy = quaternion_to_euler(*target_q)
    target_eul = LbotEuler(target_rpy[0], target_rpy[1], target_rpy[2])

    print(
        f"[{label}] ({coord_tag}) d_base=({base_dx:.4f}, {base_dy:.4f}, {base_dz:.4f}) -> "
        f"({target_pos.x:.4f}, {target_pos.y:.4f}, {target_pos.z:.4f}) | "
        f"eul=({target_eul.x:.4f}, {target_eul.y:.4f}, {target_eul.z:.4f})"
    )
    return target_pos, target_eul


def move_segment_linear(robot, arm, dx, dy, dz, speed, accel, label, use_flange_coord=None):
    """笛卡尔直线运动（与 demo_cut_move_smooth_full 一致）。"""
    target_pos, target_eul = get_target_pose(
        robot, arm, dx, dy, dz, label, use_flange_coord
    )
    if target_pos is None:
        return False

    ok = robot.linear_move_to_pose(
        arm,
        target_pos,
        target_eul,
        speed=speed,
        accel=accel,
        block=True,
    )
    if not ok:
        print(f"[{label}] ERROR: linear_move_to_pose failed: {robot.get_last_error()}")
        return False

    final_pose = robot.get_cartesian_pose(arm)
    if final_pose:
        pos, eul = final_pose
        print(
            f"[{label}] 直线运动完成 -> pos=({pos.x:.4f}, {pos.y:.4f}, {pos.z:.4f}) "
            f"eul=({eul.x:.4f}, {eul.y:.4f}, {eul.z:.4f})"
        )
    return True


def get_flange_negative_z_axis(eul):
    """返回当前法兰坐标系 -Z 轴在 base 坐标系下的单位向量。"""
    rot = rpy_to_rot(eul.x, eul.y, eul.z)
    return (-rot[0][2], -rot[1][2], -rot[2][2])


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

def flange_normal_angles_from_joint_angles(joints, robot, arm):
    fk = robot.compute_forward_kinematics(arm, joints)
    if not fk:
        raise RuntimeError("FK 失败")
    _p, eul = fk
    nx, ny, nz = flange_normal_in_base_from_euler(eul, True)
    return {"angle_vs_ground_deg": angle_line_to_plane_deg(nx, ny, nz, 0.0, 0.0, 1.0)}

def calc_ground_angle_from_eul(eul: LbotEuler) -> float:
    nx, ny, nz = flange_normal_in_base_from_euler(eul, use_flange_plus_z_as_normal=True)
    return angle_line_to_plane_deg(nx, ny, nz, 0.0, 0.0, 1.0)


def _wrap_to_pi(a: float) -> float:
    return math.atan2(math.sin(a), math.cos(a))


def _ang_dist(a: float, b: float) -> float:
    return abs(_wrap_to_pi(a - b))


def solve_prealign_eul(base_eul: LbotEuler, target_angle_deg: Optional[float]) -> LbotEuler:
    """
    预对刀姿态解算：
    - 若开启 PREALIGN_TOOL_X_PARALLEL_BASE_X，则强约束工具X轴 ∥ 基座X轴
      (实现为 pitch=0, yaw≈0/π)，同时尽量满足目标地面夹角。
    - 否则退回普通角度锁定。
    """
    if not PREALIGN_TOOL_X_PARALLEL_BASE_X:
        return solve_locked_eul_for_target(base_eul, target_angle_deg)

    target = (
        calc_ground_angle_from_eul(base_eul)
        if target_angle_deg is None
        else max(0.0, min(90.0, float(target_angle_deg)))
    )
    # 在 pitch=0 条件下：angle_vs_ground = asin(|cos(roll)|)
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


def solve_locked_eul_for_target(base_eul: LbotEuler, target_angle_deg: Optional[float]) -> LbotEuler:
    """
    锁定姿态解算：保持 roll/yaw，不改变工具朝向主趋势，通过 pitch 逼近目标夹角。
    """
    if target_angle_deg is None:
        return LbotEuler(base_eul.x, base_eul.y, base_eul.z)

    target = max(0.0, min(90.0, float(target_angle_deg)))
    r, y = base_eul.x, base_eul.z
    cabs = abs(math.cos(r))
    if cabs < 1e-6:
        print("[角度控制] WARN: roll接近90°，无法稳定反解，退回当前姿态")
        return LbotEuler(base_eul.x, base_eul.y, base_eul.z)

    # angle_vs_ground = asin(|nz|), nz = cp*cr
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


def compute_prealign_target_z() -> float:
    return (
        BASE_GROUND_Z
        + CUT_TABLE_HEIGHT
        + WORKPIECE_HEIGHT
        + CLEARANCE_ABOVE_WORKPIECE
    )


def prealign_height_and_angle(robot, arm, pos_now, eul_now, seed_joints):
    """
    切割前预对刀：
    1) 根据目标地面夹角得到锁定姿态 fixed_eul
    2) 将 TCP 调整到目标安全高度 target_z（x/y 保持当前）
    返回: (ok, fixed_eul, moved_start_pos, seed_joints_after_move)
    """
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
    pos_after, _eul_after = pose_after
    return True, fixed_eul, pos_after, seed_joints


def get_projected_cut_depth(robot, arm, start_pos, start_eul):
    """返回当前位姿相对起点在法兰 -Z 上的投影深度（m，绝对值）。"""
    pose = robot.get_cartesian_pose(arm)
    if not pose:
        return None, None
    pos, _ = pose
    dx = pos.x - start_pos[0]
    dy = pos.y - start_pos[1]
    dz = pos.z - start_pos[2]
    start_eul_obj = LbotEuler(start_eul[0], start_eul[1], start_eul[2])
    flange_neg_z = get_flange_negative_z_axis(start_eul_obj)
    projected = abs(dx * flange_neg_z[0] + dy * flange_neg_z[1] + dz * flange_neg_z[2])
    return projected, flange_neg_z


def report_cycle_cut_depth(robot, arm, start_pos, start_eul, dz_per_step, cut_steps):
    desired = abs(dz_per_step) * cut_steps
    if desired <= 0.0:
        return True

    pose = robot.get_cartesian_pose(arm)
    if not pose:
        print("[下切总深度] ERROR: get_cartesian_pose failed")
        return False
    pos, _ = pose

    dx = pos.x - start_pos[0]
    dy = pos.y - start_pos[1]
    dz = pos.z - start_pos[2]

    base_z_drop = abs(dz)
    euclidean_distance = math.sqrt(dx * dx + dy * dy + dz * dz)
    start_eul_obj = LbotEuler(start_eul[0], start_eul[1], start_eul[2])
    flange_neg_z = get_flange_negative_z_axis(start_eul_obj)
    projected_distance = abs(dx * flange_neg_z[0] + dy * flange_neg_z[1] + dz * flange_neg_z[2])

    print(
        f"[下切总深度] 目标沿切削方向={desired * 1000:.3f}mm | "
        f"base_Z位移={base_z_drop * 1000:.3f}mm | "
        f"欧式距离={euclidean_distance * 1000:.3f}mm | "
        f"沿起始法兰-Z投影={projected_distance * 1000:.3f}mm"
    )
    return True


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
        # 轨迹优先：超出位置容差的候选强惩罚，避免“看似可解但路径偏离”
        joint_cost += POSE_ERR_WEIGHT * pose_err
    return joint_cost + POSE_ERR_WEIGHT * pose_err


def enforce_cycle_cut_depth(
    robot,
    arm,
    start_pos,
    start_eul,
    desired_depth,
    speed,
    accel,
    fixed_eul: LbotEuler,
):
    """下切深度闭环：法兰 -Z 补偿量经「基座 Y=0」投影后，锁姿态直线到位。"""
    if not ENABLE_DEPTH_CLOSE_LOOP or desired_depth <= 0.0:
        return True

    rot = rpy_to_rot(fixed_eul.x, fixed_eul.y, fixed_eul.z)
    for k in range(DEPTH_CORR_MAX_ITERS):
        actual_depth, _axis = get_projected_cut_depth(robot, arm, start_pos, start_eul)
        if actual_depth is None:
            print("[下切闭环] ERROR: get_cartesian_pose failed")
            return False
        deficit = desired_depth - actual_depth
        if deficit <= DEPTH_TOLERANCE:
            if k > 0:
                print(
                    f"[下切闭环] 收敛: 实际={actual_depth * 1000:.3f}mm, "
                    f"目标={desired_depth * 1000:.3f}mm, 差值={deficit * 1000:.3f}mm"
                )
            return True

        corr_dz = -deficit
        print(
            f"[下切闭环] 补偿第{k + 1}次: 还差 {deficit * 1000:.3f}mm, "
            f"法兰追加 dz={corr_dz * 1000:.3f}mm（基座 ΔY=0）"
        )
        pose = robot.get_cartesian_pose(arm)
        if not pose:
            print("[下切闭环] ERROR: get_cartesian_pose failed")
            return False
        pos, _ = pose
        bdx, _bdy, bdz = flange_delta_to_base_zero_base_y(0.0, 0.0, corr_dz, rot)
        tgt = LbotPosition(pos.x + bdx, pos.y, pos.z + bdz)
        ok = robot.linear_move_to_pose(
            arm, tgt, fixed_eul, speed=speed, accel=accel, block=True
        )
        if not ok:
            print(f"[下切闭环] ERROR: linear_move_to_pose: {robot.get_last_error()}")
            return False

    actual_depth, _axis = get_projected_cut_depth(robot, arm, start_pos, start_eul)
    if actual_depth is None:
        print("[下切闭环] ERROR: get_cartesian_pose failed(收尾)")
        return False
    deficit = desired_depth - actual_depth
    if deficit > DEPTH_TOLERANCE:
        print(
            f"[下切闭环] ERROR: 未收敛, 实际={actual_depth * 1000:.3f}mm, "
            f"目标={desired_depth * 1000:.3f}mm, 差值={deficit * 1000:.3f}mm"
        )
        return False
    return True


def build_down_cut_steps_for_cycle(
    start_pos: LbotPosition,
    fixed_eul: LbotEuler,
    cycle_step_dz: float,
    cycle_total_depth: float,
    cycle_idx: int,
):
    """仅本轮下刀：法兰步进转基座后强制 ΔY=0，再积分 CUT_STEPS 个 TCP 目标。"""
    x, y, z = start_pos.x, start_pos.y, start_pos.z
    rot = rpy_to_rot(fixed_eul.x, fixed_eul.y, fixed_eul.z)
    steps = []
    for i in range(CUT_STEPS):
        dx, dy, dz = flange_delta_to_base_zero_base_y(STEP_DX, STEP_DY, cycle_step_dz, rot)
        x += dx
        y += dy
        z += dz
        steps.append(
            (f"C{cycle_idx + 1}-下行{i + 1}", LbotPosition(x, y, z), cycle_total_depth, cycle_idx)
        )
    return steps


def build_return_cut_steps_for_cycle(
    start_pos: LbotPosition,
    fixed_eul: LbotEuler,
    cycle_step_dz: float,
    cycle_total_depth: float,
    cycle_idx: int,
):
    """本轮回刀：与下刀对称的法兰增量，经基座 ΔY=0 后积分 CUT_STEPS 个目标点。"""
    x, y, z = start_pos.x, start_pos.y, start_pos.z
    rot = rpy_to_rot(fixed_eul.x, fixed_eul.y, fixed_eul.z)
    steps = []
    for i in range(CUT_STEPS):
        dx, dy, dz = flange_delta_to_base_zero_base_y(-STEP_DX, -STEP_DY, -cycle_step_dz, rot)
        x += dx
        y += dy
        z += dz
        steps.append(
            (f"C{cycle_idx + 1}-上行{i + 1}", LbotPosition(x, y, z), cycle_total_depth, cycle_idx)
        )
    return steps


def precompute_joint_plan(robot, arm, steps, fixed_eul, seed_joints):
    """对给定笛卡尔步序（下刀或回刀）做 IK 链式预解算，执行阶段走关节序列。"""
    plan = []
    seed = list(seed_joints)
    locked = calc_ground_angle_from_eul(fixed_eul)

    for idx, (label, target_pos, cycle_total_depth, cycle_idx) in enumerate(steps, start=1):
        solved = solve_ik_with_multi_seeds(
            robot, arm, target_pos, fixed_eul, seed, f"预IK-{label}"
        )
        if not solved:
            print(f"[预IK] ERROR: step{idx} {label} IK失败")
            return None

        # 验证角度保持（通过 FK）
        ang = flange_normal_angles_from_joint_angles(solved, robot, arm)
        diff = abs(ang["angle_vs_ground_deg"] - locked)
        if diff > 1.0:
            print(
                f"[预IK] WARN: {label} 角度偏差 {diff:.3f}° "
                f"(solved={ang['angle_vs_ground_deg']:.3f}°, lock={locked:.3f}°)"
            )

        plan.append((label, list(solved), cycle_total_depth, cycle_idx))
        seed = list(solved)

    return plan


def interpolate_cartesian_linear(start_pos, target_pos, num_segments):
    poses = []
    for i in range(1, num_segments + 1):
        t = i / num_segments
        pos = LbotPosition(
            start_pos.x + t * (target_pos.x - start_pos.x),
            start_pos.y + t * (target_pos.y - start_pos.y),
            start_pos.z + t * (target_pos.z - start_pos.z),
        )
        poses.append(pos)
    return poses


def linear_move_to_pose_with_joint1_constraint(
    robot,
    arm,
    dx,
    dy,
    dz,
    speed,
    accel,
    label,
    fixed_eul,
):
    """整段位移->插值IK->step/stream执行（自包含实现）。"""
    pose = robot.get_cartesian_pose(arm)
    if not pose:
        print(f"[{label}] ERROR: get_cartesian_pose failed")
        return False
    start_pos, _ = pose

    rot = rpy_to_rot(fixed_eul.x, fixed_eul.y, fixed_eul.z)
    base_dx, base_dy, base_dz = flange_delta_to_base_zero_base_y(dx, dy, dz, rot)
    target_pos = LbotPosition(start_pos.x + base_dx, start_pos.y + base_dy, start_pos.z + base_dz)

    interp_poses = interpolate_cartesian_linear(start_pos, target_pos, INTERPOLATION_SEGMENTS)
    seed = robot.get_joint_positions(arm)
    if not seed:
        print(f"[{label}] ERROR: get_joint_positions failed")
        return False

    traj = []
    for idx, pos_i in enumerate(interp_poses, start=1):
        if HAS_STREAM_STACK:
            fk = lambda j: (lambda r: [r[0].x, r[0].y, r[0].z, r[1].x, r[1].y, r[1].z] if r else None)(robot.compute_forward_kinematics(arm, list(j)))
            ik = WeightedIK(fk)
            target = np.array([pos_i.x, pos_i.y, pos_i.z, fixed_eul.x, fixed_eul.y, fixed_eul.z])
            weights = np.array([0.001, 1, 1, 1, 1, 1, 1])
            solved = ik.solve(target, np.array(seed), custom_weights=weights, max_iter=100, pos_tolerance=1e-4, ori_tolerance=1e-3)
            if solved is not None:
                solved = list(solved)
        else:
            solved = None
        if solved is None:
            solved = solve_ik_with_multi_seeds(robot, arm, pos_i, fixed_eul, seed, f"{label}-IK{idx}")
        if not solved:
            print(f"[{label}] ERROR: 插值点{idx}/{len(interp_poses)} IK失败")
            return False
        traj.append(list(solved))
        seed = list(solved)

    if EXECUTION_MODE == "stream" and HAS_STREAM_STACK:
        t = Trajectory(mode="joint", total_time=STREAM_DURATION)
        dt = STREAM_DURATION / max(1, len(traj))
        for i, joints in enumerate(traj):
            t.append(TrajectoryPoint(time=i * dt, joints=list(joints)))
        ex = StreamExecutor(robot, arm)
        cfg = StreamConfig()
        cfg.CONTROL_FREQUENCY = STREAM_CONTROL_HZ
        cfg.EMA_ALPHA = STREAM_EMA_ALPHA
        cfg.WARMUP_COUNT = STREAM_WARMUP_COUNT
        cfg.FOLLOW_MODE = STREAM_FOLLOW_MODE
        cfg.ENDPOINT_SETTLE_TIME = STREAM_ENDPOINT_SETTLE_TIME
        ex.config = cfg
        rep = ex.execute(t)
        print(f"[{label}] stream完成: {rep.get('points_sent',0)}/{rep.get('num_points',0)}")
        return True

    for idx, joints in enumerate(traj, start=1):
        ok = robot.move_to_joint_target(arm, joints, speed=speed, accel=accel, block=True)
        if not ok:
            print(f"[{label}] ERROR: 轨迹段{idx}/{len(traj)}执行失败: {robot.get_last_error()}")
            return False
    return True


def main():
    if CUT_STEPS < 1 or NUM_CYCLES < 1:
        print("[ERROR] CUT_STEPS / NUM_CYCLES 必须 >= 1")
        raise SystemExit(2)
    if CYCLE_Z_COMP_PER_LOOP < 0:
        print("[ERROR] CYCLE_Z_COMP_PER_LOOP 必须 >= 0")
        raise SystemExit(2)

    arm = LbotArm.RIGHT_ARM if ARM_SIDE == "right" else LbotArm.LEFT_ARM

    robot = LbotRobot(ROBOT_IP)
    if not robot.connect():
        print(f"[ERROR] connect failed: {robot.get_last_error()}")
        raise SystemExit(1)

    try:
        print("=" * 60)
        print("测试脚本：全程平滑控制（角度锁定 + 预IK）")
        print(
            f"全程参数: Jerk={JERK_PERCENT * 100:.0f}%, 速度={MOVE_SPEED}, 加速度={MOVE_ACCEL}"
        )
        print("=" * 60)

        pose = robot.get_cartesian_pose(arm)
        if not pose:
            print("[ERROR] get_cartesian_pose failed")
            raise SystemExit(1)
        pos0, eul0 = pose

        coord_system = "法兰坐标系" if USE_FLANGE_COORDINATE else "基坐标系"
        print(
            f"[起点] pos=({pos0.x:.4f}, {pos0.y:.4f}, {pos0.z:.4f}) "
            f"eul=({eul0.x:.4f}, {eul0.y:.4f}, {eul0.z:.4f})"
        )
        print(f"[移动参考坐标系] {coord_system}")
        print("[控制器] 参考 demo_cut_move_11_v4_fixed：下刀/回刀整段插值IK执行；平移仍用 smooth_full 直线")

        set_jerk_control(robot, ACC_PERCENT, JERK_PERCENT)

        current_joints = robot.get_joint_positions(arm)
        if not current_joints:
            print("[ERROR] get_joint_positions failed")
            raise SystemExit(1)

        ok_pre, fixed_eul, pos0, current_joints = prealign_height_and_angle(
            robot, arm, pos0, eul0, current_joints
        )
        if not ok_pre:
            raise SystemExit(1)

        locked_angle = calc_ground_angle_from_eul(fixed_eul)
        print(
            f"[角度锁定] TARGET_FLANGE_GROUND_ANGLE_DEG={TARGET_FLANGE_GROUND_ANGLE_DEG}, "
            f"实际锁定角={locked_angle:.3f}°"
        )
        print(
            f"[预对刀后起点] pos=({pos0.x:.4f}, {pos0.y:.4f}, {pos0.z:.4f}) "
            f"eul=({fixed_eul.x:.4f}, {fixed_eul.y:.4f}, {fixed_eul.z:.4f})"
        )

        for cycle in range(NUM_CYCLES):
            print(f"\n===== 循环 {cycle + 1}/{NUM_CYCLES} =====")
            cycle_comp = CYCLE_Z_COMP_PER_LOOP * cycle
            dz_sign = -1.0 if STEP_DZ < 0 else 1.0
            base_total_depth = abs(STEP_DZ) * CUT_STEPS
            cycle_total_depth = base_total_depth + cycle_comp
            cycle_step_dz = dz_sign * (cycle_total_depth / CUT_STEPS)
            print(
                f"[循环{cycle + 1}] Z总补偿={cycle_comp * 1000:.3f}mm, "
                f"本轮总下切={cycle_total_depth * 1000:.3f}mm, "
                f"本轮Z单步位移={cycle_step_dz * 1000:.3f}mm"
            )

            cycle_start_pose = robot.get_cartesian_pose(arm)
            if not cycle_start_pose:
                print("[ERROR] 本轮开始前 get_cartesian_pose failed")
                raise SystemExit(1)
            cycle_start_pos, cycle_start_eul = cycle_start_pose
            cycle_start_pos_snapshot = (
                cycle_start_pos.x,
                cycle_start_pos.y,
                cycle_start_pos.z,
            )
            cycle_start_eul_snapshot = (
                cycle_start_eul.x,
                cycle_start_eul.y,
                cycle_start_eul.z,
            )

            print(f"[循环{cycle + 1}] ---- 下切阶段（整段插值IK） ----")
            total_dx = STEP_DX * CUT_STEPS
            total_dy = STEP_DY * CUT_STEPS
            total_dz = cycle_step_dz * CUT_STEPS
            if ENABLE_WEIGHTED_IK_LINEAR:
                if not linear_move_to_pose_with_joint1_constraint(
                    robot,
                    arm,
                    total_dx,
                    total_dy,
                    total_dz,
                    MOVE_SPEED,
                    MOVE_ACCEL,
                    f"下行{cycle + 1}",
                    fixed_eul,
                ):
                    raise SystemExit(1)
            else:
                for i in range(CUT_STEPS):
                    if not move_segment_linear(
                        robot,
                        arm,
                        STEP_DX,
                        STEP_DY,
                        cycle_step_dz,
                        MOVE_SPEED,
                        MOVE_ACCEL,
                        f"下行{i + 1}",
                    ):
                        raise SystemExit(1)

            if not report_cycle_cut_depth(
                robot,
                arm,
                cycle_start_pos_snapshot,
                cycle_start_eul_snapshot,
                cycle_step_dz,
                CUT_STEPS,
            ):
                raise SystemExit(1)

            if not enforce_cycle_cut_depth(
                robot,
                arm,
                cycle_start_pos_snapshot,
                cycle_start_eul_snapshot,
                cycle_total_depth,
                MOVE_SPEED,
                MOVE_ACCEL,
                fixed_eul,
            ):
                raise SystemExit(1)

            print(f"[循环{cycle + 1}] ---- 回刀阶段（整段插值IK） ----")
            total_dx_up = -STEP_DX * CUT_STEPS
            total_dy_up = -STEP_DY * CUT_STEPS
            total_dz_up = -cycle_step_dz * CUT_STEPS
            if ENABLE_WEIGHTED_IK_LINEAR:
                if not linear_move_to_pose_with_joint1_constraint(
                    robot,
                    arm,
                    total_dx_up,
                    total_dy_up,
                    total_dz_up,
                    MOVE_SPEED,
                    MOVE_ACCEL,
                    f"上行{cycle + 1}",
                    fixed_eul,
                ):
                    raise SystemExit(1)
            else:
                for i in range(CUT_STEPS):
                    if not move_segment_linear(
                        robot,
                        arm,
                        -STEP_DX,
                        -STEP_DY,
                        -cycle_step_dz,
                        MOVE_SPEED,
                        MOVE_ACCEL,
                        f"上行{i + 1}",
                    ):
                        raise SystemExit(1)

            if cycle < NUM_CYCLES - 1:
                print(f"[循环{cycle + 1}] ---- 平移阶段（直线平移，同 smooth_full） ----")
                if not move_segment_linear(
                    robot,
                    arm,
                    0.0,
                    Y_OFFSET,
                    0.0,
                    MOVE_SPEED,
                    MOVE_ACCEL,
                    "平移",
                    False,
                ):
                    raise SystemExit(1)

            live_joints = robot.get_joint_positions(arm)
            if live_joints:
                live_ang = flange_normal_angles_from_joint_angles(live_joints, robot, arm)
                diff = abs(live_ang["angle_vs_ground_deg"] - locked_angle)
                print(
                    f"[循环{cycle + 1}] 角度检查 live={live_ang['angle_vs_ground_deg']:.3f}°, "
                    f"lock={locked_angle:.3f}°, diff={diff:.3f}°"
                )

        print("\n[完成] 全部循环结束")

    finally:
        restore_default_jerk(robot)
        robot.disconnect()


if __name__ == "__main__":
    main()
