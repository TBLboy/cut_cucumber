"""
planner/trajectory_validator.py - 轨迹验证器

验证项：
- 关节限位
- 速度限制
- 加速度限制
- 关节连续性
- 奇异性检测（三类分类：肩部/肘部/腕部）
- 臂型角连续性（可选）

作者: Bryntt
"""
import numpy as np
from typing import List, Optional
from dataclasses import dataclass, field

from .config import (
    NUM_JOINTS, JOINT_LIMITS_RAD,
    MAX_JOINT_VELOCITY_DEG, MAX_JOINT_ACCEL_DEG,
    TrajectoryConfig, SingularityConfig,
)


@dataclass
class ValidationResult:
    valid: bool = True
    errors: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)

    def add_error(self, msg):
        self.valid = False
        self.errors.append(msg)

    def add_warning(self, msg):
        self.warnings.append(msg)

    def summary(self):
        status = "PASS" if self.valid else "FAIL"
        lines = [f"Validation: {status}"]
        for e in self.errors:
            lines.append(f"  ERROR: {e}")
        for w in self.warnings:
            lines.append(f"  WARN:  {w}")
        return chr(10).join(lines)


class TrajectoryValidator:
    def __init__(self, config=None, ik_solver=None, singularity_detector=None,
                 arm_angle_computer=None):
        self.config = config or TrajectoryConfig()
        self.ik_solver = ik_solver
        self.singularity_detector = singularity_detector
        self.arm_angle_computer = arm_angle_computer
        self.joint_limits = JOINT_LIMITS_RAD
        self.max_vel_rad = np.radians(MAX_JOINT_VELOCITY_DEG)
        self.max_accel_rad = np.radians(MAX_JOINT_ACCEL_DEG)

    def validate(self, trajectory, check_singularity=False, check_arm_angle=False):
        result = ValidationResult()
        if trajectory.num_points < 2:
            result.add_error(f"trajectory has only {trajectory.num_points} points")
            return result
        joints = trajectory.joint_matrix
        times = trajectory.time_vector
        self._check_joint_limits(joints, result)
        self._check_velocity_limits(joints, times, result)
        self._check_acceleration_limits(joints, times, result)
        self._check_continuity(joints, result)
        if check_singularity:
            self._check_singularity(joints, result)
        if check_arm_angle and self.arm_angle_computer is not None:
            self._check_arm_angle_continuity(joints, result)
        return result

    def _check_joint_limits(self, joints, result):
        # 起始点容差: 机器人可能已经略微超限（如 120.5° vs 120° limit），
        # 前几个点允许更大容差（~2°），只要轨迹在收敛回合法范围
        start_tol = np.radians(2.0)   # 起始点额外容差
        n_grace = min(10, joints.shape[0] // 4)  # 前 N 个点享受额外容差
        for i in range(joints.shape[0]):
            tol = start_tol if i < n_grace else 1e-6
            for j in range(NUM_JOINTS):
                lo, hi = self.joint_limits[j]
                val_deg = np.degrees(joints[i, j])
                if joints[i, j] < lo - tol:
                    result.add_error(f"pt {i} J{j+1}={val_deg:.1f}d < {np.degrees(lo):.1f}d")
                if joints[i, j] > hi + tol:
                    result.add_error(f"pt {i} J{j+1}={val_deg:.1f}d > {np.degrees(hi):.1f}d")

    def _check_velocity_limits(self, joints, times, result):
        if len(times) < 2:
            return
        for i in range(1, len(times)):
            dt = times[i] - times[i - 1]
            if dt < 1e-9:
                result.add_warning(f"pts {i-1}->{i} zero dt")
                continue
            vel = np.abs(joints[i] - joints[i - 1]) / dt
            for j in range(NUM_JOINTS):
                v_deg = np.degrees(vel[j])
                lim = MAX_JOINT_VELOCITY_DEG[j]
                if vel[j] > self.max_vel_rad[j] * 1.1:
                    result.add_error(f"pt {i} J{j+1} vel={v_deg:.1f}d/s > {lim}d/s")
                elif vel[j] > self.max_vel_rad[j] * 0.9:
                    result.add_warning(f"pt {i} J{j+1} vel={v_deg:.1f}d/s near {lim}d/s")

    def _check_acceleration_limits(self, joints, times, result):
        if len(times) < 3:
            return
        for i in range(1, len(times) - 1):
            dt1 = times[i] - times[i - 1]
            dt2 = times[i + 1] - times[i]
            if dt1 < 1e-9 or dt2 < 1e-9:
                continue
            v1 = (joints[i] - joints[i - 1]) / dt1
            v2 = (joints[i + 1] - joints[i]) / dt2
            accel = np.abs(v2 - v1) / ((dt1 + dt2) / 2.0)
            for j in range(NUM_JOINTS):
                if accel[j] > self.max_accel_rad[j] * 1.1:
                    a_deg = np.degrees(accel[j])
                    lim = MAX_JOINT_ACCEL_DEG[j]
                    result.add_error(f"pt {i} J{j+1} accel={a_deg:.1f}d/s2 > {lim}d/s2")

    def _check_continuity(self, joints, result):
        threshold = np.radians(self.config.JOINT_CONTINUITY_THRESHOLD_DEG)
        for i in range(1, joints.shape[0]):
            delta = np.abs(joints[i] - joints[i - 1])
            for j in range(NUM_JOINTS):
                if delta[j] > threshold:
                    d_deg = np.degrees(delta[j])
                    t_deg = self.config.JOINT_CONTINUITY_THRESHOLD_DEG
                    result.add_error(f"discontinuity pt {i} J{j+1} jump={d_deg:.1f}d thr={t_deg}d")

    def _check_singularity(self, joints, result):
        """增强型奇异性检查 — 支持三类分类"""
        if self.singularity_detector is not None:
            # 先计算整条轨迹的奇异信息，便于做“起点奇异宽限”判断
            infos = [self.singularity_detector.detect(joints[i])
                     for i in range(joints.shape[0])]

            # 起点奇异宽限：
            # 如果轨迹一开始处于 critical，但在较短段内脱离 critical，
            # 且严重度有明显下降，则将起始这段 critical 降级为 warning。
            startup_grace = False
            startup_critical_end = 0
            if infos and infos[0].is_critical:
                while (
                    startup_critical_end < len(infos)
                    and infos[startup_critical_end].is_critical
                ):
                    startup_critical_end += 1

                if startup_critical_end > 0:
                    grace_limit = min(
                        SingularityConfig.STARTUP_CRITICAL_GRACE_POINTS,
                        max(10, len(infos) // 3),
                    )
                    end_idx = min(startup_critical_end, len(infos) - 1)
                    severity_drop = infos[0].severity - infos[end_idx].severity
                    if (
                        startup_critical_end <= grace_limit
                        and severity_drop >=
                        SingularityConfig.STARTUP_CRITICAL_MIN_SEVERITY_DROP
                    ):
                        startup_grace = True

            for i, info in enumerate(infos):
                if info.is_critical:
                    if startup_grace and i < startup_critical_end:
                        result.add_warning(
                            f"pt {i} 启动宽限奇异 type={info.type.value} "
                            f"severity={info.severity:.2f} cond={info.condition_number:.1f}"
                        )
                    else:
                        result.add_error(
                            f"pt {i} 严重奇异 type={info.type.value} "
                            f"severity={info.severity:.2f} cond={info.condition_number:.1f}"
                        )
                elif info.is_warning:
                    result.add_warning(
                        f"pt {i} 接近奇异 type={info.type.value} "
                        f"severity={info.severity:.2f} cond={info.condition_number:.1f}"
                        f"{' (可通过调整臂型角规避)' if info.avoidable_by_psi else ''}"
                    )
        elif self.ik_solver is not None:
            # 回退到旧的条件数检查
            for i in range(joints.shape[0]):
                is_singular, cond = self.ik_solver.check_singularity(joints[i])
                if is_singular:
                    result.add_warning(f"pt {i} near singularity cond={cond:.1f}")

    def _check_arm_angle_continuity(self, joints, result):
        """检查臂型角连续性"""
        if self.arm_angle_computer is None:
            return

        psi_values = []
        for i in range(joints.shape[0]):
            psi = self.arm_angle_computer.compute_swivel_angle(joints[i])
            psi_values.append(psi)

        psi_arr = np.array(psi_values)
        # 检查相邻路点的 ψ 跳变
        threshold = np.radians(30.0)  # 30° 跳变阈值
        for i in range(1, len(psi_arr)):
            delta = abs(psi_arr[i] - psi_arr[i - 1])
            # 处理 ±π 边界
            delta = min(delta, 2 * np.pi - delta)
            if delta > threshold:
                result.add_warning(
                    f"pt {i} 臂型角跳变 Δψ={np.degrees(delta):.1f}° "
                    f"(ψ={np.degrees(psi_arr[i]):.1f}°)"
                )
