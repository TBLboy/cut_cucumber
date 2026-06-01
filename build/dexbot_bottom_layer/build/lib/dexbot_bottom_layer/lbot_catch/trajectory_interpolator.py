"""
planner/trajectory_interpolator.py - 轨迹插值器

支持三种插值模式：
1. 关节空间线性插值 (Joint Space Linear)
2. 关节空间三次样条插值 (Joint Space Cubic Spline)
3. 笛卡尔空间插值 (Cartesian Space)

作者: Bryntt
"""
import numpy as np
from scipy.interpolate import CubicSpline
from dataclasses import dataclass, field
from typing import List, Optional, Callable, Tuple

from .config import (
    NUM_JOINTS, JOINT_LIMITS_RAD, TrajectoryConfig,
    MAX_JOINT_VELOCITY_DEG, MAX_JOINT_ACCEL_DEG,
)
from .math_utils import (
    euler_to_quat, quat_to_euler, quat_slerp, normalize_angle,
    orientation_error_scalar,
)


@dataclass
class TrajectoryPoint:
    time: float
    joints: np.ndarray
    pose: Optional[np.ndarray] = None
    velocity: Optional[np.ndarray] = None
    acceleration: Optional[np.ndarray] = None

    def __post_init__(self):
        self.joints = np.asarray(self.joints, dtype=float)


@dataclass
class Trajectory:
    points: List[TrajectoryPoint] = field(default_factory=list)
    mode: str = "joint"
    total_time: float = 0.0

    @property
    def num_points(self) -> int:
        return len(self.points)

    @property
    def joint_matrix(self) -> np.ndarray:
        return np.array([p.joints for p in self.points])

    @property
    def time_vector(self) -> np.ndarray:
        return np.array([p.time for p in self.points])

    def append(self, point: TrajectoryPoint):
        self.points.append(point)
        if point.time > self.total_time:
            self.total_time = point.time


class JointSpaceInterpolator:
    def __init__(self, config: TrajectoryConfig = None):
        self.config = config or TrajectoryConfig()

    def interpolate(self, start_joints, end_joints, num_points=None, duration=None):
        start = np.asarray(start_joints, dtype=float)
        end = np.asarray(end_joints, dtype=float)
        delta = np.array([normalize_angle(e - s) for s, e in zip(start, end)])

        if num_points is None:
            if duration is not None:
                max_vel_rad = np.radians(MAX_JOINT_VELOCITY_DEG)
                min_vel = np.min(max_vel_rad)
                min_time = np.max(np.abs(delta)) / min_vel if min_vel > 0 else 1.0
                actual_duration = max(duration, min_time)
                num_points = max(self.config.MIN_TRAJECTORY_POINTS, int(np.ceil(actual_duration * 50)))
            else:
                max_delta_deg = np.degrees(np.max(np.abs(delta)))
                num_points = max(self.config.MIN_TRAJECTORY_POINTS, int(np.ceil(max_delta_deg / 2.0)))

        if duration is None:
            max_vel_rad = np.radians(MAX_JOINT_VELOCITY_DEG)
            time_per_joint = np.abs(delta) / np.maximum(max_vel_rad, 1e-6)
            duration = max(np.max(time_per_joint), 0.2)

        trajectory = Trajectory(mode="joint", total_time=duration)
        for i in range(num_points):
            t = i / max(num_points - 1, 1)
            trajectory.append(TrajectoryPoint(time=t * duration, joints=start + t * delta))
        return trajectory

    def interpolate_waypoints(self, waypoints, durations=None):
        if len(waypoints) < 2:
            raise ValueError("need >= 2 waypoints")
        trajectory = Trajectory(mode="joint")
        time_offset = 0.0
        for i in range(len(waypoints) - 1):
            seg_dur = durations[i] if durations else None
            seg = self.interpolate(waypoints[i], waypoints[i + 1], duration=seg_dur)
            for j, pt in enumerate(seg.points):
                if i > 0 and j == 0:
                    continue
                trajectory.append(TrajectoryPoint(time=pt.time + time_offset, joints=pt.joints.copy()))
            time_offset += seg.total_time
        trajectory.total_time = time_offset
        return trajectory


