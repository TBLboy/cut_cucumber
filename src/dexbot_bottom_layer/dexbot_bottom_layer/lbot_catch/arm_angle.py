"""
planner/arm_angle.py - 臂型角（Swivel Angle）计算与规划

几何定义：
  对于 SRS 构型的 7 轴机械臂，给定末端位姿后，
  肘部可以在一个圆弧上旋转（Swivel Circle）。
  臂型角 ψ = 肩-肘-腕平面与参考平面的夹角。

  参考平面由 肩→腕 向量 u 和参考方向 v_ref（默认重力方向）确定。
  ψ = 0 时肘部在参考方向一侧。

关键点：
  S (Shoulder) = J1-J2 交点
  E (Elbow)    = J3-J4 交点
  W (Wrist)    = J5-J6-J7 交点

作者: Bryntt
"""
import numpy as np
from typing import Optional, Callable, List, Tuple
from dataclasses import dataclass

from .config import NUM_JOINTS, ArmAngleConfig, JOINT_LIMITS_RAD
from .singularity import SingularityDetector, SingularityInfo


@dataclass
class ArmGeometry:
    """标定后的臂部几何参数"""
    shoulder_pos: np.ndarray    # 肩关节位置 [x,y,z]
    upper_arm_length: float     # 大臂长度（肩→肘）
    forearm_length: float       # 前臂长度（肘→腕）


