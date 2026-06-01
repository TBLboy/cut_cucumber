"""
calibrate_arm_geometry.py - 臂型角几何参数自动标定

通过嵌套 FK 采样拟合旋转中心，自动计算：
  - 肩关节位置 (SHOULDER_POSITION)
  - 大臂长度 (UPPER_ARM_LENGTH)
  - 前臂长度 (FOREARM_LENGTH)

用法：
  python3 -m lbot_planner.calibration.calibrate_arm_geometry --ip 192.168.10.21 --arm right

原理（嵌套标定）：
  1. 扫描 J7 → TCP 画圆弧 → 拟合圆心 = 腕关节位置 W
  2. 扫描 J4，每个 J4 角度下重新求 W → W 画圆弧 → 拟合圆心 = 肘关节位置 E
  3. 扫描 J2，每个 J2 角度下重新求 E → E 画圆弧 → 拟合圆心 = 肩关节位置 S
  这样每层只依赖相邻关节，消除了下游关节对结果的干扰。

作者: Bryntt
"""
import argparse
import numpy as np
import yaml
import os
import re
import time
from typing import Optional, Tuple

from dexbot_bottom_layer.lbot_catch.arm_api.Python.lbot.lbot_robot import LbotRobot, LbotArm
from dexbot_bottom_layer.lbot_catch.config import NUM_JOINTS, JOINT_LIMITS_RAD


def _fk_to_pos(robot: LbotRobot, arm: LbotArm, joints_rad) -> Optional[np.ndarray]:
    """调用 SDK FK，返回 [x, y, z] 或 None"""
    result = robot.compute_forward_kinematics(arm, list(joints_rad))
    if result is None:
        return None
    pos, euler = result
    return np.array([pos.x, pos.y, pos.z], dtype=float)


def fit_circle_3d(points: np.ndarray) -> Tuple[np.ndarray, float, np.ndarray]:
    """三维空间中拟合圆弧，返回 (圆心, 半径, 法向量)

    方法：PCA 找平面 → 投影 2D → 最小二乘拟合圆 → 反投影 3D
    """
    N = points.shape[0]
    assert N >= 3, f'至少需要 3 个点，当前 {N} 个'

    centroid = points.mean(axis=0)
    pts_centered = points - centroid

    _, S, Vt = np.linalg.svd(pts_centered, full_matrices=False)
    e1, e2, normal = Vt[0], Vt[1], Vt[2]

    u = pts_centered @ e1
    v = pts_centered @ e2

    A = np.column_stack([2 * u, 2 * v, np.ones(N)])
    b = u**2 + v**2
    result, _, _, _ = np.linalg.lstsq(A, b, rcond=None)
    cx, cy, d = result
    radius = np.sqrt(max(d + cx**2 + cy**2, 0.0))

    center_3d = centroid + cx * e1 + cy * e2
    return center_3d, radius, normal


def _sweep_angles(q_base: np.ndarray, joint_idx: int,
                  num_samples: int, sweep_range_deg: float) -> np.ndarray:
    """生成关节扫描角度序列，限制在关节限位内"""
    lo, hi = JOINT_LIMITS_RAD[joint_idx]
    half_range = np.radians(sweep_range_deg) / 2.0
    j_center = q_base[joint_idx]
    j_lo = max(lo + 0.05, j_center - half_range)
    j_hi = min(hi - 0.05, j_center + half_range)
    return np.linspace(j_lo, j_hi, num_samples)


def find_wrist_center(
    robot: LbotRobot, arm: LbotArm, q: np.ndarray,
    num_samples: int = 12, sweep_deg: float = 40.0,
) -> Optional[np.ndarray]:
    """扫描 J7 追踪 TCP → 拟合圆心 = 腕关节位置"""
    angles = _sweep_angles(q, joint_idx=6, num_samples=num_samples, sweep_range_deg=sweep_deg)
    points = []
    for angle in angles:
        q_test = q.copy()
        q_test[6] = angle
        p = _fk_to_pos(robot, arm, q_test)
        if p is not None:
            points.append(p)
    if len(points) < 3:
        return None
    try:
        center, _, _ = fit_circle_3d(np.array(points))
        return center
    except Exception:
        return None