class CubicSplineInterpolator:
    """三次样条关节空间插值器

    保证位置、速度、加速度连续（C2 连续），消除路点处的速度尖角。
    起止点速度为零（natural-like clamped boundary）。
    """

    def __init__(self, config: TrajectoryConfig = None):
        self.config = config or TrajectoryConfig()

    def interpolate(self, waypoints, durations=None, frequency=50.0):
        """对多个路点做三次样条插值

        Args:
            waypoints: 路点列表，每个是 (7,) 关节角（弧度）
            durations: 各段持续时间列表（秒），None 则自动计算
            frequency: 输出采样频率 (Hz)

        Returns:
            Trajectory，关节角在路点间三次样条平滑过渡
        """
        waypoints = [np.asarray(w, dtype=float) for w in waypoints]
        n_wp = len(waypoints)
        if n_wp < 2:
            raise ValueError("need >= 2 waypoints")

        joints_matrix = np.array(waypoints)  # (n_wp, 7)

        # 计算各段时间
        if durations is not None:
            seg_times = list(durations)
        else:
            seg_times = self._auto_durations(joints_matrix)

        # 累积时间
        t_knots = np.zeros(n_wp)
        for i in range(n_wp - 1):
            t_knots[i + 1] = t_knots[i] + seg_times[i]
        total_time = t_knots[-1]

        # 对每个关节构建三次样条
        # 边界条件：起止速度为零（clamped）
        splines = []
        for j in range(NUM_JOINTS):
            cs = CubicSpline(
                t_knots, joints_matrix[:, j],
                bc_type=((1, 0.0), (1, 0.0))  # 起止速度 = 0
            )
            splines.append(cs)

        # 按频率采样
        n_samples = max(2, int(total_time * frequency) + 1)
        dt = total_time / max(n_samples - 1, 1)

        trajectory = Trajectory(mode="joint", total_time=total_time)
        for i in range(n_samples):
            t = min(i * dt, total_time)
            joints = np.array([splines[j](t) for j in range(NUM_JOINTS)])
            velocity = np.array([splines[j](t, 1) for j in range(NUM_JOINTS)])
            acceleration = np.array([splines[j](t, 2) for j in range(NUM_JOINTS)])
            trajectory.append(TrajectoryPoint(
                time=t, joints=joints,
                velocity=velocity, acceleration=acceleration,
            ))

        return trajectory

    def smooth_trajectory(self, trajectory, frequency=50.0):
        """对已有轨迹做三次样条平滑

        将轨迹的路点作为样条节点，重新插值。
        适用于：线性插值后的轨迹、IK 求解后的关节序列。

        Args:
            trajectory: 输入 Trajectory
            frequency: 输出采样频率 (Hz)

        Returns:
            平滑后的 Trajectory（速度/加速度连续）
        """
        if trajectory.num_points < 3:
            return trajectory

        joints = trajectory.joint_matrix  # (N, 7)
        times = trajectory.time_vector    # (N,)
        poses = [p.pose for p in trajectory.points]

        # 去除重复时间点
        unique_mask = np.diff(times, prepend=-1) > 1e-9
        times_u = times[unique_mask]
        joints_u = joints[unique_mask]

        if len(times_u) < 3:
            return trajectory

        total_time = times_u[-1]

        # 对每个关节构建样条
        splines = []
        for j in range(NUM_JOINTS):
            cs = CubicSpline(
                times_u, joints_u[:, j],
                bc_type=((1, 0.0), (1, 0.0))
            )
            splines.append(cs)

        # 位姿也做线性插值（如果有的话）
        has_poses = any(p is not None for p in poses)

        # 按频率重采样
        n_samples = max(2, int(total_time * frequency) + 1)
        dt = total_time / max(n_samples - 1, 1)

        result = Trajectory(mode=trajectory.mode, total_time=total_time)
        for i in range(n_samples):
            t = min(i * dt, total_time)
            j_vals = np.array([splines[j](t) for j in range(NUM_JOINTS)])
            v_vals = np.array([splines[j](t, 1) for j in range(NUM_JOINTS)])
            a_vals = np.array([splines[j](t, 2) for j in range(NUM_JOINTS)])

            # 位姿线性插值
            pose = None
            if has_poses:
                idx = np.searchsorted(times_u, t, side='right') - 1
                idx = np.clip(idx, 0, len(times_u) - 2)
                t0, t1 = times_u[idx], times_u[idx + 1]
                seg_dt = t1 - t0
                alpha = (t - t0) / seg_dt if seg_dt > 1e-9 else 0.0
                # 找原始 poses 中对应的
                orig_indices = np.where(unique_mask)[0]
                p0 = poses[orig_indices[idx]]
                p1 = poses[orig_indices[idx + 1]] if idx + 1 < len(orig_indices) else p0
                if p0 is not None and p1 is not None:
                    pose = p0 + alpha * (p1 - p0)
            result.append(TrajectoryPoint(
                time=t, joints=j_vals, pose=pose,
                velocity=v_vals, acceleration=a_vals,
            ))

        return result

    def _auto_durations(self, joints_matrix):
        """自动计算各段持续时间（基于关节速度限制）"""
        max_vel_rad = np.radians(MAX_JOINT_VELOCITY_DEG)
        n = joints_matrix.shape[0]
        seg_times = []
        for i in range(n - 1):
            delta = np.abs(joints_matrix[i + 1] - joints_matrix[i])
            # 速度限制：t >= delta / (0.8 * v_max)（留 20% 裕度给加减速）
            t_vel = delta / np.maximum(max_vel_rad * 0.8, 1e-9)
            seg_times.append(max(np.max(t_vel), 0.1))
        return seg_times


