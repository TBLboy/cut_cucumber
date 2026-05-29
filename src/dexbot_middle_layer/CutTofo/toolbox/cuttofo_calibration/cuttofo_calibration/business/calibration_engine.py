"""
手眼标定核心求解器

从 dexbot_toolbox 的 hand_eye_calibration_node.py 提取，
提供多方法初始化 + 离群点剔除 + 加权 LM 优化的手眼标定求解。

Eye-on-base 场景：相机固定，ArUco 标记在 TCP 上。
约束方程：T_base_tcp_i @ T_tcp_marker = T_base_cam @ T_cam_marker_i

求解两个未知量：
- T_base_cam：基坐标系 → 相机坐标系
- T_tcp_marker：TCP → 标记坐标系
"""

from typing import Sequence

import numpy as np
from scipy.spatial.transform import Rotation


def _rodrigues_to_matrix(rvec: np.ndarray) -> np.ndarray:
    """罗德里格斯向量 → 3x3 旋转矩阵（小角度 Taylor 展开，避免除零）"""
    theta = np.linalg.norm(rvec)
    if theta < 1e-8:
        K = np.array([
            [0, -rvec[2], rvec[1]],
            [rvec[2], 0, -rvec[0]],
            [-rvec[1], rvec[0], 0],
        ])
        return np.eye(3) + K
    k = rvec / theta
    K = np.array([
        [0, -k[2], k[1]],
        [k[2], 0, -k[0]],
        [-k[1], k[0], 0],
    ])
    return np.eye(3) + np.sin(theta) * K + (1 - np.cos(theta)) * K @ K


def _matrix_to_rodrigues(R_mat: np.ndarray) -> np.ndarray:
    """3x3 旋转矩阵 → 罗德里格斯向量"""
    return Rotation.from_matrix(R_mat).as_rotvec()


def _params_to_transform(params: np.ndarray) -> np.ndarray:
    """6 参数 (tx, ty, tz, rx, ry, rz) → 4x4 变换矩阵"""
    T = np.eye(4)
    T[:3, 3] = params[:3]
    T[:3, :3] = _rodrigues_to_matrix(params[3:6])
    return T


def _transform_to_params(T: np.ndarray) -> np.ndarray:
    """4x4 变换矩阵 → 6 参数"""
    params = np.zeros(6)
    params[:3] = T[:3, 3]
    params[3:6] = _matrix_to_rodrigues(T[:3, :3])
    return params


def _project_to_so3(R_mat: np.ndarray) -> np.ndarray:
    """将近似旋转矩阵投影回 SO(3)（SVD 正交化）"""
    U, _, Vt = np.linalg.svd(R_mat)
    R_proj = U @ Vt
    if np.linalg.det(R_proj) < 0:
        U[:, -1] *= -1
        R_proj = U @ Vt
    return R_proj


def _compute_residuals_vectorized(
    x: np.ndarray,
    T_base_tcp_arr: np.ndarray,
    T_cam_marker_arr: np.ndarray,
    n: int,
    rot_weight: float,
) -> np.ndarray:
    """
    向量化残差计算。

    Args:
        x: 12 维参数向量 [T_base_cam(6), T_tcp_marker(6)]
        T_base_tcp_arr: (n, 4, 4) 数组
        T_cam_marker_arr: (n, 4, 4) 数组
        n: 样本数
        rot_weight: 旋转残差权重

    Returns:
        (6n,) 残差向量
    """
    T_bc = _params_to_transform(x[:6])
    T_tm = _params_to_transform(x[6:12])

    lhs = T_base_tcp_arr @ T_tm
    rhs = T_bc @ T_cam_marker_arr

    res = np.empty(6 * n)

    t_err = lhs[:, :3, 3] - rhs[:, :3, 3]
    res[0::6] = t_err[:, 0]
    res[1::6] = t_err[:, 1]
    res[2::6] = t_err[:, 2]

    for i in range(n):
        R_err = lhs[i, :3, :3] @ rhs[i, :3, :3].T
        rvec = _matrix_to_rodrigues(R_err)
        res[i * 6 + 3] = rvec[0] * rot_weight
        res[i * 6 + 4] = rvec[1] * rot_weight
        res[i * 6 + 5] = rvec[2] * rot_weight

    return res


