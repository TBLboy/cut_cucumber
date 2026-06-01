"""
planner/config.py - 轨迹规划器配置

关节限位、权重、控制频率等可调参数集中管理。

作者: Bryntt
"""
import numpy as np


# ============================================================
# 机器人参数 (LKRS73-I2, 7-DOF)
# ============================================================

NUM_JOINTS = 7

# 关节限位（度） - 电机硬限位 ±180°，软件留 10° 安全裕度
# 格式: (min_deg, max_deg)
JOINT_LIMITS_DEG = [
    (-170, 170),   # J1 - 肩旋转
    (-170, 170),   # J2 - 肩俯仰
    (-170, 170),   # J3 - 肘旋转
    (-170, 170),   # J4 - 肘俯仰
    (-170, 170),   # J5 - 腕旋转
    (-170, 170),   # J6 - 腕俯仰
    (-170, 170),   # J7 - 腕自转
]

# 关节限位（弧度）- 自动从度数转换
JOINT_LIMITS_RAD = [
    (np.radians(lo), np.radians(hi)) for lo, hi in JOINT_LIMITS_DEG
]

# 关节速度限制（度/秒）
MAX_JOINT_VELOCITY_DEG = [
    150, 150, 150, 150, 180, 180, 180
]

# 关节加速度限制（度/秒²）
MAX_JOINT_ACCEL_DEG = [
    300, 300, 300, 300, 360, 360, 360
]

# 关节 Jerk 限制（度/秒³）
MAX_JOINT_JERK_DEG = [
    600, 600, 600, 600, 720, 720, 720
]


# ============================================================
# IK 权重配置 — 三层架构
#
# 7-DOF 机械臂关节角色划分：
#   位置层 (Position):  J1(腰旋转), J2(肩俯仰), J4(肘弯曲)
#   姿态层 (Orientation): J5(腕旋转), J6(腕俯仰), J7(腕自转)
#   构型层 (Arm Angle):  J3(大臂旋转/肘旋转) — 零空间冗余自由度
#
# J3 的特殊性：
#   当位置和姿态都确定后，J3 仍可在一个圆弧上旋转（Swivel Circle）。
#   J3 用于：避障、奇异点规避、能量最小化。
# ============================================================

class IKWeightMode:
    """IK 求解权重模式"""
    POSITION = "position"       # 位置优先（J1,J2,J4 高权重）
    ORIENTATION = "orientation"  # 姿态优先（J5,J6,J7 高权重）
    BALANCED = "balanced"       # 均衡模式


# 关节角色索引
POSITION_JOINTS = [0, 1, 3]    # J1, J2, J4 — 控制末端位置
ORIENTATION_JOINTS = [4, 5, 6]  # J5, J6, J7 — 控制末端姿态
ARM_ANGLE_JOINT = 2             # J3 — 控制臂角/构型（零空间）


# 关节权重 - 值越大该关节越"愿意"动
# 可以在运行时修改这些值来调优
IK_WEIGHTS = {
    # 位置优先：J1,J2,J4 高权重，J5-J7 低权重，J3 中等
    IKWeightMode.POSITION: np.array([
        1.0,   # J1 - 腰旋转，左右定位
        0.9,   # J2 - 肩俯仰，上下定位
        0.3,   # J3 - 臂角（构型），位置阶段适度参与
        0.85,  # J4 - 肘弯曲，伸展半径
        0.15,  # J5 - 腕旋转
        0.1,   # J6 - 腕俯仰
        0.05,  # J7 - 腕自转，位置阶段几乎不动
    ]),

    # 姿态优先：J5,J6,J7 高权重，J1,J2 低权重，J3 中等
    IKWeightMode.ORIENTATION: np.array([
        0.05,  # J1 - 姿态阶段几乎不动
        0.1,   # J2
        0.3,   # J3 - 臂角，姿态阶段适度参与（补偿耦合）
        0.15,  # J4 - 肘弯曲
        0.85,  # J5 - 腕旋转
        0.9,   # J6 - 腕俯仰
        1.0,   # J7 - 腕自转，对姿态影响最大
    ]),

    # 均衡模式：所有关节均匀参与
    IKWeightMode.BALANCED: np.array([
        0.7,   # J1
        0.7,   # J2
        0.5,   # J3 - 构型关节权重稍低，避免不必要的臂角变化
        0.7,   # J4
        0.7,   # J5
        0.7,   # J6
        0.7,   # J7
    ]),
}


# ============================================================
# 零空间（Null Space）配置 — J3 臂角控制
# ============================================================

