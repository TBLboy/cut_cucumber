"""
planner/time_parameterization.py - 时间参数化

将几何路径（关节序列）转换为带时间戳的轨迹，
使速度/加速度满足关节限制。

支持：
1. 梯形速度曲线 (Trapezoidal) — 真正的加速→匀速→减速关节角重分布
2. 轨迹重采样 (Resample to fixed frequency)

作者: Bryntt
"""
import numpy as np
from typing import Optional

from .config import (
    NUM_JOINTS,
    MAX_JOINT_VELOCITY_DEG,
    MAX_JOINT_ACCEL_DEG,
    TrajectoryConfig,
)
from .trajectory_interpolator import Trajectory, TrajectoryPoint


class TrapezoidalTimeParameterization:
    """梯形速度曲线时间参数化

    对每个路段用真正的梯形速度曲线（加速→匀速→减速）重新分布关节角，
    保证速度和加速度在限制范围内。

    每段的瓶颈关节（需要时间最长的关节）决定该段的时间分配，
    其他关节按同样的时间窗口内完成运动。
    """

    def __init__(self, vel_scale=0.8, accel_scale=0.8):
        self.max_vel = np.radians(MAX_JOINT_VELOCITY_DEG) * vel_scale
        self.max_accel = np.radians(MAX_JOINT_ACCEL_DEG) * accel_scale

    def apply(self, trajectory: Trajectory, frequency: float = 50.0) -> Trajectory:
        """应用梯形速度曲线

        Args:
            trajectory: 输入轨迹（路点序列）
            frequency: 输出采样频率 (Hz)

        Returns:
            重新参数化的轨迹，关节角按梯形速度曲线分布
        """
        if trajectory.num_points < 2:
            return trajectory

        joints = trajectory.joint_matrix  # (N, 7)
        poses = [p.pose for p in trajectory.points]
        n = joints.shape[0]

        # 对每段计算梯形参数并采样
        all_seg_points = []

        cum_time = 0.0
        for seg_idx in range(n - 1):
            q0 = joints[seg_idx]
            q1 = joints[seg_idx + 1]
            delta = q1 - q0
            abs_delta = np.abs(delta)

            # 找瓶颈关节，计算加速时间、匀速时间、总时间
            seg_time, t_accel, t_cruise = self._compute_segment_profile(abs_delta)

            # 按频率采样该段
            n_samples = max(2, int(np.ceil(seg_time * frequency)) + 1)
            dt = seg_time / max(n_samples - 1, 1)

            seg_joints = []
            seg_vels = []
            seg_accels = []
            seg_times = []

            for k in range(n_samples):
                t_local = min(k * dt, seg_time)
                q_k = np.zeros(NUM_JOINTS)
                v_k = np.zeros(NUM_JOINTS)
                a_k = np.zeros(NUM_JOINTS)

                for j in range(NUM_JOINTS):
                    if abs_delta[j] < 1e-9:
                        q_k[j] = q0[j]
                        continue
                    q_k[j], v_k[j], a_k[j] = self._trapezoid_at_time(
                        t_local, seg_time, t_accel, t_cruise,
                        q0[j], delta[j]
                    )

                seg_joints.append(q_k)
                seg_vels.append(v_k)
                seg_accels.append(a_k)
                seg_times.append(cum_time + t_local)

            all_seg_points.append((seg_times, seg_joints, seg_vels, seg_accels))
            cum_time += seg_time

        # 合并所有段（去除段间重复点）
        result = Trajectory(mode=trajectory.mode, total_time=cum_time)
        for seg_idx, (seg_t, seg_j, seg_v, seg_a) in enumerate(all_seg_points):
            start_k = 1 if seg_idx > 0 else 0
            for k in range(start_k, len(seg_t)):
                # 位姿线性插值
                pose = None
                if poses[seg_idx] is not None and poses[seg_idx + 1] is not None:
                    seg_dur = seg_t[-1] - seg_t[0]
                    alpha = (seg_t[k] - seg_t[0]) / max(seg_dur, 1e-9)
                    pose = poses[seg_idx] + alpha * (poses[seg_idx + 1] - poses[seg_idx])

                result.append(TrajectoryPoint(
                    time=seg_t[k],
                    joints=seg_j[k],
                    pose=pose,
                    velocity=seg_v[k],
                    acceleration=seg_a[k],
                ))

        return result

    def _compute_segment_profile(self, abs_delta: np.ndarray):
        """计算一段的梯形速度曲线参数

        找瓶颈关节，计算加速时间、匀速时间、总时间。

        Returns:
            (seg_time, t_accel, t_cruise)
        """
        best_seg_time = 0.02
        best_t_accel = 0.01
        best_t_cruise = 0.0

        for j in range(NUM_JOINTS):
            d = abs_delta[j]
            if d < 1e-9:
                continue

            v_max = self.max_vel[j]
            a_max = self.max_accel[j]

            # 加速到 v_max 需要的时间
            t_acc = v_max / a_max
            # 加速阶段走过的距离
            d_acc = 0.5 * a_max * t_acc ** 2

            if 2 * d_acc >= d:
                # 三角形曲线（达不到最大速度）
                t_acc = np.sqrt(d / a_max)
                t_cruise_j = 0.0
                seg_time_j = 2 * t_acc
            else:
                # 梯形曲线
                d_cruise = d - 2 * d_acc
                t_cruise_j = d_cruise / v_max
                seg_time_j = 2 * t_acc + t_cruise_j

            if seg_time_j > best_seg_time:
                best_seg_time = seg_time_j
                best_t_accel = t_acc
                best_t_cruise = t_cruise_j

        return best_seg_time, best_t_accel, best_t_cruise

    def _trapezoid_at_time(self, t, seg_time, t_accel, t_cruise, q_start, delta):
        """在梯形速度曲线的时刻 t 计算位置、速度、加速度

        Args:
            t: 段内时间
            seg_time: 段总时间
            t_accel: 加速时间（瓶颈关节的）
            t_cruise: 匀速时间（瓶颈关节的）
            q_start: 起始关节角
            delta: 关节角变化量（带符号）

        Returns:
            (position, velocity, acceleration)
        """
        sign = np.sign(delta) if abs(delta) > 1e-9 else 0.0
        abs_d = abs(delta)

        if seg_time < 1e-9 or abs_d < 1e-9:
            return q_start, 0.0, 0.0

        # 该关节的实际峰值速度和加速度
        # 所有关节共享同一个时间窗口 (t_accel, t_cruise, t_accel)
        if t_cruise > 1e-9:
            # 梯形：v_peak = d / (t_accel + t_cruise)
            v_peak = abs_d / (t_accel + t_cruise)
        else:
            # 三角形：v_peak = d / t_accel
            v_peak = abs_d / max(t_accel, 1e-9)

        a_val = v_peak / max(t_accel, 1e-9)

        t_decel_start = t_accel + t_cruise

        if t <= 0:
            return q_start, 0.0, 0.0
        elif t >= seg_time:
            return q_start + delta, 0.0, 0.0
        elif t < t_accel:
            # 加速段
            pos = 0.5 * a_val * t ** 2
            vel = a_val * t
            acc = a_val
        elif t < t_decel_start:
            # 匀速段
            pos = 0.5 * a_val * t_accel ** 2 + v_peak * (t - t_accel)
            vel = v_peak
            acc = 0.0
        else:
            # 减速段
            t_in_decel = t - t_decel_start
            pos = (0.5 * a_val * t_accel ** 2
                   + v_peak * t_cruise
                   + v_peak * t_in_decel - 0.5 * a_val * t_in_decel ** 2)
            vel = v_peak - a_val * t_in_decel
            acc = -a_val

        return q_start + sign * pos, sign * vel, sign * acc