def _compute_position_rmse(
    T_base_cam: np.ndarray,
    T_tcp_marker: np.ndarray,
    T_base_tcp_arr: np.ndarray,
    T_cam_marker_arr: np.ndarray,
) -> float:
    """向量化计算平移 RMSE（米）"""
    lhs = T_base_tcp_arr @ T_tcp_marker
    rhs = T_base_cam @ T_cam_marker_arr
    t_err = lhs[:, :3, 3] - rhs[:, :3, 3]
    return np.sqrt(np.mean(np.sum(t_err ** 2, axis=1)))


def _compute_rotation_rmse(
    T_base_cam: np.ndarray,
    T_tcp_marker: np.ndarray,
    T_base_tcp_arr: np.ndarray,
    T_cam_marker_arr: np.ndarray,
) -> float:
    """计算旋转 RMSE（度）"""
    lhs = T_base_tcp_arr @ T_tcp_marker
    rhs = T_base_cam @ T_cam_marker_arr
    n = len(T_base_tcp_arr)
    angles = np.empty(n)
    for i in range(n):
        R_err = lhs[i, :3, :3] @ rhs[i, :3, :3].T
        cos_angle = (np.trace(R_err) - 1.0) / 2.0
        cos_angle = np.clip(cos_angle, -1.0, 1.0)
        angles[i] = np.degrees(np.arccos(cos_angle))
    return np.sqrt(np.mean(angles ** 2))


def _try_opencv_init(
    R_base_tcp: list[np.ndarray],
    t_base_tcp: list[np.ndarray],
    R_cam_marker: list[np.ndarray],
    t_cam_marker: list[np.ndarray],
    method: int,
) -> tuple[np.ndarray, np.ndarray] | None:
    """尝试用 OpenCV 某个方法获取初始估计，失败返回 None"""
    import cv2
    try:
        R_bc, t_bc, R_tm, t_tm = cv2.calibrateRobotWorldHandEye(
            R_base_tcp, t_base_tcp,
            R_cam_marker, t_cam_marker,
            method=method,
        )
        T_bc = np.eye(4)
        T_bc[:3, :3] = R_bc
        T_bc[:3, 3] = t_bc.flatten()
        T_tm = np.eye(4)
        T_tm[:3, :3] = R_tm
        T_tm[:3, 3] = t_tm.flatten()
        return T_bc, T_tm
    except Exception:
        return None


