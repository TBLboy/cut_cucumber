"""
planner/singularity.py - 奇异性检测、分类与规避

三种奇异类型：
1. 肩部奇异 (Shoulder): J2 ≈ 0，末端接近肩轴线
2. 肘部奇异 (Elbow):    J4 ≈ 0 或 π，臂完全伸展或折叠
3. 腕部奇异 (Wrist):    J6 ≈ 0，J5 和 J7 轴对齐

基于雅可比 SVD 分析 + 关节角几何判断。

作者: Bryntt
"""
import numpy as np
from enum import Enum
from dataclasses import dataclass, field
from typing import List, Optional, Callable, Tuple

from .config import (
    NUM_JOINTS, SingularityConfig, IKConfig,
    POSITION_JOINTS, ORIENTATION_JOINTS, ARM_ANGLE_JOINT,
)


class SingularityType(Enum):
    """奇异类型"""
    NONE = "none"
    SHOULDER = "shoulder"   # 肩部奇异：J2 ≈ 0
    ELBOW = "elbow"         # 肘部奇异：J4 ≈ 0 或 π
    WRIST = "wrist"         # 腕部奇异：J6 ≈ 0


@dataclass
class SingularityInfo:
    """奇异性检测结果"""
    type: SingularityType = SingularityType.NONE
    severity: float = 0.0             # 0~1, 1=完全奇异
    condition_number: float = 1.0
    min_singular_value: float = 1.0
    manipulability: float = 1.0
    joint_proximity: dict = field(default_factory=dict)
    avoidable_by_psi: bool = False    # 是否可通过调整臂型角规避

    @property
    def is_warning(self) -> bool:
        return self.severity > 0.3

    @property
    def is_critical(self) -> bool:
        return self.severity > 0.7

    def __repr__(self):
        if self.type == SingularityType.NONE:
            return f"SingularityInfo(NONE, cond={self.condition_number:.1f})"
        return (f"SingularityInfo({self.type.value}, severity={self.severity:.2f}, "
                f"cond={self.condition_number:.1f}, avoidable_by_psi={self.avoidable_by_psi})")


