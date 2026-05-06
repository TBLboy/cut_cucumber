"""
planner - 自定义轨迹规划器

模块结构：
- config.py:                  关节限位、权重、控制频率等配置
- math_utils.py:              四元数/旋转矩阵/姿态误差工具
- weighted_ik.py:             加权阻尼最小二乘 IK 求解器
- trajectory_interpolator.py: 关节空间 + 笛卡尔空间插值
- trajectory_validator.py:    轨迹验证（限位/速度/加速度/连续性/奇异点）
- time_parameterization.py:   梯形速度曲线时间参数化 + 重采样
- robot_controller.py:        机器人轨迹控制器（连接/状态/IK/运动）

作者: kim
"""

from .config import (
    NUM_JOINTS,
    JOINT_LIMITS_DEG,
    JOINT_LIMITS_RAD,
    POSITION_JOINTS,
    ORIENTATION_JOINTS,
    ARM_ANGLE_JOINT,
    IKWeightMode,
    IKConfig,
    IK_WEIGHTS,
    NullSpaceConfig,
    StreamConfig,
    TrajectoryConfig,
    WorkspaceConfig,
    ArmAngleConfig,
    SingularityConfig,
)

from .weighted_ik import WeightedIK

from .math_utils import (
    euler_to_quat,
    quat_to_euler,
    quat_slerp,
    pose_error_6d,
    orientation_error_scalar,
    orientation_error_axis_angle,
    normalize_joints,
)

from .trajectory_interpolator import (
    TrajectoryPoint,
    Trajectory,
    JointSpaceInterpolator,
    CubicSplineInterpolator,
    CartesianInterpolator,
    DecoupledInterpolator,
)

from .trajectory_validator import (
    ValidationResult,
    TrajectoryValidator,
)

from .time_parameterization import (
    TrapezoidalTimeParameterization,
    resample_trajectory,
)

from .arm_angle import (
    ArmAngleComputer,
    ArmAnglePlanner,
    ArmGeometry,
)

from .singularity import (
    SingularityType,
    SingularityInfo,
    SingularityDetector,
    SingularityAvoidance,
)

# from .robot_controller import RobotController, HandController
from .stream_executor import StreamExecutor

__all__ = [
    # 配置
    "NUM_JOINTS",
    "JOINT_LIMITS_DEG",
    "JOINT_LIMITS_RAD",
    "IKWeightMode",
    "IKConfig",
    "IK_WEIGHTS",
    "NullSpaceConfig",
    "StreamConfig",
    "TrajectoryConfig",
    "WorkspaceConfig",
    "ArmAngleConfig",
    "SingularityConfig",
    # IK 求解器
    "WeightedIK",
    # 数学工具
    "euler_to_quat",
    "quat_to_euler",
    "quat_slerp",
    "pose_error_6d",
    "orientation_error_scalar",
    "orientation_error_axis_angle",
    "normalize_joints",
    # 轨迹
    "TrajectoryPoint",
    "Trajectory",
    "JointSpaceInterpolator",
    "CubicSplineInterpolator",
    "CartesianInterpolator",
    "DecoupledInterpolator",
    "ValidationResult",
    "TrajectoryValidator",
    "TrapezoidalTimeParameterization",
    "resample_trajectory",
    # 臂型角
    "ArmAngleComputer",
    "ArmAnglePlanner",
    "ArmGeometry",
    # 奇异性
    "SingularityType",
    "SingularityInfo",
    "SingularityDetector",
    "SingularityAvoidance",
    # 控制器
    "StreamExecutor",
]