class ArmAngleComputer:
    """几何臂型角（swivel angle）计算器

    通过 FK 差分估算肩/肘/腕三个关键点坐标，
    然后用几何方法计算 swivel angle。
    """

    def __init__(self, fk_func: Callable, config: ArmAngleConfig = None):
        """
        Args:
            fk_func: 正运动学函数 joints_rad -> [x,y,z,rx,ry,rz]
            config: 臂型角配置（含连杆参数）
        """
        self.fk = fk_func
        self.cfg = config or ArmAngleConfig()

    def compute_joint_positions(self, q: np.ndarray) -> dict:
        """计算肩/肘/腕三个关键点的笛卡尔坐标

        方法：通过 FK 差分估算中间关节点位置。
        对关节 j 施加微小扰动，FK 输出变化的旋转中心即为该关节位置。

        Args:
            q: 关节角（弧度），7维

        Returns:
            {'shoulder': [x,y,z], 'elbow': [x,y,z], 'wrist': [x,y,z]}
        """
        q = np.asarray(q, dtype=float)

        if self.cfg.CALIBRATED:
            # 使用标定参数 + 部分 FK 计算
            return self._compute_from_calibration(q)
        else:
            # 使用 FK 差分估算
            return self._estimate_from_fk(q)

    def compute_swivel_angle(self, q: np.ndarray) -> float:
        """从关节角计算几何 swivel angle ψ

        Args:
            q: 关节角（弧度），7维

        Returns:
            ψ（弧度），范围 [-π, π]
        """
        pts = self.compute_joint_positions(q)
        S = pts['shoulder']
        E = pts['elbow']
        W = pts['wrist']

        return self._swivel_from_sew(S, E, W)

    def swivel_angle_range(self, q: np.ndarray, target_pose: np.ndarray = None,
                           resolution: int = 36) -> Tuple[float, float]:
        """估算当前位姿下可行的 swivel angle 范围

        通过在零空间中扫描 J3，检查关节限位，
        返回可行的 [ψ_min, ψ_max]。

        Args:
            q: 当前关节角
            target_pose: 目标末端位姿（可选）
            resolution: 扫描分辨率

        Returns:
            (psi_min, psi_max) 弧度
        """
        q = np.asarray(q, dtype=float)
        j3_lo, j3_hi = JOINT_LIMITS_RAD[2]  # J3 限位

        # 扫描 J3 范围，计算对应的 ψ
        psi_values = []
        j3_range = np.linspace(j3_lo + 0.05, j3_hi - 0.05, resolution)

        for j3_val in j3_range:
            q_test = q.copy()
            q_test[2] = j3_val

            # 检查 FK 是否有效
            pose = self.fk(q_test)
            if pose is None:
                continue

            # 如果指定了目标位姿，检查位置误差是否可接受
            if target_pose is not None:
                pose = np.array(pose, dtype=float)
                pos_err = np.linalg.norm(pose[:3] - target_pose[:3])
                if pos_err > 0.05:  # 5cm 容差（粗略扫描）
                    continue

            psi = self.compute_swivel_angle(q_test)
            psi_values.append(psi)

        if not psi_values:
            return (-np.pi, np.pi)  # 无法确定，返回全范围

        return (min(psi_values), max(psi_values))

    def swivel_angle_gradient(self, q: np.ndarray) -> np.ndarray:
        """计算 swivel angle 对各关节角的梯度 ∂ψ/∂q

        用于零空间投影：将 ψ 误差映射到关节空间。

        Args:
            q: 关节角（弧度），7维

        Returns:
            (7,) 梯度向量
        """
        delta = 1e-4
        psi_0 = self.compute_swivel_angle(q)
        grad = np.zeros(NUM_JOINTS)

        for j in range(NUM_JOINTS):
            q_plus = q.copy()
            q_plus[j] += delta
            psi_plus = self.compute_swivel_angle(q_plus)
            grad[j] = (psi_plus - psi_0) / delta

        return grad

    # ================================================================
    # 内部方法
    # ================================================================

    def _swivel_from_sew(self, S: np.ndarray, E: np.ndarray, W: np.ndarray) -> float:
        """从 S/E/W 三点坐标计算 swivel angle

        ψ = 肩-肘-腕平面与参考平面的夹角

        参考平面由 S→W 向量和 REFERENCE_VECTOR 确定。
        """
        u = W - S  # 肩→腕向量
        u_norm = np.linalg.norm(u)
        if u_norm < 1e-6:
            return 0.0  # S 和 W 重合，无法定义
        u_hat = u / u_norm

        # 肘部相对于 S→W 轴的偏移
        SE = E - S
        # 投影到 S→W 轴上
        proj_len = np.dot(SE, u_hat)
        E_proj = S + proj_len * u_hat
        # 肘部偏移向量（垂直于 S→W 轴）
        v_elbow = E - E_proj
        v_elbow_norm = np.linalg.norm(v_elbow)
        if v_elbow_norm < 1e-6:
            return 0.0  # 肘部在 S→W 轴上（完全伸展奇异）

        v_elbow_hat = v_elbow / v_elbow_norm

        # 参考向量：将 REFERENCE_VECTOR 投影到垂直于 u 的平面上
        v_ref = self.cfg.REFERENCE_VECTOR.copy()
        v_ref = v_ref - np.dot(v_ref, u_hat) * u_hat
        v_ref_norm = np.linalg.norm(v_ref)
        if v_ref_norm < 1e-6:
            # 参考向量与 S→W 平行，用备选方向
            v_ref = np.array([1.0, 0.0, 0.0])
            v_ref = v_ref - np.dot(v_ref, u_hat) * u_hat
            v_ref_norm = np.linalg.norm(v_ref)
            if v_ref_norm < 1e-6:
                v_ref = np.array([0.0, 1.0, 0.0])
                v_ref = v_ref - np.dot(v_ref, u_hat) * u_hat
                v_ref_norm = np.linalg.norm(v_ref)
        v_ref_hat = v_ref / v_ref_norm

        # ψ = atan2(cross(v_ref, v_elbow) · u_hat, dot(v_ref, v_elbow))
        cross_val = np.dot(np.cross(v_ref_hat, v_elbow_hat), u_hat)
        dot_val = np.dot(v_ref_hat, v_elbow_hat)
        psi = np.arctan2(cross_val, dot_val)

        return float(psi)

    def _estimate_from_fk(self, q: np.ndarray) -> dict:
        """通过 FK 差分估算关节点位置

        方法：对某个关节施加微小扰动，观察末端位置变化。
        变化的旋转中心即为该关节的位置。

        对于旋转关节 j，末端位置变化 Δp 垂直于旋转轴，
        旋转中心 = 末端位置 - (Δp / |Δp|) × (|Δp| / (2 sin(δ/2))) × ...
        简化方法：用三点拟合圆弧。
        """
        delta = 0.02  # 2° 扰动（比雅可比差分大，提高精度）

        # --- 肩关节位置（J2 旋转中心）---
        shoulder = self._find_rotation_center(q, joint_idx=1, delta=delta)

        # --- 肘关节位置（J4 旋转中心）---
        elbow = self._find_rotation_center(q, joint_idx=3, delta=delta)

        # --- 腕关节位置（J6 旋转中心）---
        wrist = self._find_rotation_center(q, joint_idx=5, delta=delta)

        return {'shoulder': shoulder, 'elbow': elbow, 'wrist': wrist}

    def _find_rotation_center(self, q: np.ndarray, joint_idx: int,
                               delta: float = 0.02) -> np.ndarray:
        """通过三点拟合找到旋转关节的旋转中心

        对关节 j 施加 -δ, 0, +δ 三个角度，
        得到末端三个位置 P1, P0, P2。
        旋转中心在 P1-P0-P2 所确定的圆弧的圆心。

        Args:
            q: 基准关节角
            joint_idx: 要扰动的关节索引
            delta: 扰动量（弧度）

        Returns:
            旋转中心 [x, y, z]
        """
        q0 = q.copy()
        q1 = q.copy()
        q2 = q.copy()
        q1[joint_idx] -= delta
        q2[joint_idx] += delta

        p0 = self.fk(q0)
        p1 = self.fk(q1)
        p2 = self.fk(q2)

        if p0 is None or p1 is None or p2 is None:
            # FK 失败，返回末端位置作为近似
            if p0 is not None:
                return np.array(p0[:3], dtype=float)
            return np.zeros(3)

        P0 = np.array(p0[:3], dtype=float)
        P1 = np.array(p1[:3], dtype=float)
        P2 = np.array(p2[:3], dtype=float)

        # 三点拟合圆弧的圆心
        # 方法：圆心在 P0-P1 和 P0-P2 的中垂面的交线上
        # 简化：用向量法
        A = P1 - P0
        B = P2 - P0

        # 法向量（旋转轴方向）
        N = np.cross(A, B)
        N_norm = np.linalg.norm(N)

        if N_norm < 1e-10:
            # 三点共线（关节不影响末端位置，或扰动太小）
            return P0.copy()

        N_hat = N / N_norm

        # 圆心在包含三点的平面内
        # 用中垂线交点法
        mid_A = (P0 + P1) / 2.0
        mid_B = (P0 + P2) / 2.0

        # 中垂线方向（在平面内，垂直于对应弦）
        perp_A = np.cross(A, N_hat)
        perp_B = np.cross(B, N_hat)

        perp_A_norm = np.linalg.norm(perp_A)
        perp_B_norm = np.linalg.norm(perp_B)

        if perp_A_norm < 1e-10 or perp_B_norm < 1e-10:
            return P0.copy()

        perp_A = perp_A / perp_A_norm
        perp_B = perp_B / perp_B_norm

        # 求两条中垂线的交点：mid_A + t*perp_A = mid_B + s*perp_B
        # 用最小二乘解
        # [perp_A, -perp_B] * [t, s]^T = mid_B - mid_A
        rhs = mid_B - mid_A
        M = np.column_stack([perp_A, -perp_B])

        try:
            # 用伪逆求解
            params, _, _, _ = np.linalg.lstsq(M, rhs, rcond=None)
            center = mid_A + params[0] * perp_A
        except np.linalg.LinAlgError:
            center = P0.copy()

        return center

    def _compute_from_calibration(self, q: np.ndarray) -> dict:
        """使用标定参数计算关节点位置

        当连杆长度已知时，可以更精确地计算。
        肩关节位置固定，肘和腕通过部分 FK 计算。
        """
        shoulder = self.cfg.SHOULDER_POSITION.copy()

        # 肘关节：将 J5-J7 设为 0，FK 得到的末端位置
        # 减去前臂长度方向即为肘关节位置
        # 更好的方法：用 J1-J4 的 FK
        q_elbow = q.copy()
        q_elbow[4:] = 0.0  # J5-J7 归零
        pose_elbow = self.fk(q_elbow)
        if pose_elbow is not None:
            # 末端位置 ≈ 腕关节位置（J5-J7 归零时）
            wrist_approx = np.array(pose_elbow[:3], dtype=float)
            # 肘关节 = 沿 肩→腕 方向，距肩 upper_arm_length
            sw = wrist_approx - shoulder
            sw_norm = np.linalg.norm(sw)
            if sw_norm > 1e-6:
                # 用余弦定理计算肘关节在 S→W 轴上的投影
                L1 = self.cfg.UPPER_ARM_LENGTH
                L2 = self.cfg.FOREARM_LENGTH
                d = sw_norm
                if d > 1e-6 and L1 > 0 and L2 > 0:
                    cos_alpha = (L1**2 + d**2 - L2**2) / (2 * L1 * d)
                    cos_alpha = np.clip(cos_alpha, -1, 1)
                    proj = L1 * cos_alpha
                    # 肘部偏移量
                    sin_alpha = np.sqrt(1 - cos_alpha**2)
                    h = L1 * sin_alpha

                    # 需要知道肘部偏移方向 — 用 FK 差分
                    elbow = self._find_rotation_center(q, joint_idx=3)
                else:
                    elbow = self._find_rotation_center(q, joint_idx=3)
            else:
                elbow = shoulder.copy()
        else:
            elbow = self._find_rotation_center(q, joint_idx=3)

        # 腕关节：末端 FK 位置（近似，忽略工具偏移）
        pose_full = self.fk(q)
        if pose_full is not None:
            wrist = np.array(pose_full[:3], dtype=float)
        else:
            wrist = np.zeros(3)

        return {'shoulder': shoulder, 'elbow': elbow, 'wrist': wrist}