def solve_hand_eye_with_offset(
    robot_poses: Sequence[tuple[np.ndarray, np.ndarray]],
    camera_poses: Sequence[np.ndarray],
) -> tuple[np.ndarray, np.ndarray, float, float]:
    """
    手眼标定 AX=YB 求解（多方法初始化 + 离群点剔除 + 加权 LM 优化）。

    Args:
        robot_poses: List of (position, rpy) tuples
            - position: (3,) ndarray, TCP 在基坐标系的位置 (米)
            - rpy: (3,) ndarray, TCP 的 RPY 欧拉角 (弧度)
        camera_poses: List of (4, 4) ndarray, T_cam_marker 矩阵

    Returns:
        tuple: (T_base_cam, T_tcp_marker, rmse, rot_rmse)
            - T_base_cam: (4, 4) ndarray, 基坐标系 → 相机坐标系
            - T_tcp_marker: (4, 4) ndarray, TCP → 标记坐标系
            - rmse: float, 平移 RMSE（米）
            - rot_rmse: float, 旋转 RMSE（度）
    """
    from scipy.optimize import least_squares
    import cv2

    n = len(robot_poses)
    if n < 3:
        raise ValueError(f"至少需要 3 组样本，当前只有 {n} 组")

    T_base_tcp_arr = np.zeros((n, 4, 4))
    for i, (pos, rpy) in enumerate(robot_poses):
        T_base_tcp_arr[i] = np.eye(4)
        T_base_tcp_arr[i, :3, :3] = Rotation.from_euler('xyz', rpy).as_matrix()
        T_base_tcp_arr[i, :3, 3] = np.asarray(pos)

    T_cam_marker_arr = np.array(camera_poses)

    R_bt = [T_base_tcp_arr[i, :3, :3] for i in range(n)]
    t_bt = [T_base_tcp_arr[i, :3, 3].reshape(3, 1) for i in range(n)]
    R_cm = [T_cam_marker_arr[i, :3, :3] for i in range(n)]
    t_cm = [T_cam_marker_arr[i, :3, 3].reshape(3, 1) for i in range(n)]

    methods = [
        cv2.CALIB_ROBOT_WORLD_HAND_EYE_SHAH,
        cv2.CALIB_ROBOT_WORLD_HAND_EYE_LI,
    ]

    best_init = None
    best_init_rmse = float('inf')
    for method in methods:
        result = _try_opencv_init(R_bt, t_bt, R_cm, t_cm, method)
        if result is not None:
            T_bc, T_tm = result
            rmse = _compute_position_rmse(T_bc, T_tm, T_base_tcp_arr, T_cam_marker_arr)
            if rmse < best_init_rmse:
                best_init_rmse = rmse
                best_init = (T_bc, T_tm)

    if best_init is not None:
        T_base_cam_init, T_tcp_marker_init = best_init
    else:
        T_base_cam_init = np.eye(4)
        T_base_cam_init[:3, 3] = T_base_tcp_arr[0, :3, 3]
        T_tcp_marker_init = np.eye(4)
        T_tcp_marker_init[:3, 3] = [0, 0, -0.1]

    inlier_mask = np.ones(n, dtype=bool)
    if n >= 6:
        lhs_all = T_base_tcp_arr @ T_tcp_marker_init
        rhs_all = T_base_cam_init @ T_cam_marker_arr
        per_sample_err = np.linalg.norm(
            lhs_all[:, :3, 3] - rhs_all[:, :3, 3], axis=1
        )

        median_err = np.median(per_sample_err)
        mad = np.median(np.abs(per_sample_err - median_err))
        if mad > 1e-10:
            threshold = median_err + 3.5 * 1.4826 * mad
            inlier_mask = per_sample_err < threshold
            min_keep = max(5, int(n * 0.7))
            if np.sum(inlier_mask) < min_keep:
                sorted_idx = np.argsort(per_sample_err)
                inlier_mask[:] = False
                inlier_mask[sorted_idx[:min_keep]] = True

    T_base_tcp_clean = T_base_tcp_arr[inlier_mask]
    T_cam_marker_clean = T_cam_marker_arr[inlier_mask]
    n_clean = int(np.sum(inlier_mask))

    char_length = max(np.linalg.norm(T_tcp_marker_init[:3, 3]), 0.05)
    rot_weight = char_length

    x0 = np.concatenate([
        _transform_to_params(T_base_cam_init),
        _transform_to_params(T_tcp_marker_init),
    ])

    result = least_squares(
        _compute_residuals_vectorized, x0,
        args=(T_base_tcp_clean, T_cam_marker_clean, n_clean, rot_weight),
        method='trf', loss='huber', f_scale=0.002,
        ftol=1e-14, xtol=1e-14, gtol=1e-14, max_nfev=10000,
    )

    T_base_cam = _params_to_transform(result.x[:6])
    T_tcp_marker = _params_to_transform(result.x[6:12])

    T_base_cam[:3, :3] = _project_to_so3(T_base_cam[:3, :3])
    T_tcp_marker[:3, :3] = _project_to_so3(T_tcp_marker[:3, :3])

    rmse = _compute_position_rmse(T_base_cam, T_tcp_marker, T_base_tcp_arr, T_cam_marker_arr)
    rot_rmse = _compute_rotation_rmse(T_base_cam, T_tcp_marker, T_base_tcp_arr, T_cam_marker_arr)

    return T_base_cam, T_tcp_marker, rmse, rot_rmse