class NullSpaceConfig:
    """零空间优化配置（主要控制 J3 臂角）"""

    # J3 的"自然"角度（弧度）— 肘部自然下垂位置
    # 当没有其他约束时，J3 趋向这个角度
    ARM_ANGLE_REST = 0.0

    # 零空间投影增益（越大 J3 越积极趋向自然位置）
    # 太大会干扰主任务收敛，太小则零空间优化无效
    NULL_SPACE_GAIN = 0.1

    # 是否启用零空间优化
    ENABLED = True

    # J3 臂角控制策略
    class Strategy:
        REST = "rest"           # 趋向自然位置（默认）
        ELBOW_UP = "elbow_up"   # 肘部朝上（避开桌面）
        ELBOW_DOWN = "elbow_down"  # 肘部朝下
        MINIMIZE_MOTION = "minimize_motion"  # 最小化 J3 变化

    # 各策略对应的 J3 目标角度（弧度）
    STRATEGY_TARGETS = {
        Strategy.REST: 0.0,
        Strategy.ELBOW_UP: -1.0,    # 约 -57°
        Strategy.ELBOW_DOWN: 1.0,   # 约 +57°
    }


# ============================================================
# IK 求解器参数
# ============================================================

class IKConfig:
    """IK 求解器参数"""
    # 数值差分步长（弧度）
    FINITE_DIFF_DELTA = 1e-4

    # 阻尼因子（避免奇异点附近发散）
    DAMPING_LAMBDA = 0.01

    # 自适应阻尼：当雅可比条件数超过此值时增大阻尼
    CONDITION_NUMBER_THRESHOLD = 100.0
    DAMPING_LAMBDA_HIGH = 0.1

    # 最大迭代次数（平衡可达率与实时响应）
    MAX_ITERATIONS = 80

    # 收敛阈值
    POSITION_TOLERANCE = 1e-4     # 位置收敛阈值（米）= 0.1mm
    ORIENTATION_TOLERANCE = 1e-3  # 姿态收敛阈值（弧度）≈ 0.057°

    # 单步最大关节变化（弧度）- 防止跳变
    MAX_JOINT_STEP = np.radians(8.0)

    # 关节限位安全裕度（弧度）
    JOINT_LIMIT_MARGIN = np.radians(2.0)

    # 奇异点检测阈值（雅可比最小奇异值）
    SINGULARITY_THRESHOLD = 0.01


# ============================================================
# 流式控制参数
# ============================================================

class StreamConfig:
    """流式执行器参数"""
    # 控制频率（Hz）— 低跟随模式下 SDK 内部平滑，可以用更高频率
    CONTROL_FREQUENCY = 50  # 50Hz = 20ms 间隔

    # 最大控制频率（API 限制）
    MAX_FREQUENCY = 100

    # joint_follow 跟随模式
    # True  = 高跟随（低延迟，直接跳到目标位置，容易抖动）
    # False = 低跟随（SDK 内部平滑处理，运动更丝滑）
    FOLLOW_MODE = False

    # 预热缓冲区发送次数
    WARMUP_COUNT = 20
    WARMUP_INTERVAL = 0.01  # 10ms

    # 终点锁定等待时间（秒）
    # EMA 滤波会造成系统性滞后，终点锁定需要足够时间让 EMA 平滑收敛
    ENDPOINT_SETTLE_TIME = 0.8

    # 终点锁定速度
    ENDPOINT_LOCK_SPEED = 0.01

    # EMA 平滑滤波器系数 (0<alpha<1 启用, 1.0=禁用)
    # SDK 低跟随模式已有内部平滑，EMA 是多余的双重平滑层
    # alpha=0.2 会产生 80ms 群延迟，在方向反转时导致逆向运动（"抽筋"）
    EMA_ALPHA = 1.0


# ============================================================
# 轨迹规划参数
# ============================================================

class TrajectoryConfig:
    """轨迹规划参数"""
    # 默认插值步长（米）
    DEFAULT_POSITION_STEP = 0.01  # 1cm

    # 最大插值步长（米）
    MAX_POSITION_STEP = 0.05  # 5cm

    # 最小轨迹点数
    MIN_TRAJECTORY_POINTS = 10

    # 关节角连续性阈值（度）- 相邻路点关节变化超过此值视为不连续
    JOINT_CONTINUITY_THRESHOLD_DEG = 15.0

    # 位置漂移上限（米）- 解耦运动中姿态阶段的位置漂移
    MAX_POSITION_DRIFT = 0.005  # 5mm

    # 姿态漂移上限（弧度）- 解耦运动中位置阶段的姿态漂移
    MAX_ORIENTATION_DRIFT = 0.3  # ~17°


# ============================================================
# 工作空间限制
# ============================================================

class WorkspaceConfig:
    """工作空间边界"""
    # 基坐标系下的工作空间范围（米）
    X_RANGE = (-0.8, 0.8)
    Y_RANGE = (-0.8, 0.8)
    Z_RANGE = (-0.6, 0.4)

    # 最大可达半径（米）
    MAX_REACH = 0.73  # LKRS73 臂展约 730mm