def find_elbow_center(
    robot: LbotRobot, arm: LbotArm, q: np.ndarray,
    n_outer: int = 16, n_inner: int = 10, sweep_deg: float = 40.0,
) -> Tuple[Optional[np.ndarray], float]:
    """扫描 J4，每个角度下求腕关节位置 → 拟合圆心 = 肘关节位置

    Returns:
        (elbow_center, radius) 或 (None, 0)
    """
    angles = _sweep_angles(q, joint_idx=3, num_samples=n_outer, sweep_range_deg=sweep_deg)
    wrist_points = []
    for angle in angles:
        q_test = q.copy()
        q_test[3] = angle
        w = find_wrist_center(robot, arm, q_test, num_samples=n_inner, sweep_deg=sweep_deg)
        if w is not None:
            wrist_points.append(w)
    if len(wrist_points) < 3:
        return None, 0.0
    try:
        center, radius, _ = fit_circle_3d(np.array(wrist_points))
        return center, radius
    except Exception:
        return None, 0.0


def find_shoulder_center(
    robot: LbotRobot, arm: LbotArm, q: np.ndarray,
    n_outer: int = 12, n_mid: int = 10, n_inner: int = 8, sweep_deg: float = 40.0,
) -> Tuple[Optional[np.ndarray], float]:
    """扫描 J2，每个角度下求肘关节位置 → 拟合圆心 = 肩关节位置

    Returns:
        (shoulder_center, radius) 或 (None, 0)
    """
    angles = _sweep_angles(q, joint_idx=1, num_samples=n_outer, sweep_range_deg=sweep_deg)
    elbow_points = []
    for angle in angles:
        q_test = q.copy()
        q_test[1] = angle
        e, _ = find_elbow_center(robot, arm, q_test, n_outer=n_mid, n_inner=n_inner, sweep_deg=sweep_deg)
        if e is not None:
            elbow_points.append(e)
    if len(elbow_points) < 3:
        return None, 0.0
    try:
        center, radius, _ = fit_circle_3d(np.array(elbow_points))
        return center, radius
    except Exception:
        return None, 0.0