class CartesianInterpolator:
    def __init__(self, ik_solver, fk_func=None, config=None):
        self.ik = ik_solver
        self.fk = fk_func
        self.config = config or TrajectoryConfig()

    def interpolate(self, start_pose, end_pose, seed_joints, num_points=None,
                    duration=None, ik_mode="balanced", psi_profile=None,
                    use_fast=False):
        """笛卡尔空间插值

        Args:
            start_pose: 起始位姿 [x,y,z,rx,ry,rz]
            end_pose: 目标位姿
            seed_joints: IK 初始关节角
            num_points: 插值点数
            duration: 持续时间
            ik_mode: IK 权重模式
            psi_profile: 臂型角曲线 (num_points,)，None 则不约束臂型角

        Returns:
            (trajectory, ik_reports)
        """
        start = np.asarray(start_pose, dtype=float)
        end = np.asarray(end_pose, dtype=float)
        pos_diff = np.linalg.norm(end[:3] - start[:3])

        if num_points is None:
            step = self.config.DEFAULT_POSITION_STEP
            num_points = max(self.config.MIN_TRAJECTORY_POINTS, int(np.ceil(pos_diff / step)) + 1)
        if duration is None:
            duration = max(pos_diff / 0.1, 0.5)

        q_start = euler_to_quat(start[3:])
        q_end = euler_to_quat(end[3:])
        trajectory = Trajectory(mode="cartesian", total_time=duration)
        ik_reports = []
        current_seed = np.asarray(seed_joints, dtype=float).copy()

        for i in range(num_points):
            t = i / max(num_points - 1, 1)
            time_stamp = t * duration
            pos = start[:3] + t * (end[:3] - start[:3])
            q_interp = quat_slerp(q_start, q_end, t)
            euler_interp = quat_to_euler(q_interp)
            target_pose = np.concatenate([pos, euler_interp])

            # 构建 IK 参数（支持 target_psi）
            if use_fast:
                # solve_fast: 30 iter, 无奇异检测，适合插值中间点
                result = self.ik.solve_fast(target_pose, current_seed)
            else:
                ik_kwargs = dict(target_pose=target_pose, seed_joints=current_seed, mode=ik_mode)
                if psi_profile is not None and i < len(psi_profile):
                    ik_kwargs['target_psi'] = float(psi_profile[i])
                result = self.ik.solve(**ik_kwargs)

            # 兼容两种返回格式：(success, joints) 或 Optional[joints]
            if isinstance(result, tuple):
                success, joints = result
            else:
                success = result is not None
                joints = result

            report = {"index": i, "t": t, "target_pose": target_pose.copy(), "success": success}

            if success and joints is not None:
                current_seed = joints.copy()
                trajectory.append(TrajectoryPoint(time=time_stamp, joints=joints.copy(), pose=target_pose.copy()))
                report["joints"] = joints.copy()
            else:
                report["fallback"] = True
                # IK 失败回退：用插值估计代替直接复制
                fallback_joints = self._interpolate_fallback(
                    trajectory, i, num_points, seed_joints
                )
                trajectory.append(TrajectoryPoint(
                    time=time_stamp, joints=fallback_joints, pose=target_pose.copy()
                ))
                # 用估计值作为下一个点的种子（比复制上一个点更好）
                current_seed = fallback_joints.copy()
            ik_reports.append(report)

        # 后处理：修补 IK 失败的点（用前后成功点插值）
        trajectory = self._patch_failed_points(trajectory, ik_reports)

        return trajectory, ik_reports

    def _interpolate_fallback(self, trajectory, current_idx, total_points, seed_joints):
        """IK 失败时的插值回退

        策略：
        1. 如果有前一个成功点，用前一个点 + 趋势外推
        2. 如果是第一个点就失败，用 seed_joints
        """
        if trajectory.num_points == 0:
            return np.asarray(seed_joints, dtype=float).copy()

        if trajectory.num_points >= 2:
            # 有两个以上的点：线性外推
            j_prev2 = trajectory.points[-2].joints
            j_prev1 = trajectory.points[-1].joints
            # 外推但限制步长
            delta = j_prev1 - j_prev2
            max_step = np.radians(3.0)  # 保守一点，3° 步长
            scale = np.max(np.abs(delta)) / max_step if np.max(np.abs(delta)) > max_step else 1.0
            if scale > 1.0:
                delta = delta / scale
            return j_prev1 + delta
        else:
            # 只有一个点：直接复制
            return trajectory.points[-1].joints.copy()

    def _patch_failed_points(self, trajectory, ik_reports):
        """后处理：用前后成功点的线性插值修补 IK 失败的点

        遍历 ik_reports，找到连续失败的区间，
        用区间两端的成功点做线性插值填补。
        """
        if trajectory.num_points < 3:
            return trajectory

        failed_indices = set()
        for r in ik_reports:
            if r.get("fallback", False):
                failed_indices.add(r["index"])

        if not failed_indices:
            return trajectory

        joints = trajectory.joint_matrix.copy()  # (N, 7)
        n = len(joints)

        # 找连续失败区间
        i = 0
        while i < n:
            if i in failed_indices:
                # 找区间起点（前一个成功点）
                start = i - 1 if i > 0 else 0
                # 找区间终点（下一个成功点）
                j = i
                while j < n and j in failed_indices:
                    j += 1
                end = j if j < n else n - 1

                # 线性插值填补
                if start != end and start not in failed_indices and end not in failed_indices:
                    for k in range(start + 1, end):
                        alpha = (k - start) / (end - start)
                        joints[k] = joints[start] + alpha * (joints[end] - joints[start])

                i = j
            else:
                i += 1

        # 写回
        for i in range(n):
            trajectory.points[i].joints = joints[i]

        return trajectory

    def interpolate_arc(self, center, start_pose, angle_rad, axis, seed_joints, num_points=20, duration=None, ik_mode="balanced"):
        center = np.asarray(center, dtype=float)
        start = np.asarray(start_pose, dtype=float)
        axis = np.asarray(axis, dtype=float)
        axis = axis / np.linalg.norm(axis)
        r_vec = start[:3] - center
        radius = np.linalg.norm(r_vec)

        if duration is None:
            duration = max(radius * abs(angle_rad) / 0.1, 0.5)

        q_start = euler_to_quat(start[3:])
        trajectory = Trajectory(mode="cartesian", total_time=duration)
        ik_reports = []
        current_seed = np.asarray(seed_joints, dtype=float).copy()

        for i in range(num_points):
            t = i / max(num_points - 1, 1)
            time_stamp = t * duration
            theta = t * angle_rad
            pos = center + r_vec * np.cos(theta) + np.cross(axis, r_vec) * np.sin(theta) + axis * np.dot(axis, r_vec) * (1 - np.cos(theta))
            euler_interp = quat_to_euler(q_start)
            target_pose = np.concatenate([pos, euler_interp])

            result = self.ik.solve(target_pose=target_pose, seed_joints=current_seed, mode=ik_mode)
            # 兼容两种返回格式：(success, joints) 或 Optional[joints]
            if isinstance(result, tuple):
                success, joints = result
            else:
                success = result is not None
                joints = result
            report = {"index": i, "t": t, "target_pose": target_pose.copy(), "success": success}

            if success and joints is not None:
                current_seed = joints.copy()
                trajectory.append(TrajectoryPoint(time=time_stamp, joints=joints.copy(), pose=target_pose.copy()))
                report["joints"] = joints.copy()
            else:
                if trajectory.num_points > 0:
                    trajectory.append(TrajectoryPoint(time=time_stamp, joints=trajectory.points[-1].joints.copy(), pose=target_pose.copy()))
                report["fallback"] = True
            ik_reports.append(report)

        return trajectory, ik_reports


