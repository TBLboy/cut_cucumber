#!/usr/bin/env python3
"""
测试脚本：基于 WeightedIK 的带关节1约束的笛卡尔直线插补 (手动缓存版)

原理：
1. 在起止点之间进行笛卡尔直线插值（保证末端轨迹是直线）
2. 对每个插值点使用 WeightedIK 求解IK（关节1权重设为极小值）
3. 使用 StreamExecutor 流式执行器平滑连续执行整个轨迹

改进点（相比v2）：
- 增加手动保存/加载轨迹功能
- IK求解结果可保存到文件供下次手动加载使用
- 支持命令行参数选择：重新计算 or 加载轨迹

这是方案的技术验证版本（A3手动缓存版）
"""

import sys
import os
import math
import time
import argparse
import json
import numpy as np
from pathlib import Path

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
    if api_root.is_dir():
        candidates.append(str(api_root))

    lbot_catch_root = (
        src_root / "dexbot_bottom_layer" / "dexbot_bottom_layer" / "lbot_catch"
    )
    if lbot_catch_root.is_dir():
        candidates.append(str(lbot_catch_root))

    for c in candidates:
        p = str(c)
        if p not in sys.path:
            sys.path.insert(0, p)
    return


_setup_path()
from lbot.lbot_robot import LbotArm, LbotEuler, LbotPosition, LbotRobot
from lbot_catch.weighted_ik import WeightedIK
from lbot_catch.stream_executor import StreamExecutor
from lbot_catch.trajectory_interpolator import Trajectory, TrajectoryPoint

try:
    import yaml

    HAS_YAML = True
except ImportError:
    HAS_YAML = False
    print("[警告] yaml 模块未安装，轨迹保存功能将不可用")


# =============================================================================
# 🎛️ 可调参数区（根据需求修改以下参数）
# =============================================================================

# -------------------- 机械臂连接参数 --------------------
ROBOT_IP = "192.168.10.21"  # 机械臂IP地址
ARM_SIDE = "right"  # 机械臂侧边: "left" 或 "right"

# -------------------- 切割运动参数 --------------------
STEP_DX = 0.0  # X方向单步位移 (m)
STEP_DY = 0.0  # Y方向单步位移 (m)
STEP_DZ = -0.017  # Z方向单步位移 (m)

CUT_STEPS = 1  # 每轮下切步数
Y_OFFSET = 0.015  # 每轮切割后Y方向平移距离 (m)
NUM_CYCLES = 6  # 切割循环次数

# -------------------- 速度和加速度参数 --------------------
MOVE_SPEED = 0.15  # 速度因子 (0.0 ~ 1.0)
MOVE_ACCEL = 0.075  # 加速度因子 (0.0 ~ 1.0)

# -------------------- 平滑控制参数 --------------------
JERK_PERCENT = 0.02  # Jerk百分比 (0.0 ~ 1.0)
ACC_PERCENT = 0.06  # 加速度百分比 (0.0 ~ 1.0)

USE_FLANGE_COORDINATE = True  # True=使用法兰坐标系，False=使用基坐标系
CYCLE_Z_COMP_PER_LOOP = 0.001  # 循环补偿量 (m)

# -------------------- WeightedIK 参数 --------------------
ENABLE_WEIGHTED_IK_LINEAR = True  # 是否启用WeightedIK
INTERPOLATION_SEGMENTS = 15  # 笛卡尔直线插值分段数
JOINT1_LOCK_WEIGHT = 0.001  # 关节1锁定权重
IK_MAX_ITER = 100  # IK最大迭代次数
IK_POS_TOLERANCE = 1e-4  # IK位置收敛容差 (m)
IK_ORI_TOLERANCE = 1e-3  # IK姿态收敛容差 (rad)

# -------------------- 流式执行参数 --------------------
EXECUTION_MODE = "stream"  # "stream"=流式执行(平滑), "step"=逐段执行
STREAM_DURATION = 2.0  # 流式执行轨迹时长 (秒)
STREAM_FOLLOW_MODE = True  # True=高跟随模式，False=平滑模式
STREAM_CONTROL_HZ = 100  # 控制频率 (Hz)
STREAM_EMA_ALPHA = 0.1  # EMA滤波系数 (0.0 ~ 1.0)
STREAM_WARMUP_COUNT = 1  # 预热次数
STREAM_ENDPOINT_SETTLE_TIME = 0.5  # 终点锁定时间 (秒)
SHIFT_Y_CORRECTION_TOL = 0.0005  # 平移后Y闭环容差 (m)

# -------------------- 轨迹缓存配置 --------------------
TRAJECTORY_DIR = "trajectory_cache"  # 轨迹缓存目录
FULL_TRAJECTORY_FILE = "full_trajectory_cache.yaml"  # 单文件全程缓存

# =============================================================================


def set_jerk_control(robot, acc_percent=ACC_PERCENT, jerk_percent=JERK_PERCENT):
    try:
        if hasattr(robot, "adjust_acceleration"):
            success = robot.adjust_acceleration(acc_percent, jerk_percent)
            if success:
                print(
                    f"[Jerk] acc={acc_percent * 100:.0f}%, jerk={jerk_percent * 100:.0f}%"
                )
            else:
                print("[Jerk] 设置失败")
            return success
        else:
            print("[Jerk] 警告: adjust_acceleration 方法不可用，跳过Jerk设置")
            return False
    except Exception as e:
        print(f"[Jerk] 异常: {e}")
        return False


def restore_default_jerk(robot):
    try:
        robot.adjust_acceleration(1.0, 1.0)
        print("[Jerk] 恢复默认")
    except:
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


def euler_to_quaternion(r, p, y):
    cr, sr = math.cos(r * 0.5), math.sin(r * 0.5)
    cp, sp = math.cos(p * 0.5), math.sin(p * 0.5)
    cy, sy = math.cos(y * 0.5), math.sin(y * 0.5)
    w = cr * cp * cy + sr * sp * sy
    x = sr * cp * cy - cr * sp * sy
    y = cr * sp * cy + sr * cp * sy
    z = cr * cp * sy - sr * sp * cy
    return (w, x, y, z)


def quaternion_to_euler(w, x, y, z):
    roll = math.atan2(2 * (w * x + y * z), 1 - 2 * (x * x + y * y))
    sinp = 2 * (w * y - z * x)
    pitch = math.copysign(math.pi * 0.5, sinp) if abs(sinp) >= 1 else math.asin(sinp)
    yaw = math.atan2(2 * (w * z + x * y), 1 - 2 * (y * y + z * z))
    return (roll, pitch, yaw)


def quaternion_slerp(q1, q2, t):
    w1, x1, y1, z1 = q1
    w2, x2, y2, z2 = q2
    dot = w1 * w2 + x1 * x2 + y1 * y2 + z1 * z2
    if dot < 0:
        w2, x2, y2, z2 = -w2, -x2, -y2, -z2
        dot = -dot
    if dot > 0.9995:
        rw = w1 + t * (w2 - w1)
        rx = x1 + t * (x2 - x1)
        ry = y1 + t * (y2 - y1)
        rz = z1 + t * (z2 - z1)
        norm = math.sqrt(rw**2 + rx**2 + ry**2 + rz**2)
        return (rw / norm, rx / norm, ry / norm, rz / norm)
    angle = math.acos(dot)
    a = math.sin((1 - t) * angle) / math.sin(angle)
    b = math.sin(t * angle) / math.sin(angle)
    return (a * w1 + b * w2, a * x1 + b * x2, a * y1 + b * y2, a * z1 + b * z2)


def transform_flange_to_base(dx, dy, dz, R_flange):
    dx_base = R_flange[0][0] * dx + R_flange[0][1] * dy + R_flange[0][2] * dz
    dy_base = R_flange[1][0] * dx + R_flange[1][1] * dy + R_flange[1][2] * dz
    dz_base = R_flange[2][0] * dx + R_flange[2][1] * dy + R_flange[2][2] * dz
    return dx_base, dy_base, dz_base


def get_flange_negative_z_axis(eul):
    rot = rpy_to_rot(eul.x, eul.y, eul.z)
    return (-rot[0][2], -rot[1][2], -rot[2][2])


def get_target_pose(robot, arm, dx, dy, dz, label, use_flange_coord=None):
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
    else:
        base_dx, base_dy, base_dz = dx, dy, dz
    target_pos = LbotPosition(pos.x + base_dx, pos.y + base_dy, pos.z + base_dz)
    q = euler_to_quaternion(eul.x, eul.y, eul.z)
    target_q = quaternion_slerp(q, q, 1.0)
    target_rpy = quaternion_to_euler(*target_q)
    target_eul = LbotEuler(target_rpy[0], target_rpy[1], target_rpy[2])
    print(f"[{label}] -> ({target_pos.x:.4f}, {target_pos.y:.4f}, {target_pos.z:.4f})")
    return target_pos, target_eul


# ==================== 手动轨迹缓存功能 ====================


def _to_list(obj):
    """递归将所有tuple/numpy类型转换为list"""
    if isinstance(obj, tuple):
        return [_to_list(item) for item in obj]
    elif isinstance(obj, list):
        return [_to_list(item) for item in obj]
    elif isinstance(obj, np.ndarray):
        return obj.tolist()
    elif isinstance(obj, dict):
        return {key: _to_list(value) for key, value in obj.items()}
    else:
        return obj


def _to_numpy(obj):
    """递归将list转换为numpy数组"""
    if isinstance(obj, list):
        if all(isinstance(i, (int, float)) for i in obj):
            return np.array(obj)
        return [_to_numpy(i) for i in obj]
    elif isinstance(obj, dict):
        return {key: _to_numpy(value) for key, value in obj.items()}
    else:
        return obj


def _fmt_float(v):
    if abs(v) < 1e-12:
        v = 0.0
    return f"{v:.9f}"


def _build_run_param_key():
    """构建严格参数键（字符串化，无容差匹配）。"""
    key = {
        "arm_side": ARM_SIDE,
        "step_dx": _fmt_float(STEP_DX),
        "step_dy": _fmt_float(STEP_DY),
        "step_dz": _fmt_float(STEP_DZ),
        "cut_steps": str(CUT_STEPS),
        "y_offset": _fmt_float(Y_OFFSET),
        "num_cycles": str(NUM_CYCLES),
        "cycle_z_comp_per_loop": _fmt_float(CYCLE_Z_COMP_PER_LOOP),
        "use_flange_coordinate": str(int(USE_FLANGE_COORDINATE)),
        "interpolation_segments": str(INTERPOLATION_SEGMENTS),
        "joint1_lock_weight": _fmt_float(JOINT1_LOCK_WEIGHT),
        "ik_pos_tolerance": _fmt_float(IK_POS_TOLERANCE),
        "ik_ori_tolerance": _fmt_float(IK_ORI_TOLERANCE),
        "execution_mode": EXECUTION_MODE,
        "stream_duration": _fmt_float(STREAM_DURATION),
        "stream_follow_mode": str(int(STREAM_FOLLOW_MODE)),
        "stream_control_hz": str(STREAM_CONTROL_HZ),
    }
    return key


def _run_param_key_str(run_key):
    return json.dumps(run_key, sort_keys=True, ensure_ascii=True)


def _full_cache_file_path():
    os.makedirs(TRAJECTORY_DIR, exist_ok=True)
    return os.path.join(TRAJECTORY_DIR, FULL_TRAJECTORY_FILE)


def load_full_trajectory_cache(verbose=True):
    """从单一缓存文件加载所有全程轨迹记录。"""
    if not HAS_YAML:
        print("[加载] 错误: yaml模块未安装，无法加载")
        return None

    filename = _full_cache_file_path()

    try:
        if not os.path.exists(filename):
            return {"entries": []}

        with open(filename, "r") as f:
            data = yaml.safe_load(f)

        if not data:
            return {"entries": []}

        if verbose:
            print(f"[加载] ✓ 全程缓存文件: {filename}")
            print(f"[加载]   记录条目数: {len(data.get('entries', []))}")

        if "entries" not in data:
            data["entries"] = []
        return data
    except Exception as e:
        print(f"[加载] ✗ 加载失败: {e}")
        return None


def find_exact_full_run_cache(run_key):
    """严格参数全等匹配（无容差），返回命中记录。"""
    data = load_full_trajectory_cache(verbose=False)
    if not data:
        return None

    target_key = _run_param_key_str(run_key)
    for entry in data.get("entries", []):
        if _run_param_key_str(entry.get("run_key", {})) == target_key:
            return entry
    return None


