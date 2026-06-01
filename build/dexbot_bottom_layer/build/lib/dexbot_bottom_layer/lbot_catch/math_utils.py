"""
planner/math_utils.py - 旋转与四元数工具

提供欧拉角 ↔ 四元数 ↔ 旋转矩阵转换，以及姿态误差计算。
避免依赖 scipy.spatial.transform，纯 numpy 实现。

作者: Bryntt
"""
import numpy as np


# ============================================================
# 四元数运算 (w, x, y, z) 约定
# ============================================================

def quat_multiply(q1, q2):
    """四元数乘法 q1 * q2，约定 [w, x, y, z]"""
    w1, x1, y1, z1 = q1
    w2, x2, y2, z2 = q2
    return np.array([
        w1*w2 - x1*x2 - y1*y2 - z1*z2,
        w1*x2 + x1*w2 + y1*z2 - z1*y2,
        w1*y2 - x1*z2 + y1*w2 + z1*x2,
        w1*z2 + x1*y2 - y1*x2 + z1*w2,
    ])


def quat_conjugate(q):
    """四元数共轭（等价于逆，当 |q|=1）"""
    return np.array([q[0], -q[1], -q[2], -q[3]])


def quat_normalize(q):
    """归一化四元数"""
    n = np.linalg.norm(q)
    if n < 1e-12:
        return np.array([1.0, 0.0, 0.0, 0.0])
    return q / n


def quat_to_axis_angle(q):
    """
    四元数 → 轴角向量 (3维)

    返回 axis * angle，其中 angle ∈ [0, π]。
    用于计算姿态误差，避免万向锁。
    """
    q = quat_normalize(q)
    # 确保 w >= 0（取最短路径）
    if q[0] < 0:
        q = -q

    w = np.clip(q[0], -1.0, 1.0)
    angle = 2.0 * np.arccos(w)

    sin_half = np.sqrt(1.0 - w * w)
    if sin_half < 1e-8:
        # 角度接近 0，轴无意义，返回零向量
        return np.zeros(3)

    axis = q[1:4] / sin_half
    return axis * angle


def axis_angle_to_quat(aa):
    """轴角向量 (3维) → 四元数 [w, x, y, z]"""
    angle = np.linalg.norm(aa)
    if angle < 1e-10:
        return np.array([1.0, 0.0, 0.0, 0.0])

    axis = aa / angle
    half = angle / 2.0
    return np.array([
        np.cos(half),
        axis[0] * np.sin(half),
        axis[1] * np.sin(half),
        axis[2] * np.sin(half),
    ])


def quat_slerp(q0, q1, t):
    """
    球面线性插值 (Slerp)

    Args:
        q0: 起始四元数 [w, x, y, z]
        q1: 终止四元数 [w, x, y, z]
        t: 插值参数 [0, 1]
    Returns:
        插值后的四元数
    """
    q0 = quat_normalize(q0)
    q1 = quat_normalize(q1)

    dot = np.dot(q0, q1)

    # 取最短路径
    if dot < 0:
        q1 = -q1
        dot = -dot

    dot = np.clip(dot, -1.0, 1.0)

    if dot > 0.9995:
        # 角度很小，用线性插值
        result = q0 + t * (q1 - q0)
        return quat_normalize(result)

    theta = np.arccos(dot)
    sin_theta = np.sin(theta)

    s0 = np.sin((1.0 - t) * theta) / sin_theta
    s1 = np.sin(t * theta) / sin_theta

    return quat_normalize(s0 * q0 + s1 * q1)


# ============================================================
# 欧拉角 ↔ 四元数 转换
# LBot API 使用 XYZ 内旋欧拉角（等价于 ZYX 外旋）
# ============================================================

def euler_to_quat(euler):
    """
    XYZ 内旋欧拉角 → 四元数 [w, x, y, z]

    Args:
        euler: [rx, ry, rz] 弧度，XYZ 内旋顺序
    """
    rx, ry, rz = euler[0], euler[1], euler[2]

    cx, sx = np.cos(rx / 2), np.sin(rx / 2)
    cy, sy = np.cos(ry / 2), np.sin(ry / 2)
    cz, sz = np.cos(rz / 2), np.sin(rz / 2)

    # XYZ 内旋 = ZYX 外旋
    w = cx * cy * cz + sx * sy * sz
    x = sx * cy * cz - cx * sy * sz
    y = cx * sy * cz + sx * cy * sz
    z = cx * cy * sz - sx * sy * cz

    return quat_normalize(np.array([w, x, y, z]))


def quat_to_euler(q):
    """
    四元数 [w, x, y, z] → XYZ 内旋欧拉角 [rx, ry, rz]

    注意：当 ry 接近 ±π/2 时存在万向锁。
    """
    q = quat_normalize(q)
    w, x, y, z = q

    # XYZ 内旋欧拉角
    sinr_cosp = 2.0 * (w * x + y * z)
    cosr_cosp = 1.0 - 2.0 * (x * x + y * y)
    rx = np.arctan2(sinr_cosp, cosr_cosp)

    sinp = 2.0 * (w * y - z * x)
    sinp = np.clip(sinp, -1.0, 1.0)
    ry = np.arcsin(sinp)

    siny_cosp = 2.0 * (w * z + x * y)
    cosy_cosp = 1.0 - 2.0 * (y * y + z * z)
    rz = np.arctan2(siny_cosp, cosy_cosp)

    return np.array([rx, ry, rz])