# ============================================================
# 工具坐标系偏移（TCP → 抓取工作点）
# ============================================================

class ToolOffsetConfig:
    """抓取工作点相对于 TCP（法兰盘）的固定偏移。

    TCP 坐标系约定（L10 灵巧手）：
    - X 轴：手心方向（手背→手心）
    - Y 轴：由右手定则确定
    - Z 轴：手指延伸方向（手腕→指尖）

    T_tcp_grasp 表示抓取工作点在 TCP 坐标系下的位置，
    控制时反算：T_base_tcp = T_base_grasp @ inv(T_tcp_grasp)
    """
    # 沿手指延伸方向（Z 轴）的偏移（米）
    Z_OFFSET = -0.2085
    # 沿手心方向（X 轴）的偏移（米）
    X_OFFSET = -0.0031
    # Y 轴偏移
    Y_OFFSET = 0.0898
    # 是否启用工具偏移（False 时直接控制 TCP）
    ENABLED = True


# ============================================================
# 臂型角（Swivel Angle）配置
# ============================================================

class ArmAngleConfig:
    """几何臂型角配置

    Swivel angle ψ 定义：肩-肘-腕平面与参考平面的夹角。
    参考平面由 肩→腕 向量和 REFERENCE_VECTOR 确定。
    """
    # 参考向量（定义 ψ=0 的方向）
    # 默认用重力方向（z 轴负方向），即 ψ=0 时肘部朝下
    REFERENCE_VECTOR = np.array([0.0, 0.0, -1.0])

    # --- 连杆参数（需要通过标定脚本获取） ---
    # 肩关节在基坐标系中的位置 [x, y, z]（米）
    SHOULDER_POSITION = np.array([-0.01382, -0.17100, -0.00687])
    # 大臂长度：肩关节 → 肘关节（米）
    UPPER_ARM_LENGTH = 0.27002
    # 前臂长度：肘关节 → 腕关节（米）
    FOREARM_LENGTH = 0.23229
    # 标定完成标志
    CALIBRATED = True

    # --- 臂型角限制 ---
    PSI_MIN = -np.pi
    PSI_MAX = np.pi

    # --- 臂型角规划权重 ---
    PSI_CONTINUITY_WEIGHT = 1.0     # 连续性权重（相邻路点 ψ 变化小）
    PSI_SINGULARITY_WEIGHT = 2.0    # 远离奇异权重
    PSI_JOINT_LIMIT_WEIGHT = 0.5    # 关节限位裕度权重
    PSI_SMOOTHNESS_WEIGHT = 0.3     # 平滑性权重（二阶导小）


# ============================================================
# 奇异性检测配置
# ============================================================

class SingularityConfig:
    """奇异性检测与规避配置"""

    # --- 关节角阈值（弧度）：判断是否接近各类奇异 ---
    SHOULDER_THRESHOLD = np.radians(5.0)   # |J2| < 5° → 肩部奇异
    ELBOW_THRESHOLD = np.radians(5.0)      # |J4| < 5° 或 |J4-π| < 5° → 肘部奇异
    WRIST_THRESHOLD = np.radians(5.0)      # |J6| < 5° → 腕部奇异

    # --- 条件数阈值 ---
    CONDITION_WARNING = 50.0       # 条件数 > 50 → 警告
    CONDITION_CRITICAL = 200.0     # 条件数 > 200 → 严重

    # --- 最小奇异值阈值 ---
    MIN_SV_WARNING = 0.02          # σ_min < 0.02 → 警告
    MIN_SV_CRITICAL = 0.005        # σ_min < 0.005 → 严重

    # --- 可操作度阈值 ---
    MANIPULABILITY_WARNING = 0.001
    MANIPULABILITY_CRITICAL = 0.0001

    # --- 规避参数 ---
    AVOIDANCE_GAIN = 0.3           # 规避梯度增益
    DAMPING_SCALE_SHOULDER = 3.0   # 肩部奇异时阻尼放大倍数
    DAMPING_SCALE_ELBOW = 2.0      # 肘部奇异时阻尼放大倍数
    DAMPING_SCALE_WRIST = 2.5      # 腕部奇异时阻尼放大倍数

    # --- 启动宽限（避免“起点已在奇异区”导致所有轨迹直接失败） ---
    # 起始连续 critical 点数不超过该值，且严重度有明显下降时，
    # 将这段 critical 降级为 warning（视为“正在脱离奇异区”）。
    STARTUP_CRITICAL_GRACE_POINTS = 80
    STARTUP_CRITICAL_MIN_SEVERITY_DROP = 0.05