def save_full_run_cache(run_key, segments):
    """将一次完整demo轨迹保存到单一文件。"""
    if not HAS_YAML:
        print("[保存] 错误: yaml模块未安装，无法保存")
        return False

    data = load_full_trajectory_cache(verbose=False)
    if data is None:
        data = {"entries": []}

    key_str = _run_param_key_str(run_key)
    entries = data.get("entries", [])
    filtered = []
    for e in entries:
        if _run_param_key_str(e.get("run_key", {})) != key_str:
            filtered.append(e)

    dedup = {}
    ordered_ids = []
    for seg in segments:
        sid = seg.get("segment_id")
        if not sid:
            continue
        if sid not in dedup:
            ordered_ids.append(sid)
        dedup[sid] = {
            "segment_id": sid,
            "label": seg["label"],
            "direction": seg["direction"],
            "displacement": _to_list(seg["displacement"]),
            "start_joints": _to_list(seg["start_joints"]),
            "trajectory": _to_list(seg["trajectory"]),
        }

    normalized_segments = [dedup[k] for k in ordered_ids]

    filtered.append(
        {
            "run_key": run_key,
            "segments": normalized_segments,
            "saved_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        }
    )
    data["entries"] = filtered

    filename = _full_cache_file_path()
    try:
        with open(filename, "w") as f:
            yaml.dump(data, f, default_flow_style=False, allow_unicode=True)
        total_points = sum(len(seg["trajectory"]) for seg in normalized_segments)
        print(f"[保存] ✓ 全程轨迹已保存: {filename}")
        print(f"[保存]   段数: {len(normalized_segments)}, 轨迹点总数: {total_points}")
        return True
    except Exception as e:
        print(f"[保存] ✗ 保存失败: {e}")
        return False


# ==================== 核心函数 ====================


def create_fk_func(robot, arm):
    """创建正运动学函数"""

    def fk_func(joints_rad):
        joints_list = list(joints_rad)
        try:
            result = robot.compute_forward_kinematics(arm, joints_list)
        except AttributeError:
            print("[FK] 错误: compute_forward_kinematics 方法不可用")
            return None
        if result is None:
            return None
        position, euler = result
        return [position.x, position.y, position.z, euler.x, euler.y, euler.z]

    return fk_func


def interpolate_cartesian_linear(start_pose, target_pose, num_segments):
    """笛卡尔直线插值"""
    start_pos, start_eul = start_pose
    target_pos, target_eul = target_pose

    dx = target_pos.x - start_pos.x
    dy = target_pos.y - start_pos.y
    dz = target_pos.z - start_pos.z
    total_distance = math.sqrt(dx * dx + dy * dy + dz * dz)

    print(f"[插值] 起点: ({start_pos.x:.6f}, {start_pos.y:.6f}, {start_pos.z:.6f})")
    print(f"[插值] 终点: ({target_pos.x:.6f}, {target_pos.y:.6f}, {target_pos.z:.6f})")
    print(
        f"[插值] 位移: dx={dx * 1000:.3f}mm, dy={dy * 1000:.3f}mm, dz={dz * 1000:.3f}mm"
    )
    print(f"[插值] 总距离: {total_distance * 1000:.3f}mm, 分段数: {num_segments}")

    poses = []
    for i in range(1, num_segments + 1):
        t = i / num_segments
        pos = LbotPosition(
            start_pos.x + t * (target_pos.x - start_pos.x),
            start_pos.y + t * (target_pos.y - start_pos.y),
            start_pos.z + t * (target_pos.z - start_pos.z),
        )
        eul = start_eul
        poses.append((pos, eul))
    return poses


def solve_ik_with_joint1_constraint(
    ik_solver, target_pos, target_eul, current_joints, joint1_weight
):
    """使用 WeightedIK 求解IK，约束关节1"""
    target_pose = np.array(
        [
            target_pos.x,
            target_pos.y,
            target_pos.z,
            target_eul.x,
            target_eul.y,
            target_eul.z,
        ]
    )
    custom_weights = np.array([joint1_weight, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0])

    joints = ik_solver.solve(
        target_pose,
        np.array(current_joints),
        custom_weights=custom_weights,
        max_iter=IK_MAX_ITER,
        pos_tolerance=IK_POS_TOLERANCE,
        ori_tolerance=IK_ORI_TOLERANCE,
    )
    if joints is not None:
        j1_deg = joints[0] * 180 / math.pi
        j1_change = (joints[0] - current_joints[0]) * 180 / math.pi
        print(
            f"    [IK求解] ✓ 成功! pos_err={ik_solver._last_pos_error * 1000:.4f}mm, "
            f"ori_err={ik_solver._last_ori_error * 180 / math.pi:.4f}deg"
        )
        print(f"    [IK求解] 结果关节1: {j1_deg:.4f}° (变化: {j1_change:+.4f}°)")
    else:
        print(f"    [IK求解] ✗ 失败!")
    return joints


def build_joint_trajectory(
    robot,
    arm,
    start_pos,
    start_eul,
    target_pos,
    target_eul,
    num_segments,
    joint1_weight,
    label,
):
    """构建关节轨迹"""
    print(f"\n[{label}] [IK求解] 开始求解...")

    fk_func = create_fk_func(robot, arm)
    if fk_func is None:
        print(f"[{label}] [IK求解] ERROR: 创建FK函数失败")
        return None
    ik_solver = WeightedIK(fk_func)

    current_joints = robot.get_joint_positions(arm)
    if not current_joints:
        print(f"[{label}] [IK求解] ERROR: 获取关节角失败")
        return None
    print(f"[{label}] [IK求解] 起始关节1: {current_joints[0] * 180 / math.pi:.3f}°")

    poses = interpolate_cartesian_linear(
        (start_pos, start_eul), (target_pos, target_eul), num_segments
    )

    print(f"[{label}] [IK求解] 共{len(poses)}个目标点")

    joint_trajectory = []
    total_j1_change = 0.0
    solve_time = 0.0
    failed_count = 0

    for idx, (pos, eul) in enumerate(poses, start=1):
        t_start = time.time()
        joints = solve_ik_with_joint1_constraint(
            ik_solver, pos, eul, current_joints, joint1_weight
        )
        solve_time += time.time() - t_start

        if joints is None:
            print(f"[{label}] [IK求解] ✗ 段{idx}失败")
            failed_count += 1
            continue

        j1_change = (joints[0] - current_joints[0]) * 180 / math.pi
        total_j1_change += j1_change

        joint_trajectory.append(joints)
        current_joints = joints

        if idx == len(poses):
            print(f"[{label}] [IK求解] 进度 {idx}/{len(poses)}")

    if failed_count > 0:
        print(f"[{label}] [IK求解] ⚠️ {failed_count}个点求解失败")

    print(
        f"[{label}] [IK求解] ✓ 完成! 耗时: {solve_time:.2f}s, 关节1总变化: {total_j1_change:+.4f}°"
    )

    return joint_trajectory


def execute_trajectory_stream(
    robot, arm, joint_trajectory, duration, speed, accel, label
):
    """使用 StreamExecutor 流式执行关节轨迹"""
    print(
        f"\n[{label}] [执行] 流式执行 ({len(joint_trajectory)}个点, 时长={duration:.2f}s)"
    )

    if len(joint_trajectory) == 0:
        print(f"[{label}] [执行] 轨迹为空!")
        return False

    # 不再移动到缓存轨迹起点，直接重放，避免“先到旧点位再切割”

    trajectory = Trajectory(mode="joint", total_time=duration)
    dt = duration / len(joint_trajectory)

    for idx, joints in enumerate(joint_trajectory):
        t = idx * dt
        trajectory.append(TrajectoryPoint(time=t, joints=list(joints)))

    executor = StreamExecutor(robot, arm)

    from lbot_catch.config import StreamConfig

    config = StreamConfig()
    config.CONTROL_FREQUENCY = STREAM_CONTROL_HZ
    config.EMA_ALPHA = STREAM_EMA_ALPHA
    config.WARMUP_COUNT = STREAM_WARMUP_COUNT
    config.FOLLOW_MODE = STREAM_FOLLOW_MODE
    config.ENDPOINT_SETTLE_TIME = STREAM_ENDPOINT_SETTLE_TIME
    executor.config = config

    print(f"[{label}] [执行] 开始流式发送轨迹...")
    report = executor.execute(trajectory)

    print(
        f"[{label}] [执行] ✓ 完成! 发送:{report['points_sent']}/{report['num_points']}, 耗时:{report.get('actual_duration', 0):.2f}s"
    )
    return True


def execute_trajectory_step(robot, arm, joint_trajectory, speed, accel, label):
    """使用传统方式逐段执行关节轨迹"""
    print(f"\n[{label}] [执行] 逐段执行 ({len(joint_trajectory)}段)")

    if len(joint_trajectory) == 0:
        print(f"[{label}] [执行] 轨迹为空!")
        return False

    for idx, joints in enumerate(joint_trajectory, start=1):
        ok = robot.move_to_joint_target(
            arm, joints, speed=speed, accel=accel, block=True
        )
        if not ok:
            print(f"[{label}] [执行] ✗ ERROR: 段 {idx} 失败: {robot.get_last_error()}")
            return False
    return True


def linear_move_to_pose_with_joint1_constraint(
    robot,
    arm,
    dx,
    dy,
    dz,
    speed,
    accel,
    label,
    num_segments=INTERPOLATION_SEGMENTS,
    joint1_weight=JOINT1_LOCK_WEIGHT,
    execution_mode=EXECUTION_MODE,
    use_cache=False,
    cached_segment=None,
    segment_id=None,
    record_segments=None,
    use_flange_coord_for_target=True,
):
    """执行带关节1约束的笛卡尔直线运动"""
    print(f"\n{'=' * 60}")
    print(
        f"[{label}] WeightedIK直线插补 (模式: {'缓存' if cached_segment else ('计算' if not use_cache else '混合')})"
    )
    print(f"{'=' * 60}")
    print(f"[{label}] 参数: 分段数={num_segments}, 关节1权重={joint1_weight}")
    print(
        f"[{label}] 目标位移: dx={dx * 1000:.1f}mm, dy={dy * 1000:.1f}mm, dz={dz * 1000:.1f}mm"
    )

    current_pose = robot.get_cartesian_pose(arm)
    if not current_pose:
        print(f"[{label}] ERROR: 获取位姿失败")
        return False
    start_pos, start_eul = current_pose
    start_joints = robot.get_joint_positions(arm)
    if not start_joints:
        print(f"[{label}] ERROR: 获取起始关节角失败")
        return False
    print(f"[{label}] 起点: ({start_pos.x:.6f}, {start_pos.y:.6f}, {start_pos.z:.6f})")

    target_pos, target_eul = get_target_pose(
        robot, arm, dx, dy, dz, label, use_flange_coord_for_target
    )
    if target_pos is None:
        return False

    if abs(dz) < 1e-12 and abs(dy) > 1e-12 and abs(dx) < 1e-12:
        direction = "shift"
    else:
        direction = "down" if dz < 0 else "up"
    joint_trajectory = None

    if cached_segment is not None:
        print(f"[{label}] [缓存] ✓ 命中全程缓存段: {segment_id}")
        cached_start_joints = cached_segment.get("start_joints")
        joint_trajectory = [
            np.array(joints, dtype=float) for joints in cached_segment.get("trajectory", [])
        ]
        if not joint_trajectory:
            print(f"[{label}] [缓存] ✗ 缓存段为空，回退到IK重算")
            joint_trajectory = None
        elif cached_start_joints is not None:
            base = np.array(cached_start_joints, dtype=float)
            now = np.array(start_joints, dtype=float)
            replay = []
            for joints in joint_trajectory:
                replay.append(now + (joints - base))
            joint_trajectory = replay

    # 如果没有缓存，则重新计算
    if joint_trajectory is None:
        print(f"[{label}] [IK求解] 需要重新计算...")
        joint_trajectory = build_joint_trajectory(
            robot,
            arm,
            start_pos,
            start_eul,
            target_pos,
            target_eul,
            num_segments,
            joint1_weight,
            label,
        )

        if joint_trajectory is None:
            return False

        if record_segments is not None:
            record_segments.append(
                {
                    "segment_id": segment_id,
                    "label": label,
                    "direction": direction,
                    "displacement": {"dx": dx, "dy": dy, "dz": dz},
                    "start_joints": list(start_joints),
                    "trajectory": [
                        joints.tolist() if isinstance(joints, np.ndarray) else list(joints)
                        for joints in joint_trajectory
                    ],
                }
            )

    # 执行轨迹
    if execution_mode == "stream":
        ok = execute_trajectory_stream(
            robot, arm, joint_trajectory, STREAM_DURATION, speed, accel, label
        )
    else:
        ok = execute_trajectory_step(robot, arm, joint_trajectory, speed, accel, label)

    if ok:
        final_joints = robot.get_joint_positions(arm)
        if final_joints:
            final_j1 = final_joints[0] * 180 / math.pi
            print(f"[{label}] ✓ 执行完成! 最终关节1: {final_j1:.4f}°")
        return True
    return False


def move_segment_linear(
    robot, arm, dx, dy, dz, speed, accel, label, use_flange_coord=None
):
    """执行笛卡尔直线运动（原始方法）"""
    target_pos, target_eul = get_target_pose(
        robot, arm, dx, dy, dz, label, use_flange_coord
    )
    if target_pos is None:
        return False
    ok = robot.linear_move_to_pose(
        arm, target_pos, target_eul, speed=speed, accel=accel, block=True
    )
    if not ok:
        print(f"[{label}] ERROR: linear_move failed: {robot.get_last_error()}")
        return False
    return True


def stabilize_shift_y_endpoint(
    robot, arm, shift_start_y, expected_y_offset, speed, accel, tol=SHIFT_Y_CORRECTION_TOL
):
    """平移阶段结束后，按基坐标Y进行小闭环修正，不改下切/回刀逻辑。"""
    pose = robot.get_cartesian_pose(arm)
    if not pose:
        print("[平移校正] ERROR: get_cartesian_pose failed")
        return False
    pos, _ = pose
    target_y = shift_start_y + expected_y_offset
    err_y = target_y - pos.y
    if abs(err_y) <= tol:
        print(f"[平移校正] 已在容差内，err={err_y * 1000:.3f}mm")
        return True
    print(f"[平移校正] 进行补偿: err={err_y * 1000:.3f}mm")
    return move_segment_linear(
        robot,
        arm,
        0.0,
        err_y,
        0.0,
        speed,
        accel,
        "平移校正",
        False,
    )


def get_projected_cut_depth(robot, arm, start_pos, start_eul):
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


def report_cycle_cut_depth(robot, arm, start_pos, start_eul, desired_depth):
    pose = robot.get_cartesian_pose(arm)
    if not pose:
        print("[深度] ERROR: get_cartesian_pose failed")
        return False
    pos, _ = pose
    dx = pos.x - start_pos[0]
    dy = pos.y - start_pos[1]
    dz = pos.z - start_pos[2]
    euclidean = math.sqrt(dx * dx + dy * dy + dz * dz)
    actual, flange_neg_z = get_projected_cut_depth(robot, arm, start_pos, start_eul)
    print(
        f"[深度] 目标={desired_depth * 1000:.3f}mm, 实际={actual * 1000:.3f}mm, "
        f"欧式={euclidean * 1000:.3f}mm"
    )
    return True


def main():
    parser = argparse.ArgumentParser(description="WeightedIK带关节1约束的直线插补")
    parser.add_argument(
        "--use-cache", action="store_true", help="按参数严格匹配全程缓存并直接回放"
    )
    parser.add_argument("--no-save", action="store_true", help="计算后不保存全程缓存")
    parser.add_argument(
        "--list-cache", action="store_true", help="列出所有缓存的轨迹文件"
    )
    args = parser.parse_args()

    # 列出缓存文件
    if args.list_cache:
        cache_path = _full_cache_file_path()
        if not os.path.exists(cache_path):
            print(f"全程缓存文件不存在: {cache_path}")
            return
        data = load_full_trajectory_cache(verbose=False)
        if data is None:
            print(f"全程缓存文件读取失败: {cache_path}")
            return
        entries = data.get("entries", [])
        print(f"全程缓存文件: {cache_path}")
        print(f"条目总数: {len(entries)}")
        for idx, entry in enumerate(entries, start=1):
            seg_count = len(entry.get("segments", []))
            total_points = sum(len(s.get("trajectory", [])) for s in entry.get("segments", []))
            print(f"  - 条目{idx}: 段数={seg_count}, 点数={total_points}, 保存时间={entry.get('saved_at', 'unknown')}")
        return

    if CUT_STEPS < 1 or NUM_CYCLES < 1:
        print("[ERROR] CUT_STEPS / NUM_CYCLES 必须 >= 1")
        raise SystemExit(2)

    arm = LbotArm.RIGHT_ARM if ARM_SIDE == "right" else LbotArm.LEFT_ARM
    robot = LbotRobot(ROBOT_IP)
    if not robot.connect():
        print(f"[ERROR] connect failed: {robot.get_last_error()}")
        raise SystemExit(1)

    use_cache = args.use_cache
    save_after_execute = not args.no_save

    try:
        print("=" * 70)
        print("测试脚本：WeightedIK 带关节1约束的直线插补 (手动缓存版)")
        print("=" * 70)
        print(f"[配置] 机械臂IP: {ROBOT_IP}, 臂侧: {ARM_SIDE}")
        print(f"[配置] Backend: {robot.backend_name}")
        print(f"[配置] 执行模式: {EXECUTION_MODE}")
        print(f"[配置] 缓存模式: {'启用' if use_cache else '禁用'}")
        print(f"[配置] 自动保存: {'启用' if save_after_execute else '禁用'}")
        print(
            f"[配置] 关节1权重: {JOINT1_LOCK_WEIGHT}, 分段数: {INTERPOLATION_SEGMENTS}"
        )
        print(
            f"[配置] 下切: dx={STEP_DX * 1000:.1f}mm, dy={STEP_DY * 1000:.1f}mm, dz={STEP_DZ * 1000:.1f}mm"
        )
        print(f"[配置] 循环: {NUM_CYCLES}次, 平移: {Y_OFFSET * 1000:.1f}mm")
        print("=" * 70)

        pose = robot.get_cartesian_pose(arm)
        if not pose:
            print("[ERROR] get_cartesian_pose failed")
            raise SystemExit(1)
        pos0, eul0 = pose
        print(f"\n[起点] 位置: ({pos0.x:.6f}, {pos0.y:.6f}, {pos0.z:.6f})")
        print(
            f"[起点] 欧拉: roll={math.degrees(eul0.x):.2f}°, pitch={math.degrees(eul0.y):.2f}°, yaw={math.degrees(eul0.z):.2f}°"
        )

        current_joints = robot.get_joint_positions(arm)
        if current_joints:
            print(
                f"[起点] 关节角: {[f'{j * 180 / math.pi:.2f}°' for j in current_joints]}"
            )
            print(f"[起点] 关节1: {current_joints[0] * 180 / math.pi:.4f}°")

        set_jerk_control(robot, ACC_PERCENT, JERK_PERCENT)

        run_key = _build_run_param_key()
        cached_run_entry = None
        cached_segments_map = {}
        recorded_segments = []

        if use_cache:
            cached_run_entry = find_exact_full_run_cache(run_key)
            if cached_run_entry:
                print("[缓存] ✓ 严格参数匹配命中，按保存点位执行")
                recorded_segments = list(cached_run_entry.get("segments", []))
                for seg in cached_run_entry.get("segments", []):
                    sid = seg.get("segment_id")
                    if sid:
                        cached_segments_map[sid] = seg
                print(f"[缓存]   可用段数: {len(cached_segments_map)}")
            else:
                print("[缓存] 未命中严格参数缓存，转为实时IK求解")

        for cycle in range(NUM_CYCLES):
            print(f"\n{'=' * 70}")
            print(f"===== 循环 {cycle + 1}/{NUM_CYCLES} =====")
            print(f"{'=' * 70}")

            cycle_comp = CYCLE_Z_COMP_PER_LOOP * cycle
            dz_sign = -1.0 if STEP_DZ < 0 else 1.0
            base_total_depth = abs(STEP_DZ) * CUT_STEPS
            cycle_total_depth = base_total_depth + cycle_comp
            cycle_step_dz = dz_sign * (cycle_total_depth / CUT_STEPS)
            print(
                f"[循环{cycle + 1}] 计划: 总下切={cycle_total_depth * 1000:.1f}mm, 单步={cycle_step_dz * 1000:.1f}mm"
            )

            cycle_start_pose = robot.get_cartesian_pose(arm)
            if not cycle_start_pose:
                print("[ERROR] get_cartesian_pose failed")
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

            current_joints_before = robot.get_joint_positions(arm)
            if current_joints_before:
                print(
                    f"[循环{cycle + 1}] 下切前关节1: {current_joints_before[0] * 180 / math.pi:.4f}°"
                )

            print(f"\n[循环{cycle + 1}] ================== 下切阶段 ==================")
            if ENABLE_WEIGHTED_IK_LINEAR:
                total_dz = cycle_step_dz * CUT_STEPS
                down_seg_id = f"cycle_{cycle + 1}_down"
                if not linear_move_to_pose_with_joint1_constraint(
                    robot,
                    arm,
                    STEP_DX * CUT_STEPS,
                    STEP_DY * CUT_STEPS,
                    total_dz,
                    MOVE_SPEED,
                    MOVE_ACCEL,
                    f"下行{cycle + 1}",
                    use_cache=use_cache,
                    cached_segment=cached_segments_map.get(down_seg_id),
                    segment_id=down_seg_id,
                    record_segments=recorded_segments,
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

            report_cycle_cut_depth(
                robot,
                arm,
                cycle_start_pos_snapshot,
                cycle_start_eul_snapshot,
                cycle_total_depth,
            )

            current_joints_after = robot.get_joint_positions(arm)
            if current_joints_after:
                j1_change = (
                    (current_joints_after[0] - current_joints_before[0]) * 180 / math.pi
                )
                print(
                    f"[循环{cycle + 1}] 下切后关节1: {current_joints_after[0] * 180 / math.pi:.4f}° (变化: {j1_change:+.4f}°)"
                )

            print(f"\n[循环{cycle + 1}] ================== 回刀阶段 ==================")
            if ENABLE_WEIGHTED_IK_LINEAR:
                total_dz = -cycle_step_dz * CUT_STEPS
                up_seg_id = f"cycle_{cycle + 1}_up"
                if not linear_move_to_pose_with_joint1_constraint(
                    robot,
                    arm,
                    -STEP_DX * CUT_STEPS,
                    -STEP_DY * CUT_STEPS,
                    total_dz,
                    MOVE_SPEED,
                    MOVE_ACCEL,
                    f"上行{cycle + 1}",
                    use_cache=use_cache,
                    cached_segment=cached_segments_map.get(up_seg_id),
                    segment_id=up_seg_id,
                    record_segments=recorded_segments,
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
                print(
                    f"\n[循环{cycle + 1}] ================== 平移阶段 =================="
                )
                shift_start_pose = robot.get_cartesian_pose(arm)
                if not shift_start_pose:
                    print("[ERROR] get_cartesian_pose failed")
                    raise SystemExit(1)
                shift_start_pos, _ = shift_start_pose
                # 必须在执行前做数值快照，避免SDK对象被后续运动原地更新
                shift_start_y_snapshot = float(shift_start_pos.y)
                if ENABLE_WEIGHTED_IK_LINEAR:
                    shift_seg_id = f"cycle_{cycle + 1}_shift"
                    if not linear_move_to_pose_with_joint1_constraint(
                        robot,
                        arm,
                        0.0,
                        Y_OFFSET,
                        0.0,
                        MOVE_SPEED,
                        MOVE_ACCEL,
                        f"平移{cycle + 1}",
                        use_cache=use_cache,
                        cached_segment=cached_segments_map.get(shift_seg_id),
                        segment_id=shift_seg_id,
                        record_segments=recorded_segments,
                        use_flange_coord_for_target=False,
                    ):
                        raise SystemExit(1)
                    if not stabilize_shift_y_endpoint(
                        robot,
                        arm,
                        shift_start_y_snapshot,
                        Y_OFFSET,
                        MOVE_SPEED,
                        MOVE_ACCEL,
                    ):
                        raise SystemExit(1)
                else:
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

        if save_after_execute and ENABLE_WEIGHTED_IK_LINEAR and recorded_segments:
            save_full_run_cache(run_key, recorded_segments)

        print(f"\n{'=' * 70}")
        print("[完成] 全部循环结束")
        print(f"{'=' * 70}")

        if ENABLE_WEIGHTED_IK_LINEAR:
            final_joints = robot.get_joint_positions(arm)
            if final_joints:
                print(
                    f"[总结] 最终关节角: {[f'{j * 180 / math.pi:.2f}°' for j in final_joints]}"
                )
                print(f"[总结] 最终关节1: {final_joints[0] * 180 / math.pi:.4f}°")

    finally:
        restore_default_jerk(robot)
        robot.disconnect()
        print("[断开] 已断开连接")


if __name__ == "__main__":
    main()#!/usr/bin/env python3
"""
测试脚本：基于 WeightedIK 的带关节1约束的笛卡尔直线插补 (手动缓存版)

原理：
1. 在起止点之间进行笛卡尔直线插值（保证末端轨迹是直线）
2. 对每个插值点使用 WeightedIK 求解IK（关节1权重设为极小值）
3. 使用 StreamExecutor 流式执行器平滑连续执行整个轨迹

改进点（相比v2）：
- 增加手动保存/加载轨迹功能
- IK求解结果可保存到文件供下次手动加载使用
- 支持命令行参数选择：重新计算 or 加载轨迹

这是方案的技术验证版本（A3手动缓存版）
"""

import sys
import os
import math
import time
import argparse
import json
import numpy as np
from pathlib import Path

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
    if api_root.is_dir():
        candidates.append(str(api_root))

    lbot_catch_root = (
        src_root / "dexbot_bottom_layer" / "dexbot_bottom_layer" / "lbot_catch"
    )
    if lbot_catch_root.is_dir():
        candidates.append(str(lbot_catch_root))

    for c in candidates:
        p = str(c)
        if p not in sys.path:
            sys.path.insert(0, p)
    return


_setup_path()
from lbot.lbot_robot import LbotArm, LbotEuler, LbotPosition, LbotRobot
from lbot_catch.weighted_ik import WeightedIK
from lbot_catch.stream_executor import StreamExecutor
from lbot_catch.trajectory_interpolator import Trajectory, TrajectoryPoint

try:
    import yaml

    HAS_YAML = True
except ImportError:
    HAS_YAML = False
    print("[警告] yaml 模块未安装，轨迹保存功能将不可用")


# =============================================================================
# 🎛️ 可调参数区（根据需求修改以下参数）
# =============================================================================

# -------------------- 机械臂连接参数 --------------------
ROBOT_IP = "192.168.10.21"  # 机械臂IP地址
ARM_SIDE = "right"  # 机械臂侧边: "left" 或 "right"

# -------------------- 切割运动参数 --------------------
STEP_DX = 0.0  # X方向单步位移 (m)
STEP_DY = 0.0  # Y方向单步位移 (m)
STEP_DZ = -0.017  # Z方向单步位移 (m)

CUT_STEPS = 1  # 每轮下切步数
Y_OFFSET = 0.015  # 每轮切割后Y方向平移距离 (m)
NUM_CYCLES = 6  # 切割循环次数

# -------------------- 速度和加速度参数 --------------------
MOVE_SPEED = 0.15  # 速度因子 (0.0 ~ 1.0)
MOVE_ACCEL = 0.075  # 加速度因子 (0.0 ~ 1.0)

# -------------------- 平滑控制参数 --------------------
JERK_PERCENT = 0.02  # Jerk百分比 (0.0 ~ 1.0)
ACC_PERCENT = 0.06  # 加速度百分比 (0.0 ~ 1.0)

USE_FLANGE_COORDINATE = True  # True=使用法兰坐标系，False=使用基坐标系
CYCLE_Z_COMP_PER_LOOP = 0.001  # 循环补偿量 (m)

# -------------------- WeightedIK 参数 --------------------
ENABLE_WEIGHTED_IK_LINEAR = True  # 是否启用WeightedIK
INTERPOLATION_SEGMENTS = 15  # 笛卡尔直线插值分段数
JOINT1_LOCK_WEIGHT = 0.001  # 关节1锁定权重
IK_MAX_ITER = 100  # IK最大迭代次数
IK_POS_TOLERANCE = 1e-4  # IK位置收敛容差 (m)
IK_ORI_TOLERANCE = 1e-3  # IK姿态收敛容差 (rad)

# -------------------- 流式执行参数 --------------------
EXECUTION_MODE = "stream"  # "stream"=流式执行(平滑), "step"=逐段执行
STREAM_DURATION = 2.0  # 流式执行轨迹时长 (秒)
STREAM_FOLLOW_MODE = True  # True=高跟随模式，False=平滑模式
STREAM_CONTROL_HZ = 100  # 控制频率 (Hz)
STREAM_EMA_ALPHA = 0.1  # EMA滤波系数 (0.0 ~ 1.0)
STREAM_WARMUP_COUNT = 1  # 预热次数
STREAM_ENDPOINT_SETTLE_TIME = 0.5  # 终点锁定时间 (秒)
SHIFT_Y_CORRECTION_TOL = 0.0005  # 平移后Y闭环容差 (m)

# -------------------- 轨迹缓存配置 --------------------
TRAJECTORY_DIR = "trajectory_cache"  # 轨迹缓存目录
FULL_TRAJECTORY_FILE = "full_trajectory_cache.yaml"  # 单文件全程缓存

# =============================================================================


def set_jerk_control(robot, acc_percent=ACC_PERCENT, jerk_percent=JERK_PERCENT):
    try:
        if hasattr(robot, "adjust_acceleration"):
            success = robot.adjust_acceleration(acc_percent, jerk_percent)
            if success:
                print(
                    f"[Jerk] acc={acc_percent * 100:.0f}%, jerk={jerk_percent * 100:.0f}%"
                )
            else:
                print("[Jerk] 设置失败")
            return success
        else:
            print("[Jerk] 警告: adjust_acceleration 方法不可用，跳过Jerk设置")
            return False
    except Exception as e:
        print(f"[Jerk] 异常: {e}")
        return False


def restore_default_jerk(robot):
    try:
        robot.adjust_acceleration(1.0, 1.0)
        print("[Jerk] 恢复默认")
    except:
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


def euler_to_quaternion(r, p, y):
    cr, sr = math.cos(r * 0.5), math.sin(r * 0.5)
    cp, sp = math.cos(p * 0.5), math.sin(p * 0.5)
    cy, sy = math.cos(y * 0.5), math.sin(y * 0.5)
    w = cr * cp * cy + sr * sp * sy
    x = sr * cp * cy - cr * sp * sy
    y = cr * sp * cy + sr * cp * sy
    z = cr * cp * sy - sr * sp * cy
    return (w, x, y, z)


def quaternion_to_euler(w, x, y, z):
    roll = math.atan2(2 * (w * x + y * z), 1 - 2 * (x * x + y * y))
    sinp = 2 * (w * y - z * x)
    pitch = math.copysign(math.pi * 0.5, sinp) if abs(sinp) >= 1 else math.asin(sinp)
    yaw = math.atan2(2 * (w * z + x * y), 1 - 2 * (y * y + z * z))
    return (roll, pitch, yaw)


def quaternion_slerp(q1, q2, t):
    w1, x1, y1, z1 = q1
    w2, x2, y2, z2 = q2
    dot = w1 * w2 + x1 * x2 + y1 * y2 + z1 * z2
    if dot < 0:
        w2, x2, y2, z2 = -w2, -x2, -y2, -z2
        dot = -dot
    if dot > 0.9995:
        rw = w1 + t * (w2 - w1)
        rx = x1 + t * (x2 - x1)
        ry = y1 + t * (y2 - y1)
        rz = z1 + t * (z2 - z1)
        norm = math.sqrt(rw**2 + rx**2 + ry**2 + rz**2)
        return (rw / norm, rx / norm, ry / norm, rz / norm)
    angle = math.acos(dot)
    a = math.sin((1 - t) * angle) / math.sin(angle)
    b = math.sin(t * angle) / math.sin(angle)
    return (a * w1 + b * w2, a * x1 + b * x2, a * y1 + b * y2, a * z1 + b * z2)


def transform_flange_to_base(dx, dy, dz, R_flange):
    dx_base = R_flange[0][0] * dx + R_flange[0][1] * dy + R_flange[0][2] * dz
    dy_base = R_flange[1][0] * dx + R_flange[1][1] * dy + R_flange[1][2] * dz
    dz_base = R_flange[2][0] * dx + R_flange[2][1] * dy + R_flange[2][2] * dz
    return dx_base, dy_base, dz_base


def get_flange_negative_z_axis(eul):
    rot = rpy_to_rot(eul.x, eul.y, eul.z)
    return (-rot[0][2], -rot[1][2], -rot[2][2])


def get_target_pose(robot, arm, dx, dy, dz, label, use_flange_coord=None):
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
    else:
        base_dx, base_dy, base_dz = dx, dy, dz
    target_pos = LbotPosition(pos.x + base_dx, pos.y + base_dy, pos.z + base_dz)
    q = euler_to_quaternion(eul.x, eul.y, eul.z)
    target_q = quaternion_slerp(q, q, 1.0)
    target_rpy = quaternion_to_euler(*target_q)
    target_eul = LbotEuler(target_rpy[0], target_rpy[1], target_rpy[2])
    print(f"[{label}] -> ({target_pos.x:.4f}, {target_pos.y:.4f}, {target_pos.z:.4f})")
    return target_pos, target_eul


# ==================== 手动轨迹缓存功能 ====================


def _to_list(obj):
    """递归将所有tuple/numpy类型转换为list"""
    if isinstance(obj, tuple):
        return [_to_list(item) for item in obj]
    elif isinstance(obj, list):
        return [_to_list(item) for item in obj]
    elif isinstance(obj, np.ndarray):
        return obj.tolist()
    elif isinstance(obj, dict):
        return {key: _to_list(value) for key, value in obj.items()}
    else:
        return obj


def _to_numpy(obj):
    """递归将list转换为numpy数组"""
    if isinstance(obj, list):
        if all(isinstance(i, (int, float)) for i in obj):
            return np.array(obj)
        return [_to_numpy(i) for i in obj]
    elif isinstance(obj, dict):
        return {key: _to_numpy(value) for key, value in obj.items()}
    else:
        return obj


def _fmt_float(v):
    if abs(v) < 1e-12:
        v = 0.0
    return f"{v:.9f}"


def _build_run_param_key():
    """构建严格参数键（字符串化，无容差匹配）。"""
    key = {
        "arm_side": ARM_SIDE,
        "step_dx": _fmt_float(STEP_DX),
        "step_dy": _fmt_float(STEP_DY),
        "step_dz": _fmt_float(STEP_DZ),
        "cut_steps": str(CUT_STEPS),
        "y_offset": _fmt_float(Y_OFFSET),
        "num_cycles": str(NUM_CYCLES),
        "cycle_z_comp_per_loop": _fmt_float(CYCLE_Z_COMP_PER_LOOP),
        "use_flange_coordinate": str(int(USE_FLANGE_COORDINATE)),
        "interpolation_segments": str(INTERPOLATION_SEGMENTS),
        "joint1_lock_weight": _fmt_float(JOINT1_LOCK_WEIGHT),
        "ik_pos_tolerance": _fmt_float(IK_POS_TOLERANCE),
        "ik_ori_tolerance": _fmt_float(IK_ORI_TOLERANCE),
        "execution_mode": EXECUTION_MODE,
        "stream_duration": _fmt_float(STREAM_DURATION),
        "stream_follow_mode": str(int(STREAM_FOLLOW_MODE)),
        "stream_control_hz": str(STREAM_CONTROL_HZ),
    }
    return key


def _run_param_key_str(run_key):
    return json.dumps(run_key, sort_keys=True, ensure_ascii=True)


def _full_cache_file_path():
    os.makedirs(TRAJECTORY_DIR, exist_ok=True)
    return os.path.join(TRAJECTORY_DIR, FULL_TRAJECTORY_FILE)


def load_full_trajectory_cache(verbose=True):
    """从单一缓存文件加载所有全程轨迹记录。"""
    if not HAS_YAML:
        print("[加载] 错误: yaml模块未安装，无法加载")
        return None

    filename = _full_cache_file_path()

    try:
        if not os.path.exists(filename):
            return {"entries": []}

        with open(filename, "r") as f:
            data = yaml.safe_load(f)

        if not data:
            return {"entries": []}

        if verbose:
            print(f"[加载] ✓ 全程缓存文件: {filename}")
            print(f"[加载]   记录条目数: {len(data.get('entries', []))}")

        if "entries" not in data:
            data["entries"] = []
        return data
    except Exception as e:
        print(f"[加载] ✗ 加载失败: {e}")
        return None


def find_exact_full_run_cache(run_key):
    """严格参数全等匹配（无容差），返回命中记录。"""
    data = load_full_trajectory_cache(verbose=False)
    if not data:
        return None

    target_key = _run_param_key_str(run_key)
    for entry in data.get("entries", []):
        if _run_param_key_str(entry.get("run_key", {})) == target_key:
            return entry
    return None


def save_full_run_cache(run_key, segments):
    """将一次完整demo轨迹保存到单一文件。"""
    if not HAS_YAML:
        print("[保存] 错误: yaml模块未安装，无法保存")
        return False

    data = load_full_trajectory_cache(verbose=False)
    if data is None:
        data = {"entries": []}

    key_str = _run_param_key_str(run_key)
    entries = data.get("entries", [])
    filtered = []
    for e in entries:
        if _run_param_key_str(e.get("run_key", {})) != key_str:
            filtered.append(e)

    dedup = {}
    ordered_ids = []
    for seg in segments:
        sid = seg.get("segment_id")
        if not sid:
            continue
        if sid not in dedup:
            ordered_ids.append(sid)
        dedup[sid] = {
            "segment_id": sid,
            "label": seg["label"],
            "direction": seg["direction"],
            "displacement": _to_list(seg["displacement"]),
            "start_joints": _to_list(seg["start_joints"]),
            "trajectory": _to_list(seg["trajectory"]),
        }

    normalized_segments = [dedup[k] for k in ordered_ids]

    filtered.append(
        {
            "run_key": run_key,
            "segments": normalized_segments,
            "saved_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        }
    )
    data["entries"] = filtered

    filename = _full_cache_file_path()
    try:
        with open(filename, "w") as f:
            yaml.dump(data, f, default_flow_style=False, allow_unicode=True)
        total_points = sum(len(seg["trajectory"]) for seg in normalized_segments)
        print(f"[保存] ✓ 全程轨迹已保存: {filename}")
        print(f"[保存]   段数: {len(normalized_segments)}, 轨迹点总数: {total_points}")
        return True
    except Exception as e:
        print(f"[保存] ✗ 保存失败: {e}")
        return False


# ==================== 核心函数 ====================


def create_fk_func(robot, arm):
    """创建正运动学函数"""

    def fk_func(joints_rad):
        joints_list = list(joints_rad)
        try:
            result = robot.compute_forward_kinematics(arm, joints_list)
        except AttributeError:
            print("[FK] 错误: compute_forward_kinematics 方法不可用")
            return None
        if result is None:
            return None
        position, euler = result
        return [position.x, position.y, position.z, euler.x, euler.y, euler.z]

    return fk_func


def interpolate_cartesian_linear(start_pose, target_pose, num_segments):
    """笛卡尔直线插值"""
    start_pos, start_eul = start_pose
    target_pos, target_eul = target_pose

    dx = target_pos.x - start_pos.x
    dy = target_pos.y - start_pos.y
    dz = target_pos.z - start_pos.z
    total_distance = math.sqrt(dx * dx + dy * dy + dz * dz)

    print(f"[插值] 起点: ({start_pos.x:.6f}, {start_pos.y:.6f}, {start_pos.z:.6f})")
    print(f"[插值] 终点: ({target_pos.x:.6f}, {target_pos.y:.6f}, {target_pos.z:.6f})")
    print(
        f"[插值] 位移: dx={dx * 1000:.3f}mm, dy={dy * 1000:.3f}mm, dz={dz * 1000:.3f}mm"
    )
    print(f"[插值] 总距离: {total_distance * 1000:.3f}mm, 分段数: {num_segments}")

    poses = []
    for i in range(1, num_segments + 1):
        t = i / num_segments
        pos = LbotPosition(
            start_pos.x + t * (target_pos.x - start_pos.x),
            start_pos.y + t * (target_pos.y - start_pos.y),
            start_pos.z + t * (target_pos.z - start_pos.z),
        )
        eul = start_eul
        poses.append((pos, eul))
    return poses


def solve_ik_with_joint1_constraint(
    ik_solver, target_pos, target_eul, current_joints, joint1_weight
):
    """使用 WeightedIK 求解IK，约束关节1"""
    target_pose = np.array(
        [
            target_pos.x,
            target_pos.y,
            target_pos.z,
            target_eul.x,
            target_eul.y,
            target_eul.z,
        ]
    )
    custom_weights = np.array([joint1_weight, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0])

    joints = ik_solver.solve(
        target_pose,
        np.array(current_joints),
        custom_weights=custom_weights,
        max_iter=IK_MAX_ITER,
        pos_tolerance=IK_POS_TOLERANCE,
        ori_tolerance=IK_ORI_TOLERANCE,
    )
    if joints is not None:
        j1_deg = joints[0] * 180 / math.pi
        j1_change = (joints[0] - current_joints[0]) * 180 / math.pi
        print(
            f"    [IK求解] ✓ 成功! pos_err={ik_solver._last_pos_error * 1000:.4f}mm, "
            f"ori_err={ik_solver._last_ori_error * 180 / math.pi:.4f}deg"
        )
        print(f"    [IK求解] 结果关节1: {j1_deg:.4f}° (变化: {j1_change:+.4f}°)")
    else:
        print(f"    [IK求解] ✗ 失败!")
    return joints


def build_joint_trajectory(
    robot,
    arm,
    start_pos,
    start_eul,
    target_pos,
    target_eul,
    num_segments,
    joint1_weight,
    label,
):
    """构建关节轨迹"""
    print(f"\n[{label}] [IK求解] 开始求解...")

    fk_func = create_fk_func(robot, arm)
    if fk_func is None:
        print(f"[{label}] [IK求解] ERROR: 创建FK函数失败")
        return None
    ik_solver = WeightedIK(fk_func)

    current_joints = robot.get_joint_positions(arm)
    if not current_joints:
        print(f"[{label}] [IK求解] ERROR: 获取关节角失败")
        return None
    print(f"[{label}] [IK求解] 起始关节1: {current_joints[0] * 180 / math.pi:.3f}°")

    poses = interpolate_cartesian_linear(
        (start_pos, start_eul), (target_pos, target_eul), num_segments
    )

    print(f"[{label}] [IK求解] 共{len(poses)}个目标点")

    joint_trajectory = []
    total_j1_change = 0.0
    solve_time = 0.0
    failed_count = 0

    for idx, (pos, eul) in enumerate(poses, start=1):
        t_start = time.time()
        joints = solve_ik_with_joint1_constraint(
            ik_solver, pos, eul, current_joints, joint1_weight
        )
        solve_time += time.time() - t_start

        if joints is None:
            print(f"[{label}] [IK求解] ✗ 段{idx}失败")
            failed_count += 1
            continue

        j1_change = (joints[0] - current_joints[0]) * 180 / math.pi
        total_j1_change += j1_change

        joint_trajectory.append(joints)
        current_joints = joints

        if idx == len(poses):
            print(f"[{label}] [IK求解] 进度 {idx}/{len(poses)}")

    if failed_count > 0:
        print(f"[{label}] [IK求解] ⚠️ {failed_count}个点求解失败")

    print(
        f"[{label}] [IK求解] ✓ 完成! 耗时: {solve_time:.2f}s, 关节1总变化: {total_j1_change:+.4f}°"
    )

    return joint_trajectory


def execute_trajectory_stream(
    robot, arm, joint_trajectory, duration, speed, accel, label
):
    """使用 StreamExecutor 流式执行关节轨迹"""
    print(
        f"\n[{label}] [执行] 流式执行 ({len(joint_trajectory)}个点, 时长={duration:.2f}s)"
    )

    if len(joint_trajectory) == 0:
        print(f"[{label}] [执行] 轨迹为空!")
        return False

    # 不再移动到缓存轨迹起点，直接重放，避免“先到旧点位再切割”

    trajectory = Trajectory(mode="joint", total_time=duration)
    dt = duration / len(joint_trajectory)

    for idx, joints in enumerate(joint_trajectory):
        t = idx * dt
        trajectory.append(TrajectoryPoint(time=t, joints=list(joints)))

    executor = StreamExecutor(robot, arm)

    from lbot_catch.config import StreamConfig

    config = StreamConfig()
    config.CONTROL_FREQUENCY = STREAM_CONTROL_HZ
    config.EMA_ALPHA = STREAM_EMA_ALPHA
    config.WARMUP_COUNT = STREAM_WARMUP_COUNT
    config.FOLLOW_MODE = STREAM_FOLLOW_MODE
    config.ENDPOINT_SETTLE_TIME = STREAM_ENDPOINT_SETTLE_TIME
    executor.config = config

    print(f"[{label}] [执行] 开始流式发送轨迹...")
    report = executor.execute(trajectory)

    print(
        f"[{label}] [执行] ✓ 完成! 发送:{report['points_sent']}/{report['num_points']}, 耗时:{report.get('actual_duration', 0):.2f}s"
    )
    return True


def execute_trajectory_step(robot, arm, joint_trajectory, speed, accel, label):
    """使用传统方式逐段执行关节轨迹"""
    print(f"\n[{label}] [执行] 逐段执行 ({len(joint_trajectory)}段)")

    if len(joint_trajectory) == 0:
        print(f"[{label}] [执行] 轨迹为空!")
        return False

    for idx, joints in enumerate(joint_trajectory, start=1):
        ok = robot.move_to_joint_target(
            arm, joints, speed=speed, accel=accel, block=True
        )
        if not ok:
            print(f"[{label}] [执行] ✗ ERROR: 段 {idx} 失败: {robot.get_last_error()}")
            return False
    return True


def linear_move_to_pose_with_joint1_constraint(
    robot,
    arm,
    dx,
    dy,
    dz,
    speed,
    accel,
    label,
    num_segments=INTERPOLATION_SEGMENTS,
    joint1_weight=JOINT1_LOCK_WEIGHT,
    execution_mode=EXECUTION_MODE,
    use_cache=False,
    cached_segment=None,
    segment_id=None,
    record_segments=None,
    use_flange_coord_for_target=True,
):
    """执行带关节1约束的笛卡尔直线运动"""
    print(f"\n{'=' * 60}")
    print(
        f"[{label}] WeightedIK直线插补 (模式: {'缓存' if cached_segment else ('计算' if not use_cache else '混合')})"
    )
    print(f"{'=' * 60}")
    print(f"[{label}] 参数: 分段数={num_segments}, 关节1权重={joint1_weight}")
    print(
        f"[{label}] 目标位移: dx={dx * 1000:.1f}mm, dy={dy * 1000:.1f}mm, dz={dz * 1000:.1f}mm"
    )

    current_pose = robot.get_cartesian_pose(arm)
    if not current_pose:
        print(f"[{label}] ERROR: 获取位姿失败")
        return False
    start_pos, start_eul = current_pose
    start_joints = robot.get_joint_positions(arm)
    if not start_joints:
        print(f"[{label}] ERROR: 获取起始关节角失败")
        return False
    print(f"[{label}] 起点: ({start_pos.x:.6f}, {start_pos.y:.6f}, {start_pos.z:.6f})")

    target_pos, target_eul = get_target_pose(
        robot, arm, dx, dy, dz, label, use_flange_coord_for_target
    )
    if target_pos is None:
        return False

    if abs(dz) < 1e-12 and abs(dy) > 1e-12 and abs(dx) < 1e-12:
        direction = "shift"
    else:
        direction = "down" if dz < 0 else "up"
    joint_trajectory = None

    if cached_segment is not None:
        print(f"[{label}] [缓存] ✓ 命中全程缓存段: {segment_id}")
        cached_start_joints = cached_segment.get("start_joints")
        joint_trajectory = [
            np.array(joints, dtype=float) for joints in cached_segment.get("trajectory", [])
        ]
        if not joint_trajectory:
            print(f"[{label}] [缓存] ✗ 缓存段为空，回退到IK重算")
            joint_trajectory = None
        elif cached_start_joints is not None:
            base = np.array(cached_start_joints, dtype=float)
            now = np.array(start_joints, dtype=float)
            replay = []
            for joints in joint_trajectory:
                replay.append(now + (joints - base))
            joint_trajectory = replay

    # 如果没有缓存，则重新计算
    if joint_trajectory is None:
        print(f"[{label}] [IK求解] 需要重新计算...")
        joint_trajectory = build_joint_trajectory(
            robot,
            arm,
            start_pos,
            start_eul,
            target_pos,
            target_eul,
            num_segments,
            joint1_weight,
            label,
        )

        if joint_trajectory is None:
            return False

        if record_segments is not None:
            record_segments.append(
                {
                    "segment_id": segment_id,
                    "label": label,
                    "direction": direction,
                    "displacement": {"dx": dx, "dy": dy, "dz": dz},
                    "start_joints": list(start_joints),
                    "trajectory": [
                        joints.tolist() if isinstance(joints, np.ndarray) else list(joints)
                        for joints in joint_trajectory
                    ],
                }
            )

    # 执行轨迹
    if execution_mode == "stream":
        ok = execute_trajectory_stream(
            robot, arm, joint_trajectory, STREAM_DURATION, speed, accel, label
        )
    else:
        ok = execute_trajectory_step(robot, arm, joint_trajectory, speed, accel, label)

    if ok:
        final_joints = robot.get_joint_positions(arm)
        if final_joints:
            final_j1 = final_joints[0] * 180 / math.pi
            print(f"[{label}] ✓ 执行完成! 最终关节1: {final_j1:.4f}°")
        return True
    return False


def move_segment_linear(
    robot, arm, dx, dy, dz, speed, accel, label, use_flange_coord=None
):
    """执行笛卡尔直线运动（原始方法）"""
    target_pos, target_eul = get_target_pose(
        robot, arm, dx, dy, dz, label, use_flange_coord
    )
    if target_pos is None:
        return False
    ok = robot.linear_move_to_pose(
        arm, target_pos, target_eul, speed=speed, accel=accel, block=True
    )
    if not ok:
        print(f"[{label}] ERROR: linear_move failed: {robot.get_last_error()}")
        return False
    return True


def stabilize_shift_y_endpoint(
    robot, arm, shift_start_y, expected_y_offset, speed, accel, tol=SHIFT_Y_CORRECTION_TOL
):
    """平移阶段结束后，按基坐标Y进行小闭环修正，不改下切/回刀逻辑。"""
    pose = robot.get_cartesian_pose(arm)
    if not pose:
        print("[平移校正] ERROR: get_cartesian_pose failed")
        return False
    pos, _ = pose
    target_y = shift_start_y + expected_y_offset
    err_y = target_y - pos.y
    if abs(err_y) <= tol:
        print(f"[平移校正] 已在容差内，err={err_y * 1000:.3f}mm")
        return True
    print(f"[平移校正] 进行补偿: err={err_y * 1000:.3f}mm")
    return move_segment_linear(
        robot,
        arm,
        0.0,
        err_y,
        0.0,
        speed,
        accel,
        "平移校正",
        False,
    )


def get_projected_cut_depth(robot, arm, start_pos, start_eul):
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


def report_cycle_cut_depth(robot, arm, start_pos, start_eul, desired_depth):
    pose = robot.get_cartesian_pose(arm)
    if not pose:
        print("[深度] ERROR: get_cartesian_pose failed")
        return False
    pos, _ = pose
    dx = pos.x - start_pos[0]
    dy = pos.y - start_pos[1]
    dz = pos.z - start_pos[2]
    euclidean = math.sqrt(dx * dx + dy * dy + dz * dz)
    actual, flange_neg_z = get_projected_cut_depth(robot, arm, start_pos, start_eul)
    print(
        f"[深度] 目标={desired_depth * 1000:.3f}mm, 实际={actual * 1000:.3f}mm, "
        f"欧式={euclidean * 1000:.3f}mm"
    )
    return True


def main():
    parser = argparse.ArgumentParser(description="WeightedIK带关节1约束的直线插补")
    parser.add_argument(
        "--use-cache", action="store_true", help="按参数严格匹配全程缓存并直接回放"
    )
    parser.add_argument("--no-save", action="store_true", help="计算后不保存全程缓存")
    parser.add_argument(
        "--list-cache", action="store_true", help="列出所有缓存的轨迹文件"
    )
    args = parser.parse_args()

    # 列出缓存文件
    if args.list_cache:
        cache_path = _full_cache_file_path()
        if not os.path.exists(cache_path):
            print(f"全程缓存文件不存在: {cache_path}")
            return
        data = load_full_trajectory_cache(verbose=False)
        if data is None:
            print(f"全程缓存文件读取失败: {cache_path}")
            return
        entries = data.get("entries", [])
        print(f"全程缓存文件: {cache_path}")
        print(f"条目总数: {len(entries)}")
        for idx, entry in enumerate(entries, start=1):
            seg_count = len(entry.get("segments", []))
            total_points = sum(len(s.get("trajectory", [])) for s in entry.get("segments", []))
            print(f"  - 条目{idx}: 段数={seg_count}, 点数={total_points}, 保存时间={entry.get('saved_at', 'unknown')}")
        return

    if CUT_STEPS < 1 or NUM_CYCLES < 1:
        print("[ERROR] CUT_STEPS / NUM_CYCLES 必须 >= 1")
        raise SystemExit(2)

    arm = LbotArm.RIGHT_ARM if ARM_SIDE == "right" else LbotArm.LEFT_ARM
    robot = LbotRobot(ROBOT_IP)
    if not robot.connect():
        print(f"[ERROR] connect failed: {robot.get_last_error()}")
        raise SystemExit(1)

    use_cache = args.use_cache
    save_after_execute = not args.no_save

    try:
        print("=" * 70)
        print("测试脚本：WeightedIK 带关节1约束的直线插补 (手动缓存版)")
        print("=" * 70)
        print(f"[配置] 机械臂IP: {ROBOT_IP}, 臂侧: {ARM_SIDE}")
        print(f"[配置] Backend: {robot.backend_name}")
        print(f"[配置] 执行模式: {EXECUTION_MODE}")
        print(f"[配置] 缓存模式: {'启用' if use_cache else '禁用'}")
        print(f"[配置] 自动保存: {'启用' if save_after_execute else '禁用'}")
        print(
            f"[配置] 关节1权重: {JOINT1_LOCK_WEIGHT}, 分段数: {INTERPOLATION_SEGMENTS}"
        )
        print(
            f"[配置] 下切: dx={STEP_DX * 1000:.1f}mm, dy={STEP_DY * 1000:.1f}mm, dz={STEP_DZ * 1000:.1f}mm"
        )
        print(f"[配置] 循环: {NUM_CYCLES}次, 平移: {Y_OFFSET * 1000:.1f}mm")
        print("=" * 70)

        pose = robot.get_cartesian_pose(arm)
        if not pose:
            print("[ERROR] get_cartesian_pose failed")
            raise SystemExit(1)
        pos0, eul0 = pose
        print(f"\n[起点] 位置: ({pos0.x:.6f}, {pos0.y:.6f}, {pos0.z:.6f})")
        print(
            f"[起点] 欧拉: roll={math.degrees(eul0.x):.2f}°, pitch={math.degrees(eul0.y):.2f}°, yaw={math.degrees(eul0.z):.2f}°"
        )

        current_joints = robot.get_joint_positions(arm)
        if current_joints:
            print(
                f"[起点] 关节角: {[f'{j * 180 / math.pi:.2f}°' for j in current_joints]}"
            )
            print(f"[起点] 关节1: {current_joints[0] * 180 / math.pi:.4f}°")

        set_jerk_control(robot, ACC_PERCENT, JERK_PERCENT)

        run_key = _build_run_param_key()
        cached_run_entry = None
        cached_segments_map = {}
        recorded_segments = []

        if use_cache:
            cached_run_entry = find_exact_full_run_cache(run_key)
            if cached_run_entry:
                print("[缓存] ✓ 严格参数匹配命中，按保存点位执行")
                recorded_segments = list(cached_run_entry.get("segments", []))
                for seg in cached_run_entry.get("segments", []):
                    sid = seg.get("segment_id")
                    if sid:
                        cached_segments_map[sid] = seg
                print(f"[缓存]   可用段数: {len(cached_segments_map)}")
            else:
                print("[缓存] 未命中严格参数缓存，转为实时IK求解")

        for cycle in range(NUM_CYCLES):
            print(f"\n{'=' * 70}")
            print(f"===== 循环 {cycle + 1}/{NUM_CYCLES} =====")
            print(f"{'=' * 70}")

            cycle_comp = CYCLE_Z_COMP_PER_LOOP * cycle
            dz_sign = -1.0 if STEP_DZ < 0 else 1.0
            base_total_depth = abs(STEP_DZ) * CUT_STEPS
            cycle_total_depth = base_total_depth + cycle_comp
            cycle_step_dz = dz_sign * (cycle_total_depth / CUT_STEPS)
            print(
                f"[循环{cycle + 1}] 计划: 总下切={cycle_total_depth * 1000:.1f}mm, 单步={cycle_step_dz * 1000:.1f}mm"
            )

            cycle_start_pose = robot.get_cartesian_pose(arm)
            if not cycle_start_pose:
                print("[ERROR] get_cartesian_pose failed")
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

            current_joints_before = robot.get_joint_positions(arm)
            if current_joints_before:
                print(
                    f"[循环{cycle + 1}] 下切前关节1: {current_joints_before[0] * 180 / math.pi:.4f}°"
                )

            print(f"\n[循环{cycle + 1}] ================== 下切阶段 ==================")
            if ENABLE_WEIGHTED_IK_LINEAR:
                total_dz = cycle_step_dz * CUT_STEPS
                down_seg_id = f"cycle_{cycle + 1}_down"
                if not linear_move_to_pose_with_joint1_constraint(
                    robot,
                    arm,
                    STEP_DX * CUT_STEPS,
                    STEP_DY * CUT_STEPS,
                    total_dz,
                    MOVE_SPEED,
                    MOVE_ACCEL,
                    f"下行{cycle + 1}",
                    use_cache=use_cache,
                    cached_segment=cached_segments_map.get(down_seg_id),
                    segment_id=down_seg_id,
                    record_segments=recorded_segments,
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

            report_cycle_cut_depth(
                robot,
                arm,
                cycle_start_pos_snapshot,
                cycle_start_eul_snapshot,
                cycle_total_depth,
            )

            current_joints_after = robot.get_joint_positions(arm)
            if current_joints_after:
                j1_change = (
                    (current_joints_after[0] - current_joints_before[0]) * 180 / math.pi
                )
                print(
                    f"[循环{cycle + 1}] 下切后关节1: {current_joints_after[0] * 180 / math.pi:.4f}° (变化: {j1_change:+.4f}°)"
                )

            print(f"\n[循环{cycle + 1}] ================== 回刀阶段 ==================")
            if ENABLE_WEIGHTED_IK_LINEAR:
                total_dz = -cycle_step_dz * CUT_STEPS
                up_seg_id = f"cycle_{cycle + 1}_up"
                if not linear_move_to_pose_with_joint1_constraint(
                    robot,
                    arm,
                    -STEP_DX * CUT_STEPS,
                    -STEP_DY * CUT_STEPS,
                    total_dz,
                    MOVE_SPEED,
                    MOVE_ACCEL,
                    f"上行{cycle + 1}",
                    use_cache=use_cache,
                    cached_segment=cached_segments_map.get(up_seg_id),
                    segment_id=up_seg_id,
                    record_segments=recorded_segments,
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
                print(
                    f"\n[循环{cycle + 1}] ================== 平移阶段 =================="
                )
                shift_start_pose = robot.get_cartesian_pose(arm)
                if not shift_start_pose:
                    print("[ERROR] get_cartesian_pose failed")
                    raise SystemExit(1)
                shift_start_pos, _ = shift_start_pose
                # 必须在执行前做数值快照，避免SDK对象被后续运动原地更新
                shift_start_y_snapshot = float(shift_start_pos.y)
                if ENABLE_WEIGHTED_IK_LINEAR:
                    shift_seg_id = f"cycle_{cycle + 1}_shift"
                    if not linear_move_to_pose_with_joint1_constraint(
                        robot,
                        arm,
                        0.0,
                        Y_OFFSET,
                        0.0,
                        MOVE_SPEED,
                        MOVE_ACCEL,
                        f"平移{cycle + 1}",
                        use_cache=use_cache,
                        cached_segment=cached_segments_map.get(shift_seg_id),
                        segment_id=shift_seg_id,
                        record_segments=recorded_segments,
                        use_flange_coord_for_target=False,
                    ):
                        raise SystemExit(1)
                    if not stabilize_shift_y_endpoint(
                        robot,
                        arm,
                        shift_start_y_snapshot,
                        Y_OFFSET,
                        MOVE_SPEED,
                        MOVE_ACCEL,
                    ):
                        raise SystemExit(1)
                else:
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

        if save_after_execute and ENABLE_WEIGHTED_IK_LINEAR and recorded_segments:
            save_full_run_cache(run_key, recorded_segments)

        print(f"\n{'=' * 70}")
        print("[完成] 全部循环结束")
        print(f"{'=' * 70}")

        if ENABLE_WEIGHTED_IK_LINEAR:
            final_joints = robot.get_joint_positions(arm)
            if final_joints:
                print(
                    f"[总结] 最终关节角: {[f'{j * 180 / math.pi:.2f}°' for j in final_joints]}"
                )
                print(f"[总结] 最终关节1: {final_joints[0] * 180 / math.pi:.4f}°")

    finally:
        restore_default_jerk(robot)
        robot.disconnect()
        print("[断开] 已断开连接")


if __name__ == "__main__":
    main()#!/usr/bin/env python3
"""
测试脚本：基于 WeightedIK 的带关节1约束的笛卡尔直线插补 (手动缓存版)

原理：
1. 在起止点之间进行笛卡尔直线插值（保证末端轨迹是直线）
2. 对每个插值点使用 WeightedIK 求解IK（关节1权重设为极小值）
3. 使用 StreamExecutor 流式执行器平滑连续执行整个轨迹

改进点（相比v2）：
- 增加手动保存/加载轨迹功能
- IK求解结果可保存到文件供下次手动加载使用
- 支持命令行参数选择：重新计算 or 加载轨迹

这是方案的技术验证版本（A3手动缓存版）
"""

import sys
import os
import math
import time
import argparse
import json
import numpy as np
from pathlib import Path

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
    if api_root.is_dir():
        candidates.append(str(api_root))

    lbot_catch_root = (
        src_root / "dexbot_bottom_layer" / "dexbot_bottom_layer" / "lbot_catch"
    )
    if lbot_catch_root.is_dir():
        candidates.append(str(lbot_catch_root))

    for c in candidates:
        p = str(c)
        if p not in sys.path:
            sys.path.insert(0, p)
    return


_setup_path()
from lbot.lbot_robot import LbotArm, LbotEuler, LbotPosition, LbotRobot
from lbot_catch.weighted_ik import WeightedIK
from lbot_catch.stream_executor import StreamExecutor
from lbot_catch.trajectory_interpolator import Trajectory, TrajectoryPoint

try:
    import yaml

    HAS_YAML = True
except ImportError:
    HAS_YAML = False
    print("[警告] yaml 模块未安装，轨迹保存功能将不可用")


# =============================================================================
# 🎛️ 可调参数区（根据需求修改以下参数）
# =============================================================================

# -------------------- 机械臂连接参数 --------------------
ROBOT_IP = "192.168.10.21"  # 机械臂IP地址
ARM_SIDE = "right"  # 机械臂侧边: "left" 或 "right"

# -------------------- 切割运动参数 --------------------
STEP_DX = 0.0  # X方向单步位移 (m)
STEP_DY = 0.0  # Y方向单步位移 (m)
STEP_DZ = -0.017  # Z方向单步位移 (m)

CUT_STEPS = 1  # 每轮下切步数
Y_OFFSET = 0.015  # 每轮切割后Y方向平移距离 (m)
NUM_CYCLES = 6  # 切割循环次数

# -------------------- 速度和加速度参数 --------------------
MOVE_SPEED = 0.15  # 速度因子 (0.0 ~ 1.0)
MOVE_ACCEL = 0.075  # 加速度因子 (0.0 ~ 1.0)

# -------------------- 平滑控制参数 --------------------
JERK_PERCENT = 0.02  # Jerk百分比 (0.0 ~ 1.0)
ACC_PERCENT = 0.06  # 加速度百分比 (0.0 ~ 1.0)

USE_FLANGE_COORDINATE = True  # True=使用法兰坐标系，False=使用基坐标系
CYCLE_Z_COMP_PER_LOOP = 0.001  # 循环补偿量 (m)

# -------------------- WeightedIK 参数 --------------------
ENABLE_WEIGHTED_IK_LINEAR = True  # 是否启用WeightedIK
INTERPOLATION_SEGMENTS = 15  # 笛卡尔直线插值分段数
JOINT1_LOCK_WEIGHT = 0.001  # 关节1锁定权重
IK_MAX_ITER = 100  # IK最大迭代次数
IK_POS_TOLERANCE = 1e-4  # IK位置收敛容差 (m)
IK_ORI_TOLERANCE = 1e-3  # IK姿态收敛容差 (rad)

# -------------------- 流式执行参数 --------------------
EXECUTION_MODE = "stream"  # "stream"=流式执行(平滑), "step"=逐段执行
STREAM_DURATION = 2.0  # 流式执行轨迹时长 (秒)
STREAM_FOLLOW_MODE = True  # True=高跟随模式，False=平滑模式
STREAM_CONTROL_HZ = 100  # 控制频率 (Hz)
STREAM_EMA_ALPHA = 0.1  # EMA滤波系数 (0.0 ~ 1.0)
STREAM_WARMUP_COUNT = 1  # 预热次数
STREAM_ENDPOINT_SETTLE_TIME = 0.5  # 终点锁定时间 (秒)
SHIFT_Y_CORRECTION_TOL = 0.0005  # 平移后Y闭环容差 (m)

# -------------------- 轨迹缓存配置 --------------------
TRAJECTORY_DIR = "trajectory_cache"  # 轨迹缓存目录
FULL_TRAJECTORY_FILE = "full_trajectory_cache.yaml"  # 单文件全程缓存

# =============================================================================


def set_jerk_control(robot, acc_percent=ACC_PERCENT, jerk_percent=JERK_PERCENT):
    try:
        if hasattr(robot, "adjust_acceleration"):
            success = robot.adjust_acceleration(acc_percent, jerk_percent)
            if success:
                print(
                    f"[Jerk] acc={acc_percent * 100:.0f}%, jerk={jerk_percent * 100:.0f}%"
                )
            else:
                print("[Jerk] 设置失败")
            return success
        else:
            print("[Jerk] 警告: adjust_acceleration 方法不可用，跳过Jerk设置")
            return False
    except Exception as e:
        print(f"[Jerk] 异常: {e}")
        return False


def restore_default_jerk(robot):
    try:
        robot.adjust_acceleration(1.0, 1.0)
        print("[Jerk] 恢复默认")
    except:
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


def euler_to_quaternion(r, p, y):
    cr, sr = math.cos(r * 0.5), math.sin(r * 0.5)
    cp, sp = math.cos(p * 0.5), math.sin(p * 0.5)
    cy, sy = math.cos(y * 0.5), math.sin(y * 0.5)
    w = cr * cp * cy + sr * sp * sy
    x = sr * cp * cy - cr * sp * sy
    y = cr * sp * cy + sr * cp * sy
    z = cr * cp * sy - sr * sp * cy
    return (w, x, y, z)


def quaternion_to_euler(w, x, y, z):
    roll = math.atan2(2 * (w * x + y * z), 1 - 2 * (x * x + y * y))
    sinp = 2 * (w * y - z * x)
    pitch = math.copysign(math.pi * 0.5, sinp) if abs(sinp) >= 1 else math.asin(sinp)
    yaw = math.atan2(2 * (w * z + x * y), 1 - 2 * (y * y + z * z))
    return (roll, pitch, yaw)


def quaternion_slerp(q1, q2, t):
    w1, x1, y1, z1 = q1
    w2, x2, y2, z2 = q2
    dot = w1 * w2 + x1 * x2 + y1 * y2 + z1 * z2
    if dot < 0:
        w2, x2, y2, z2 = -w2, -x2, -y2, -z2
        dot = -dot
    if dot > 0.9995:
        rw = w1 + t * (w2 - w1)
        rx = x1 + t * (x2 - x1)
        ry = y1 + t * (y2 - y1)
        rz = z1 + t * (z2 - z1)
        norm = math.sqrt(rw**2 + rx**2 + ry**2 + rz**2)
        return (rw / norm, rx / norm, ry / norm, rz / norm)
    angle = math.acos(dot)
    a = math.sin((1 - t) * angle) / math.sin(angle)
    b = math.sin(t * angle) / math.sin(angle)
    return (a * w1 + b * w2, a * x1 + b * x2, a * y1 + b * y2, a * z1 + b * z2)


def transform_flange_to_base(dx, dy, dz, R_flange):
    dx_base = R_flange[0][0] * dx + R_flange[0][1] * dy + R_flange[0][2] * dz
    dy_base = R_flange[1][0] * dx + R_flange[1][1] * dy + R_flange[1][2] * dz
    dz_base = R_flange[2][0] * dx + R_flange[2][1] * dy + R_flange[2][2] * dz
    return dx_base, dy_base, dz_base


def get_flange_negative_z_axis(eul):
    rot = rpy_to_rot(eul.x, eul.y, eul.z)
    return (-rot[0][2], -rot[1][2], -rot[2][2])


def get_target_pose(robot, arm, dx, dy, dz, label, use_flange_coord=None):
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
    else:
        base_dx, base_dy, base_dz = dx, dy, dz
    target_pos = LbotPosition(pos.x + base_dx, pos.y + base_dy, pos.z + base_dz)
    q = euler_to_quaternion(eul.x, eul.y, eul.z)
    target_q = quaternion_slerp(q, q, 1.0)
    target_rpy = quaternion_to_euler(*target_q)
    target_eul = LbotEuler(target_rpy[0], target_rpy[1], target_rpy[2])
    print(f"[{label}] -> ({target_pos.x:.4f}, {target_pos.y:.4f}, {target_pos.z:.4f})")
    return target_pos, target_eul


# ==================== 手动轨迹缓存功能 ====================


def _to_list(obj):
    """递归将所有tuple/numpy类型转换为list"""
    if isinstance(obj, tuple):
        return [_to_list(item) for item in obj]
    elif isinstance(obj, list):
        return [_to_list(item) for item in obj]
    elif isinstance(obj, np.ndarray):
        return obj.tolist()
    elif isinstance(obj, dict):
        return {key: _to_list(value) for key, value in obj.items()}
    else:
        return obj


def _to_numpy(obj):
    """递归将list转换为numpy数组"""
    if isinstance(obj, list):
        if all(isinstance(i, (int, float)) for i in obj):
            return np.array(obj)
        return [_to_numpy(i) for i in obj]
    elif isinstance(obj, dict):
        return {key: _to_numpy(value) for key, value in obj.items()}
    else:
        return obj


def _fmt_float(v):
    if abs(v) < 1e-12:
        v = 0.0
    return f"{v:.9f}"


def _build_run_param_key():
    """构建严格参数键（字符串化，无容差匹配）。"""
    key = {
        "arm_side": ARM_SIDE,
        "step_dx": _fmt_float(STEP_DX),
        "step_dy": _fmt_float(STEP_DY),
        "step_dz": _fmt_float(STEP_DZ),
        "cut_steps": str(CUT_STEPS),
        "y_offset": _fmt_float(Y_OFFSET),
        "num_cycles": str(NUM_CYCLES),
        "cycle_z_comp_per_loop": _fmt_float(CYCLE_Z_COMP_PER_LOOP),
        "use_flange_coordinate": str(int(USE_FLANGE_COORDINATE)),
        "interpolation_segments": str(INTERPOLATION_SEGMENTS),
        "joint1_lock_weight": _fmt_float(JOINT1_LOCK_WEIGHT),
        "ik_pos_tolerance": _fmt_float(IK_POS_TOLERANCE),
        "ik_ori_tolerance": _fmt_float(IK_ORI_TOLERANCE),
        "execution_mode": EXECUTION_MODE,
        "stream_duration": _fmt_float(STREAM_DURATION),
        "stream_follow_mode": str(int(STREAM_FOLLOW_MODE)),
        "stream_control_hz": str(STREAM_CONTROL_HZ),
    }
    return key


def _run_param_key_str(run_key):
    return json.dumps(run_key, sort_keys=True, ensure_ascii=True)


def _full_cache_file_path():
    os.makedirs(TRAJECTORY_DIR, exist_ok=True)
    return os.path.join(TRAJECTORY_DIR, FULL_TRAJECTORY_FILE)


def load_full_trajectory_cache(verbose=True):
    """从单一缓存文件加载所有全程轨迹记录。"""
    if not HAS_YAML:
        print("[加载] 错误: yaml模块未安装，无法加载")
        return None

    filename = _full_cache_file_path()

    try:
        if not os.path.exists(filename):
            return {"entries": []}

        with open(filename, "r") as f:
            data = yaml.safe_load(f)

        if not data:
            return {"entries": []}

        if verbose:
            print(f"[加载] ✓ 全程缓存文件: {filename}")
            print(f"[加载]   记录条目数: {len(data.get('entries', []))}")

        if "entries" not in data:
            data["entries"] = []
        return data
    except Exception as e:
        print(f"[加载] ✗ 加载失败: {e}")
        return None


def find_exact_full_run_cache(run_key):
    """严格参数全等匹配（无容差），返回命中记录。"""
    data = load_full_trajectory_cache(verbose=False)
    if not data:
        return None

    target_key = _run_param_key_str(run_key)
    for entry in data.get("entries", []):
        if _run_param_key_str(entry.get("run_key", {})) == target_key:
            return entry
    return None


def save_full_run_cache(run_key, segments):
    """将一次完整demo轨迹保存到单一文件。"""
    if not HAS_YAML:
        print("[保存] 错误: yaml模块未安装，无法保存")
        return False

    data = load_full_trajectory_cache(verbose=False)
    if data is None:
        data = {"entries": []}

    key_str = _run_param_key_str(run_key)
    entries = data.get("entries", [])
    filtered = []
    for e in entries:
        if _run_param_key_str(e.get("run_key", {})) != key_str:
            filtered.append(e)

    dedup = {}
    ordered_ids = []
    for seg in segments:
        sid = seg.get("segment_id")
        if not sid:
            continue
        if sid not in dedup:
            ordered_ids.append(sid)
        dedup[sid] = {
            "segment_id": sid,
            "label": seg["label"],
            "direction": seg["direction"],
            "displacement": _to_list(seg["displacement"]),
            "start_joints": _to_list(seg["start_joints"]),
            "trajectory": _to_list(seg["trajectory"]),
        }

    normalized_segments = [dedup[k] for k in ordered_ids]

    filtered.append(
        {
            "run_key": run_key,
            "segments": normalized_segments,
            "saved_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        }
    )
    data["entries"] = filtered

    filename = _full_cache_file_path()
    try:
        with open(filename, "w") as f:
            yaml.dump(data, f, default_flow_style=False, allow_unicode=True)
        total_points = sum(len(seg["trajectory"]) for seg in normalized_segments)
        print(f"[保存] ✓ 全程轨迹已保存: {filename}")
        print(f"[保存]   段数: {len(normalized_segments)}, 轨迹点总数: {total_points}")
        return True
    except Exception as e:
        print(f"[保存] ✗ 保存失败: {e}")
        return False


# ==================== 核心函数 ====================


def create_fk_func(robot, arm):
    """创建正运动学函数"""

    def fk_func(joints_rad):
        joints_list = list(joints_rad)
        try:
            result = robot.compute_forward_kinematics(arm, joints_list)
        except AttributeError:
            print("[FK] 错误: compute_forward_kinematics 方法不可用")
            return None
        if result is None:
            return None
        position, euler = result
        return [position.x, position.y, position.z, euler.x, euler.y, euler.z]

    return fk_func


def interpolate_cartesian_linear(start_pose, target_pose, num_segments):
    """笛卡尔直线插值"""
    start_pos, start_eul = start_pose
    target_pos, target_eul = target_pose

    dx = target_pos.x - start_pos.x
    dy = target_pos.y - start_pos.y
    dz = target_pos.z - start_pos.z
    total_distance = math.sqrt(dx * dx + dy * dy + dz * dz)

    print(f"[插值] 起点: ({start_pos.x:.6f}, {start_pos.y:.6f}, {start_pos.z:.6f})")
    print(f"[插值] 终点: ({target_pos.x:.6f}, {target_pos.y:.6f}, {target_pos.z:.6f})")
    print(
        f"[插值] 位移: dx={dx * 1000:.3f}mm, dy={dy * 1000:.3f}mm, dz={dz * 1000:.3f}mm"
    )
    print(f"[插值] 总距离: {total_distance * 1000:.3f}mm, 分段数: {num_segments}")

    poses = []
    for i in range(1, num_segments + 1):
        t = i / num_segments
        pos = LbotPosition(
            start_pos.x + t * (target_pos.x - start_pos.x),
            start_pos.y + t * (target_pos.y - start_pos.y),
            start_pos.z + t * (target_pos.z - start_pos.z),
        )
        eul = start_eul
        poses.append((pos, eul))
    return poses


def solve_ik_with_joint1_constraint(
    ik_solver, target_pos, target_eul, current_joints, joint1_weight
):
    """使用 WeightedIK 求解IK，约束关节1"""
    target_pose = np.array(
        [
            target_pos.x,
            target_pos.y,
            target_pos.z,
            target_eul.x,
            target_eul.y,
            target_eul.z,
        ]
    )
    custom_weights = np.array([joint1_weight, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0])

    joints = ik_solver.solve(
        target_pose,
        np.array(current_joints),
        custom_weights=custom_weights,
        max_iter=IK_MAX_ITER,
        pos_tolerance=IK_POS_TOLERANCE,
        ori_tolerance=IK_ORI_TOLERANCE,
    )
    if joints is not None:
        j1_deg = joints[0] * 180 / math.pi
        j1_change = (joints[0] - current_joints[0]) * 180 / math.pi
        print(
            f"    [IK求解] ✓ 成功! pos_err={ik_solver._last_pos_error * 1000:.4f}mm, "
            f"ori_err={ik_solver._last_ori_error * 180 / math.pi:.4f}deg"
        )
        print(f"    [IK求解] 结果关节1: {j1_deg:.4f}° (变化: {j1_change:+.4f}°)")
    else:
        print(f"    [IK求解] ✗ 失败!")
    return joints


def build_joint_trajectory(
    robot,
    arm,
    start_pos,
    start_eul,
    target_pos,
    target_eul,
    num_segments,
    joint1_weight,
    label,
):
    """构建关节轨迹"""
    print(f"\n[{label}] [IK求解] 开始求解...")

    fk_func = create_fk_func(robot, arm)
    if fk_func is None:
        print(f"[{label}] [IK求解] ERROR: 创建FK函数失败")
        return None
    ik_solver = WeightedIK(fk_func)

    current_joints = robot.get_joint_positions(arm)
    if not current_joints:
        print(f"[{label}] [IK求解] ERROR: 获取关节角失败")
        return None
    print(f"[{label}] [IK求解] 起始关节1: {current_joints[0] * 180 / math.pi:.3f}°")

    poses = interpolate_cartesian_linear(
        (start_pos, start_eul), (target_pos, target_eul), num_segments
    )

    print(f"[{label}] [IK求解] 共{len(poses)}个目标点")

    joint_trajectory = []
    total_j1_change = 0.0
    solve_time = 0.0
    failed_count = 0

    for idx, (pos, eul) in enumerate(poses, start=1):
        t_start = time.time()
        joints = solve_ik_with_joint1_constraint(
            ik_solver, pos, eul, current_joints, joint1_weight
        )
        solve_time += time.time() - t_start

        if joints is None:
            print(f"[{label}] [IK求解] ✗ 段{idx}失败")
            failed_count += 1
            continue

        j1_change = (joints[0] - current_joints[0]) * 180 / math.pi
        total_j1_change += j1_change

        joint_trajectory.append(joints)
        current_joints = joints

        if idx == len(poses):
            print(f"[{label}] [IK求解] 进度 {idx}/{len(poses)}")

    if failed_count > 0:
        print(f"[{label}] [IK求解] ⚠️ {failed_count}个点求解失败")

    print(
        f"[{label}] [IK求解] ✓ 完成! 耗时: {solve_time:.2f}s, 关节1总变化: {total_j1_change:+.4f}°"
    )

    return joint_trajectory


def execute_trajectory_stream(
    robot, arm, joint_trajectory, duration, speed, accel, label
):
    """使用 StreamExecutor 流式执行关节轨迹"""
    print(
        f"\n[{label}] [执行] 流式执行 ({len(joint_trajectory)}个点, 时长={duration:.2f}s)"
    )

    if len(joint_trajectory) == 0:
        print(f"[{label}] [执行] 轨迹为空!")
        return False

    # 不再移动到缓存轨迹起点，直接重放，避免“先到旧点位再切割”

    trajectory = Trajectory(mode="joint", total_time=duration)
    dt = duration / len(joint_trajectory)

    for idx, joints in enumerate(joint_trajectory):
        t = idx * dt
        trajectory.append(TrajectoryPoint(time=t, joints=list(joints)))

    executor = StreamExecutor(robot, arm)

    from lbot_catch.config import StreamConfig

    config = StreamConfig()
    config.CONTROL_FREQUENCY = STREAM_CONTROL_HZ
    config.EMA_ALPHA = STREAM_EMA_ALPHA
    config.WARMUP_COUNT = STREAM_WARMUP_COUNT
    config.FOLLOW_MODE = STREAM_FOLLOW_MODE
    config.ENDPOINT_SETTLE_TIME = STREAM_ENDPOINT_SETTLE_TIME
    executor.config = config

    print(f"[{label}] [执行] 开始流式发送轨迹...")
    report = executor.execute(trajectory)

    print(
        f"[{label}] [执行] ✓ 完成! 发送:{report['points_sent']}/{report['num_points']}, 耗时:{report.get('actual_duration', 0):.2f}s"
    )
    return True


def execute_trajectory_step(robot, arm, joint_trajectory, speed, accel, label):
    """使用传统方式逐段执行关节轨迹"""
    print(f"\n[{label}] [执行] 逐段执行 ({len(joint_trajectory)}段)")

    if len(joint_trajectory) == 0:
        print(f"[{label}] [执行] 轨迹为空!")
        return False

    for idx, joints in enumerate(joint_trajectory, start=1):
        ok = robot.move_to_joint_target(
            arm, joints, speed=speed, accel=accel, block=True
        )
        if not ok:
            print(f"[{label}] [执行] ✗ ERROR: 段 {idx} 失败: {robot.get_last_error()}")
            return False
    return True


def linear_move_to_pose_with_joint1_constraint(
    robot,
    arm,
    dx,
    dy,
    dz,
    speed,
    accel,
    label,
    num_segments=INTERPOLATION_SEGMENTS,
    joint1_weight=JOINT1_LOCK_WEIGHT,
    execution_mode=EXECUTION_MODE,
    use_cache=False,
    cached_segment=None,
    segment_id=None,
    record_segments=None,
    use_flange_coord_for_target=True,
):
    """执行带关节1约束的笛卡尔直线运动"""
    print(f"\n{'=' * 60}")
    print(
        f"[{label}] WeightedIK直线插补 (模式: {'缓存' if cached_segment else ('计算' if not use_cache else '混合')})"
    )
    print(f"{'=' * 60}")
    print(f"[{label}] 参数: 分段数={num_segments}, 关节1权重={joint1_weight}")
    print(
        f"[{label}] 目标位移: dx={dx * 1000:.1f}mm, dy={dy * 1000:.1f}mm, dz={dz * 1000:.1f}mm"
    )

    current_pose = robot.get_cartesian_pose(arm)
    if not current_pose:
        print(f"[{label}] ERROR: 获取位姿失败")
        return False
    start_pos, start_eul = current_pose
    start_joints = robot.get_joint_positions(arm)
    if not start_joints:
        print(f"[{label}] ERROR: 获取起始关节角失败")
        return False
    print(f"[{label}] 起点: ({start_pos.x:.6f}, {start_pos.y:.6f}, {start_pos.z:.6f})")

    target_pos, target_eul = get_target_pose(
        robot, arm, dx, dy, dz, label, use_flange_coord_for_target
    )
    if target_pos is None:
        return False

    if abs(dz) < 1e-12 and abs(dy) > 1e-12 and abs(dx) < 1e-12:
        direction = "shift"
    else:
        direction = "down" if dz < 0 else "up"
    joint_trajectory = None

    if cached_segment is not None:
        print(f"[{label}] [缓存] ✓ 命中全程缓存段: {segment_id}")
        cached_start_joints = cached_segment.get("start_joints")
        joint_trajectory = [
            np.array(joints, dtype=float) for joints in cached_segment.get("trajectory", [])
        ]
        if not joint_trajectory:
            print(f"[{label}] [缓存] ✗ 缓存段为空，回退到IK重算")
            joint_trajectory = None
        elif cached_start_joints is not None:
            base = np.array(cached_start_joints, dtype=float)
            now = np.array(start_joints, dtype=float)
            replay = []
            for joints in joint_trajectory:
                replay.append(now + (joints - base))
            joint_trajectory = replay

    # 如果没有缓存，则重新计算
    if joint_trajectory is None:
        print(f"[{label}] [IK求解] 需要重新计算...")
        joint_trajectory = build_joint_trajectory(
            robot,
            arm,
            start_pos,
            start_eul,
            target_pos,
            target_eul,
            num_segments,
            joint1_weight,
            label,
        )

        if joint_trajectory is None:
            return False

        if record_segments is not None:
            record_segments.append(
                {
                    "segment_id": segment_id,
                    "label": label,
                    "direction": direction,
                    "displacement": {"dx": dx, "dy": dy, "dz": dz},
                    "start_joints": list(start_joints),
                    "trajectory": [
                        joints.tolist() if isinstance(joints, np.ndarray) else list(joints)
                        for joints in joint_trajectory
                    ],
                }
            )

    # 执行轨迹
    if execution_mode == "stream":
        ok = execute_trajectory_stream(
            robot, arm, joint_trajectory, STREAM_DURATION, speed, accel, label
        )
    else:
        ok = execute_trajectory_step(robot, arm, joint_trajectory, speed, accel, label)

    if ok:
        final_joints = robot.get_joint_positions(arm)
        if final_joints:
            final_j1 = final_joints[0] * 180 / math.pi
            print(f"[{label}] ✓ 执行完成! 最终关节1: {final_j1:.4f}°")
        return True
    return False


def move_segment_linear(
    robot, arm, dx, dy, dz, speed, accel, label, use_flange_coord=None
):
    """执行笛卡尔直线运动（原始方法）"""
    target_pos, target_eul = get_target_pose(
        robot, arm, dx, dy, dz, label, use_flange_coord
    )
    if target_pos is None:
        return False
    ok = robot.linear_move_to_pose(
        arm, target_pos, target_eul, speed=speed, accel=accel, block=True
    )
    if not ok:
        print(f"[{label}] ERROR: linear_move failed: {robot.get_last_error()}")
        return False
    return True


def stabilize_shift_y_endpoint(
    robot, arm, shift_start_y, expected_y_offset, speed, accel, tol=SHIFT_Y_CORRECTION_TOL
):
    """平移阶段结束后，按基坐标Y进行小闭环修正，不改下切/回刀逻辑。"""
    pose = robot.get_cartesian_pose(arm)
    if not pose:
        print("[平移校正] ERROR: get_cartesian_pose failed")
        return False
    pos, _ = pose
    target_y = shift_start_y + expected_y_offset
    err_y = target_y - pos.y
    if abs(err_y) <= tol:
        print(f"[平移校正] 已在容差内，err={err_y * 1000:.3f}mm")
        return True
    print(f"[平移校正] 进行补偿: err={err_y * 1000:.3f}mm")
    return move_segment_linear(
        robot,
        arm,
        0.0,
        err_y,
        0.0,
        speed,
        accel,
        "平移校正",
        False,
    )


def get_projected_cut_depth(robot, arm, start_pos, start_eul):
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


def report_cycle_cut_depth(robot, arm, start_pos, start_eul, desired_depth):
    pose = robot.get_cartesian_pose(arm)
    if not pose:
        print("[深度] ERROR: get_cartesian_pose failed")
        return False
    pos, _ = pose
    dx = pos.x - start_pos[0]
    dy = pos.y - start_pos[1]
    dz = pos.z - start_pos[2]
    euclidean = math.sqrt(dx * dx + dy * dy + dz * dz)
    actual, flange_neg_z = get_projected_cut_depth(robot, arm, start_pos, start_eul)
    print(
        f"[深度] 目标={desired_depth * 1000:.3f}mm, 实际={actual * 1000:.3f}mm, "
        f"欧式={euclidean * 1000:.3f}mm"
    )
    return True


def main():
    parser = argparse.ArgumentParser(description="WeightedIK带关节1约束的直线插补")
    parser.add_argument(
        "--use-cache", action="store_true", help="按参数严格匹配全程缓存并直接回放"
    )
    parser.add_argument("--no-save", action="store_true", help="计算后不保存全程缓存")
    parser.add_argument(
        "--list-cache", action="store_true", help="列出所有缓存的轨迹文件"
    )
    args = parser.parse_args()

    # 列出缓存文件
    if args.list_cache:
        cache_path = _full_cache_file_path()
        if not os.path.exists(cache_path):
            print(f"全程缓存文件不存在: {cache_path}")
            return
        data = load_full_trajectory_cache(verbose=False)
        if data is None:
            print(f"全程缓存文件读取失败: {cache_path}")
            return
        entries = data.get("entries", [])
        print(f"全程缓存文件: {cache_path}")
        print(f"条目总数: {len(entries)}")
        for idx, entry in enumerate(entries, start=1):
            seg_count = len(entry.get("segments", []))
            total_points = sum(len(s.get("trajectory", [])) for s in entry.get("segments", []))
            print(f"  - 条目{idx}: 段数={seg_count}, 点数={total_points}, 保存时间={entry.get('saved_at', 'unknown')}")
        return

    if CUT_STEPS < 1 or NUM_CYCLES < 1:
        print("[ERROR] CUT_STEPS / NUM_CYCLES 必须 >= 1")
        raise SystemExit(2)

    arm = LbotArm.RIGHT_ARM if ARM_SIDE == "right" else LbotArm.LEFT_ARM
    robot = LbotRobot(ROBOT_IP)
    if not robot.connect():
        print(f"[ERROR] connect failed: {robot.get_last_error()}")
        raise SystemExit(1)

    use_cache = args.use_cache
    save_after_execute = not args.no_save

    try:
        print("=" * 70)
        print("测试脚本：WeightedIK 带关节1约束的直线插补 (手动缓存版)")
        print("=" * 70)
        print(f"[配置] 机械臂IP: {ROBOT_IP}, 臂侧: {ARM_SIDE}")
        print(f"[配置] Backend: {robot.backend_name}")
        print(f"[配置] 执行模式: {EXECUTION_MODE}")
        print(f"[配置] 缓存模式: {'启用' if use_cache else '禁用'}")
        print(f"[配置] 自动保存: {'启用' if save_after_execute else '禁用'}")
        print(
            f"[配置] 关节1权重: {JOINT1_LOCK_WEIGHT}, 分段数: {INTERPOLATION_SEGMENTS}"
        )
        print(
            f"[配置] 下切: dx={STEP_DX * 1000:.1f}mm, dy={STEP_DY * 1000:.1f}mm, dz={STEP_DZ * 1000:.1f}mm"
        )
        print(f"[配置] 循环: {NUM_CYCLES}次, 平移: {Y_OFFSET * 1000:.1f}mm")
        print("=" * 70)

        pose = robot.get_cartesian_pose(arm)
        if not pose:
            print("[ERROR] get_cartesian_pose failed")
            raise SystemExit(1)
        pos0, eul0 = pose
        print(f"\n[起点] 位置: ({pos0.x:.6f}, {pos0.y:.6f}, {pos0.z:.6f})")
        print(
            f"[起点] 欧拉: roll={math.degrees(eul0.x):.2f}°, pitch={math.degrees(eul0.y):.2f}°, yaw={math.degrees(eul0.z):.2f}°"
        )

        current_joints = robot.get_joint_positions(arm)
        if current_joints:
            print(
                f"[起点] 关节角: {[f'{j * 180 / math.pi:.2f}°' for j in current_joints]}"
            )
            print(f"[起点] 关节1: {current_joints[0] * 180 / math.pi:.4f}°")

        set_jerk_control(robot, ACC_PERCENT, JERK_PERCENT)

        run_key = _build_run_param_key()
        cached_run_entry = None
        cached_segments_map = {}
        recorded_segments = []

        if use_cache:
            cached_run_entry = find_exact_full_run_cache(run_key)
            if cached_run_entry:
                print("[缓存] ✓ 严格参数匹配命中，按保存点位执行")
                recorded_segments = list(cached_run_entry.get("segments", []))
                for seg in cached_run_entry.get("segments", []):
                    sid = seg.get("segment_id")
                    if sid:
                        cached_segments_map[sid] = seg
                print(f"[缓存]   可用段数: {len(cached_segments_map)}")
            else:
                print("[缓存] 未命中严格参数缓存，转为实时IK求解")

        for cycle in range(NUM_CYCLES):
            print(f"\n{'=' * 70}")
            print(f"===== 循环 {cycle + 1}/{NUM_CYCLES} =====")
            print(f"{'=' * 70}")

            cycle_comp = CYCLE_Z_COMP_PER_LOOP * cycle
            dz_sign = -1.0 if STEP_DZ < 0 else 1.0
            base_total_depth = abs(STEP_DZ) * CUT_STEPS
            cycle_total_depth = base_total_depth + cycle_comp
            cycle_step_dz = dz_sign * (cycle_total_depth / CUT_STEPS)
            print(
                f"[循环{cycle + 1}] 计划: 总下切={cycle_total_depth * 1000:.1f}mm, 单步={cycle_step_dz * 1000:.1f}mm"
            )

            cycle_start_pose = robot.get_cartesian_pose(arm)
            if not cycle_start_pose:
                print("[ERROR] get_cartesian_pose failed")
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

            current_joints_before = robot.get_joint_positions(arm)
            if current_joints_before:
                print(
                    f"[循环{cycle + 1}] 下切前关节1: {current_joints_before[0] * 180 / math.pi:.4f}°"
                )

            print(f"\n[循环{cycle + 1}] ================== 下切阶段 ==================")
            if ENABLE_WEIGHTED_IK_LINEAR:
                total_dz = cycle_step_dz * CUT_STEPS
                down_seg_id = f"cycle_{cycle + 1}_down"
                if not linear_move_to_pose_with_joint1_constraint(
                    robot,
                    arm,
                    STEP_DX * CUT_STEPS,
                    STEP_DY * CUT_STEPS,
                    total_dz,
                    MOVE_SPEED,
                    MOVE_ACCEL,
                    f"下行{cycle + 1}",
                    use_cache=use_cache,
                    cached_segment=cached_segments_map.get(down_seg_id),
                    segment_id=down_seg_id,
                    record_segments=recorded_segments,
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

            report_cycle_cut_depth(
                robot,
                arm,
                cycle_start_pos_snapshot,
                cycle_start_eul_snapshot,
                cycle_total_depth,
            )

            current_joints_after = robot.get_joint_positions(arm)
            if current_joints_after:
                j1_change = (
                    (current_joints_after[0] - current_joints_before[0]) * 180 / math.pi
                )
                print(
                    f"[循环{cycle + 1}] 下切后关节1: {current_joints_after[0] * 180 / math.pi:.4f}° (变化: {j1_change:+.4f}°)"
                )

            print(f"\n[循环{cycle + 1}] ================== 回刀阶段 ==================")
            if ENABLE_WEIGHTED_IK_LINEAR:
                total_dz = -cycle_step_dz * CUT_STEPS
                up_seg_id = f"cycle_{cycle + 1}_up"
                if not linear_move_to_pose_with_joint1_constraint(
                    robot,
                    arm,
                    -STEP_DX * CUT_STEPS,
                    -STEP_DY * CUT_STEPS,
                    total_dz,
                    MOVE_SPEED,
                    MOVE_ACCEL,
                    f"上行{cycle + 1}",
                    use_cache=use_cache,
                    cached_segment=cached_segments_map.get(up_seg_id),
                    segment_id=up_seg_id,
                    record_segments=recorded_segments,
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
                print(
                    f"\n[循环{cycle + 1}] ================== 平移阶段 =================="
                )
                shift_start_pose = robot.get_cartesian_pose(arm)
                if not shift_start_pose:
                    print("[ERROR] get_cartesian_pose failed")
                    raise SystemExit(1)
                shift_start_pos, _ = shift_start_pose
                # 必须在执行前做数值快照，避免SDK对象被后续运动原地更新
                shift_start_y_snapshot = float(shift_start_pos.y)
                if ENABLE_WEIGHTED_IK_LINEAR:
                    shift_seg_id = f"cycle_{cycle + 1}_shift"
                    if not linear_move_to_pose_with_joint1_constraint(
                        robot,
                        arm,
                        0.0,
                        Y_OFFSET,
                        0.0,
                        MOVE_SPEED,
                        MOVE_ACCEL,
                        f"平移{cycle + 1}",
                        use_cache=use_cache,
                        cached_segment=cached_segments_map.get(shift_seg_id),
                        segment_id=shift_seg_id,
                        record_segments=recorded_segments,
                        use_flange_coord_for_target=False,
                    ):
                        raise SystemExit(1)
                    if not stabilize_shift_y_endpoint(
                        robot,
                        arm,
                        shift_start_y_snapshot,
                        Y_OFFSET,
                        MOVE_SPEED,
                        MOVE_ACCEL,
                    ):
                        raise SystemExit(1)
                else:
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

        if save_after_execute and ENABLE_WEIGHTED_IK_LINEAR and recorded_segments:
            save_full_run_cache(run_key, recorded_segments)

        print(f"\n{'=' * 70}")
        print("[完成] 全部循环结束")
        print(f"{'=' * 70}")

        if ENABLE_WEIGHTED_IK_LINEAR:
            final_joints = robot.get_joint_positions(arm)
            if final_joints:
                print(
                    f"[总结] 最终关节角: {[f'{j * 180 / math.pi:.2f}°' for j in final_joints]}"
                )
                print(f"[总结] 最终关节1: {final_joints[0] * 180 / math.pi:.4f}°")

    finally:
        restore_default_jerk(robot)
        robot.disconnect()
        print("[断开] 已断开连接")


if __name__ == "__main__":
    main()