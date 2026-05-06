"""
planner/weighted_ik.py - 加权阻尼最小二乘 IK 求解器

核心特性：
- 基于 FK 数值差分计算雅可比矩阵（不需要 DH 参数）
- 加权阻尼最小二乘法求解（Weighted Damped Least Squares）
- 三种权重模式：位置优先 / 姿态优先 / 均衡
- 关节限位约束 + 奇异点检测 + 解连续性保证
- 几何臂型角（swivel angle）约束（通过零空间投影）
- 三类奇异性感知阻尼（肩部/肘部/腕部）

作者: Bryntt
"""
import numpy as np
import time
from typing import Optional, Tuple, List, Callable

from .config import (
    NUM_JOINTS, JOINT_LIMITS_RAD, IK_WEIGHTS,
    IKWeightMode, IKConfig, NullSpaceConfig, ARM_ANGLE_JOINT,
    ArmAngleConfig, SingularityConfig,
)
from .math_utils import (
    euler_to_quat, quat_to_euler, quat_multiply, quat_conjugate,
    quat_to_axis_angle, normalize_joints, normalize_angle,
    pose_error_6d, orientation_error_axis_angle,
)


class WeightedIK:
    """
    加权阻尼最小二乘 IK 求解器

    使用 LBot API 的 forward_kinematics 做数值差分计算雅可比矩阵，
    然后用加权阻尼最小二乘法迭代求解逆运动学。

    Usage:
        ik = WeightedIK(fk_func)
        result = ik.solve(target_pose, seed_joints, mode='position')
    """

    def __init__(self, fk_func: Callable, null_space_config: NullSpaceConfig = None):
        """
        Args:
            fk_func: 正运动学函数
                签名: fk_func(joints_rad) -> [x, y, z, rx, ry, rz] 或 None
                joints_rad: 7个关节角（弧度）
                返回: 6维位姿（米/弧度），失败返回 None
            null_space_config: 零空间优化配置（None 则使用默认配置）
        """
        self.fk = fk_func
        self.config = IKConfig()
        self.ns_config = null_space_config or NullSpaceConfig()

        # 零空间策略（可运行时切换）
        self.arm_angle_strategy = NullSpaceConfig.Strategy.ELBOW_DOWN
        # 实例级臂型角目标，避免修改类变量污染其他实例
        self._arm_angle_target = None

        # 臂型角计算器和奇异性检测器（延迟初始化）
        self._arm_angle_computer = None
        self._singularity_detector = None
        self._singularity_avoidance = None

        # swivel_angle_gradient 缓存（相邻迭代关节角变化 < 0.5° 时复用）
        self._cached_psi_grad = None
        self._cached_psi_grad_q = None

        # 统计信息
        self._last_iterations = 0
        self._last_pos_error = 0.0
        self._last_ori_error = 0.0
        self._last_condition_number = 0.0
        self._last_solve_time = 0.0
        self._last_singularity_info = None

    # ================================================================
    # 公开接口
    # ================================================================

    def solve(
        self,
        target_pose: np.ndarray,
        seed_joints: np.ndarray,
        mode: str = IKWeightMode.BALANCED,
        custom_weights: Optional[np.ndarray] = None,
        max_iter: Optional[int] = None,
        pos_tolerance: Optional[float] = None,
        ori_tolerance: Optional[float] = None,
        target_psi: Optional[float] = None,
    ) -> Optional[np.ndarray]:
        """
        求解逆运动学

        Args:
            target_pose: 目标位姿 [x, y, z, rx, ry, rz]（米/弧度）
            seed_joints: 初始关节角（弧度），7维
            mode: 权重模式 ('position' / 'orientation' / 'balanced')
            custom_weights: 自定义关节权重（7维），覆盖 mode 设置
            max_iter: 最大迭代次数（覆盖默认值）
            pos_tolerance: 位置收敛阈值（覆盖默认值）
            ori_tolerance: 姿态收敛阈值（覆盖默认值）
            target_psi: 目标臂型角 ψ（弧度），None 则使用原有零空间策略

        Returns:
            关节角（弧度），7维。失败返回 None。
        """
        t0 = time.time()

        target = np.array(target_pose, dtype=float)
        q = np.array(seed_joints, dtype=float)

        # 选择权重
        if custom_weights is not None:
            weights = np.array(custom_weights, dtype=float)
        else:
            weights = IK_WEIGHTS[mode].copy()

        # 奇异性感知权重调整
        sing_info = self._detect_singularity(q)
        if sing_info is not None and sing_info.severity > 0.3:
            weights = self._get_singularity_avoidance().weight_adjustment(
                weights, sing_info
            )

        # 权重矩阵 W = diag(w)，W_inv = diag(1/w)
        W_inv = np.diag(1.0 / weights)

        max_it = max_iter or self.config.MAX_ITERATIONS
        pos_tol = pos_tolerance or self.config.POSITION_TOLERANCE
        # ori_tolerance 支持标量或 (rx_tol, ry_tol, rz_tol) 分轴容差
        if ori_tolerance is not None and hasattr(ori_tolerance, '__len__') and len(ori_tolerance) == 3:
            ori_tol_vec = np.array(ori_tolerance, dtype=float)  # 分轴容差
            ori_tol = None  # 标记使用分轴模式
        else:
            ori_tol = ori_tolerance or self.config.ORIENTATION_TOLERANCE
            ori_tol_vec = None

        # 初始化误差，防止 max_it=0 时 _record_stats 引用未定义变量
        pos_err = float('inf')
        ori_err = float('inf')

        for iteration in range(max_it):
            # 1. FK 计算当前位姿
            current_pose = self.fk(q)
            if current_pose is None:
                self._record_stats(iteration, float('inf'), float('inf'), 0, t0)
                return None

            current_pose = np.array(current_pose, dtype=float)

            # 2. 计算 6 维位姿误差
            error = pose_error_6d(current_pose, target)
            pos_err = np.linalg.norm(error[:3])
            ori_err = np.linalg.norm(error[3:])

            # 3. 收敛检查（支持分轴姿态容差）
            if ori_tol_vec is not None:
                ori_ok = np.all(np.abs(error[3:]) < ori_tol_vec)
            else:
                ori_ok = ori_err < ori_tol
            if pos_err < pos_tol and ori_ok:
                self._record_stats(iteration + 1, pos_err, ori_err, 0, t0)
                return q

            # 4. 计算雅可比矩阵
            J = self._compute_jacobian(q, current_pose)
            if J is None:
                self._record_stats(iteration, pos_err, ori_err, 0, t0)
                return None

            # 5. 奇异性感知自适应阻尼
            sing_info = self._detect_singularity(q)
            if sing_info is not None and sing_info.severity > 0.1:
                damping = self._get_singularity_avoidance().adaptive_damping(
                    J, sing_info, self.config.DAMPING_LAMBDA
                )
                self._last_singularity_info = sing_info
            else:
                damping = self._adaptive_damping(J)

            # 6. 加权阻尼最小二乘求解
            # Δq = W⁻¹ · J^T · (J · W⁻¹ · J^T + λI)⁻¹ · Δx
            JW = J @ W_inv
            A = JW @ J.T + damping * np.eye(6)
            try:
                b = np.linalg.solve(A, error)
            except np.linalg.LinAlgError:
                # 矩阵奇异，增大阻尼重试
                A = JW @ J.T + self.config.DAMPING_LAMBDA_HIGH * np.eye(6)
                try:
                    b = np.linalg.solve(A, error)
                except np.linalg.LinAlgError:
                    self._record_stats(iteration, pos_err, ori_err, 0, t0)
                    return None

            dq = W_inv @ J.T @ b

            # 6.5 零空间优化（臂型角控制）
            if NullSpaceConfig.ENABLED:
                dq_null = self._compute_null_space_gradient(
                    J, W_inv, q, damping, target_psi=target_psi
                )
                dq = dq + dq_null

            # 7. 限制单步关节变化
            dq = self._clamp_joint_step(dq)

            # 8. 更新关节角
            q = q + dq

            # 9. 关节限位裁剪
            q = self._clamp_to_joint_limits(q)

        # 未收敛 - 检查是否足够接近
        final_pose = self.fk(q)
        if final_pose is not None:
            final_pose = np.array(final_pose, dtype=float)
            error = pose_error_6d(final_pose, target)
            pos_err = np.linalg.norm(error[:3])
            ori_err = np.linalg.norm(error[3:])

            # 放宽阈值：位置 < 5mm 且姿态 < 3° 也算成功
            if pos_err < 0.005 and ori_err < np.radians(3.0):
                self._record_stats(max_it, pos_err, ori_err, 0, t0)
                return q

        self._record_stats(max_it, pos_err, ori_err, 0, t0)
        return None

    def solve_fast(
        self,
        target_pose: np.ndarray,
        seed_joints: np.ndarray,
        max_iter: int = 30,
        pos_tolerance: float = 0.01,
        ori_tolerance: float = 0.017,
    ) -> Optional[np.ndarray]:
        """快速 IK 求解（搜索专用，牺牲精度换速度）

        与 solve() 的区别：
          - 前向差分雅可比（7 次 FK/迭代 vs 14 次中心差分）→ 2× 快
          - 固定阻尼（跳过 SVD 自适应）
          - 无零空间优化（跳过臂角控制）
          - 无奇异性检测
          - 无统计记录
        """
        target = np.asarray(target_pose, dtype=float)
        q = np.asarray(seed_joints, dtype=float).copy()

        delta = self.config.FINITE_DIFF_DELTA
        damping = self.config.DAMPING_LAMBDA
        weights = IK_WEIGHTS[IKWeightMode.BALANCED]
        W_inv = np.diag(1.0 / weights)
        max_step = self.config.MAX_JOINT_STEP
        _jl = np.array(JOINT_LIMITS_RAD)
        j_limits_lo = _jl[:, 0] + self.config.JOINT_LIMIT_MARGIN
        j_limits_hi = _jl[:, 1] - self.config.JOINT_LIMIT_MARGIN

        # 支持分轴姿态容差
        if hasattr(ori_tolerance, '__len__') and len(ori_tolerance) == 3:
            ori_tol_vec = np.asarray(ori_tolerance, dtype=float)
            ori_tol_scalar = None
        else:
            ori_tol_scalar = float(ori_tolerance)
            ori_tol_vec = None

        for _ in range(max_iter):
            # FK 当前位姿
            cur = self.fk(q)
            if cur is None:
                return None
            cur = np.asarray(cur, dtype=float)

            # 6D 误差
            error = pose_error_6d(cur, target)
            pos_err = np.linalg.norm(error[:3])
            ori_err = np.linalg.norm(error[3:])

            # 收敛检查
            if ori_tol_vec is not None:
                ori_ok = np.all(np.abs(error[3:]) < ori_tol_vec)
            else:
                ori_ok = ori_err < ori_tol_scalar
            if pos_err < pos_tolerance and ori_ok:
                return q

            # 前向差分雅可比（7 次 FK，比中心差分 14 次快一倍）
            J = np.empty((6, NUM_JOINTS))
            for j in range(NUM_JOINTS):
                q_fwd = q.copy()
                q_fwd[j] += delta
                p_fwd = self.fk(q_fwd)
                if p_fwd is None:
                    return None
                p_fwd = np.asarray(p_fwd, dtype=float)
                J[:3, j] = (p_fwd[:3] - cur[:3]) / delta
                ori_diff = orientation_error_axis_angle(cur[3:], p_fwd[3:])
                J[3:, j] = ori_diff / delta

            # 加权阻尼最小二乘（固定阻尼，跳过 SVD）
            JW = J @ W_inv
            A = JW @ J.T + damping * np.eye(6)
            try:
                b = np.linalg.solve(A, error)
            except np.linalg.LinAlgError:
                return None

            dq = W_inv @ J.T @ b
            # 限幅
            np.clip(dq, -max_step, max_step, out=dq)
            q += dq
            np.clip(q, j_limits_lo, j_limits_hi, out=q)

        # 未收敛 — 宽松检查
        final = self.fk(q)
        if final is not None:
            final = np.asarray(final, dtype=float)
            err = pose_error_6d(final, target)
            if np.linalg.norm(err[:3]) < 0.005 and np.linalg.norm(err[3:]) < np.radians(3.0):
                return q
        return None

    def solve_position_only(
        self,
        target_position: np.ndarray,
        seed_joints: np.ndarray,
        mode: str = IKWeightMode.POSITION,
        custom_weights: Optional[np.ndarray] = None,
        pos_tolerance: Optional[float] = None,
    ) -> Optional[np.ndarray]:
        """
        仅求解位置（姿态自由）

        用于解耦运动的位置阶段。只约束末端位置，姿态不约束。

        Args:
            target_position: [x, y, z]（米）
            seed_joints: 初始关节角（弧度）
            mode: 权重模式
            pos_tolerance: 位置收敛阈值

        Returns:
            关节角（弧度），失败返回 None
        """
        t0 = time.time()

        target_pos = np.array(target_position[:3], dtype=float)
        q = np.array(seed_joints, dtype=float)

        if custom_weights is not None:
            weights = np.array(custom_weights, dtype=float)
        else:
            weights = IK_WEIGHTS[mode].copy()

        W_inv = np.diag(1.0 / weights)
        pos_tol = pos_tolerance or self.config.POSITION_TOLERANCE

        for iteration in range(self.config.MAX_ITERATIONS):
            current_pose = self.fk(q)
            if current_pose is None:
                return None

            current_pose = np.array(current_pose, dtype=float)

            # 只计算位置误差（3维）
            pos_error = target_pos - current_pose[:3]
            pos_err = np.linalg.norm(pos_error)

            if pos_err < pos_tol:
                self._record_stats(iteration + 1, pos_err, 0, 0, t0)
                return q

            # 只用雅可比的位置部分（前3行）
            J_full = self._compute_jacobian(q, current_pose)
            if J_full is None:
                return None

            J_pos = J_full[:3, :]  # 3x7

            damping = self._adaptive_damping(J_pos)

            JW = J_pos @ W_inv
            A = JW @ J_pos.T + damping * np.eye(3)
            try:
                b = np.linalg.solve(A, pos_error)
            except np.linalg.LinAlgError:
                return None

            dq = W_inv @ J_pos.T @ b
            dq = self._clamp_joint_step(dq)
            q = q + dq
            q = self._clamp_to_joint_limits(q)

        # 检查最终精度 — 放宽到 5mm
        final_pose = self.fk(q)
        if final_pose is not None:
            pos_err = np.linalg.norm(np.array(final_pose[:3]) - target_pos)
            if pos_err < 0.005:  # 5mm
                self._record_stats(self.config.MAX_ITERATIONS, pos_err, 0, 0, t0)
                return q

        return None

    def solve_orientation_only(
        self,
        target_euler: np.ndarray,
        seed_joints: np.ndarray,
        mode: str = IKWeightMode.ORIENTATION,
        custom_weights: Optional[np.ndarray] = None,
        ori_tolerance: Optional[float] = None,
        max_position_drift: float = 0.005,
    ) -> Optional[np.ndarray]:
        """
        仅求解姿态（位置自由，但限制漂移）

        用于解耦运动的姿态阶段。主要约束末端姿态，
        位置允许小范围漂移（默认 5mm）。

        Args:
            target_euler: [rx, ry, rz]（弧度）
            seed_joints: 初始关节角（弧度）
            mode: 权重模式
            ori_tolerance: 姿态收敛阈值
            max_position_drift: 允许的最大位置漂移（米）

        Returns:
            关节角（弧度），失败返回 None
        """
        t0 = time.time()

        target_ori = np.array(target_euler[:3], dtype=float)
        q = np.array(seed_joints, dtype=float)

        # 记录初始位置
        init_pose = self.fk(q)
        if init_pose is None:
            return None
        init_position = np.array(init_pose[:3], dtype=float)

        if custom_weights is not None:
            weights = np.array(custom_weights, dtype=float)
        else:
            weights = IK_WEIGHTS[mode].copy()

        W_inv = np.diag(1.0 / weights)
        ori_tol = ori_tolerance or self.config.ORIENTATION_TOLERANCE

        for iteration in range(self.config.MAX_ITERATIONS):
            current_pose = self.fk(q)
            if current_pose is None:
                return None

            current_pose = np.array(current_pose, dtype=float)

            # 检查位置漂移
            pos_drift = np.linalg.norm(current_pose[:3] - init_position)
            if pos_drift > max_position_drift:
                # 位置漂移过大，切换到全约束模式
                target_full = np.concatenate([init_position, target_ori])
                return self.solve(target_full, q, IKWeightMode.BALANCED)

            # 只计算姿态误差（3维轴角）
            from .math_utils import orientation_error_axis_angle
            ori_error = orientation_error_axis_angle(current_pose[3:], target_ori)
            ori_err = np.linalg.norm(ori_error)

            if ori_err < ori_tol:
                self._record_stats(iteration + 1, pos_drift, ori_err, 0, t0)
                return q

            # 只用雅可比的姿态部分（后3行）
            J_full = self._compute_jacobian(q, current_pose)
            if J_full is None:
                return None

            J_ori = J_full[3:, :]  # 3x7

            damping = self._adaptive_damping(J_ori)

            JW = J_ori @ W_inv
            A = JW @ J_ori.T + damping * np.eye(3)
            try:
                b = np.linalg.solve(A, ori_error)
            except np.linalg.LinAlgError:
                return None

            dq = W_inv @ J_ori.T @ b
            dq = self._clamp_joint_step(dq)
            q = q + dq
            q = self._clamp_to_joint_limits(q)

        return None

    # ================================================================
    # 雅可比矩阵计算
    # ================================================================

    def _compute_jacobian(
        self, q: np.ndarray, current_pose: Optional[np.ndarray] = None
    ) -> Optional[np.ndarray]:
        """
        数值差分计算 6x7 雅可比矩阵

        J[i, j] = ∂x_i / ∂q_j

        使用中心差分：J[:, j] = (FK(q+δ) - FK(q-δ)) / (2δ)

        Args:
            q: 当前关节角（弧度）
            current_pose: 当前位姿（可选，避免重复计算 FK）

        Returns:
            6x7 雅可比矩阵，失败返回 None
        """
        delta = self.config.FINITE_DIFF_DELTA
        J = np.zeros((6, NUM_JOINTS))

        for j in range(NUM_JOINTS):
            q_plus = q.copy()
            q_minus = q.copy()
            q_plus[j] += delta
            q_minus[j] -= delta

            pose_plus = self.fk(q_plus)
            pose_minus = self.fk(q_minus)

            if pose_plus is None or pose_minus is None:
                return None

            pose_plus = np.array(pose_plus, dtype=float)
            pose_minus = np.array(pose_minus, dtype=float)

            # 位置部分：直接差分
            J[:3, j] = (pose_plus[:3] - pose_minus[:3]) / (2 * delta)

            # 姿态部分：用轴角误差差分（避免欧拉角不连续）
            from .math_utils import orientation_error_axis_angle
            # 计算 pose_plus 相对于 pose_minus 的姿态变化
            ori_diff = orientation_error_axis_angle(pose_minus[3:], pose_plus[3:])
            J[3:, j] = ori_diff / (2 * delta)

        return J

    def compute_jacobian(self, q: np.ndarray) -> Optional[np.ndarray]:
        """公开接口：计算雅可比矩阵"""
        return self._compute_jacobian(q)

    # ================================================================
    # 奇异点检测
    # ================================================================

    def check_singularity(self, q: np.ndarray) -> Tuple[bool, float]:
        """
        检测当前构型是否接近奇异点

        Args:
            q: 关节角（弧度）

        Returns:
            (is_singular, condition_number)
            is_singular: True 表示接近奇异点
            condition_number: 雅可比条件数（越大越接近奇异）
        """
        J = self._compute_jacobian(q)
        if J is None:
            return True, float('inf')

        try:
            sv = np.linalg.svd(J, compute_uv=False)
            min_sv = sv[-1]
            max_sv = sv[0]

            if min_sv < 1e-10:
                return True, float('inf')

            cond = max_sv / min_sv
            is_singular = min_sv < self.config.SINGULARITY_THRESHOLD
            self._last_condition_number = cond
            return is_singular, cond
        except np.linalg.LinAlgError:
            return True, float('inf')

    def get_manipulability(self, q: np.ndarray) -> float:
        """
        计算可操作度（Yoshikawa manipulability）

        w = sqrt(det(J * J^T))

        值越大，离奇异点越远，运动能力越强。
        """
        J = self._compute_jacobian(q)
        if J is None:
            return 0.0

        try:
            return np.sqrt(max(0, np.linalg.det(J @ J.T)))
        except np.linalg.LinAlgError:
            return 0.0

    # ================================================================
    # 内部工具
    # ================================================================

    def _adaptive_damping(self, J: np.ndarray) -> float:
        """根据雅可比条件数自适应调整阻尼因子"""
        try:
            sv = np.linalg.svd(J, compute_uv=False)
            min_sv = sv[-1]
            max_sv = sv[0]

            if min_sv < 1e-10:
                return self.config.DAMPING_LAMBDA_HIGH

            cond = max_sv / min_sv
            self._last_condition_number = cond

            if cond > self.config.CONDITION_NUMBER_THRESHOLD:
                # 接近奇异，增大阻尼
                ratio = min(cond / self.config.CONDITION_NUMBER_THRESHOLD, 10.0)
                return self.config.DAMPING_LAMBDA * ratio
            else:
                return self.config.DAMPING_LAMBDA
        except np.linalg.LinAlgError:
            return self.config.DAMPING_LAMBDA_HIGH

    def _compute_null_space_gradient(
        self, J: np.ndarray, W_inv: np.ndarray, q: np.ndarray, damping: float,
        target_psi: Optional[float] = None,
    ) -> np.ndarray:
        """
        计算零空间梯度（臂型角控制）

        两种模式：
        1. target_psi 指定时：用几何 swivel angle 梯度驱动
        2. target_psi 为 None：使用原有 J3 近似策略

        零空间投影：dq_null = (I - J⁺J) · q_gradient

        Args:
            J: 6x7 雅可比矩阵
            W_inv: 7x7 权重逆矩阵
            q: 当前关节角
            damping: 阻尼因子
            target_psi: 目标 swivel angle（弧度），None 使用 J3 策略

        Returns:
            7维零空间关节增量
        """
        gain = self.ns_config.NULL_SPACE_GAIN

        # 计算零空间目标梯度
        q_gradient = np.zeros(NUM_JOINTS)

        if target_psi is not None:
            # 模式 1：几何 swivel angle 控制
            computer = self._get_arm_angle_computer()
            if computer is not None:
                current_psi = computer.compute_swivel_angle(q)
                psi_error = target_psi - current_psi
                # 缓存 swivel_angle_gradient：关节角变化 > 0.5° 才重算（省 7 次 FK）
                if (self._cached_psi_grad_q is None or
                        np.max(np.abs(np.degrees(q - self._cached_psi_grad_q))) > 0.5):
                    self._cached_psi_grad = computer.swivel_angle_gradient(q)
                    self._cached_psi_grad_q = q.copy()
                psi_grad = self._cached_psi_grad
                psi_grad_norm = np.linalg.norm(psi_grad)
                if psi_grad_norm > 1e-6:
                    q_gradient = gain * psi_error * psi_grad / psi_grad_norm
            else:
                # 计算器不可用，回退到 J3 近似
                q_gradient[ARM_ANGLE_JOINT] = gain * (target_psi - q[ARM_ANGLE_JOINT])
        elif self.arm_angle_strategy == NullSpaceConfig.Strategy.MINIMIZE_MOTION:
            # 最小化 J3 变化：梯度为零（不主动动 J3）
            return np.zeros(NUM_JOINTS)
        elif self.arm_angle_strategy in NullSpaceConfig.STRATEGY_TARGETS:
            # 优先使用实例级目标角度（set_arm_angle_target 设置的值）
            if self._arm_angle_target is not None:
                target_angle = self._arm_angle_target
            else:
                target_angle = NullSpaceConfig.STRATEGY_TARGETS[self.arm_angle_strategy]
            q_gradient[ARM_ANGLE_JOINT] = gain * (target_angle - q[ARM_ANGLE_JOINT])
        else:
            # 默认：趋向自然位置
            q_gradient[ARM_ANGLE_JOINT] = gain * (
                NullSpaceConfig.ARM_ANGLE_REST - q[ARM_ANGLE_JOINT]
            )

        # 计算加权伪逆: J⁺ = W⁻¹·J^T·(J·W⁻¹·J^T + λI)⁻¹
        JW = J @ W_inv
        A = JW @ J.T + damping * np.eye(6)
        try:
            A_inv = np.linalg.inv(A)
        except np.linalg.LinAlgError:
            return np.zeros(NUM_JOINTS)

        J_pinv = W_inv @ J.T @ A_inv

        # 零空间投影: N = I - J⁺·J
        N = np.eye(NUM_JOINTS) - J_pinv @ J
        dq_null = N @ q_gradient

        return dq_null

    def set_arm_angle_strategy(self, strategy: str):
        """
        设置 J3 臂角控制策略

        Args:
            strategy: 'rest' / 'elbow_up' / 'elbow_down' / 'minimize_motion'
        """
        self.arm_angle_strategy = strategy

    def set_arm_angle_target(self, target_rad: float):
        """
        直接设置 J3 臂角目标值

        Args:
            target_rad: J3 目标角度（弧度）
        """
        # 存到实例变量，不污染类变量
        self._arm_angle_target = target_rad
        self.arm_angle_strategy = NullSpaceConfig.Strategy.REST

    def _clamp_joint_step(self, dq: np.ndarray) -> np.ndarray:
        """限制单步关节变化量"""
        max_step = self.config.MAX_JOINT_STEP
        scale = np.max(np.abs(dq)) / max_step
        if scale > 1.0:
            dq = dq / scale
        return dq

    def _clamp_to_joint_limits(self, q: np.ndarray) -> np.ndarray:
        """裁剪关节角到限位范围内（带安全裕度）"""
        margin = self.config.JOINT_LIMIT_MARGIN
        for i in range(NUM_JOINTS):
            lo, hi = JOINT_LIMITS_RAD[i]
            q[i] = np.clip(q[i], lo + margin, hi - margin)
        return q

    def _record_stats(self, iterations, pos_err, ori_err, cond, t0):
        """记录求解统计信息"""
        self._last_iterations = iterations
        self._last_pos_error = pos_err
        self._last_ori_error = ori_err
        self._last_solve_time = time.time() - t0

    # ================================================================
    # 臂型角 & 奇异性 — 延迟初始化
    # ================================================================

    def _get_arm_angle_computer(self):
        """延迟初始化臂型角计算器"""
        if self._arm_angle_computer is None:
            try:
                from .arm_angle import ArmAngleComputer
                self._arm_angle_computer = ArmAngleComputer(self.fk)
            except Exception:
                return None
        return self._arm_angle_computer

    def _get_singularity_detector(self):
        """延迟初始化奇异性检测器"""
        if self._singularity_detector is None:
            try:
                from .singularity import SingularityDetector
                self._singularity_detector = SingularityDetector(self.fk)
            except Exception:
                return None
        return self._singularity_detector

    def _get_singularity_avoidance(self):
        """延迟初始化奇异规避策略"""
        if self._singularity_avoidance is None:
            detector = self._get_singularity_detector()
            if detector is not None:
                try:
                    from .singularity import SingularityAvoidance
                    self._singularity_avoidance = SingularityAvoidance(detector)
                except Exception:
                    return None
        return self._singularity_avoidance

    def _detect_singularity(self, q: np.ndarray):
        """检测奇异性（如果检测器可用）"""
        detector = self._get_singularity_detector()
        if detector is None:
            return None
        try:
            return detector.detect(q)
        except Exception:
            return None

    # ================================================================
    # 诊断信息
    # =========================================================

    @property
    def stats(self) -> dict:
        """获取上次求解的统计信息"""
        result = {
            'iterations': self._last_iterations,
            'position_error_mm': self._last_pos_error * 1000,
            'orientation_error_deg': np.degrees(self._last_ori_error),
            'condition_number': self._last_condition_number,
            'solve_time_ms': self._last_solve_time * 1000,
        }
        if self._last_singularity_info is not None:
            result['singularity_type'] = self._last_singularity_info.type.value
            result['singularity_severity'] = self._last_singularity_info.severity
        return result

    def print_stats(self):
        """打印上次求解的统计信息"""
        s = self.stats
        sing_str = ""
        if 'singularity_type' in s and s['singularity_type'] != 'none':
            sing_str = f", 奇异: {s['singularity_type']}({s['singularity_severity']:.2f})"
        print(f"[WeightedIK] 迭代: {s['iterations']}, "
              f"位置误差: {s['position_error_mm']:.2f}mm, "
              f"姿态误差: {s['orientation_error_deg']:.3f}°, "
              f"条件数: {s['condition_number']:.1f}, "
              f"耗时: {s['solve_time_ms']:.1f}ms{sing_str}")
