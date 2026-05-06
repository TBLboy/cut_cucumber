"""
planner/s_curve_time_parameterization.py - 七段式 S 型速度曲线时间参数化

将几何路径（关节序列）转换为带时间戳的轨迹，
使用七段式 S 曲线保证 Jerk 连续，消除梯形曲线的加速度阶跃。

七段结构（起止速度为零）：
  1. 加加速段  (Jerk = +j_max)   时长 Tj1
  2. 匀加速段  (Jerk = 0)        时长 Ta - 2*Tj1
  3. 减加速段  (Jerk = -j_max)   时长 Tj1
  4. 匀速段    (Jerk = 0)        时长 Tv
  5. 加减速段  (Jerk = -j_max)   时长 Tj2
  6. 匀减速段  (Jerk = 0)        时长 Td - 2*Tj2
  7. 减减速段  (Jerk = +j_max)   时长 Tj2

对称情况下 Tj1 = Tj2 = Tj, Ta = Td。

退化处理：
  - 距离不足以达到 v_max → 去掉匀速段 (Tv=0)
  - 距离不足以达到 a_max → 去掉匀加速段 (Ta=2*Tj)
  - 极短距离 → 纯 Jerk 三角形

作者: Bryntt
"""
import numpy as np
from typing import Optional, Tuple

from .config import (
    NUM_JOINTS,
    MAX_JOINT_VELOCITY_DEG,
    MAX_JOINT_ACCEL_DEG,
    MAX_JOINT_JERK_DEG,
)
from .trajectory_interpolator import Trajectory, TrajectoryPoint