def calibrate(
    robot: LbotRobot,
    arm: LbotArm,
    num_base_poses: int = 3,
    sweep_deg: float = 40.0,
) -> dict:
    """执行嵌套标定流程

    Args:
        robot: 已连接的机器人实例
        arm: 左/右臂
        num_base_poses: 基准姿态数量（嵌套法精度高，不需要太多）
        sweep_deg: 关节扫描范围（度）
    """
    sep = '=' * 60
    print(f'\n{sep}')
    print(f'  臂型角几何参数标定（嵌套法）')
    print(f'  基准姿态数: {num_base_poses}')
    print(f'{sep}\n')

    rng = np.random.default_rng(42)
    base_poses = []

    # 第一组：当前关节角（优先用 Robot 兼容接口，后端无关）
    current_joints = robot.get_joint_positions(arm)
    if current_joints is not None and len(current_joints) >= NUM_JOINTS:
        current = np.array(current_joints[:NUM_JOINTS], dtype=float)
        base_poses.append(current)
        print(f'  基准姿态 1: 当前关节角 (度) = {np.degrees(current).round(1).tolist()}')

    # 其余组：在关节限位 40% 范围内随机
    safe_ratio = 0.4
    for _ in range(num_base_poses - len(base_poses)):
        q = np.array([
            rng.uniform(
                lo + (hi - lo) * (0.5 - safe_ratio / 2),
                lo + (hi - lo) * (0.5 + safe_ratio / 2),
            )
            for lo, hi in JOINT_LIMITS_RAD
        ])
        if _fk_to_pos(robot, arm, q) is not None:
            base_poses.append(q)
            print(f'  基准姿态 {len(base_poses)}: 随机 (度) = {np.degrees(q).round(1).tolist()}')

    if len(base_poses) < 1:
        raise RuntimeError('无法获取任何有效基准姿态')

    all_shoulders = []
    all_elbows = []
    all_wrists = []
    all_upper = []
    all_fore = []

    for idx, q_base in enumerate(base_poses):
        print(f'\n--- 基准姿态 {idx+1}/{len(base_poses)} ---')

        # 腕关节
        print('  标定腕关节 (J7 → TCP)...')
        w = find_wrist_center(robot, arm, q_base, num_samples=16, sweep_deg=sweep_deg)
        if w is None:
            print('    ⚠ 腕关节标定失败，跳过此姿态')
            continue
        print(f'    腕关节: [{w[0]:.4f}, {w[1]:.4f}, {w[2]:.4f}] m')
        all_wrists.append(w)

        # 肘关节（嵌套：扫描 J4，每个角度求腕关节）
        print('  标定肘关节 (J4 → 腕关节)...')
        e, r_fore = find_elbow_center(robot, arm, q_base, n_outer=16, n_inner=10, sweep_deg=sweep_deg)
        if e is None:
            print('    ⚠ 肘关节标定失败，跳过此姿态')
            continue
        print(f'    肘关节: [{e[0]:.4f}, {e[1]:.4f}, {e[2]:.4f}] m, 前臂={r_fore*1000:.1f} mm')
        all_elbows.append(e)
        all_fore.append(r_fore)

        # 肩关节（嵌套：扫描 J2，每个角度求肘关节）
        print('  标定肩关节 (J2 → 肘关节)...')
        s, r_upper = find_shoulder_center(robot, arm, q_base, n_outer=12, n_mid=10, n_inner=8, sweep_deg=sweep_deg)
        if s is None:
            print('    ⚠ 肩关节标定失败，跳过此姿态')
            continue
        print(f'    肩关节: [{s[0]:.4f}, {s[1]:.4f}, {s[2]:.4f}] m, 大臂={r_upper*1000:.1f} mm')
        all_shoulders.append(s)
        all_upper.append(r_upper)

    if not all_shoulders or not all_elbows:
        raise RuntimeError(
            f'标定数据不足: 肩={len(all_shoulders)}, 肘={len(all_elbows)}, 腕={len(all_wrists)}'
        )

    shoulder = np.median(all_shoulders, axis=0)
    upper_arm = float(np.median(all_upper))
    forearm = float(np.median(all_fore))

    # 一致性检查
    shoulder_std = np.std(all_shoulders, axis=0) if len(all_shoulders) > 1 else np.zeros(3)
    upper_std = float(np.std(all_upper)) if len(all_upper) > 1 else 0.0
    fore_std = float(np.std(all_fore)) if len(all_fore) > 1 else 0.0

    print(f'\n{sep}')
    print(f'  标定结果')
    print(f'{sep}')
    print(f'  肩关节位置: [{shoulder[0]:.5f}, {shoulder[1]:.5f}, {shoulder[2]:.5f}] m')
    if len(all_shoulders) > 1:
        print(f'    标准差:   [{shoulder_std[0]:.5f}, {shoulder_std[1]:.5f}, {shoulder_std[2]:.5f}] m')
    print(f'  大臂长度 (肩→肘): {upper_arm:.5f} m  ({upper_arm*1000:.1f} mm)')
    if len(all_upper) > 1:
        print(f'    标准差:         {upper_std:.5f} m  ({upper_std*1000:.1f} mm)')
    print(f'  前臂长度 (肘→腕): {forearm:.5f} m  ({forearm*1000:.1f} mm)')
    if len(all_fore) > 1:
        print(f'    标准差:         {fore_std:.5f} m  ({fore_std*1000:.1f} mm)')
    print(f'  总臂展:           {(upper_arm+forearm):.5f} m  ({(upper_arm+forearm)*1000:.1f} mm)')

    max_std = max(shoulder_std.max(), upper_std, fore_std)
    if max_std > 0.005:
        print(f'\n  ⚠ 标定一致性较差 (最大标准差 {max_std*1000:.1f} mm > 5 mm)')
    else:
        print(f'\n  ✓ 标定一致性良好 (最大标准差 {max_std*1000:.1f} mm)')

    return {
        'shoulder_position': shoulder.tolist(),
        'upper_arm_length': upper_arm,
        'forearm_length': forearm,
        'raw_shoulders': [c.tolist() for c in all_shoulders],
        'raw_upper_arms': all_upper,
        'raw_forearms': all_fore,
    }