class SingularityDetector:
    """增强型奇异性检测器 — 分类 + 量化 + 预测"""

    def __init__(self, fk_func: Callable, config: SingularityConfig = None):
        """
        Args:
            fk_func: 正运动学函数 joints_rad -> [x,y,z,rx,ry,rz]
            config: 奇异性检测配置
        """
        self.fk = fk_func
        self.cfg = config or SingularityConfig()
        self._ik_cfg = IKConfig()

    def detect(self, q: np.ndarray) -> SingularityInfo:
        """综合检测当前构型的奇异性

        同时进行关节角几何判断和雅可比 SVD 分析。

        Args:
            q: 关节角（弧度），7维

        Returns:
            SingularityInfo 包含类型、严重程度、条件数等
        """
        q = np.asarray(q, dtype=float)
        info = SingularityInfo()

        # 1. 关节角几何分类
        sing_type, joint_prox = self._classify_by_joints(q)
        info.type = sing_type
        info.joint_proximity = joint_prox

        # 2. 雅可比 SVD 分析
        J = self._compute_jacobian(q)
        if J is not None:
            sv = np.linalg.svd(J, compute_uv=False)
            info.min_singular_value = float(sv[-1])
            max_sv = float(sv[0])

            if info.min_singular_value < 1e-10:
                info.condition_number = float('inf')
                info.manipulability = 0.0
                info.severity = 1.0
            else:
                info.condition_number = max_sv / info.min_singular_value
                info.manipulability = float(np.sqrt(max(0, np.linalg.det(J @ J.T))))
                info.severity = self._compute_severity(
                    info.condition_number, info.min_singular_value, info.manipulability
                )
        else:
            info.condition_number = float('inf')
            info.manipulability = 0.0
            info.severity = 1.0

        # 3. 判断是否可通过臂型角规避
        # 肘部奇异通常可以通过调整 ψ 来规避
        info.avoidable_by_psi = (sing_type == SingularityType.ELBOW)

        return info

    def classify(self, q: np.ndarray) -> SingularityType:
        """快速分类奇异类型（仅基于关节角）"""
        sing_type, _ = self._classify_by_joints(q)
        return sing_type

    def predict_along_path(self, joint_trajectory: np.ndarray) -> List[SingularityInfo]:
        """沿轨迹预测奇异性分布

        Args:
            joint_trajectory: (N, 7) 关节角矩阵

        Returns:
            每个路点的 SingularityInfo 列表
        """
        trajectory = np.atleast_2d(joint_trajectory)
        return [self.detect(q) for q in trajectory]

    def compute_singularity_map(
        self,
        cartesian_path: np.ndarray,
        seed_joints: np.ndarray,
        ik_solver,
        psi_values: np.ndarray = None,
    ) -> np.ndarray:
        """计算笛卡尔路径上的奇异性地图

        对每个路点、每个可行 ψ 值，计算可操作度。
        返回 (num_points, num_psi) 矩阵，值越大越远离奇异。

        Args:
            cartesian_path: (N, 6) 笛卡尔路径 [x,y,z,rx,ry,rz]
            seed_joints: 初始关节角
            ik_solver: IK 求解器（需要支持 target_psi 参数）
            psi_values: 要评估的 ψ 值数组，默认 [-π, π] 均匀采样 20 点

        Returns:
            (N, M) 可操作度矩阵
        """
        if psi_values is None:
            psi_values = np.linspace(-np.pi, np.pi, 20)

        path = np.atleast_2d(cartesian_path)
        n_points = path.shape[0]
        n_psi = len(psi_values)
        manip_map = np.zeros((n_points, n_psi))

        current_seed = np.array(seed_joints, dtype=float)

        for i in range(n_points):
            for j, psi in enumerate(psi_values):
                # 尝试用指定 ψ 求解 IK
                result = ik_solver.solve(
                    target_pose=path[i], seed_joints=current_seed, target_psi=psi
                )
                if result is not None:
                    J = self._compute_jacobian(result)
                    if J is not None:
                        manip_map[i, j] = float(
                            np.sqrt(max(0, np.linalg.det(J @ J.T)))
                        )
            # 用最佳 ψ 的解作为下一个路点的 seed
            best_j = np.argmax(manip_map[i])
            best_result = ik_solver.solve(
                target_pose=path[i], seed_joints=current_seed,
                target_psi=psi_values[best_j]
            )
            if best_result is not None:
                current_seed = best_result

        return manip_map

    # ================================================================
    # 内部方法
    # ================================================================

    def _classify_by_joints(self, q: np.ndarray) -> Tuple[SingularityType, dict]:
        """基于关节角几何判断奇异类型

        Returns:
            (type, proximity_dict)
            proximity_dict: 各关节距奇异的角度距离（弧度）
        """
        proximity = {}

        # 肩部奇异：J2 ≈ 0（末端接近肩轴线上方/下方）
        j2_dist = abs(q[1])
        proximity['shoulder_j2'] = j2_dist

        # 肘部奇异：J4 ≈ 0（完全伸展）或 J4 ≈ ±π（完全折叠）
        j4_dist_zero = abs(q[3])
        j4_dist_pi = min(abs(q[3] - np.pi), abs(q[3] + np.pi))
        j4_dist = min(j4_dist_zero, j4_dist_pi)
        proximity['elbow_j4'] = j4_dist
        proximity['elbow_extended'] = j4_dist_zero < j4_dist_pi

        # 腕部奇异：J6 ≈ 0（J5 和 J7 轴对齐）
        j6_dist = abs(q[5])
        proximity['wrist_j6'] = j6_dist

        # 判断最严重的奇异类型
        candidates = []
        if j2_dist < self.cfg.SHOULDER_THRESHOLD:
            candidates.append((SingularityType.SHOULDER, j2_dist / self.cfg.SHOULDER_THRESHOLD))
        if j4_dist < self.cfg.ELBOW_THRESHOLD:
            candidates.append((SingularityType.ELBOW, j4_dist / self.cfg.ELBOW_THRESHOLD))
        if j6_dist < self.cfg.WRIST_THRESHOLD:
            candidates.append((SingularityType.WRIST, j6_dist / self.cfg.WRIST_THRESHOLD))

        if not candidates:
            return SingularityType.NONE, proximity

        # 返回最严重的（ratio 最小的）
        candidates.sort(key=lambda x: x[1])
        return candidates[0][0], proximity

    def _compute_severity(self, cond: float, min_sv: float, manip: float) -> float:
        """综合计算奇异严重程度 (0~1)

        融合条件数、最小奇异值、可操作度三个指标。
        """
        # 条件数贡献
        if cond >= self.cfg.CONDITION_CRITICAL:
            s_cond = 1.0
        elif cond >= self.cfg.CONDITION_WARNING:
            s_cond = (cond - self.cfg.CONDITION_WARNING) / (
                self.cfg.CONDITION_CRITICAL - self.cfg.CONDITION_WARNING
            )
        else:
            s_cond = 0.0

        # 最小奇异值贡献
        if min_sv <= self.cfg.MIN_SV_CRITICAL:
            s_sv = 1.0
        elif min_sv <= self.cfg.MIN_SV_WARNING:
            s_sv = (self.cfg.MIN_SV_WARNING - min_sv) / (
                self.cfg.MIN_SV_WARNING - self.cfg.MIN_SV_CRITICAL
            )
        else:
            s_sv = 0.0

        # 可操作度贡献
        if manip <= self.cfg.MANIPULABILITY_CRITICAL:
            s_manip = 1.0
        elif manip <= self.cfg.MANIPULABILITY_WARNING:
            s_manip = (self.cfg.MANIPULABILITY_WARNING - manip) / (
                self.cfg.MANIPULABILITY_WARNING - self.cfg.MANIPULABILITY_CRITICAL
            )
        else:
            s_manip = 0.0

        # 加权融合（取最大值为主，平均值为辅）
        severity = 0.6 * max(s_cond, s_sv, s_manip) + 0.4 * np.mean([s_cond, s_sv, s_manip])
        return float(np.clip(severity, 0.0, 1.0))

    def _compute_jacobian(self, q: np.ndarray) -> Optional[np.ndarray]:
        """数值差分计算 6x7 雅可比矩阵"""
        delta = self._ik_cfg.FINITE_DIFF_DELTA
        J = np.zeros((6, NUM_JOINTS))

        base_pose = self.fk(q)
        if base_pose is None:
            return None
        base_pose = np.array(base_pose, dtype=float)

        for j in range(NUM_JOINTS):
            q_plus = q.copy()
            q_plus[j] += delta
            pose_plus = self.fk(q_plus)
            if pose_plus is None:
                return None
            pose_plus = np.array(pose_plus, dtype=float)

            # 位置部分：直接差分
            J[:3, j] = (pose_plus[:3] - base_pose[:3]) / delta

            # 姿态部分：用轴角差分
            from .math_utils import orientation_error_axis_angle
            ori_diff = orientation_error_axis_angle(base_pose[3:], pose_plus[3:])
            J[3:, j] = ori_diff / delta

        return J