class DecoupledInterpolator:
    def __init__(self, ik_solver, fk_func=None, config=None):
        self.ik = ik_solver
        self.fk = fk_func
        self.config = config or TrajectoryConfig()

    def interpolate(self, start_pose, end_pose, seed_joints, position_points=None,
                    orientation_points=None, position_duration=None,
                    orientation_duration=None, blend_ratio=0.15):
        """解耦运动插值（带过渡段）

        三阶段运动：
        1. 纯位置阶段：位置从 start→end，姿态保持 start
        2. 过渡段（blend zone）：位置完成最后一段 + 姿态开始变化
        3. 纯姿态阶段：位置保持 end，姿态从 start→end

        过渡段消除了位置→姿态切换点的速度突变。

        Args:
            start_pose: 起始位姿 [x,y,z,rx,ry,rz]
            end_pose: 目标位姿
            seed_joints: IK 初始关节角
            position_points: 位置阶段点数
            orientation_points: 姿态阶段点数
            position_duration: 位置阶段时间
            orientation_duration: 姿态阶段时间
            blend_ratio: 过渡段占比（0~0.5），默认 15%
        """
        start = np.asarray(start_pose, dtype=float)
        end = np.asarray(end_pose, dtype=float)
        pos_diff = np.linalg.norm(end[:3] - start[:3])

        if position_points is None:
            step = self.config.DEFAULT_POSITION_STEP
            position_points = max(self.config.MIN_TRAJECTORY_POINTS, int(np.ceil(pos_diff / step)) + 1)
        if position_duration is None:
            position_duration = max(pos_diff / 0.1, 0.3)

        ori_diff = orientation_error_scalar(start[3:], end[3:])
        if orientation_points is None:
            orientation_points = max(self.config.MIN_TRAJECTORY_POINTS, int(np.ceil(np.degrees(ori_diff) / 2.0)))
        if orientation_duration is None:
            orientation_duration = max(0.3, orientation_points * 0.02)

        # 过渡段参数
        blend_ratio = np.clip(blend_ratio, 0.0, 0.4)
        blend_time = blend_ratio * min(position_duration, orientation_duration)
        # 过渡段点数
        blend_points = max(3, int(blend_ratio * min(position_points, orientation_points)))

        # 调整纯位置/纯姿态的点数和时间
        pure_pos_points = max(2, position_points - blend_points)
        pure_ori_points = max(2, orientation_points - blend_points)
        pure_pos_duration = position_duration - blend_time
        pure_ori_duration = orientation_duration - blend_time

        trajectory = Trajectory(mode="cartesian")
        current_seed = np.asarray(seed_joints, dtype=float).copy()
        all_reports = []

        q_start_ori = euler_to_quat(start[3:])
        q_end_ori = euler_to_quat(end[3:])

        # ---- Phase 1: 纯位置（姿态保持 start） ----
        for i in range(pure_pos_points):
            t = i / max(pure_pos_points - 1, 1)
            # 位置进度：0 → (1 - blend_ratio)
            pos_progress = t * (1.0 - blend_ratio)
            time_stamp = t * pure_pos_duration
            pos = start[:3] + pos_progress * (end[:3] - start[:3])
            target_pose = np.concatenate([pos, start[3:]])

            result = self.ik.solve(target_pose=target_pose, seed_joints=current_seed, mode="position")
            success = result is not None
            joints = result

            report = {"index": len(all_reports), "t": t, "success": success, "phase": "position"}
            if success and joints is not None:
                current_seed = joints.copy()
                trajectory.append(TrajectoryPoint(time=time_stamp, joints=joints.copy(), pose=target_pose.copy()))
                report["joints"] = joints.copy()
            else:
                if trajectory.num_points > 0:
                    trajectory.append(TrajectoryPoint(time=time_stamp, joints=trajectory.points[-1].joints.copy(), pose=target_pose.copy()))
                report["fallback"] = True
            all_reports.append(report)

        # ---- Phase 2: 过渡段（位置完成最后部分 + 姿态开始变化） ----
        blend_start_time = pure_pos_duration
        for i in range(blend_points):
            t = (i + 1) / (blend_points + 1)  # 不包含端点（与 phase1/3 衔接）
            time_stamp = blend_start_time + t * blend_time

            # 位置：从 (1-blend_ratio) → 1.0
            pos_progress = (1.0 - blend_ratio) + t * blend_ratio
            pos = start[:3] + pos_progress * (end[:3] - start[:3])

            # 姿态：从 0 → blend_ratio（用 smooth step 缓入）
            # smooth step: 3t² - 2t³
            smooth_t = 3 * t**2 - 2 * t**3
            ori_progress = smooth_t * blend_ratio
            q_interp = quat_slerp(q_start_ori, q_end_ori, ori_progress)
            euler_interp = quat_to_euler(q_interp)

            target_pose = np.concatenate([pos, euler_interp])

            result = self.ik.solve(target_pose=target_pose, seed_joints=current_seed, mode="balanced")
            success = result is not None
            joints = result

            report = {"index": len(all_reports), "t": t, "success": success, "phase": "blend"}
            if success and joints is not None:
                current_seed = joints.copy()
                trajectory.append(TrajectoryPoint(time=time_stamp, joints=joints.copy(), pose=target_pose.copy()))
                report["joints"] = joints.copy()
            else:
                if trajectory.num_points > 0:
                    trajectory.append(TrajectoryPoint(time=time_stamp, joints=trajectory.points[-1].joints.copy(), pose=target_pose.copy()))
                report["fallback"] = True
            all_reports.append(report)

        # ---- Phase 3: 纯姿态（位置保持 end） ----
        ori_start_time = pure_pos_duration + blend_time
        for i in range(pure_ori_points):
            t = i / max(pure_ori_points - 1, 1)
            time_stamp = ori_start_time + t * pure_ori_duration

            # 姿态进度：blend_ratio → 1.0
            ori_progress = blend_ratio + t * (1.0 - blend_ratio)
            q_interp = quat_slerp(q_start_ori, q_end_ori, ori_progress)
            euler_interp = quat_to_euler(q_interp)

            target_pose = np.concatenate([end[:3], euler_interp])

            result = self.ik.solve(target_pose=target_pose, seed_joints=current_seed, mode="orientation")
            success = result is not None
            joints = result

            report = {"index": len(all_reports), "t": t, "success": success, "phase": "orientation"}
            if success and joints is not None:
                current_seed = joints.copy()
                trajectory.append(TrajectoryPoint(time=time_stamp, joints=joints.copy(), pose=target_pose.copy()))
                report["joints"] = joints.copy()
            else:
                if trajectory.num_points > 0:
                    trajectory.append(TrajectoryPoint(time=time_stamp, joints=trajectory.points[-1].joints.copy(), pose=target_pose.copy()))
                report["fallback"] = True
            all_reports.append(report)

        total_time = pure_pos_duration + blend_time + pure_ori_duration
        trajectory.total_time = total_time

        # 统计
        pos_reports = [r for r in all_reports if r["phase"] == "position"]
        blend_reports = [r for r in all_reports if r["phase"] == "blend"]
        ori_reports = [r for r in all_reports if r["phase"] == "orientation"]

        full_report = {
            "position_phase": {
                "num_points": len(pos_reports),
                "duration": pure_pos_duration,
                "success_rate": sum(1 for r in pos_reports if r["success"]) / max(len(pos_reports), 1),
            },
            "blend_phase": {
                "num_points": len(blend_reports),
                "duration": blend_time,
                "success_rate": sum(1 for r in blend_reports if r["success"]) / max(len(blend_reports), 1),
            },
            "orientation_phase": {
                "num_points": len(ori_reports),
                "duration": pure_ori_duration,
                "success_rate": sum(1 for r in ori_reports if r["success"]) / max(len(ori_reports), 1),
            },
            "total_duration": total_time,
            "reports": all_reports,
        }
        return trajectory, full_report