def save_result(result: dict, output_path: str):
    """保存标定结果到 YAML"""
    data = {
        'arm_geometry': {
            'shoulder_position': result['shoulder_position'],
            'upper_arm_length': result['upper_arm_length'],
            'forearm_length': result['forearm_length'],
            'calibrated': True,
            'timestamp': time.strftime('%Y-%m-%d %H:%M:%S'),
        },
        'raw_data': {
            'shoulder_centers': result['raw_shoulders'],
            'upper_arm_lengths': result['raw_upper_arms'],
            'forearm_lengths': result['raw_forearms'],
        },
    }

    os.makedirs(os.path.dirname(output_path) or '.', exist_ok=True)
    with open(output_path, 'w') as f:
        yaml.dump(data, f, default_flow_style=False, allow_unicode=True)
    print(f'\n  结果已保存到: {output_path}')


def update_config_py(result: dict):
    """自动将标定结果写入 config.py 的 ArmAngleConfig"""
    config_path = os.path.normpath(os.path.join(
        os.path.dirname(os.path.realpath(__file__)), '..', 'config.py'
    ))

    if not os.path.exists(config_path):
        print(f'\n  ⚠ 找不到 config.py: {config_path}')
        return False

    with open(config_path, 'r') as f:
        content = f.read()

    sp = result['shoulder_position']
    replacements = [
        (r'SHOULDER_POSITION\s*=\s*np\.array\(\[.*?\]\)',
         f'SHOULDER_POSITION = np.array([{sp[0]:.5f}, {sp[1]:.5f}, {sp[2]:.5f}])'),
        (r'UPPER_ARM_LENGTH\s*=\s*[\d.]+',
         f'UPPER_ARM_LENGTH = {result["upper_arm_length"]:.5f}'),
        (r'FOREARM_LENGTH\s*=\s*[\d.]+',
         f'FOREARM_LENGTH = {result["forearm_length"]:.5f}'),
        (r'CALIBRATED\s*=\s*(?:True|False)',
         'CALIBRATED = True'),
    ]

    for pattern, replacement in replacements:
        content, count = re.subn(pattern, replacement, content, count=1)
        if count == 0:
            print(f'  ⚠ 未找到匹配项: {pattern}')

    with open(config_path, 'w') as f:
        f.write(content)

    print(f'\n  ✓ 已自动更新 config.py: {config_path}')
    print(f'    SHOULDER_POSITION = [{sp[0]:.5f}, {sp[1]:.5f}, {sp[2]:.5f}]')
    print(f'    UPPER_ARM_LENGTH  = {result["upper_arm_length"]:.5f}')
    print(f'    FOREARM_LENGTH    = {result["forearm_length"]:.5f}')
    print(f'    CALIBRATED        = True')
    return True


def main():
    parser = argparse.ArgumentParser(description='臂型角几何参数自动标定（嵌套法）')
    parser.add_argument('--ip', default='192.168.10.21', help='机器人 IP')
    parser.add_argument('--arm', default='right', choices=['left', 'right'], help='左/右臂')
    parser.add_argument('--poses', type=int, default=5, help='基准姿态数量')
    parser.add_argument('--sweep', type=float, default=40.0, help='关节扫描范围（度）')
    parser.add_argument('--output', default=None, help='输出 YAML 路径')
    args = parser.parse_args()

    arm_enum = LbotArm.LEFT_ARM if args.arm == 'left' else LbotArm.RIGHT_ARM

    if args.output is None:
        src_dir = os.path.normpath(os.path.join(
            os.path.dirname(os.path.realpath(__file__)), '..', '..', 'config'
        ))
        args.output = os.path.join(src_dir, 'arm_geometry.yaml')

    print(f'连接机器人 {args.ip} ({args.arm} arm)...')
    robot = LbotRobot(args.ip)
    if not robot.connect(timeout=10.0):
        print(f'连接失败: {robot.get_last_error()}')
        return

    print('连接成功')

    try:
        result = calibrate(robot, arm_enum, num_base_poses=args.poses, sweep_deg=args.sweep)
        save_result(result, args.output)
        update_config_py(result)
    except Exception as e:
        print(f'\n标定失败: {e}')
        import traceback
        traceback.print_exc()
    finally:
        robot.disconnect()
        print('\n已断开连接')


if __name__ == '__main__':
    main()