# ============================================================
# 欧拉角 ↔ 旋转矩阵
# ============================================================

def euler_to_rotmat(euler):
    """XYZ 内旋欧拉角 → 3x3 旋转矩阵"""
    rx, ry, rz = euler[0], euler[1], euler[2]

    Rx = np.array([
        [1, 0, 0],
        [0, np.cos(rx), -np.sin(rx)],
        [0, np.sin(rx), np.cos(rx)],
    ])
    Ry = np.array([
        [np.cos(ry), 0, np.sin(ry)],
        [0, 1, 0],
        [-np.sin(ry), 0, np.cos(ry)],
    ])
    Rz = np.array([
        [np.cos(rz), -np.sin(rz), 0],
        [np.sin(rz), np.cos(rz), 0],
        [0, 0, 1],
    ])

    # XYZ 内旋: R = Rz * Ry * Rx
    return Rz @ Ry @ Rx


def rotmat_to_quat(R):
    """3x3 旋转矩阵 → 四元数 [w, x, y, z]（Shepperd 方法）"""
    trace = R[0, 0] + R[1, 1] + R[2, 2]

    if trace > 0:
        s = 0.5 / np.sqrt(trace + 1.0)
        w = 0.25 / s
        x = (R[2, 1] - R[1, 2]) * s
        y = (R[0, 2] - R[2, 0]) * s
        z = (R[1, 0] - R[0, 1]) * s
    elif R[0, 0] > R[1, 1] and R[0, 0] > R[2, 2]:
        s = 2.0 * np.sqrt(1.0 + R[0, 0] - R[1, 1] - R[2, 2])
        w = (R[2, 1] - R[1, 2]) / s
        x = 0.25 * s
        y = (R[0, 1] + R[1, 0]) / s
        z = (R[0, 2] + R[2, 0]) / s
    elif R[1, 1] > R[2, 2]:
        s = 2.0 * np.sqrt(1.0 + R[1, 1] - R[0, 0] - R[2, 2])
        w = (R[0, 2] - R[2, 0]) / s
        x = (R[0, 1] + R[1, 0]) / s
        y = 0.25 * s
        z = (R[1, 2] + R[2, 1]) / s
    else:
        s = 2.0 * np.sqrt(1.0 + R[2, 2] - R[0, 0] - R[1, 1])
        w = (R[1, 0] - R[0, 1]) / s
        x = (R[0, 2] + R[2, 0]) / s
        y = (R[1, 2] + R[2, 1]) / s
        z = 0.25 * s

    return quat_normalize(np.array([w, x, y, z]))


# ============================================================
# 姿态误差计算
# ============================================================

def orientation_error_axis_angle(current_euler, target_euler):
    """
    计算两个姿态之间的误差（轴角表示，3维向量）

    用四元数计算，避免万向锁问题。
    返回的向量方向是旋转轴，模长是旋转角度（弧度）。
    """
    q_current = euler_to_quat(current_euler)
    q_target = euler_to_quat(target_euler)

    # 误差四元数: q_error = q_target * q_current^{-1}
    q_error = quat_multiply(q_target, quat_conjugate(q_current))

    return quat_to_axis_angle(q_error)


def orientation_error_scalar(current_euler, target_euler):
    """
    计算两个姿态之间的标量误差（弧度）

    返回最短旋转角度。
    """
    aa = orientation_error_axis_angle(current_euler, target_euler)
    return np.linalg.norm(aa)


# ============================================================
# 位姿误差向量（6维：3位置 + 3姿态）
# ============================================================

def pose_error_6d(current_pose, target_pose):
    """
    计算 6 维位姿误差向量

    Args:
        current_pose: [x, y, z, rx, ry, rz]
        target_pose:  [x, y, z, rx, ry, rz]
    Returns:
        6维误差向量 [dx, dy, dz, erx, ery, erz]
        前3维是位置差，后3维是姿态轴角误差
    """
    pos_error = np.array(target_pose[:3]) - np.array(current_pose[:3])
    ori_error = orientation_error_axis_angle(current_pose[3:], target_pose[3:])
    return np.concatenate([pos_error, ori_error])


def pose_error_weighted(current_pose, target_pose, pos_weight=1.0, ori_weight=1.0):
    """
    加权位姿误差标量

    Args:
        pos_weight: 位置误差权重
        ori_weight: 姿态误差权重
    Returns:
        加权误差标量
    """
    err = pose_error_6d(current_pose, target_pose)
    pos_err = np.linalg.norm(err[:3])
    ori_err = np.linalg.norm(err[3:])
    return pos_weight * pos_err + ori_weight * ori_err


# ============================================================
# 关节角工具
# ============================================================

def normalize_angle(angle):
    """归一化角度到 [-π, π]，对 inf/nan 安全"""
    if not np.isfinite(angle):
        return 0.0
    return np.arctan2(np.sin(angle), np.cos(angle))


def normalize_joints(joints):
    """归一化所有关节角到 [-π, π]"""
    return np.array([normalize_angle(j) for j in joints])


def joint_distance(q1, q2):
    """计算两组关节角之间的加权距离（弧度）"""
    diff = normalize_joints(np.array(q1) - np.array(q2))
    return np.linalg.norm(diff)