class SCurveTimeParameterization:
    """七段式 S 型速度曲线时间参数化

    对每个路段，为每个关节独立计算七段时间参数，
    取最慢关节的总时间作为全局时间，其他关节按比例缩放 jerk/accel/vel。
    """

    def __init__(self, vel_scale: float = 0.8, accel_scale: float = 0.8, jerk_scale: float = 0.8):
        self.max_vel = np.radians(MAX_JOINT_VELOCITY_DEG) * vel_scale
        self.max_accel = np.radians(MAX_JOINT_ACCEL_DEG) * accel_scale
        self.max_jerk = np.radians(MAX_JOINT_JERK_DEG) * jerk_scale

    def apply(self, trajectory: Trajectory, frequency: float = 50.0) -> Trajectory:
        """应用七段式 S 型速度曲线

        Args:
            trajectory: 输入轨迹（路点序列）
            frequency: 输出采样频率 (Hz)

        Returns:
            重新参数化的轨迹，关节角按 S 曲线分布
        """
        if trajectory.num_points < 2:
            return trajectory

        joints = trajectory.joint_matrix  # (N, 7)
        poses = [p.pose for p in trajectory.points]
        n = joints.shape[0]

        all_seg_points = []
        cum_time = 0.0

        for seg_idx in range(n - 1):
            q0 = joints[seg_idx]
            q1 = joints[seg_idx + 1]
            delta = q1 - q0
            abs_delta = np.abs(delta)

            # 为每个关节计算七段参数，取最慢关节的总时间
            seg_time, profiles = self._compute_segment_profile(abs_delta)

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
                    q_k[j], v_k[j], a_k[j] = self._s_curve_at_time(
                        t_local, profiles[j], q0[j], delta[j]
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
        """计算一段的七段 S 曲线参数

        对每个关节独立求解七段时间，取最慢关节的总时间。
        然后为每个关节反算缩放后的参数，使所有关节在相同时间内完成运动。

        Returns:
            (seg_time, profiles) — profiles[j] 是关节 j 的 (Tj, Ta, Tv, Td, T, v_peak, a_peak, j_peak) 元组
        """
        best_seg_time = 0.02  # 最小段时间
        joint_raw_profiles = []

        for j in range(NUM_JOINTS):
            d = abs_delta[j]
            if d < 1e-9:
                # 无运动的关节
                joint_raw_profiles.append((0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0))
                continue

            v_max = self.max_vel[j]
            a_max = self.max_accel[j]
            j_max = self.max_jerk[j]

            Tj, Ta, Tv, Td, T, v_peak, a_peak = self._solve_s_curve(d, v_max, a_max, j_max)
            joint_raw_profiles.append((Tj, Ta, Tv, Td, T, v_peak, a_peak, j_max))

            if T > best_seg_time:
                best_seg_time = T

        # 对每个关节，按全局时间缩放参数
        profiles = []
        for j in range(NUM_JOINTS):
            d = abs_delta[j]
            if d < 1e-9:
                profiles.append((0.0, 0.0, 0.0, 0.0, best_seg_time, 0.0, 0.0, 0.0))
                continue

            raw = joint_raw_profiles[j]
            raw_T = raw[4]

            if raw_T >= best_seg_time - 1e-9:
                # 这是瓶颈关节（或接近），直接用原始参数
                profiles.append(raw)
            else:
                # 非瓶颈关节：需要在 best_seg_time 内完成距离 d 的运动
                # 重新求解，用降低的速度/加速度/jerk 限制
                scaled = self._rescale_for_time(d, best_seg_time, self.max_vel[j], self.max_accel[j], self.max_jerk[j])
                profiles.append(scaled)

        return best_seg_time, profiles

    def _solve_s_curve(self, d: float, v_max: float, a_max: float, j_max: float):
        """求解单关节的七段 S 曲线参数（起止速度为零，对称情况 Ta=Td）

        Args:
            d: 运动距离（正值）
            v_max: 最大速度
            a_max: 最大加速度
            j_max: 最大 Jerk

        Returns:
            (Tj, Ta, Tv, Td, T, v_peak, a_peak)
            Tj: jerk 段时长（加速阶段的 jerk 上升/下降时间）
            Ta: 加速阶段总时长 (= Td，对称)
            Tv: 匀速段时长
            Td: 减速阶段总时长
            T:  总时长
            v_peak: 实际峰值速度
            a_peak: 实际峰值加速度
        """
        # Jerk 段时间：加速到 a_max 需要的时间
        Tj = a_max / j_max

        # 加速阶段能达到的最大速度
        # 加速阶段总时间 Ta = 2*Tj（无匀加速段时）或 Ta = v_max/a_max + Tj（有匀加速段时）
        # 加速阶段走过的距离

        # 情况 1：能达到 a_max 和 v_max
        # Ta = v_max / a_max + Tj
        # 加速阶段距离 = v_max * Ta / 2 = v_max * (v_max/a_max + Tj) / 2
        Ta_full = v_max / a_max + Tj
        d_accel_full = 0.5 * v_max * Ta_full  # 加速阶段距离（起止速度为零时）

        if 2 * d_accel_full <= d:
            # 完整七段：加速 + 匀速 + 减速
            Ta = Ta_full
            Td = Ta  # 对称
            v_peak = v_max
            a_peak = a_max
            Tv = (d - 2 * d_accel_full) / v_max
            T = Ta + Tv + Td
            return (Tj, Ta, Tv, Td, T, v_peak, a_peak)

        # 情况 2：达不到 v_max，去掉匀速段 (Tv=0)
        # 需要找到实际峰值速度 v_peak < v_max
        # 检查能否达到 a_max
        # 如果能达到 a_max：Ta = v_peak/a_max + Tj, d = v_peak * Ta
        # 如果达不到 a_max：Ta = 2*Tj', d = j_max * Tj'^2 * 2 (纯 jerk 三角形)

        # 先尝试能达到 a_max 的情况
        # d = v_peak * (v_peak/a_max + Tj)  (两个加速阶段)
        # v_peak^2/a_max + v_peak*Tj - d = 0
        # 解一元二次方程
        discriminant = Tj * Tj + 4.0 * d / a_max
        if discriminant >= 0:
            v_peak_candidate = 0.5 * (-Tj * a_max + a_max * np.sqrt(discriminant))
        else:
            v_peak_candidate = 0.0

        if v_peak_candidate > 0 and v_peak_candidate <= v_max:
            # 检查 Ta 是否允许匀加速段存在（Ta >= 2*Tj）
            Ta_candidate = v_peak_candidate / a_max + Tj
            if Ta_candidate >= 2 * Tj - 1e-9:
                # 有匀加速段的五段曲线（去掉匀速段）
                v_peak = v_peak_candidate
                a_peak = a_max
                Ta = Ta_candidate
                Td = Ta
                Tv = 0.0
                T = Ta + Td
                return (Tj, Ta, Tv, Td, T, v_peak, a_peak)

        # 情况 3：达不到 a_max，去掉匀加速段 (Ta = 2*Tj')
        # 纯 jerk 三角形加速：a_peak = j_max * Tj', v_peak = j_max * Tj'^2 / 2 ... 不对
        # 加速阶段：jerk 上升 Tj' + jerk 下降 Tj'，Ta = 2*Tj'
        # a_peak = j_max * Tj'
        # v_peak = 0.5 * a_peak * Ta = 0.5 * j_max * Tj' * 2 * Tj' = j_max * Tj'^2
        # 加速距离 = (积分) = j_max * Tj'^3 / 3 + j_max * Tj'^2 * Tj' - j_max * Tj'^3 / 6
        # 简化：加速距离 = j_max * Tj'^3  (对称三角形加速的精确积分)
        # 总距离 d = 2 * 加速距离 = 2 * j_max * Tj'^3
        # Tj' = (d / (2 * j_max))^(1/3)
        Tj_new = (d / (2.0 * j_max)) ** (1.0 / 3.0)
        a_peak = j_max * Tj_new
        v_peak = j_max * Tj_new * Tj_new  # = a_peak * Tj_new
        Ta = 2.0 * Tj_new
        Td = Ta
        Tv = 0.0
        T = Ta + Td

        return (Tj_new, Ta, Tv, Td, T, v_peak, a_peak)

    def _rescale_for_time(self, d: float, T_target: float, v_max: float, a_max: float, j_max: float):
        """为非瓶颈关节重新计算参数，使其在 T_target 时间内完成距离 d

        策略：二分搜索速度缩放因子，使总时间匹配 T_target。
        如果直接缩放不够精确，回退到均匀运动。

        Returns:
            (Tj, Ta, Tv, Td, T, v_peak, a_peak, j_val)
        """
        # 用二分法找速度缩放因子 s，使 _solve_s_curve(d, v_max*s, a_max, j_max) 的总时间 = T_target
        # 降低速度会增加总时间（匀速段变长或出现匀速段）
        # 但也可能需要同时降低加速度和 jerk

        # 简单方法：等比缩放所有限制，使时间拉长到 T_target
        # 先求原始时间
        _, _, _, _, T_orig, _, _ = self._solve_s_curve(d, v_max, a_max, j_max)

        if T_orig >= T_target - 1e-9:
            # 已经够慢了（不应该发生，但防御性处理）
            Tj, Ta, Tv, Td, T, vp, ap = self._solve_s_curve(d, v_max, a_max, j_max)
            return (Tj, Ta, Tv, Td, T, vp, ap, j_max)

        # 二分搜索：降低 v_max 使总时间增加到 T_target
        lo, hi = 1e-6, 1.0
        for _ in range(50):
            mid = (lo + hi) / 2.0
            _, _, _, _, T_try, _, _ = self._solve_s_curve(d, v_max * mid, a_max, j_max)
            if T_try < T_target:
                hi = mid  # 速度太高，时间太短，需要更低速度
            else:
                lo = mid

        scale = (lo + hi) / 2.0
        Tj, Ta, Tv, Td, T, vp, ap = self._solve_s_curve(d, v_max * scale, a_max, j_max)

        # 微调：如果时间仍有偏差，用匀速段补偿
        if T < T_target - 1e-6 and vp > 1e-9:
            Tv += (T_target - T)
            T = T_target

        return (Tj, Ta, Tv, Td, T, vp, ap, j_max)

    def _s_curve_at_time(self, t: float, profile: tuple, q_start: float, delta: float):
        """在 S 曲线的时刻 t 计算位置、速度、加速度

        Args:
            t: 段内时间
            profile: (Tj, Ta, Tv, Td, T, v_peak, a_peak, j_val)
            q_start: 起始关节角
            delta: 关节角变化量（带符号）

        Returns:
            (position, velocity, acceleration)
        """
        Tj, Ta, Tv, Td, T, v_peak, a_peak, j_val = profile
        sign = np.sign(delta) if abs(delta) > 1e-9 else 0.0
        abs_d = abs(delta)

        if T < 1e-9 or abs_d < 1e-9:
            return q_start, 0.0, 0.0

        if t <= 0:
            return q_start, 0.0, 0.0
        if t >= T:
            return q_start + delta, 0.0, 0.0

        # 为该关节计算实际 jerk 值
        # 加速阶段的 jerk：使得在 Tj 时间内加速度从 0 到 a_peak
        if Tj > 1e-9:
            j_acc = a_peak / Tj
        else:
            j_acc = 0.0

        # 减速阶段的 Tj（对称情况下 Tj_dec = Tj）
        Tj_dec = Tj
        if Tj_dec > 1e-9:
            j_dec = a_peak / Tj_dec
        else:
            j_dec = 0.0

        # 七段时间节点
        t1 = Tj                    # 加加速段结束
        t2 = Ta - Tj               # 匀加速段结束
        t3 = Ta                    # 减加速段结束
        t4 = Ta + Tv               # 匀速段结束
        t5 = Ta + Tv + Tj_dec      # 加减速段结束
        t6 = Ta + Tv + Td - Tj_dec # 匀减速段结束
        t7 = T                     # 减减速段结束

        # 处理退化情况：当 Ta <= 2*Tj 时，t2 可能 <= t1
        # 此时没有匀加速段，t1 和 t2 重合
        has_const_accel = (Ta > 2 * Tj + 1e-9)

        pos = 0.0
        vel = 0.0
        acc = 0.0

        if t < t1 and Tj > 1e-9:
            # 段 1：加加速段 (0 ~ Tj)
            # jerk = +j_acc
            # a(t) = j_acc * t
            # v(t) = 0.5 * j_acc * t^2
            # s(t) = (1/6) * j_acc * t^3
            acc = j_acc * t
            vel = 0.5 * j_acc * t * t
            pos = (1.0 / 6.0) * j_acc * t ** 3

        elif t < t2 and has_const_accel:
            # 段 2：匀加速段 (Tj ~ Ta-Tj)
            # jerk = 0, a = a_peak
            dt2 = t - t1
            # 段 1 结束时的状态
            v1 = 0.5 * j_acc * Tj * Tj
            s1 = (1.0 / 6.0) * j_acc * Tj ** 3

            acc = a_peak
            vel = v1 + a_peak * dt2
            pos = s1 + v1 * dt2 + 0.5 * a_peak * dt2 * dt2

        elif t < t3:
            # 段 3：减加速段 (Ta-Tj ~ Ta) 或 (Tj ~ Ta) 当无匀加速段时
            # jerk = -j_acc
            if has_const_accel:
                # 段 2 结束时的状态
                dt_const = t2 - t1  # 匀加速段时长
                v1 = 0.5 * j_acc * Tj * Tj
                s1 = (1.0 / 6.0) * j_acc * Tj ** 3
                v2 = v1 + a_peak * dt_const
                s2 = s1 + v1 * dt_const + 0.5 * a_peak * dt_const * dt_const

                dt3 = t - t2
                acc = a_peak - j_acc * dt3
                vel = v2 + a_peak * dt3 - 0.5 * j_acc * dt3 * dt3
                pos = s2 + v2 * dt3 + 0.5 * a_peak * dt3 * dt3 - (1.0 / 6.0) * j_acc * dt3 ** 3
            else:
                # 无匀加速段：段 1 直接到段 3
                # 段 1 结束时的状态
                v1 = 0.5 * j_acc * Tj * Tj
                s1 = (1.0 / 6.0) * j_acc * Tj ** 3

                dt3 = t - t1
                a_at_t1 = j_acc * Tj  # = a_peak
                acc = a_at_t1 - j_acc * dt3
                vel = v1 + a_at_t1 * dt3 - 0.5 * j_acc * dt3 * dt3
                pos = s1 + v1 * dt3 + 0.5 * a_at_t1 * dt3 * dt3 - (1.0 / 6.0) * j_acc * dt3 ** 3

        elif t < t4:
            # 段 4：匀速段 (Ta ~ Ta+Tv)
            # 加速阶段结束时的位移 = v_peak * Ta / 2（对称加速的精确结果）
            s_accel = 0.5 * v_peak * Ta
            dt4 = t - t3

            acc = 0.0
            vel = v_peak
            pos = s_accel + v_peak * dt4

        elif t < t7:
            # 段 5-7：减速阶段（与加速阶段对称）
            # 用对称性：从末尾倒推
            t_from_end = T - t  # 距离终点的时间

            # 减速阶段与加速阶段对称，用加速阶段的公式计算"倒推"的位移
            # 倒推的位移 = 从终点往回走的距离
            if t_from_end < Tj_dec and Tj_dec > 1e-9:
                # 对应段 7（减减速段），倒推等价于段 1
                acc_rev = j_dec * t_from_end
                vel_rev = 0.5 * j_dec * t_from_end * t_from_end
                pos_rev = (1.0 / 6.0) * j_dec * t_from_end ** 3
            elif t_from_end < (Td - Tj_dec) and (Td > 2 * Tj_dec + 1e-9):
                # 对应段 6（匀减速段），倒推等价于段 2
                dt_r = t_from_end - Tj_dec
                v1_r = 0.5 * j_dec * Tj_dec * Tj_dec
                s1_r = (1.0 / 6.0) * j_dec * Tj_dec ** 3
                acc_rev = a_peak
                vel_rev = v1_r + a_peak * dt_r
                pos_rev = s1_r + v1_r * dt_r + 0.5 * a_peak * dt_r * dt_r
            else:
                # 对应段 5（加减速段），倒推等价于段 3
                has_const_decel = (Td > 2 * Tj_dec + 1e-9)
                if has_const_decel:
                    dt_const_r = (Td - 2 * Tj_dec)
                    v1_r = 0.5 * j_dec * Tj_dec * Tj_dec
                    s1_r = (1.0 / 6.0) * j_dec * Tj_dec ** 3
                    v2_r = v1_r + a_peak * dt_const_r
                    s2_r = s1_r + v1_r * dt_const_r + 0.5 * a_peak * dt_const_r * dt_const_r

                    dt3_r = t_from_end - (Td - Tj_dec)
                    acc_rev = a_peak - j_dec * dt3_r
                    vel_rev = v2_r + a_peak * dt3_r - 0.5 * j_dec * dt3_r * dt3_r
                    pos_rev = s2_r + v2_r * dt3_r + 0.5 * a_peak * dt3_r * dt3_r - (1.0 / 6.0) * j_dec * dt3_r ** 3
                else:
                    v1_r = 0.5 * j_dec * Tj_dec * Tj_dec
                    s1_r = (1.0 / 6.0) * j_dec * Tj_dec ** 3
                    a_at_tj_r = j_dec * Tj_dec
                    dt3_r = t_from_end - Tj_dec
                    acc_rev = a_at_tj_r - j_dec * dt3_r
                    vel_rev = v1_r + a_at_tj_r * dt3_r - 0.5 * j_dec * dt3_r * dt3_r
                    pos_rev = s1_r + v1_r * dt3_r + 0.5 * a_at_tj_r * dt3_r * dt3_r - (1.0 / 6.0) * j_dec * dt3_r ** 3

            # 从终点倒推：位置 = 总距离 - 倒推距离，速度取正，加速度取负
            pos = abs_d - pos_rev
            vel = vel_rev       # 速度方向与运动方向一致
            acc = -acc_rev      # 减速阶段加速度为负

        else:
            # t >= T
            pos = abs_d
            vel = 0.0
            acc = 0.0

        return q_start + sign * pos, sign * vel, sign * acc