class ArmAnglePlanner:
    """沿笛卡尔轨迹规划连续臂型角曲线"""

    def __init__(self, arm_angle_computer: ArmAngleComputer,
                 singularity_detector: SingularityDetector = None,
                 config: ArmAngleConfig = None):
        self.computer = arm_angle_computer
        self.detector = singularity_detector
        self.cfg = config or ArmAngleConfig()

    def plan_constant(self, target_psi: float, num_points: int) -> np.ndarray:
        """恒定臂型角"""
        return np.full(num_points, target_psi)

    def plan_linear(self, psi_start: float, psi_end: float,
                    num_points: int) -> np.ndarray:
        """线性插值臂型角"""
        return np.linspace(psi_start, psi_end, num_points)

    def plan_smooth(self, psi_start: float, psi_end: float,
                    num_points: int) -> np.ndarray:
        """S 曲线平滑过渡（五次多项式）

        边界条件：ψ'(0) = ψ'(1) = 0, ψ''(0) = ψ''(1) = 0
        """
        t = np.linspace(0, 1, num_points)
        # 五次多项式：s(t) = 6t^5 - 15t^4 + 10t^3
        s = 6 * t**5 - 15 * t**4 + 10 * t**3
        return psi_start + (psi_end - psi_start) * s

    def plan_auto(self, joint_trajectory: np.ndarray,
                  cartesian_path: np.ndarray = None) -> np.ndarray:
        """自动规划臂型角曲线

        策略：
        1. 计算每个路点的当前 ψ
        2. 平滑化，消除跳变
        3. 如果有奇异检测器，避开奇异区域

        Args:
            joint_trajectory: (N, 7) 关节角矩阵
            cartesian_path: (N, 6) 笛卡尔路径（可选，用于奇异检测）

        Returns:
            (N,) 臂型角曲线
        """
        trajectory = np.atleast_2d(joint_trajectory)
        n = trajectory.shape[0]

        # 1. 计算每个路点的当前 ψ
        psi_raw = np.array([
            self.computer.compute_swivel_angle(trajectory[i])
            for i in range(n)
        ])

        # 2. 展开相位（避免 ±π 跳变）
        psi_unwrapped = np.unwrap(psi_raw)

        # 3. 平滑化（移动平均）
        if n > 5:
            kernel_size = min(5, n // 3)
            if kernel_size >= 3:
                kernel = np.ones(kernel_size) / kernel_size
                # 边界处理：用 'same' 模式
                psi_smooth = np.convolve(psi_unwrapped, kernel, mode='same')
                # 修正边界
                psi_smooth[:kernel_size//2] = psi_unwrapped[:kernel_size//2]
                psi_smooth[-(kernel_size//2):] = psi_unwrapped[-(kernel_size//2):]
            else:
                psi_smooth = psi_unwrapped.copy()
        else:
            psi_smooth = psi_unwrapped.copy()

        # 4. 如果有奇异检测器，检查并调整
        if self.detector is not None:
            psi_smooth = self._adjust_for_singularity(
                psi_smooth, trajectory, cartesian_path
            )

        # 5. 裁剪到 [PSI_MIN, PSI_MAX]
        psi_smooth = np.clip(psi_smooth, self.cfg.PSI_MIN, self.cfg.PSI_MAX)

        return psi_smooth

    def plan_avoid_singularity(
        self,
        cartesian_path: np.ndarray,
        joint_trajectory: np.ndarray,
        singularity_infos: List[SingularityInfo] = None,
    ) -> np.ndarray:
        """考虑奇异性的臂型角规划

        在奇异区域附近调整 ψ 以保持远离奇异构型。

        Args:
            cartesian_path: (N, 6) 笛卡尔路径
            joint_trajectory: (N, 7) 关节角矩阵
            singularity_infos: 预计算的奇异性信息（可选）

        Returns:
            (N,) 优化后的臂型角曲线
        """
        trajectory = np.atleast_2d(joint_trajectory)
        n = trajectory.shape[0]

        # 获取奇异性信息
        if singularity_infos is None and self.detector is not None:
            singularity_infos = self.detector.predict_along_path(trajectory)

        # 先用 auto 规划基础曲线
        psi_base = self.plan_auto(trajectory, cartesian_path)

        if singularity_infos is None:
            return psi_base

        # 在奇异区域调整 ψ
        psi_adjusted = psi_base.copy()
        for i in range(n):
            info = singularity_infos[i]
            if info.avoidable_by_psi and info.severity > 0.3:
                # 计算建议调整量
                from .singularity import SingularityAvoidance
                avoidance = SingularityAvoidance(self.detector)
                delta_psi = avoidance.suggest_arm_angle_adjustment(
                    trajectory[i], info
                )
                psi_adjusted[i] += delta_psi

        # 再次平滑化（避免调整引入的不连续）
        if n > 5:
            kernel_size = min(3, n // 3)
            if kernel_size >= 3:
                kernel = np.ones(kernel_size) / kernel_size
                psi_adjusted = np.convolve(psi_adjusted, kernel, mode='same')

        return np.clip(psi_adjusted, self.cfg.PSI_MIN, self.cfg.PSI_MAX)

    # ================================================================
    # 内部方法
    # ================================================================

    def _adjust_for_singularity(self, psi: np.ndarray,
                                 trajectory: np.ndarray,
                                 cartesian_path: np.ndarray = None) -> np.ndarray:
        """检查轨迹中的奇异点并调整 ψ"""
        n = len(psi)
        psi_out = psi.copy()

        for i in range(n):
            info = self.detector.detect(trajectory[i])
            if info.avoidable_by_psi and info.severity > 0.3:
                from .singularity import SingularityAvoidance
                avoidance = SingularityAvoidance(self.detector)
                delta = avoidance.suggest_arm_angle_adjustment(trajectory[i], info)
                psi_out[i] += delta * info.severity  # 严重程度越高调整越大

        return psi_out