class SingularityAvoidance:
    """奇异规避策略"""

    def __init__(self, detector: SingularityDetector, config: SingularityConfig = None):
        self.detector = detector
        self.cfg = config or SingularityConfig()

    def adaptive_damping(self, J: np.ndarray, singularity_info: SingularityInfo,
                         base_damping: float = 0.01) -> float:
        """根据奇异类型和严重程度选择阻尼

        Args:
            J: 雅可比矩阵
            singularity_info: 奇异性检测结果
            base_damping: 基础阻尼因子

        Returns:
            调整后的阻尼因子
        """
        if singularity_info.type == SingularityType.NONE:
            return base_damping

        # 根据类型选择放大倍数
        scale_map = {
            SingularityType.SHOULDER: self.cfg.DAMPING_SCALE_SHOULDER,
            SingularityType.ELBOW: self.cfg.DAMPING_SCALE_ELBOW,
            SingularityType.WRIST: self.cfg.DAMPING_SCALE_WRIST,
        }
        scale = scale_map.get(singularity_info.type, 2.0)

        # 严重程度越高，阻尼越大
        factor = 1.0 + (scale - 1.0) * singularity_info.severity
        return base_damping * factor

    def weight_adjustment(self, weights: np.ndarray,
                          singularity_info: SingularityInfo) -> np.ndarray:
        """根据奇异类型调整 IK 关节权重

        在接近奇异时，降低奇异方向关节的权重。

        Args:
            weights: 原始关节权重 (7,)
            singularity_info: 奇异性检测结果

        Returns:
            调整后的关节权重 (7,)
        """
        w = weights.copy()
        s = singularity_info.severity

        if singularity_info.type == SingularityType.SHOULDER:
            # 肩部奇异：降低 J1, J2 权重，让其他关节补偿
            w[0] *= (1.0 - 0.5 * s)
            w[1] *= (1.0 - 0.7 * s)
        elif singularity_info.type == SingularityType.ELBOW:
            # 肘部奇异：降低 J4 权重，增加 J3（臂角）权重
            w[3] *= (1.0 - 0.6 * s)
            w[ARM_ANGLE_JOINT] *= (1.0 + 0.5 * s)
        elif singularity_info.type == SingularityType.WRIST:
            # 腕部奇异：降低 J6 权重，让 J5/J7 补偿
            w[5] *= (1.0 - 0.7 * s)
            w[4] *= (1.0 + 0.3 * s)
            w[6] *= (1.0 + 0.3 * s)

        return w

    def suggest_arm_angle_adjustment(self, q: np.ndarray,
                                     singularity_info: SingularityInfo) -> float:
        """建议臂型角调整量

        对于肘部奇异，通过调整 ψ 可以有效规避。

        Args:
            q: 当前关节角
            singularity_info: 奇异性检测结果

        Returns:
            建议的 Δψ（弧度），0 表示不需要调整
        """
        if not singularity_info.avoidable_by_psi:
            return 0.0

        if singularity_info.type != SingularityType.ELBOW:
            return 0.0

        # 肘部奇异：J4 接近 0 或 π
        j4 = q[3]
        gain = self.cfg.AVOIDANCE_GAIN * singularity_info.severity

        prox = singularity_info.joint_proximity
        if prox.get('elbow_extended', True):
            # J4 ≈ 0（伸展奇异）：建议增大 J4，即弯曲肘部
            # 通过调整臂型角间接影响 J4
            return gain if j4 >= 0 else -gain
        else:
            # J4 ≈ π（折叠奇异）：建议减小 J4
            return -gain if j4 >= 0 else gain