def resample_trajectory(trajectory: Trajectory, frequency: float = 50.0,
                        use_spline: bool = True) -> Trajectory:
    """将轨迹重采样到固定频率

    Args:
        trajectory: 输入轨迹
        frequency: 目标频率 (Hz), 默认 50Hz 匹配 joint_follow
        use_spline: True 使用三次样条插值（C2 连续），False 使用线性插值

    Returns:
        重采样后的轨迹
    """
    if trajectory.num_points < 2:
        return trajectory

    dt = 1.0 / frequency
    total_time = trajectory.total_time
    n_samples = max(2, int(total_time * frequency) + 1)

    joints_matrix = trajectory.joint_matrix
    times = trajectory.time_vector

    # 去除重复时间点（样条要求严格递增）
    unique_mask = np.concatenate([[True], np.diff(times) > 1e-9])
    times_u = times[unique_mask]
    joints_u = joints_matrix[unique_mask]

    # 构建样条（如果可用且点数足够）
    splines = None
    if use_spline and len(times_u) >= 3:
        try:
            from scipy.interpolate import CubicSpline
            splines = []
            for j in range(NUM_JOINTS):
                cs = CubicSpline(
                    times_u, joints_u[:, j],
                    bc_type=((1, 0.0), (1, 0.0))  # 起止速度 = 0
                )
                splines.append(cs)
        except Exception:
            splines = None  # 回退到线性

    result = Trajectory(mode=trajectory.mode, total_time=total_time)

    # 收集原始 poses 用于线性插值
    poses = [p.pose for p in trajectory.points]
    pose_indices = np.where(unique_mask)[0]

    for i in range(n_samples):
        t = min(i * dt, total_time)

        if splines is not None:
            # 样条插值
            joints = np.array([splines[j](t) for j in range(NUM_JOINTS)])
            velocity = np.array([splines[j](t, 1) for j in range(NUM_JOINTS)])
            acceleration = np.array([splines[j](t, 2) for j in range(NUM_JOINTS)])
        else:
            # 线性插值回退
            idx = np.searchsorted(times_u, t, side='right') - 1
            idx = np.clip(idx, 0, len(times_u) - 2)
            t0, t1 = times_u[idx], times_u[idx + 1]
            seg_dt = t1 - t0
            alpha = (t - t0) / seg_dt if seg_dt > 1e-9 else 0.0
            joints = joints_u[idx] + alpha * (joints_u[idx + 1] - joints_u[idx])
            velocity = None
            acceleration = None

        # 位姿线性插值
        pose = None
        idx = np.searchsorted(times_u, t, side='right') - 1
        idx = np.clip(idx, 0, len(times_u) - 2)
        t0, t1 = times_u[idx], times_u[idx + 1]
        seg_dt = t1 - t0
        alpha = (t - t0) / seg_dt if seg_dt > 1e-9 else 0.0
        oi0 = pose_indices[idx]
        oi1 = pose_indices[idx + 1] if idx + 1 < len(pose_indices) else oi0
        if poses[oi0] is not None and poses[oi1] is not None:
            pose = poses[oi0] + alpha * (poses[oi1] - poses[oi0])

        result.append(TrajectoryPoint(
            time=t, joints=joints, pose=pose,
            velocity=velocity, acceleration=acceleration,
        ))

    return result
