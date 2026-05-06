#!/usr/bin/env python3
"""
手眼标定节点
============

提供手眼标定服务，支持手动和自动化标定流程。

Services:
    /calibration/start_calibration (std_srvs/Trigger): 启动手动标定（需手动移动机械臂）
    /calibration/record_sample (std_srvs/Trigger): 手动记录一个样本（备用触发）
    /calibration/delete_last_sample (std_srvs/Trigger): 删除最后一条样本
    /calibration/compute_calibration (std_srvs/Trigger): 计算标定结果
    /calibration/auto_calibrate (std_srvs/Trigger): 一键自动标定（自动移动+采集+计算）
    /calibration/stop_calibration (std_srvs/Trigger): 中止自动标定
    /calibration/enable_drag (std_srvs/SetBool): 开启或关闭手动拖动模式

Topics:
    Subscribed:
        /aruco/pose (geometry_msgs/PoseStamped): ArUco 标记位姿
        /robot/cartesian_pose (PoseStamped): 无 SDK 手动模式时 TCP（flangeInBase，与 xcore_controller 一致）
        /joint_states (sensor_msgs/JointState): 无 SDK 手动模式时关节角（弧度）
    Published:
        /calibration/status (std_msgs/String): 标定状态

Parameters:
    robot_ip (str): 机器人 IP 地址，默认从 $DEXBOT_ROBOT_IP 读取，fallback "192.168.2.84"
    max_samples (int): 最大采样数，默认 30
    min_samples (int): 最小采样数，默认 10
    output_file (str): 标定结果输出文件，默认 "config/calibration_result.yaml"
    settle_frames (int): ArUco 稳定判定帧数，默认 3
    settle_threshold (float): ArUco 稳定判定阈值（米），默认 0.005
    auto_vel_scale (float): 自动标定运动速度缩放，默认 0.2
    manual_enter_to_sample (bool): 手动模式下是否启用 Enter 逐点采样，默认 True
    manual_enable_drag (bool): 手动模式是否自动 enableDrag，默认 True。
        若为 False，启动手动标定时不连接 RobotController，位姿来自上述 ROS 话题，避免与
        xcore_controller 双开同一机器人 SDK 导致 move_joints 等服务长时间阻塞。
    manual_drag_space (str): 拖动空间，cartesian 或 joint
    manual_drag_type (str): 拖动类型，freely / translation / rotation
    manual_drag_enable_button (bool): 是否允许无按键直接拖动
    force_sdk_connect_on_manual_start (bool): 若 True，即使未开拖动也在 start 时连接 SDK（旧行为，可能与 xcore 冲突）

Author: Bryntt
Date: 2026-02
"""

import sys
import os
import threading
import time
import select
import csv
import json
from datetime import datetime
import rclpy
from rclpy.node import Node
from std_srvs.srv import Trigger
from std_srvs.srv import SetBool
from geometry_msgs.msg import PoseStamped
from std_msgs.msg import String
from sensor_msgs.msg import Image
from sensor_msgs.msg import JointState
import numpy as np
import yaml
from pathlib import Path
from scipy.spatial.transform import Rotation

from dexbot_bottom_layer.xcore_controller.robot_controller import RobotController
from dexbot_bottom_layer.lbot_catch.config import ToolOffsetConfig, StreamConfig
from .auto_calibration_quality import (
    choose_reliable_state_joints,
    is_transform_window_stable,
    max_joint_step_deg,
)
from .candidate_pose_sampling import generate_candidate_poses


def _as_bool(value):
    """Robust bool parsing for ROS params that may come as strings."""
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)):
        return value != 0
    if isinstance(value, str):
        return value.strip().lower() in ("1", "true", "t", "yes", "y", "on")
    return bool(value)


def matrix_to_lbot_pose(T):
    """
    Convert 4x4 transformation matrix to position and RPY.

    Args:
        T: 4x4 transformation matrix

    Returns:
        tuple: (position, rpy) where position is [x, y, z] and rpy is [roll, pitch, yaw]
    """
    position = T[:3, 3]
    rpy = Rotation.from_matrix(T[:3, :3]).as_euler("xyz", degrees=False)
    return position, rpy


def _rodrigues_to_matrix(rvec):
    """罗德里格斯向量 → 3x3 旋转矩阵（小角度 Taylor 展开，避免除零）"""
    theta = np.linalg.norm(rvec)
    if theta < 1e-8:
        # Taylor 展开：R ≈ I + [rvec]×（保留一阶项，误差 O(θ²)）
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


def _matrix_to_rodrigues(R_mat):
    """3x3 旋转矩阵 → 罗德里格斯向量"""
    return Rotation.from_matrix(R_mat).as_rotvec()


def _params_to_transform(params):
    """6 参数 (tx, ty, tz, rx, ry, rz) → 4x4 变换矩阵"""
    T = np.eye(4)
    T[:3, 3] = params[:3]
    T[:3, :3] = _rodrigues_to_matrix(params[3:6])
    return T


def _transform_to_params(T):
    """4x4 变换矩阵 → 6 参数"""
    params = np.zeros(6)
    params[:3] = T[:3, 3]
    params[3:6] = _matrix_to_rodrigues(T[:3, :3])
    return params


def _project_to_so3(R_mat):
    """将近似旋转矩阵投影回 SO(3)（SVD 正交化）"""
    U, _, Vt = np.linalg.svd(R_mat)
    R_proj = U @ Vt
    # 保证行列式为 +1（排除反射）
    if np.linalg.det(R_proj) < 0:
        U[:, -1] *= -1
        R_proj = U @ Vt
    return R_proj


def _compute_residuals_vectorized(x, T_base_tcp_arr, T_cam_marker_arr, n, rot_weight):
    """
    向量化残差计算。

    Args:
        x: 12 维参数向量
        T_base_tcp_arr: (n, 4, 4) 数组
        T_cam_marker_arr: (n, 4, 4) 数组
        n: 样本数
        rot_weight: 旋转残差权重（平衡平移和旋转的量纲差异）

    Returns:
        (6n,) 残差向量
    """
    T_bc = _params_to_transform(x[:6])
    T_tm = _params_to_transform(x[6:12])

    # 批量矩阵乘法：lhs[i] = T_base_tcp[i] @ T_tm, rhs[i] = T_bc @ T_cam_marker[i]
    lhs = T_base_tcp_arr @ T_tm  # (n, 4, 4)
    rhs = T_bc @ T_cam_marker_arr  # (n, 4, 4)，广播

    res = np.empty(6 * n)

    # 平移残差（向量化）
    t_err = lhs[:, :3, 3] - rhs[:, :3, 3]  # (n, 3)
    res[0::6] = t_err[:, 0]
    res[1::6] = t_err[:, 1]
    res[2::6] = t_err[:, 2]

    # 旋转残差（逐样本，无法完全向量化）
    for i in range(n):
        R_err = lhs[i, :3, :3] @ rhs[i, :3, :3].T
        rvec = _matrix_to_rodrigues(R_err)
        res[i * 6 + 3] = rvec[0] * rot_weight
        res[i * 6 + 4] = rvec[1] * rot_weight
        res[i * 6 + 5] = rvec[2] * rot_weight

    return res


def _compute_position_rmse(T_base_cam, T_tcp_marker, T_base_tcp_arr, T_cam_marker_arr):
    """向量化计算平移 RMSE"""
    lhs = T_base_tcp_arr @ T_tcp_marker  # (n, 4, 4)
    rhs = T_base_cam @ T_cam_marker_arr  # (n, 4, 4)
    t_err = lhs[:, :3, 3] - rhs[:, :3, 3]  # (n, 3)
    return np.sqrt(np.mean(np.sum(t_err ** 2, axis=1)))


def _compute_rotation_rmse(T_base_cam, T_tcp_marker, T_base_tcp_arr, T_cam_marker_arr):
    """计算旋转 RMSE（单位：度）"""
    lhs = T_base_tcp_arr @ T_tcp_marker  # (n, 4, 4)
    rhs = T_base_cam @ T_cam_marker_arr  # (n, 4, 4)
    n = len(T_base_tcp_arr)
    angles = np.empty(n)
    for i in range(n):
        R_err = lhs[i, :3, :3] @ rhs[i, :3, :3].T
        # 旋转角 = arccos((trace(R)-1)/2)，clamp 防止数值越界
        cos_angle = (np.trace(R_err) - 1.0) / 2.0
        cos_angle = np.clip(cos_angle, -1.0, 1.0)
        angles[i] = np.degrees(np.arccos(cos_angle))
    return np.sqrt(np.mean(angles ** 2))


def _try_opencv_init(R_base_tcp, t_base_tcp, R_cam_marker, t_cam_marker, method):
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


def solve_hand_eye_with_offset(robot_poses, camera_poses):
    """
    手眼标定 AX=YB 求解（多方法初始化 + 离群点剔除 + 加权 LM 优化）。

    Eye-on-base 场景：相机固定，ArUco 标记在 TCP 上。
    约束方程：T_base_tcp_i @ T_tcp_marker = T_base_cam @ T_cam_marker_i

    求解两个未知量：
    - T_base_cam：基坐标系 → 相机坐标系
    - T_tcp_marker：TCP → 标记坐标系

    算法流程：
    1. 多方法初始估计（Shah + Li），选残差最小的
    2. Leave-one-out 离群点剔除
    3. 加权 LM 优化（旋转/平移量纲平衡）
    4. 旋转矩阵 SVD 投影回 SO(3)

    Args:
        robot_poses: List of (position, rpy) tuples，机器人 TCP 位姿
        camera_poses: List of 4x4 transformation matrices，T_cam_marker

    Returns:
        tuple: (T_base_cam, T_tcp_marker, rmse, rot_rmse)
            - rmse: 平移 RMSE（米）
            - rot_rmse: 旋转 RMSE（度）
    """
    from scipy.optimize import least_squares
    import cv2

    n = len(robot_poses)
    if n < 3:
        raise ValueError(f"至少需要 3 组样本，当前只有 {n} 组")

    # --- 构建 T_base_tcp 矩阵数组 ---
    T_base_tcp_arr = np.zeros((n, 4, 4))
    for i, (pos, rpy) in enumerate(robot_poses):
        T_base_tcp_arr[i] = np.eye(4)
        T_base_tcp_arr[i, :3, :3] = Rotation.from_euler('xyz', rpy).as_matrix()
        T_base_tcp_arr[i, :3, 3] = np.array(pos)

    T_cam_marker_arr = np.array(camera_poses)

    # --- 多方法初始估计，选最优 ---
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
        # 所有 OpenCV 方法都失败，用粗略估计
        T_base_cam_init = np.eye(4)
        T_base_cam_init[:3, 3] = T_base_tcp_arr[0, :3, 3]
        T_tcp_marker_init = np.eye(4)
        T_tcp_marker_init[:3, 3] = [0, 0, -0.1]

    # --- Leave-one-out 离群点剔除 ---
    # 仅在样本数 >= 6 时执行（剔除后至少保留 min_samples 组）
    inlier_mask = np.ones(n, dtype=bool)
    if n >= 6:
        # 用初始估计计算每个样本的平移误差
        lhs_all = T_base_tcp_arr @ T_tcp_marker_init  # (n, 4, 4)
        rhs_all = T_base_cam_init @ T_cam_marker_arr  # (n, 4, 4)
        per_sample_err = np.linalg.norm(
            lhs_all[:, :3, 3] - rhs_all[:, :3, 3], axis=1
        )

        # MAD（中位绝对偏差）剔除，阈值 3.5 MAD
        median_err = np.median(per_sample_err)
        mad = np.median(np.abs(per_sample_err - median_err))
        if mad > 1e-10:
            threshold = median_err + 3.5 * 1.4826 * mad  # 1.4826 使 MAD 与标准差一致
            inlier_mask = per_sample_err < threshold
            # 至少保留 max(5, 原始数量的 70%) 个样本
            min_keep = max(5, int(n * 0.7))
            if np.sum(inlier_mask) < min_keep:
                # 按误差排序，保留最好的 min_keep 个
                sorted_idx = np.argsort(per_sample_err)
                inlier_mask[:] = False
                inlier_mask[sorted_idx[:min_keep]] = True

    T_base_tcp_clean = T_base_tcp_arr[inlier_mask]
    T_cam_marker_clean = T_cam_marker_arr[inlier_mask]
    n_clean = int(np.sum(inlier_mask))

    # --- 旋转权重估计（平衡平移和旋转残差的量纲）---
    # 用 T_tcp_marker 的平移范数作为特征长度（标记到 TCP 的距离），
    # 旋转误差 × 该距离 ≈ 标记处的平移误差，量纲自然平衡
    char_length = max(np.linalg.norm(T_tcp_marker_init[:3, 3]), 0.05)  # 下限 5cm，防止退化
    rot_weight = char_length

    # --- LM 优化 ---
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

    # --- SVD 投影回 SO(3)，保证旋转矩阵严格正交 ---
    T_base_cam[:3, :3] = _project_to_so3(T_base_cam[:3, :3])
    T_tcp_marker[:3, :3] = _project_to_so3(T_tcp_marker[:3, :3])

    # --- 计算 RMSE（全部样本，含被剔除的，便于对比）---
    rmse = _compute_position_rmse(T_base_cam, T_tcp_marker, T_base_tcp_arr, T_cam_marker_arr)
    rot_rmse = _compute_rotation_rmse(T_base_cam, T_tcp_marker, T_base_tcp_arr, T_cam_marker_arr)

    return T_base_cam, T_tcp_marker, rmse, rot_rmse


class HandEyeCalibrationNode(Node):
    """手眼标定节点"""

    def __init__(self):
        super().__init__("hand_eye_calibration_node")

        # 参数
        # robot_ip 的默认值遵循单一真相源：优先读取环境变量 DEXBOT_ROBOT_IP，
        # fallback 到 192.168.2.84。集中修改请见 config/robot_defaults.env。
        self.declare_parameter(
            "robot_ip", os.environ.get("DEXBOT_ROBOT_IP", "192.168.2.84")
        )
        self.declare_parameter("max_samples", 30)
        self.declare_parameter("min_samples", 10)
        self.declare_parameter("output_file",
                               os.path.expanduser("/home/kim/projects/dexbot_ros2_ws/src/config1/calibration_result.yaml"))
        self.declare_parameter("save_sample_data", True)
        self.declare_parameter("sample_log_file", "")
        self.declare_parameter("arm_type", "right")  # "right" 或 "left"
        # 全局 TCP 采样盒（米）：仅当 auto_workspace_relative=false，或相对模式尚未播种 ref 时生效。
        # 历史默认 [0.15,0.60] 偏「正向 x」工作台；负 x 工作区机械臂会误报「超出工作空间」。
        self.declare_parameter("x_min", 0.15)  # 米
        self.declare_parameter("x_max", 0.60)
        self.declare_parameter("y_min", -1.0)
        self.declare_parameter("y_max", 1.0)
        self.declare_parameter("z_min", -0.50)
        # 自动标定：候选位姿在关节空间相对当前角扰动，但 TCP 曾用固定基座框过滤。
        # 若机械臂在负 x 等区域而默认 x_min/x_max 为正值，会导致 0 个候选；开启相对框可避免。
        self.declare_parameter("auto_workspace_relative", True)
        self.declare_parameter("auto_workspace_half_extent_m", 0.45)
        # 关节扰动统一缩放：<1 则末端位移更小（仍为正运动学结果）
        self.declare_parameter("auto_joint_perturb_scale", 0.5)
        # 手动标定成功后写入关节复现文件；自动标定可读取该文件复现位姿
        self.declare_parameter("replay_poses_file", "")
        self.declare_parameter("save_manual_replay_poses", True)
        self.declare_parameter("replay_poses_output_file", "")
        # 自动标定参数
        self.declare_parameter("settle_frames", 3)
        self.declare_parameter("settle_threshold", 0.005)  # 米（放宽阈值，38mm 标记在远距离噪声 > 2mm）
        self.declare_parameter("settle_rot_threshold_deg", 1.0)  # 角度（连续帧旋转波动阈值）
        self.declare_parameter("auto_vel_scale", 0.2)
        self.declare_parameter("auto_start", False)  # 启动后自动开始标定
        # 与 calibration.launch、rs_launch 一致；勿与 Orbbec 话题混用
        self.declare_parameter("camera_image_topic", "/camera/camera/color/image_raw")
        self.declare_parameter("max_joint_step_deg", 20.0)  # 相邻标定点最大关节步长
        self.declare_parameter("state_sync_tol_deg", 2.0)  # 采样前状态与目标的最大允许偏差
        self.declare_parameter("state_sync_wait_sec", 3.0)  # 等待状态同步超时时间
        # 自动标定：move_to_joints 完成后、清 ArUco 缓存前的固定等待（秒），便于机械臂与相机稳定
        self.declare_parameter("auto_post_move_settle_sec", 3.0)
        # 严格回放模式：replay_poses_file 提供的点**原样**执行，
        # 不做 TCP 工作空间过滤 / 关节步长阈值 / 状态同步阈值的跳过；
        # ArUco 未检出时才跳过该点（否则根本没有相机对应采样）。
        self.declare_parameter("replay_strict", True)
        self.declare_parameter(
            "xcore_sdk_root",
            "src/dexbot_bottom_layer/dexbot_bottom_layer/xcoresdk_python-v0.5.1.ar_12",
        )
        self.declare_parameter("tcp_pose_coord_mode", "base")
        self.declare_parameter(
            "manual_enter_to_sample",
            True,
        )
        self.declare_parameter("manual_enable_drag", True)
        self.declare_parameter("manual_drag_space", "cartesian")
        self.declare_parameter("manual_drag_type", "freely")
        self.declare_parameter("manual_drag_enable_button", True)
        self.declare_parameter(
            "force_sdk_connect_on_manual_start",
            False,
        )

        self.robot_ip = self.get_parameter("robot_ip").value
        self.max_samples = self.get_parameter("max_samples").value
        self.min_samples = self.get_parameter("min_samples").value
        self.output_file = self.get_parameter("output_file").value
        self.save_sample_data = _as_bool(self.get_parameter("save_sample_data").value)
        self.sample_log_file = str(self.get_parameter("sample_log_file").value).strip()
        self.arm_type = self.get_parameter("arm_type").value
        self.x_min = self.get_parameter("x_min").value
        self.x_max = self.get_parameter("x_max").value
        self.y_min = self.get_parameter("y_min").value
        self.y_max = self.get_parameter("y_max").value
        self.z_min = self.get_parameter("z_min").value
        self.auto_workspace_relative = _as_bool(
            self.get_parameter("auto_workspace_relative").value
        )
        self.auto_workspace_half_extent_m = float(
            self.get_parameter("auto_workspace_half_extent_m").value
        )
        _ps = float(self.get_parameter("auto_joint_perturb_scale").value)
        self.auto_joint_perturb_scale = max(0.05, min(2.0, _ps))
        if abs(_ps - self.auto_joint_perturb_scale) > 1e-9:
            self.get_logger().warn(
                f"auto_joint_perturb_scale={_ps} 已钳位到 [0.05, 2.0] → {self.auto_joint_perturb_scale}"
            )
        self.replay_poses_file = str(self.get_parameter("replay_poses_file").value).strip()
        self.save_manual_replay_poses = _as_bool(
            self.get_parameter("save_manual_replay_poses").value
        )
        self.replay_poses_output_file = str(
            self.get_parameter("replay_poses_output_file").value
        ).strip()
        self._auto_workspace_ref = None
        self.settle_frames = self.get_parameter("settle_frames").value
        self.settle_threshold = self.get_parameter("settle_threshold").value
        self.settle_rot_threshold_deg = self.get_parameter("settle_rot_threshold_deg").value
        self.auto_vel_scale = self.get_parameter("auto_vel_scale").value
        self.auto_start = _as_bool(self.get_parameter("auto_start").value)
        self.camera_image_topic = str(self.get_parameter("camera_image_topic").value)
        self.max_joint_step_deg = self.get_parameter("max_joint_step_deg").value
        self.state_sync_tol_deg = self.get_parameter("state_sync_tol_deg").value
        self.state_sync_wait_sec = self.get_parameter("state_sync_wait_sec").value
        self.auto_post_move_settle_sec = float(
            self.get_parameter("auto_post_move_settle_sec").value
        )
        self.replay_strict = _as_bool(self.get_parameter("replay_strict").value)
        # 标识当前候选是否来自 replay 文件（影响跳过逻辑）
        self._last_candidate_source = "perturb"
        self.xcore_sdk_root = str(self.get_parameter("xcore_sdk_root").value).strip()
        self.tcp_pose_coord_mode = str(
            self.get_parameter("tcp_pose_coord_mode").value
        ).strip().lower()
        self.manual_enter_to_sample = _as_bool(
            self.get_parameter("manual_enter_to_sample").value
        )
        self.manual_enable_drag = _as_bool(
            self.get_parameter("manual_enable_drag").value
        )
        self.manual_drag_space = str(
            self.get_parameter("manual_drag_space").value
        ).strip().lower()
        self.manual_drag_type = str(
            self.get_parameter("manual_drag_type").value
        ).strip().lower()
        self.manual_drag_enable_button = _as_bool(
            self.get_parameter("manual_drag_enable_button").value
        )
        self.force_sdk_connect_on_manual_start = _as_bool(
            self.get_parameter("force_sdk_connect_on_manual_start").value
        )
        if self.tcp_pose_coord_mode not in ("base", "arm_local"):
            self.get_logger().warn(
                f"未知 tcp_pose_coord_mode='{self.tcp_pose_coord_mode}'，回退为 'base'"
            )
            self.tcp_pose_coord_mode = "base"
        if self.manual_drag_space not in ("cartesian", "joint"):
            self.get_logger().warn(
                f"未知 manual_drag_space='{self.manual_drag_space}'，回退为 'cartesian'"
            )
            self.manual_drag_space = "cartesian"
        if self.manual_drag_type not in ("freely", "translation", "rotation"):
            self.get_logger().warn(
                f"未知 manual_drag_type='{self.manual_drag_type}'，回退为 'freely'"
            )
            self.manual_drag_type = "freely"

        self._apply_xcore_sdk_env()

        # 标定数据
        self.robot_poses = []
        self.camera_poses = []
        self.sample_records = []
        self._sample_lock = threading.Lock()
        self.is_collecting = False
        self.robot_controller = None
        self._manual_input_thread = None
        self._manual_input_stop = threading.Event()
        self._stdin_interactive = (
            sys.stdin is not None and hasattr(sys.stdin, "isatty") and sys.stdin.isatty()
        )
        self._manual_drag_enabled = False
        # 无 RobotController 时：从 xcore_controller 发布的话题缓存末端位姿与关节（避免双开 SDK）
        self._robot_ros_state_lock = threading.Lock()
        self._cached_tcp_pose6 = None  # (6,) base 系 xyz + rpy(xyz)
        self._cached_joints_rad = None  # (7,)

        # 最新的 ArUco 位姿 + 稳定性检测用的历史缓冲（4x4 位姿矩阵窗口）
        self.latest_aruco_pose = None
        self._aruco_history = []
        self._aruco_lock = threading.Lock()

        # 自动标定控制
        self._auto_stop = False
        self._auto_thread = None

        # 服务
        self.start_calib_srv = self.create_service(
            Trigger, "/calibration/start_calibration", self.start_calibration_callback
        )

        self.compute_calib_srv = self.create_service(
            Trigger,
            "/calibration/compute_calibration",
            self.compute_calibration_callback,
        )

        self.auto_calib_srv = self.create_service(
            Trigger, "/calibration/auto_calibrate", self.auto_calibrate_callback
        )

        self.stop_calib_srv = self.create_service(
            Trigger, "/calibration/stop_calibration", self.stop_calibration_callback
        )
        self.record_sample_srv = self.create_service(
            Trigger, "/calibration/record_sample", self.record_sample_callback
        )
        self.delete_last_sample_srv = self.create_service(
            Trigger, "/calibration/delete_last_sample", self.delete_last_sample_callback
        )

        self.enable_drag_srv = self.create_service(
            SetBool, "/calibration/enable_drag", self.enable_drag_callback
        )

        # 订阅器
        self.aruco_sub = self.create_subscription(
            PoseStamped, "/aruco/pose", self.aruco_callback, 10
        )

        # 发布器
        self.status_pub = self.create_publisher(String, "/calibration/status", 10)

        # 兼容 launch: 通过 topic 接收“s/Enter/d/q”命令
        self.command_sub = self.create_subscription(
            String,
            "/calibration/manual_command",
            self.manual_command_callback,
            10,
        )
        self._ros_tcp_pose_sub = self.create_subscription(
            PoseStamped,
            "/robot/cartesian_pose",
            self._ros_cartesian_pose_callback,
            10,
        )
        self._ros_joint_sub = self.create_subscription(
            JointState,
            "/joint_states",
            self._ros_joint_states_callback,
            10,
        )

        self.get_logger().info("手眼标定节点已启动")
        self.get_logger().info(f"机器人 IP: {self.robot_ip}")
        self.get_logger().info(f"采样范围: {self.min_samples}-{self.max_samples}")
        if self.tcp_pose_coord_mode == "base":
            self.get_logger().info(
                f"工作空间约束(base): x=[{self.x_min:.2f}, {self.x_max:.2f}], "
                f"y=[{self.y_min:.2f}, {self.y_max:.2f}], "
                f"z>={self.z_min:.2f}"
            )
        else:
            self.get_logger().info(
                f"工作空间约束(arm_local): x=[{self.x_min:.2f}, {self.x_max:.2f}], "
                f"y=[{self.y_min:.2f}, {self.y_max:.2f}], "
                f"z>={self.z_min:.2f}"
            )
        if self.auto_workspace_relative:
            self.get_logger().info(
                "相对工作空间模式: 自动标定以自动流程开始时的 TCP 为中心；"
                "手动标定在调用 /calibration/start_calibration 成功后，以当时 TCP(base) 为中心 "
                f"±{self.auto_workspace_half_extent_m:.2f}m（xyz），并保留 z 全局下限。"
                " 在此之前日志里打印的全局 x/y 框仅作参考。"
            )
        self.get_logger().info(
            f"自动标定关节扰动缩放: {self.auto_joint_perturb_scale:.2f} "
            "(1.0≈原最大单关节约±20°；调小则末端位移更小，标定视角变化也更小)"
        )
        self.get_logger().info(
            f"TCP 采样坐标系: {self.tcp_pose_coord_mode}"
        )
        self.get_logger().info(
            f"手动采样模式: {'Enter按键采样' if self.manual_enter_to_sample else '仅服务触发采样'}"
        )
        self.get_logger().info(
            "手动拖动模式: "
            f"{'自动enableDrag' if self.manual_enable_drag else '不自动enableDrag'} "
            f"(space={self.manual_drag_space}, type={self.manual_drag_type}, "
            f"enable_button={self.manual_drag_enable_button})"
        )
        self.get_logger().info(
            f"xCore SDK root: {self.xcore_sdk_root or '(未设置)'}"
        )
        self.get_logger().info(
            f"稳定阈值: 平移<{self.settle_threshold:.4f}m, 旋转<{self.settle_rot_threshold_deg:.2f}° "
            f"(连续{self.settle_frames}帧)"
        )
        self.get_logger().info(
            f"质量门限: 关节步长<={self.max_joint_step_deg:.1f}°, "
            f"状态同步误差<={self.state_sync_tol_deg:.1f}° ({self.state_sync_wait_sec:.1f}s), "
            f"运动后静置 {self.auto_post_move_settle_sec:.1f}s"
        )
        if self.save_sample_data:
            if self.sample_log_file:
                self.get_logger().info(f"样本记录开启: {self.sample_log_file}")
            else:
                self.get_logger().info("样本记录开启: 自动命名（与 output_file 同目录）")
        else:
            self.get_logger().info("样本记录关闭")
        if self.replay_poses_file:
            self.get_logger().info(
                f"自动标定若存在回放文件则优先使用: {self.replay_poses_file}"
            )
        if self.save_manual_replay_poses:
            self.get_logger().info(
                "手动标定成功后默认写入关节复现 JSON（与 output_file 同目录，"
                "如 calibration_result_replay_poses.json；可用 replay_poses_output_file 覆盖路径）"
            )

        # auto_start: 等相机就绪后自动启动标定
        self._camera_ready = False
        if self.auto_start:
            self.get_logger().info("auto_start=True，等待相机出图后自动开始标定...")
            # 订阅相机图像，收到第一帧后触发标定
            self._camera_wait_sub = self.create_subscription(
                Image, self.camera_image_topic, self._camera_ready_callback, 1)
            # 超时保护：120 秒后如果相机还没出图，也尝试启动
            self._auto_start_timer = self.create_timer(120.0, self._auto_start_callback)

    def _camera_ready_callback(self, msg):
        """收到第一帧相机图像，触发自动标定"""
        if self._camera_ready:
            return
        self._camera_ready = True
        self.get_logger().info("相机已出图，3 秒后开始标定...")
        # 销毁等待订阅，避免持续回调
        self.destroy_subscription(self._camera_wait_sub)
        self._camera_wait_sub = None
        # 取消超时定时器
        if self._auto_start_timer is not None:
            self._auto_start_timer.cancel()
        # 延迟 3 秒再连接机器人（让相机稳定出图）
        self._auto_start_timer = self.create_timer(3.0, self._auto_start_callback)

    def _auto_start_callback(self):
        """auto_start 定时器回调，只触发一次"""
        self._auto_start_timer.cancel()
        self.get_logger().info("自动标定启动中...")
        try:
            self._ensure_connected()
            # auto_start 走自动模式，不使用拖动
            self._disable_manual_drag()
        except Exception as e:
            self.get_logger().error(f"连接机器人失败: {e}")
            return

        self.robot_poses = []
        self.camera_poses = []
        with self._sample_lock:
            self.sample_records = []
        self._auto_stop = False

        self._auto_thread = threading.Thread(
            target=self._run_auto_calibration, daemon=True
        )
        self._auto_thread.start()

    def _apply_xcore_sdk_env(self):
        """确保 RobotController 使用指定 xCore SDK 路径。"""
        if self.xcore_sdk_root:
            os.environ["DEXBOT_XCORE_SDK_ROOT"] = self.xcore_sdk_root

    @staticmethod
    def _check_xcore_ec(ec: dict, action: str) -> None:
        """检查 xCore ec 字典，非 0 则抛错。"""
        if not isinstance(ec, dict):
            return
        code = ec.get("ec", 0)
        try:
            code = int(code)
        except Exception:
            code = 0
        if code != 0:
            msg = str(ec.get("message", "")).strip()
            raise RuntimeError(f"{action} 失败: ec={code}, message={msg}")

    def _get_xcore_raw_robot_for_drag(self):
        """返回 (backend, xcore_module, raw_robot)。非 xCore 后端返回 (None, None, None)。"""
        if self.robot_controller is None or self.robot_controller.robot is None:
            return None, None, None

        robot = self.robot_controller.robot
        backend = getattr(robot, "_backend", None)
        if backend is None:
            if str(getattr(robot, "backend_name", "")).strip().lower() == "xcore":
                backend = robot
            else:
                return None, None, None

        if str(getattr(backend, "backend_name", "")).strip().lower() != "xcore":
            return None, None, None

        return backend, getattr(backend, "_xcore", None), getattr(backend, "_robot", None)

    def _enable_manual_drag(self):
        """手动采样模式下主动开启 xCore 拖动。"""
        if not self.manual_enable_drag:
            return
        if self._manual_drag_enabled:
            return

        backend, xcore, raw_robot = self._get_xcore_raw_robot_for_drag()
        if backend is None or xcore is None or raw_robot is None:
            raise RuntimeError("当前连接不是 xCore 后端，无法开启手动拖动模式(enableDrag)")

        stop_follow = getattr(backend, "_stop_follow", None)
        if callable(stop_follow):
            try:
                stop_follow()
            except Exception:
                pass

        space_map = {
            "cartesian": xcore.DragParameterSpace.cartesianSpace,
            "joint": xcore.DragParameterSpace.jointSpace,
        }
        type_map = {
            "freely": xcore.DragParameterType.freely,
            "translation": xcore.DragParameterType.translationOnly,
            "rotation": xcore.DragParameterType.rotationOnly,
        }

        # 用户组合优先，其次走兼容兜底组合
        trials = [
            (
                space_map[self.manual_drag_space],
                type_map[self.manual_drag_type],
                bool(self.manual_drag_enable_button),
            ),
            (
                xcore.DragParameterSpace.cartesianSpace,
                xcore.DragParameterType.freely,
                True,
            ),
            (
                xcore.DragParameterSpace.cartesianSpace,
                xcore.DragParameterType.freely,
                False,
            ),
            (
                xcore.DragParameterSpace.jointSpace,
                xcore.DragParameterType.freely,
                True,
            ),
            (
                xcore.DragParameterSpace.jointSpace,
                xcore.DragParameterType.freely,
                False,
            ),
        ]

        unique_trials = []
        seen = set()
        def _enum_int(v):
            base = getattr(v, "value", v)
            try:
                return int(base)
            except Exception:
                return str(base)
        for space, dtype, btn in trials:
            key = (
                _enum_int(space),
                _enum_int(dtype),
                bool(btn),
            )
            if key in seen:
                continue
            seen.add(key)
            unique_trials.append((space, dtype, btn))

        errors = []
        for space, dtype, btn in unique_trials:
            try:
                ec = {}
                raw_robot.setMotionControlMode(
                    xcore.MotionControlMode.NrtCommandMode, ec
                )
                self._check_xcore_ec(ec, "setMotionControlMode(NrtCommandMode)")

                ec = {}
                raw_robot.setOperateMode(xcore.OperateMode.manual, ec)
                self._check_xcore_ec(ec, "setOperateMode(manual)")

                ec = {}
                raw_robot.setPowerState(False, ec)
                self._check_xcore_ec(ec, "setPowerState(off)")

                ec = {}
                raw_robot.moveReset(ec)
                self._check_xcore_ec(ec, "moveReset")

                ec = {}
                raw_robot.enableDrag(space, dtype, ec, bool(btn))
                self._check_xcore_ec(ec, "enableDrag")

                self._manual_drag_enabled = True
                self.get_logger().info(
                    "手动拖动模式已开启(enableDrag): "
                    f"space={self.manual_drag_space}, type={self.manual_drag_type}, "
                    f"enable_button={self.manual_drag_enable_button}"
                )
                return
            except Exception as e:
                errors.append(str(e))

        detail = "\n  - ".join(errors) if errors else "未知错误"
        raise RuntimeError(f"enableDrag 开启失败:\n  - {detail}")

    def _disable_manual_drag(self):
        """关闭手动拖动模式（best-effort）。"""
        if not self._manual_drag_enabled:
            return

        _, _, raw_robot = self._get_xcore_raw_robot_for_drag()
        try:
            if raw_robot is None:
                return
            ec = {}
            raw_robot.disableDrag(ec)
            self._check_xcore_ec(ec, "disableDrag")
            self.get_logger().info("手动拖动模式已关闭(disableDrag)")
        except Exception as e:
            self.get_logger().warn(f"关闭手动拖动模式失败: {e}")
        finally:
            self._manual_drag_enabled = False

    def aruco_callback(self, msg):
        """接收 ArUco 位姿"""
        # 转换为 4x4 变换矩阵
        T = np.eye(4)

        # 位置
        T[0, 3] = msg.pose.position.x
        T[1, 3] = msg.pose.position.y
        T[2, 3] = msg.pose.position.z

        # 旋转（从四元数）
        quat = [
            msg.pose.orientation.x,
            msg.pose.orientation.y,
            msg.pose.orientation.z,
            msg.pose.orientation.w,
        ]
        T[:3, :3] = Rotation.from_quat(quat).as_matrix()

        with self._aruco_lock:
            self.latest_aruco_pose = T
            self._aruco_history.append(T.copy())
            # 只保留最近 settle_frames 帧
            if len(self._aruco_history) > self.settle_frames:
                self._aruco_history.pop(0)

        # 手动模式下由 Enter / 服务触发采样，这里不按帧自动记录

    @staticmethod
    def _pose_stamped_to_tcp6_xyz_rpy(msg: PoseStamped):
        """PoseStamped → [x,y,z,rx,ry,rz]，旋转为 intrinsic xyz 欧拉（与 xcore 发布约定一致）。"""
        p = msg.pose.position
        quat = [
            msg.pose.orientation.x,
            msg.pose.orientation.y,
            msg.pose.orientation.z,
            msg.pose.orientation.w,
        ]
        rpy = Rotation.from_quat(quat).as_euler("xyz", degrees=False)
        return np.array(
            [float(p.x), float(p.y), float(p.z), float(rpy[0]), float(rpy[1]), float(rpy[2])],
            dtype=float,
        )

    @staticmethod
    def _joint_state_positions_rad7(msg: JointState):
        """从 JointState 取出 7 轴弧度数组；name 含 joint_1..7 时按序号排序。"""
        if not msg.position or len(msg.position) != 7:
            return None
        if msg.name and len(msg.name) == 7:
            name_to_pos = {str(n): float(p) for n, p in zip(msg.name, msg.position)}
            out = []
            for i in range(1, 8):
                key = f"joint_{i}"
                if key not in name_to_pos:
                    return np.asarray(msg.position, dtype=float).reshape(-1)
                out.append(name_to_pos[key])
            return np.asarray(out, dtype=float).reshape(-1)
        return np.asarray(msg.position, dtype=float).reshape(-1)

    def _ros_cartesian_pose_callback(self, msg: PoseStamped):
        try:
            tcp6 = self._pose_stamped_to_tcp6_xyz_rpy(msg)
            with self._robot_ros_state_lock:
                self._cached_tcp_pose6 = tcp6
        except Exception:
            pass

    def _ros_joint_states_callback(self, msg: JointState):
        arr = self._joint_state_positions_rad7(msg)
        if arr is None:
            return
        with self._robot_ros_state_lock:
            self._cached_joints_rad = arr

    def _wait_ros_kinematics_cache(self, timeout_sec: float = 2.0) -> bool:
        """等待至少收到一帧 TCP + 关节（无 SDK 手动模式播种 / 采样前）。"""
        t0 = time.monotonic()
        while time.monotonic() - t0 < timeout_sec:
            with self._robot_ros_state_lock:
                if self._cached_tcp_pose6 is not None and self._cached_joints_rad is not None:
                    return True
            time.sleep(0.05)
        return False

    def _is_in_workspace(self, tcp_pos):
        """检查 TCP 位置是否在标定工作空间内"""
        x, y, z = tcp_pos[0], tcp_pos[1], tcp_pos[2]
        ref = getattr(self, "_auto_workspace_ref", None)
        if ref is not None:
            m = self.auto_workspace_half_extent_m
            if abs(x - ref[0]) > m:
                return False, (
                    f"相对框: Δx={x - ref[0]:.3f}m 超出 ±{m:.2f}m "
                    f"(中心 x={ref[0]:.3f})"
                )
            if abs(y - ref[1]) > m:
                return False, (
                    f"相对框: Δy={y - ref[1]:.3f}m 超出 ±{m:.2f}m "
                    f"(中心 y={ref[1]:.3f})"
                )
            if abs(z - ref[2]) > m:
                return False, (
                    f"相对框: Δz={z - ref[2]:.3f}m 超出 ±{m:.2f}m "
                    f"(中心 z={ref[2]:.3f})"
                )
            if z < self.z_min:
                return False, f"z={z:.3f} 低于全局下限 {self.z_min:.2f}"
            return True, ""

        if x < self.x_min or x > self.x_max:
            return False, f"x={x:.3f} 超出 [{self.x_min:.2f}, {self.x_max:.2f}]"
        if y < self.y_min or y > self.y_max:
            return False, f"y={y:.3f} 超出 [{self.y_min:.2f}, {self.y_max:.2f}]"
        if z < self.z_min:
            return False, f"z={z:.3f} 低于 {self.z_min:.2f}"
        return True, ""

    def _seed_manual_workspace_center_from_robot(self) -> None:
        """手动标定 start_calibration 成功后：在相对模式下以当前 TCP(base) 为采样立方体中心。

        否则 record_sample 仍走全局 x_min/x_max（默认 0.15~0.60），负 x 构型会全部被拒。
        """
        if not self.auto_workspace_relative:
            return
        try:
            pose = None
            if self.robot_controller is not None:
                pose = self.robot_controller.get_current_pose(coord_mode="base")
                if pose is None:
                    joints_try = self.robot_controller.get_current_joints()
                    fk = self.robot_controller.make_fk_func(coord_mode="base")
                    if joints_try is not None and fk is not None:
                        pose = fk(np.asarray(joints_try, dtype=float).reshape(-1))
            else:
                if self._wait_ros_kinematics_cache(timeout_sec=3.0):
                    with self._robot_ros_state_lock:
                        if self._cached_tcp_pose6 is not None:
                            pose = self._cached_tcp_pose6.copy()
                else:
                    self.get_logger().warn(
                        "相对工作空间播种：在超时内未收到 /robot/cartesian_pose 与 /joint_states，"
                        "请确认 xcore_controller_node 已启动并发布上述话题。"
                    )
            if pose is not None and len(pose) >= 3:
                self._auto_workspace_ref = np.asarray(pose[:3], dtype=float).copy()
                self.get_logger().info(
                    "手动标定相对工作空间已锁定：以当前 TCP(base) 为中心 "
                    f"({self._auto_workspace_ref[0]:.3f}, {self._auto_workspace_ref[1]:.3f}, "
                    f"{self._auto_workspace_ref[2]:.3f}) m，半边长 "
                    f"±{self.auto_workspace_half_extent_m:.2f} m（z 仍不得低于 z_min={self.z_min:.2f}）。"
                    " 若要坚持全局盒，请设参数 auto_workspace_relative:=false 并调整 x_min/x_max。"
                )
            else:
                self.get_logger().warn(
                    "无法获取当前 TCP(base) 以锁定手动相对工作空间，record_sample 将仍使用全局 x/y/z 框。"
                )
        except Exception as e:
            self.get_logger().warn(
                f"锁定手动相对工作空间失败: {e}；record_sample 将仍使用全局 x/y/z 框。"
            )

    def collect_sample(self):
        """采集一个标定样本（手动模式，用 UDP/API 状态获取位姿）。

        Returns:
            tuple[bool, str]: (是否成功, 失败时的可读原因；成功时第二项为空字符串)
        """
        with self._aruco_lock:
            if self.latest_aruco_pose is None:
                msg = (
                    "未收到 ArUco：标定节点内 latest_aruco_pose 为空（请确认与 aruco_detector "
                    "在同一 ROS_DOMAIN、且 /aruco/pose 有数据）"
                )
                self.get_logger().warn(msg)
                return False, msg

        if self.robot_controller is not None:
            # 获取机器人 TCP 位姿（与自动模式一致：笛卡尔失败时用当前关节 FK）
            tcp_pose = self.robot_controller.get_current_pose(
                coord_mode=self.tcp_pose_coord_mode
            )
            if tcp_pose is None:
                joints_try = self.robot_controller.get_current_joints()
                if joints_try is not None:
                    fk_func = self.robot_controller.make_fk_func(
                        coord_mode=self.tcp_pose_coord_mode
                    )
                    if fk_func is not None:
                        try:
                            tcp_pose = fk_func(
                                np.asarray(joints_try, dtype=float).reshape(-1)
                            )
                        except Exception as e:
                            self.get_logger().warning(f"手动采样 FK 回退失败: {e}")
                            tcp_pose = None
            if tcp_pose is None:
                msg = (
                    "无法获取 TCP 位姿：get_cartesian_pose 与「当前关节→FK」均失败。"
                    "若机械臂仅由 ROS/xcore_controller 驱动，请确认 hand_eye 节点的 robot_ip "
                    "与本机可收到机器人状态（UDP/API），或与示教器同一控制源。"
                )
                self.get_logger().error(msg)
                return False, msg

            tcp_pose_base = self.robot_controller.get_current_pose(coord_mode="base")
            if tcp_pose_base is None and self.tcp_pose_coord_mode == "base":
                tcp_pose_base = tcp_pose.copy()
            if tcp_pose_base is None:
                fk_base = self.robot_controller.make_fk_func(coord_mode="base")
                joints_b = self.robot_controller.get_current_joints()
                if fk_base is not None and joints_b is not None:
                    try:
                        tcp_pose_base = fk_base(
                            np.asarray(joints_b, dtype=float).reshape(-1)
                        )
                    except Exception:
                        tcp_pose_base = None

            joints_rad = self.robot_controller.get_current_joints()
            if joints_rad is not None:
                joints_rad = np.asarray(joints_rad, dtype=float).reshape(-1)
            else:
                joints_rad = None
        else:
            # 无直连 SDK：与 xcore_controller 共用 ROS 状态，避免双连接卡死 move_joints
            if self.tcp_pose_coord_mode != "base":
                msg = (
                    "无 RobotController 时仅支持 tcp_pose_coord_mode:=base（当前为 "
                    f"'{self.tcp_pose_coord_mode}'）。请改参数或启用 manual_enable_drag 并直连 SDK。"
                )
                self.get_logger().error(msg)
                return False, msg
            if not self._wait_ros_kinematics_cache(timeout_sec=2.0):
                msg = (
                    "无法从 ROS 读取机器人状态：未收到 /robot/cartesian_pose 与 /joint_states。"
                    "请确认 xcore_controller_node 在运行且话题有数据。"
                )
                self.get_logger().error(msg)
                return False, msg
            with self._robot_ros_state_lock:
                tcp_pose = (
                    self._cached_tcp_pose6.copy()
                    if self._cached_tcp_pose6 is not None
                    else None
                )
                joints_rad = (
                    self._cached_joints_rad.copy()
                    if self._cached_joints_rad is not None
                    else None
                )
            if tcp_pose is None:
                msg = "内部错误：ROS 缓存 TCP 为空"
                return False, msg
            tcp_pose_base = tcp_pose.copy()

        return self._record_sample(
            tcp_pose[:3],
            tcp_pose[3:6],
            sample_mode="manual",
            tcp_pose_base=tcp_pose_base,
            joints_rad=joints_rad,
        )

    def _collect_sample_with_fk(self, target_joints_rad):
        """采集标定样本（自动模式，用目标关节角 FK 计算位姿，避免 UDP 过时）"""
        with self._aruco_lock:
            if self.latest_aruco_pose is None:
                self.get_logger().warn("未检测到 ArUco 标记")
                return False, "无 ArUco"

        fk_func = self.robot_controller.make_fk_func(
            coord_mode=self.tcp_pose_coord_mode
        )
        tcp_pose = fk_func(target_joints_rad)
        if tcp_pose is None:
            self.get_logger().error("FK 计算失败")
            return False, "FK 计算 tcp_pose 失败"

        tcp_pose_base = None
        fk_func_base = self.robot_controller.make_fk_func(coord_mode="base")
        if fk_func_base is not None:
            tcp_pose_base = fk_func_base(target_joints_rad)
        if tcp_pose_base is None and self.tcp_pose_coord_mode == "base":
            tcp_pose_base = tcp_pose.copy()

        return self._record_sample(
            tcp_pose[:3],
            tcp_pose[3:6],
            sample_mode="auto",
            tcp_pose_base=tcp_pose_base,
            joints_rad=np.asarray(target_joints_rad, dtype=float).reshape(-1),
        )

    def _record_sample(
        self,
        tcp_pos,
        tcp_rpy,
        sample_mode="manual",
        tcp_pose_base=None,
        joints_rad=None,
    ):
        """记录一个标定样本。

        Returns:
            tuple[bool, str]: 成功 (True, "")；失败时 (False, 人类可读原因)。
        """
        with self._aruco_lock:
            aruco_pose = (
                self.latest_aruco_pose.copy()
                if self.latest_aruco_pose is not None
                else None
            )
        if aruco_pose is None:
            msg = "采样瞬间无 ArUco 位姿（与采集开始之间可能丢失检测）"
            self.get_logger().warning(msg)
            return False, msg

        in_ws, reason = self._is_in_workspace(tcp_pos)
        if not in_ws:
            msg = f"样本超出工作空间: {reason}"
            self.get_logger().warning(msg)
            return False, msg

        # 记录数据
        self.robot_poses.append((tcp_pos, tcp_rpy))
        self.camera_poses.append(aruco_pose)
        self._append_sample_record(
            tcp_pos=tcp_pos,
            tcp_rpy=tcp_rpy,
            tcp_pose_base=tcp_pose_base,
            aruco_pose=aruco_pose,
            sample_mode=sample_mode,
            joints_rad=joints_rad,
        )

        count = len(self.robot_poses)
        self.get_logger().info(f"采集样本 {count}/{self.max_samples}")
        self.get_logger().info(
            f"  TCP: [{tcp_pos[0]:.4f}, {tcp_pos[1]:.4f}, {tcp_pos[2]:.4f}]"
        )
        self.get_logger().info(
            f"  RPY: [{np.degrees(tcp_rpy[0]):.2f}, "
            f"{np.degrees(tcp_rpy[1]):.2f}, {np.degrees(tcp_rpy[2]):.2f}]°"
        )
        if tcp_pose_base is not None:
            self.get_logger().info(
                f"  TCP(base): [{tcp_pose_base[0]:.4f}, {tcp_pose_base[1]:.4f}, {tcp_pose_base[2]:.4f}]"
            )
            self.get_logger().info(
                "  TCP RPY(base): "
                f"[{np.degrees(tcp_pose_base[3]):.2f}, {np.degrees(tcp_pose_base[4]):.2f}, "
                f"{np.degrees(tcp_pose_base[5]):.2f}]°"
            )
        aruco_rot = Rotation.from_matrix(aruco_pose[:3, :3]).as_euler("xyz", degrees=True)
        self.get_logger().info(
            f"  ArUco(cam): [{aruco_pose[0, 3]:.4f}, {aruco_pose[1, 3]:.4f}, {aruco_pose[2, 3]:.4f}]"
        )
        self.get_logger().info(
            f"  ArUco RPY(cam): [{aruco_rot[0]:.2f}, {aruco_rot[1]:.2f}, {aruco_rot[2]:.2f}]°"
        )

        # 发布状态
        status_msg = String()
        status_msg.data = f"collecting:{count}/{self.max_samples}"
        self.status_pub.publish(status_msg)

        return True, ""

    def _append_sample_record(
        self,
        tcp_pos,
        tcp_rpy,
        aruco_pose,
        sample_mode,
        tcp_pose_base=None,
        joints_rad=None,
    ):
        """缓存样本原始数据，后续统一写盘。"""
        rot = Rotation.from_matrix(aruco_pose[:3, :3])
        aruco_quat = rot.as_quat()  # [x, y, z, w]
        aruco_rpy = rot.as_euler("xyz", degrees=False)
        if tcp_pose_base is None:
            tcp_pose_base = [None] * 6

        with self._sample_lock:
            idx = len(self.sample_records) + 1
            self.sample_records.append(
                {
                    "sample_idx": idx,
                    "timestamp_iso": datetime.now().isoformat(timespec="milliseconds"),
                    "timestamp_unix": float(time.time()),
                    "sample_mode": sample_mode,
                    "tcp_coord_mode": self.tcp_pose_coord_mode,
                    "tcp_pos_m": [float(v) for v in tcp_pos],
                    "tcp_rpy_rad": [float(v) for v in tcp_rpy],
                    "tcp_rpy_deg": [float(v) for v in np.degrees(tcp_rpy)],
                    "tcp_base_pos_m": [
                        float(tcp_pose_base[0]) if tcp_pose_base[0] is not None else None,
                        float(tcp_pose_base[1]) if tcp_pose_base[1] is not None else None,
                        float(tcp_pose_base[2]) if tcp_pose_base[2] is not None else None,
                    ],
                    "tcp_base_rpy_rad": [
                        float(tcp_pose_base[3]) if tcp_pose_base[3] is not None else None,
                        float(tcp_pose_base[4]) if tcp_pose_base[4] is not None else None,
                        float(tcp_pose_base[5]) if tcp_pose_base[5] is not None else None,
                    ],
                    "tcp_base_rpy_deg": [
                        float(np.degrees(tcp_pose_base[3])) if tcp_pose_base[3] is not None else None,
                        float(np.degrees(tcp_pose_base[4])) if tcp_pose_base[4] is not None else None,
                        float(np.degrees(tcp_pose_base[5])) if tcp_pose_base[5] is not None else None,
                    ],
                    "aruco_t_m": [float(v) for v in aruco_pose[:3, 3]],
                    "aruco_quat_xyzw": [float(v) for v in aruco_quat],
                    "aruco_rpy_rad": [float(v) for v in aruco_rpy],
                    "aruco_rpy_deg": [float(v) for v in np.degrees(aruco_rpy)],
                    "aruco_T_cam_marker": aruco_pose.tolist(),
                }
            )
            if joints_rad is not None and joints_rad.size == 7:
                jr = [float(v) for v in joints_rad.flat]
                self.sample_records[-1]["joint_positions_rad"] = jr
                self.sample_records[-1]["joint_positions_deg"] = [
                    float(v) for v in np.degrees(joints_rad.flat)
                ]

    def _resolve_sample_log_paths(self):
        """计算样本日志路径 (csv_path, json_path)。"""
        if self.sample_log_file:
            csv_path = Path(self.sample_log_file).expanduser()
            if csv_path.suffix.lower() != ".csv":
                csv_path = csv_path.with_suffix(".csv")
        else:
            output_path = Path(self.output_file).expanduser()
            csv_path = output_path.with_name(f"{output_path.stem}_samples.csv")
        return csv_path, csv_path.with_suffix(".json")

    def _save_sample_data(self, reason):
        """保存样本数据到 CSV + JSON（JSON 包含完整矩阵）。"""
        if not self.save_sample_data:
            return None

        with self._sample_lock:
            records = list(self.sample_records)

        if not records:
            return None

        try:
            csv_path, json_path = self._resolve_sample_log_paths()
            csv_path.parent.mkdir(parents=True, exist_ok=True)

            with open(csv_path, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(
                    [
                        "sample_idx",
                        "timestamp_iso",
                        "timestamp_unix",
                        "sample_mode",
                        "tcp_x_m",
                        "tcp_y_m",
                        "tcp_z_m",
                        "tcp_rx_deg",
                        "tcp_ry_deg",
                        "tcp_rz_deg",
                        "tcp_base_x_m",
                        "tcp_base_y_m",
                        "tcp_base_z_m",
                        "tcp_base_rx_deg",
                        "tcp_base_ry_deg",
                        "tcp_base_rz_deg",
                        "aruco_x_m",
                        "aruco_y_m",
                        "aruco_z_m",
                        "aruco_qx",
                        "aruco_qy",
                        "aruco_qz",
                        "aruco_qw",
                        "aruco_rx_deg",
                        "aruco_ry_deg",
                        "aruco_rz_deg",
                        "j1_deg",
                        "j2_deg",
                        "j3_deg",
                        "j4_deg",
                        "j5_deg",
                        "j6_deg",
                        "j7_deg",
                    ]
                )
                for r in records:
                    row = [
                        r["sample_idx"],
                        r["timestamp_iso"],
                        f'{r["timestamp_unix"]:.6f}',
                        r["sample_mode"],
                        f'{r["tcp_pos_m"][0]:.6f}',
                        f'{r["tcp_pos_m"][1]:.6f}',
                        f'{r["tcp_pos_m"][2]:.6f}',
                        f'{r["tcp_rpy_deg"][0]:.6f}',
                        f'{r["tcp_rpy_deg"][1]:.6f}',
                        f'{r["tcp_rpy_deg"][2]:.6f}',
                        "" if r["tcp_base_pos_m"][0] is None else f'{r["tcp_base_pos_m"][0]:.6f}',
                        "" if r["tcp_base_pos_m"][1] is None else f'{r["tcp_base_pos_m"][1]:.6f}',
                        "" if r["tcp_base_pos_m"][2] is None else f'{r["tcp_base_pos_m"][2]:.6f}',
                        "" if r["tcp_base_rpy_deg"][0] is None else f'{r["tcp_base_rpy_deg"][0]:.6f}',
                        "" if r["tcp_base_rpy_deg"][1] is None else f'{r["tcp_base_rpy_deg"][1]:.6f}',
                        "" if r["tcp_base_rpy_deg"][2] is None else f'{r["tcp_base_rpy_deg"][2]:.6f}',
                        f'{r["aruco_t_m"][0]:.6f}',
                        f'{r["aruco_t_m"][1]:.6f}',
                        f'{r["aruco_t_m"][2]:.6f}',
                        f'{r["aruco_quat_xyzw"][0]:.8f}',
                        f'{r["aruco_quat_xyzw"][1]:.8f}',
                        f'{r["aruco_quat_xyzw"][2]:.8f}',
                        f'{r["aruco_quat_xyzw"][3]:.8f}',
                        f'{r["aruco_rpy_deg"][0]:.6f}',
                        f'{r["aruco_rpy_deg"][1]:.6f}',
                        f'{r["aruco_rpy_deg"][2]:.6f}',
                    ]
                    jd = r.get("joint_positions_deg")
                    if jd is not None and len(jd) == 7:
                        row.extend(f"{float(x):.6f}" for x in jd)
                    else:
                        row.extend([""] * 7)
                    writer.writerow(row)

            payload = {
                "reason": reason,
                "saved_at": datetime.now().isoformat(timespec="seconds"),
                "sample_count": len(records),
                "tcp_pose_coord_mode": self.tcp_pose_coord_mode,
                "xcore_sdk_root": self.xcore_sdk_root,
                "records": records,
            }
            with open(json_path, "w", encoding="utf-8") as f:
                json.dump(payload, f, ensure_ascii=False, indent=2)

            self.get_logger().info(
                f"样本原始数据已保存: {csv_path} (CSV), {json_path} (JSON), N={len(records)}"
            )
            return str(csv_path)
        except Exception as e:
            self.get_logger().error(f"保存样本原始数据失败: {e}")
            return None

    def start_calibration_callback(self, request, response):
        """启动标定流程"""
        try:
            # 连接机器人：示教拖动必须直连 SDK；否则仅走 ROS，避免与 xcore_controller 双开抢 UDP
            need_sdk = bool(self.manual_enable_drag) or bool(
                self.force_sdk_connect_on_manual_start
            )
            if self.robot_controller is None and need_sdk:
                self.get_logger().info("连接机器人（SDK）...")
                self._apply_xcore_sdk_env()
                self.robot_controller = RobotController(ip=self.robot_ip, arm=self.arm_type)
                self.robot_controller.connect()
            elif self.robot_controller is None and not need_sdk:
                self.get_logger().info(
                    "manual_enable_drag:=false 且未设置 force_sdk_connect_on_manual_start："
                    "跳过 RobotController.connect()；TCP/关节从 /robot/cartesian_pose、"
                    "/joint_states 读取（需 xcore_controller_node）。"
                )
            # 仅手动模式下主动开启拖动
            self._enable_manual_drag()

            # 重置数据
            self.robot_poses = []
            self.camera_poses = []
            with self._sample_lock:
                self.sample_records = []
            # 不立即设为 True，等待用户按 s 来开始
            self.is_collecting = False
            self._start_manual_input_thread()

            # 手动 GUI / 服务采样：播种相对工作空间中心，避免误用全局 x∈[0.15,0.60]
            if not self.auto_start:
                self._seed_manual_workspace_center_from_robot()

            self.get_logger().info("标定系统已启动，等待用户命令")
            self.get_logger().info(
                "按 s 开始采集，Enter 记录数据，d 删除，q 停止并计算结果"
            )

            response.success = True
            if self.manual_enter_to_sample and self._stdin_interactive:
                response.message = (
                    f"标定已启动，目标采样数: {self.max_samples}。"
                    "按 s 开始采集，Enter 记录数据，d 删除上一条，q 停止并计算结果。"
                )
            elif self.manual_enter_to_sample and not self._stdin_interactive:
                response.message = (
                    f"标定已启动，目标采样数: {self.max_samples}。"
                    "当前进程无交互终端，按键采样不可用；请调用 "
                    "/calibration/record_sample 逐点采样，"
                    "/calibration/delete_last_sample 删除上一条。"
                )
            else:
                response.message = (
                    f"标定已启动，目标采样数: {self.max_samples}。"
                    "请调用 /calibration/record_sample 逐点采样，"
                    "/calibration/delete_last_sample 删除上一条。"
                )

        except Exception as e:
            self.get_logger().error(f"启动标定失败: {str(e)}")
            response.success = False
            response.message = str(e)

        return response

    def _compute_and_save_result(self):
        """计算并保存标定结果（从 Enter 按键或服务调用）"""
        try:
            # 停止采集
            self.is_collecting = False
            self._stop_manual_input_thread()
            self._disable_manual_drag()

            # 检查样本数
            n_samples = len(self.robot_poses)
            if n_samples < self.min_samples:
                self._save_sample_data(reason=f"manual_insufficient_samples:{n_samples}")
                self.get_logger().error(f"样本数不足: {n_samples}/{self.min_samples}")
                return

            self.get_logger().info(f"开始计算标定 (样本数: {n_samples})...")

            # 求解手眼标定
            T_base_cam, T_tcp_marker, rmse, rot_rmse = solve_hand_eye_with_offset(
                self.robot_poses, self.camera_poses
            )

            self.get_logger().info("标定计算完成")
            self.get_logger().info(f"平移 RMSE: {rmse:.6f} m")
            self.get_logger().info(f"旋转 RMSE: {rot_rmse:.4f}°")

            # 保存结果
            self._save_calibration_result(T_base_cam, T_tcp_marker, rmse, rot_rmse, n_samples)
            sample_csv_path = self._save_sample_data(reason="manual_completed")
            self._save_manual_replay_poses_file()

            # 发布状态
            status_msg = String()
            status_msg.data = f"completed:rmse={rmse:.6f},rot_rmse={rot_rmse:.4f}"
            self.status_pub.publish(status_msg)

            self.get_logger().info("标定结果已保存")

        except Exception as e:
            self._save_sample_data(reason=f"manual_error:{e}")
            self.get_logger().error(f"计算标定失败: {str(e)}")

    def compute_calibration_callback(self, request, response):
        """计算标定结果"""
        self._compute_and_save_result()

        # 检查样本数
        n_samples = len(self.robot_poses)
        if n_samples < self.min_samples:
            response.success = False
            response.message = f"样本数不足: {n_samples}/{self.min_samples}"
            return response

        response.success = True
        response.message = "标定完成，结果已保存"
        return response

    def _is_aruco_stable(self):
        """检查 ArUco 检测是否稳定（连续 N 帧平移/旋转变化均在阈值内）"""
        with self._aruco_lock:
            if len(self._aruco_history) < self.settle_frames:
                return False
            history = list(self._aruco_history)
        return is_transform_window_stable(
            history,
            trans_thresh_m=self.settle_threshold,
            rot_thresh_deg=self.settle_rot_threshold_deg,
        )

    def _wait_aruco_stable(self, timeout=5.0):
        """等待 ArUco 稳定，超时返回 False"""
        t0 = time.monotonic()
        while time.monotonic() - t0 < timeout:
            if self._auto_stop:
                return False
            if self._is_aruco_stable():
                return True
            time.sleep(0.1)
        return False

    def _get_state_synced_joints(self, target_joints):
        """采样前等待状态关节角与目标关节角同步，失败返回 (None, min_delta_deg)。"""
        if (
            self.robot_controller is None
            or self.robot_controller.robot is None
            or target_joints is None
        ):
            return None, float("inf")

        samples = []
        t0 = time.monotonic()
        while time.monotonic() - t0 < self.state_sync_wait_sec:
            try:
                raw = self.robot_controller.robot.get_joint_positions(
                    self.robot_controller.arm_enum
                )
            except Exception:
                raw = None

            if raw is not None:
                samples.append(np.array(raw, dtype=float))
                selected, min_delta = choose_reliable_state_joints(
                    samples, target_joints, tol_deg=self.state_sync_tol_deg
                )
                if selected is not None:
                    return selected, min_delta
            time.sleep(0.05)

        _, min_delta = choose_reliable_state_joints(
            samples, target_joints, tol_deg=self.state_sync_tol_deg
        )
        return None, min_delta

    def _move_to_home(self, ctrl, home_joints, stream_cfg, logger):
        """静默回到 home 位姿"""
        if home_joints is None:
            return
        try:
            import io, contextlib
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                ctrl.move_to_joints(
                    np.degrees(home_joints).tolist(),
                    label="回 home",
                    vel_scale=self.auto_vel_scale,
                    accel_scale=self.auto_vel_scale,
                    confirm=False,
                    skip_validation=True,
                    stream_config=stream_cfg,
                )
        except Exception:
            logger.warning("  回 home 失败")

    def _default_replay_poses_output_path(self) -> str:
        p = Path(self.output_file).expanduser()
        return str(p.with_name(f"{p.stem}_replay_poses.json"))

    def _save_manual_replay_poses_file(self):
        """将手动采样记录的关节角写入 JSON，供下次自动标定 replay_poses_file 使用。"""
        if not self.save_manual_replay_poses:
            return
        with self._sample_lock:
            records = [r for r in self.sample_records if r.get("joint_positions_rad")]
        if not records:
            self.get_logger().info(
                "无关节角记录，跳过 replay 文件（仅手动采样且 get_current_joints 有效时写入）"
            )
            return
        out_path = self.replay_poses_output_file or self._default_replay_poses_output_path()
        out_path = os.path.expanduser(out_path)
        Path(out_path).parent.mkdir(parents=True, exist_ok=True)
        poses_rad = [r["joint_positions_rad"] for r in records]
        payload = {
            "version": 1,
            "arm_type": self.arm_type,
            "tcp_pose_coord_mode": self.tcp_pose_coord_mode,
            "poses_joint_rad": poses_rad,
            "poses_joint_deg": [np.degrees(np.asarray(p)).tolist() for p in poses_rad],
            "n_poses": len(poses_rad),
        }
        try:
            with open(out_path, "w", encoding="utf-8") as f:
                json.dump(payload, f, ensure_ascii=False, indent=2)
            self.get_logger().info(f"已保存关节复现文件（手动标点）: {out_path}")
        except OSError as e:
            self.get_logger().error(f"写入关节复现文件失败: {e}")

    def _load_replay_joint_lists_from_file(self, path: str):
        """从 JSON 读取 7 轴关节角列表（弧度）。"""
        path = os.path.expanduser(path)
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        poses = []
        if isinstance(data, list):
            for row in data:
                poses.append(np.asarray(row, dtype=float).reshape(7))
        elif isinstance(data, dict):
            if data.get("poses_joint_rad"):
                for row in data["poses_joint_rad"]:
                    poses.append(np.asarray(row, dtype=float).reshape(7))
            elif data.get("poses_joint_deg"):
                for row in data["poses_joint_deg"]:
                    poses.append(np.radians(np.asarray(row, dtype=float).reshape(7)))
            else:
                raise ValueError("JSON 对象需含 poses_joint_rad 或 poses_joint_deg")
        else:
            raise ValueError("不支持的 JSON 格式")
        for i, p in enumerate(poses):
            if p.size != 7:
                raise ValueError(f"第 {i} 组关节数须为 7，得到 shape={p.shape}")
        return poses

    def _build_poses_from_replay_file(self, path: str, fk_func, current_joints):
        """由回放关节角生成候选 (pos, ori, joints_rad)。

        严格模式（replay_strict=True，默认）：
          - **保留 JSON 原始顺序**，不按最近邻重排
          - **不做**工作空间过滤
          - FK 失败时仍给出 (0,0,0) 占位的 pos/ori，仅用于日志展示（实际运动走 joints_rad）
        """
        try:
            joint_list = self._load_replay_joint_lists_from_file(path)
        except Exception as e:
            self.get_logger().error(f"读取回放文件失败 {path}: {e}")
            return []

        strict = bool(getattr(self, "replay_strict", True))

        poses = []
        skipped_ws = 0
        skipped_fk = 0
        for j in joint_list:
            pose = fk_func(j)
            if pose is None:
                if strict:
                    pos = (0.0, 0.0, 0.0)
                    ori = (0.0, 0.0, 0.0)
                    poses.append((pos, ori, np.asarray(j, dtype=float).copy()))
                    skipped_fk += 1
                    continue
                skipped_fk += 1
                continue
            if not strict and not self._is_in_workspace(pose[:3])[0]:
                skipped_ws += 1
                continue
            pos = (float(pose[0]), float(pose[1]), float(pose[2]))
            ori = (float(pose[3]), float(pose[4]), float(pose[5]))
            poses.append((pos, ori, np.asarray(j, dtype=float).copy()))

        if skipped_ws or skipped_fk:
            self.get_logger().warning(
                f"回放候选过滤: FK 失败={skipped_fk}, 工作空间外={skipped_ws}"
            )

        if not poses:
            return []

        if not strict and current_joints is not None:
            idx_first = min(
                range(len(poses)),
                key=lambda i: float(np.sum((poses[i][2] - current_joints) ** 2)),
            )
            sorted_poses = [poses[idx_first]]
            remaining = [i for i in range(len(poses)) if i != idx_first]
            cur_j = sorted_poses[0][2]
            while remaining:
                best_i = min(
                    remaining,
                    key=lambda i: float(np.sum((poses[i][2] - cur_j) ** 2)),
                )
                sorted_poses.append(poses[best_i])
                cur_j = poses[best_i][2]
                remaining.remove(best_i)
            poses = sorted_poses

        mode_tag = "strict" if strict else "sorted"
        self.get_logger().info(
            f"回放模式({mode_tag}): 自 {path} 得到 {len(poses)} 个候选位姿"
        )
        self._last_candidate_source = "replay"
        return poses

    def _generate_calibration_poses(self):
        """在关节空间生成标定目标位姿。

        以当前关节角为中心施加扰动（模板最大约 ±20°，再乘 auto_joint_perturb_scale），
        用 FK 验证末端在工作空间内。返回 list of (position, orientation, target_joints_rad)。
        """
        ctrl = self.robot_controller
        current = ctrl.get_current_joints()
        if current is None:
            self.get_logger().error("无法获取当前关节角")
            return []

        fk_func = ctrl.make_fk_func(coord_mode=self.tcp_pose_coord_mode)
        current_pose = fk_func(current)
        self._auto_workspace_ref = None
        if self.auto_workspace_relative:
            if current_pose is not None:
                self._auto_workspace_ref = np.asarray(current_pose[:3], dtype=float).copy()
                self.get_logger().info(
                    "自动标定使用相对工作空间: 以当前 TCP 为球心 "
                    f"±{self.auto_workspace_half_extent_m:.2f}m（xyz），"
                    f"z 仍须 ≥ {self.z_min:.2f}（全局）"
                )
            else:
                self.get_logger().warning(
                    "FK 无当前 TCP，无法启用相对工作空间，候选将仍按固定 x/y/z 框过滤"
                )

        state_pose = ctrl.get_current_pose(coord_mode=self.tcp_pose_coord_mode)
        if current_pose is not None:
            self.get_logger().info(
                f"当前 TCP: ({current_pose[0]:.3f}, {current_pose[1]:.3f}, {current_pose[2]:.3f})m, "
                f"ori=({np.degrees(current_pose[3]):.1f}, {np.degrees(current_pose[4]):.1f}, "
                f"{np.degrees(current_pose[5]):.1f})°"
            )
        if current_pose is not None and state_pose is not None:
            pos_err_mm = np.abs((current_pose[:3] - state_pose[:3]) * 1000.0)
            ang_err_deg = np.abs(np.degrees(current_pose[3:6] - state_pose[3:6]))
            self.get_logger().info(
                "TCP一致性检查(FK vs State): "
                f"Δpos_mm=({pos_err_mm[0]:.2f}, {pos_err_mm[1]:.2f}, {pos_err_mm[2]:.2f}), "
                f"Δrpy_deg=({ang_err_deg[0]:.2f}, {ang_err_deg[1]:.2f}, {ang_err_deg[2]:.2f})"
            )
        elif state_pose is not None:
            self.get_logger().info(
                f"当前 TCP(State): ({state_pose[0]:.3f}, {state_pose[1]:.3f}, {state_pose[2]:.3f})m, "
                f"ori=({np.degrees(state_pose[3]):.1f}, {np.degrees(state_pose[4]):.1f}, "
                f"{np.degrees(state_pose[5]):.1f})°"
            )

        replay_path = (self.replay_poses_file or "").strip()
        if replay_path and os.path.isfile(replay_path):
            # 严格模式：关闭「相对工作空间」候选过滤，让 replay 点原样通过
            if self.replay_strict:
                self._auto_workspace_ref = None
            poses = self._build_poses_from_replay_file(replay_path, fk_func, current)
            if poses:
                if len(poses) < self.min_samples:
                    self.get_logger().warning(
                        f"回放位姿数 {len(poses)} < min_samples={self.min_samples}，仍继续"
                    )
                return poses
            self.get_logger().warning("回放文件无有效候选，回退关节扰动生成")
        self._last_candidate_source = "perturb"

        # 对 7 个关节施加组合扰动（再乘以 auto_joint_perturb_scale）
        ps = self.auto_joint_perturb_scale
        self.get_logger().info(f"本次候选扰动缩放系数: {ps:.3f}")

        base_perturbations_deg = [
            # 单关节扰动
            [16, 0, 0, 0, 0, 0, 0],
            [-16, 0, 0, 0, 0, 0, 0],
            [0, 16, 0, 0, 0, 0, 0],
            [0, -16, 0, 0, 0, 0, 0],
            [0, 0, 12, 0, 0, 0, 0],
            [0, 0, -12, 0, 0, 0, 0],
            [0, 0, 0, 16, 0, 0, 0],
            [0, 0, 0, -16, 0, 0, 0],
            [0, 0, 0, 0, 12, 0, 0],
            [0, 0, 0, 0, -12, 0, 0],
            [0, 0, 0, 0, 0, 12, 0],
            [0, 0, 0, 0, 0, -12, 0],
            [0, 0, 0, 0, 0, 0, 12],
            [0, 0, 0, 0, 0, 0, -12],
            # 多关节组合扰动
            [12, 12, 0, 0, 0, 0, 0],
            [-12, 12, 0, 0, 0, 0, 0],
            [12, -12, 0, 0, 0, 0, 0],
            [-12, -12, 0, 0, 0, 0, 0],
            [0, 12, 0, 12, 0, 0, 0],
            [0, -12, 0, -12, 0, 0, 0],
            [12, 0, 0, 0, 12, 0, 0],
            [-12, 0, 0, 0, -12, 0, 0],
            [0, 0, 12, 0, 0, 12, 0],
            [0, 0, -12, 0, 0, -12, 0],
            [16, 12, 0, -12, 0, 0, 0],
            [-16, -12, 0, 12, 0, 0, 0],
            [0, 16, 6, 0, 12, 0, 0],
            [0, -16, -6, 0, -12, 0, 0],
            [12, 0, 0, 12, 0, 12, 0],
            [-12, 0, 0, -12, 0, -12, 0],
            [0, 12, 0, 0, 0, 0, 12],
            [0, -12, 0, 0, 0, 0, -12],
            [20, 0, 0, 0, 0, 0, 0],
            [-20, 0, 0, 0, 0, 0, 0],
            [0, 20, 0, 0, 0, 0, 0],
            [0, -20, 0, 0, 0, 0, 0],
            [0, 0, 0, 20, 0, 0, 0],
            [0, 0, 0, -20, 0, 0, 0],
            [12, 12, 6, 12, 0, 0, 0],
            [-12, -12, -6, -12, 0, 0, 0],
        ]

        perturbations_deg = [
            (np.asarray(p, dtype=float) * ps).tolist() for p in base_perturbations_deg
        ]
        rnd = (28.0, 28.0, 22.0, 22.0, 16.0, 16.0, 16.0)
        random_step_deg = tuple(x * ps for x in rnd)

        from dexbot_bottom_layer.lbot_catch.config import JOINT_LIMITS_RAD

        min_candidates = max(int(self.min_samples) * 3, 30)
        random_trials = 700 if ps >= 0.65 else int(700 + 400 * (0.65 - ps) / 0.65)
        poses, stats = generate_candidate_poses(
            current_joints=current,
            fk_func=fk_func,
            in_workspace_fn=lambda pos: self._is_in_workspace(pos)[0],
            joint_limits_rad=JOINT_LIMITS_RAD,
            perturbations_deg=perturbations_deg,
            min_count=min_candidates,
            random_trials=random_trials,
            random_step_deg=random_step_deg,
            dedup_tol_deg=max(1.5, 3.0 * ps),
        )

        # 贪心最近邻排序：从当前关节角出发，每次选最近的下一个点
        # 减少相邻位姿间的关节变化量，避免大幅跳跃
        if len(poses) > 1:
            sorted_poses = [poses[0]]
            remaining = list(range(1, len(poses)))
            current_joints = poses[0][2]
            while remaining:
                # 找关节空间距离最近的
                best_idx = min(
                    remaining,
                    key=lambda k: np.sum((poses[k][2] - current_joints) ** 2),
                )
                sorted_poses.append(poses[best_idx])
                current_joints = poses[best_idx][2]
                remaining.remove(best_idx)
            poses = sorted_poses

        if stats["random_added"] > 0:
            self.get_logger().info(
                f"候选补充: 固定扰动有效 {stats['deterministic_valid']}/"
                f"{stats['deterministic_total']}，随机补充 {stats['random_added']} "
                f"(尝试 {stats['random_trials_executed']} 次)"
            )

        if len(poses) < self.min_samples:
            self.get_logger().warning(
                "候选位姿偏少，可能仍受工作空间/关节限位约束；"
                f"过滤统计: joint_limit={stats['rejected_joint_limit']}, "
                f"fk={stats['rejected_fk']}, workspace={stats['rejected_workspace']}, "
                f"duplicate={stats['rejected_duplicate']}"
            )

        self.get_logger().info(
            f"生成 {len(poses)} 个候选位姿（关节空间小扰动，最近邻排序）"
        )
        return poses

    def _ensure_connected(self):
        """确保机器人已连接，连接失败抛异常"""
        if self.robot_controller is None:
            self.get_logger().info("连接机器人...")
            self._apply_xcore_sdk_env()
            self.robot_controller = RobotController(ip=self.robot_ip, arm=self.arm_type)
            import io, contextlib
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                ok = self.robot_controller.connect()
            # 把 connect 输出转到 logger
            for line in buf.getvalue().strip().splitlines():
                self.get_logger().info(f"  [connect] {line}")
            if not ok:
                self.robot_controller = None
                raise RuntimeError(f"连接机器人 {self.robot_ip} 失败")
            self.get_logger().info(f"机器人已连接: {self.robot_ip}")
        self.robot_controller._auto_confirm = True

    def auto_calibrate_callback(self, request, response):
        """一键自动标定：生成位姿 → 逐个移动 → 采集 → 计算"""
        if self._auto_thread is not None and self._auto_thread.is_alive():
            response.success = False
            response.message = "自动标定已在运行中"
            return response

        try:
            self._ensure_connected()
            # 自动模式不使用拖动，确保关闭
            self._disable_manual_drag()
        except Exception as e:
            response.success = False
            response.message = f"连接机器人失败: {e}"
            return response

        # 重置状态
        self.robot_poses = []
        self.camera_poses = []
        with self._sample_lock:
            self.sample_records = []
        self._auto_stop = False

        # 在独立线程中运行，避免阻塞 ROS2 回调
        self._auto_thread = threading.Thread(
            target=self._run_auto_calibration, daemon=True
        )
        self._auto_thread.start()

        response.success = True
        response.message = "自动标定已启动，订阅 /calibration/status 查看进度"
        return response

    def stop_calibration_callback(self, request, response):
        """中止自动标定"""
        self._auto_stop = True
        self.is_collecting = False
        self._stop_manual_input_thread()
        self._disable_manual_drag()
        response.success = True
        response.message = "已发送停止信号"
        return response

    def record_sample_callback(self, request, response):
        """手动采样：外部显式触发记录一个样本。"""
        if not self.is_collecting:
            response.success = False
            response.message = "当前未处于采集状态，请先调用 /calibration/start_calibration"
            return response

        ok, detail = self.collect_sample()
        response.success = bool(ok)
        if ok:
            response.message = f"采样成功，当前样本数: {len(self.robot_poses)}"
        else:
            response.message = detail or "采样失败（原因未分类）"
        return response

    def delete_last_sample_callback(self, request, response):
        """删除最后一条样本。"""
        ok, msg = self._delete_last_sample()
        response.success = ok
        response.message = msg
        return response

    def _delete_last_sample(self):
        """删除最后一条样本，返回 (success, message)。"""
        if not self.robot_poses:
            msg = "当前没有可删除的样本"
            self.get_logger().warn(msg)
            return False, msg

        self.robot_poses.pop()
        self.camera_poses.pop()
        with self._sample_lock:
            if self.sample_records:
                self.sample_records.pop()

        msg = f"已删除最后一条样本，当前样本数: {len(self.robot_poses)}"
        self.get_logger().info(msg)
        return True, msg

    def enable_drag_callback(self, request, response):
        """开启或关闭手动拖动模式"""
        try:
            if request.data:
                self._enable_manual_drag()
                response.success = True
                response.message = "手动拖动模式已开启"
            else:
                self._disable_manual_drag()
                response.success = True
                response.message = "手动拖动模式已关闭"
        except Exception as e:
            self.get_logger().error(f"拖动模式控制失败: {str(e)}")
            response.success = False
            response.message = str(e)
        return response

    def _start_manual_input_thread(self):
        """启动手动键盘采样线程（Enter 记录一个点）。"""
        self._stop_manual_input_thread()

        if not self.manual_enter_to_sample:
            self.get_logger().info(
                "manual_enter_to_sample=False，请使用 /calibration/record_sample 触发采样"
            )
            return

        if not self._stdin_interactive:
            self.get_logger().warn(
                "当前进程无交互终端，Enter 采样不可用；"
                "请改用 /calibration/record_sample 服务逐点采样"
            )
            return

        self._manual_input_stop.clear()
        self._manual_input_thread = threading.Thread(
            target=self._manual_input_loop, daemon=True
        )
        self._manual_input_thread.start()

    def _stop_manual_input_thread(self):
        """停止手动键盘采样线程。"""
        self._manual_input_stop.set()

    def _manual_input_loop(self):
        """手动采样交互：s=开始, Enter=记录, d=删除, q=停止并计算。"""
        self.get_logger().info("等待输入命令: s=开始采集, Enter=记录数据, d=删除上一条, q=停止并计算, h=帮助")
        
        collecting = False  # 是否处于采集状态
        
        while rclpy.ok() and not self._manual_input_stop.is_set():
            ready, _, _ = select.select([sys.stdin], [], [], 0.2)
            if not ready:
                continue

            line = sys.stdin.readline()
            if line == "":
                self.get_logger().warn(
                    "检测到 stdin EOF，结束输入线程。"
                    "可使用 /calibration/record_sample 服务继续采样。"
                )
                return

            cmd = line.strip().lower()
            
            # 开始采集
            if cmd == "s":
                if not collecting:
                    collecting = True
                    self.is_collecting = True
                    self.get_logger().info("已开始采集，现在可按 Enter 记录数据")
                else:
                    self.get_logger().info("采集已在进行中")
                continue
            
            # 记录数据
            if cmd == "":
                if not collecting:
                    self.get_logger().warn("未开始采集，请先按 s 开始")
                    continue
                ok_sample, why = self.collect_sample()
                if ok_sample:
                    n_samples = len(self.robot_poses)
                    self.get_logger().info(f"已记录第 {n_samples} 条样本")
                else:
                    self.get_logger().warn(f"采样失败: {why}")
                continue
            
            # 删除上一条
            if cmd in ("d", "del", "delete"):
                if not collecting:
                    self.get_logger().warn("未开始采集")
                    continue
                self._delete_last_sample()
                continue
            
            # 停止并计算
            if cmd in ("q", "quit", "stop"):
                if not collecting:
                    self.get_logger().warn("未开始采集")
                    continue
                collecting = False
                self.is_collecting = False
                self.get_logger().info("已停止采集，开始计算标定结果...")
                self._publish_status("collecting:stopped")
                self._compute_and_save_result()
                return
            
            # 帮助
            if cmd in ("h", "help", "?"):
                self.get_logger().info(
                    "命令: s=开始采集, Enter=记录数据, d=删除上一条, q=停止并计算结果, h=帮助"
                )
                continue
            
            self.get_logger().info("未知命令。输入 h 查看帮助")

    def manual_command_callback(self, msg):
        """通过 /calibration/manual_command 话题接收命令，兼容 launch 环境。"""
        cmd = str(msg.data).strip().lower()
        if cmd == "s":
            self.is_collecting = True
            self.get_logger().info("收到命令 s：手动采集已开启")
            return

        if cmd in ("", "enter"):
            if not self.is_collecting:
                self.get_logger().warn("未开始采集，请先发送 s 指令")
                return
            ok_sample, why = self.collect_sample()
            if ok_sample:
                n_samples = len(self.robot_poses)
                self.get_logger().info(f"已记录第 {n_samples} 条样本")
            else:
                self.get_logger().warn(f"record_sample(话题 Enter) 失败: {why}")
            return

        if cmd in ("d", "del", "delete"):
            self._delete_last_sample()
            return

        if cmd in ("q", "quit", "stop"):
            if not self.is_collecting:
                self.get_logger().warn("未开始采集")
                return
            self.is_collecting = False
            self.get_logger().info("收到命令 q：停止采集并计算标定结果")
            self._publish_status("collecting:stopped")
            self._compute_and_save_result()
            return

        if cmd in ("h", "help", "?"):
            self.get_logger().info(
                "命令: s=开始采集, Enter=记录数据, d=删除上一条, q=停止并计算结果, h=帮助"
            )
            return

        self.get_logger().info("未知命令，输入 h 查看帮助")

    def _run_auto_calibration(self):
        """自动标定主循环（在独立线程中运行）

        策略：关节空间扰动生成目标位姿，直接底层执行（跳过奇异性验证）。
        """
        logger = self.get_logger()
        ctrl = self.robot_controller

        # 记录 home 位姿（关节角）
        home_joints = ctrl.get_current_joints()

        # 标定时禁用工具偏移，直接控制 TCP
        tool_offset_was_enabled = ToolOffsetConfig.ENABLED
        ToolOffsetConfig.ENABLED = False

        # 临时将 SDK 工具坐标系设为零偏移（避免灵巧手偏移影响 FK/位姿查询）
        saved_tool_frame = None
        try:
            from dexbot_bottom_layer.lbot_catch.arm_api.Python.lbot.lbot_robot import LbotPosition as SdkPos, LbotEuler as SdkEuler
            saved_tool_frame = ctrl.robot.get_current_tool_frame(ctrl.arm_enum)
            if saved_tool_frame is not None:
                name, pos, euler = saved_tool_frame
                logger.info(
                    f"当前 SDK 工具坐标系: {name}, "
                    f"pos=({pos.x:.4f}, {pos.y:.4f}, {pos.z:.4f}), "
                    f"euler=({euler.x:.4f}, {euler.y:.4f}, {euler.z:.4f})"
                )
            # 设置零偏移工具坐标系用于标定
            zero_pos = SdkPos(0.0, 0.0, 0.0)
            zero_euler = SdkEuler(0.0, 0.0, 0.0)
            ctrl.robot.set_tool_frame(ctrl.arm_enum, "calib_zero", zero_pos, zero_euler)
            ctrl.robot.change_tool_frame(ctrl.arm_enum, "calib_zero")
            logger.info("已切换到零偏移工具坐标系 (calib_zero)")
        except Exception as e:
            logger.warning(f"切换工具坐标系失败（继续标定）: {e}")
            saved_tool_frame = None

        # 标定专用 StreamConfig（使用全局默认值）
        calib_stream_cfg = StreamConfig()

        try:
            candidate_poses = self._generate_calibration_poses()
            total = len(candidate_poses)
            logger.info(f"自动标定开始，{total} 个候选位姿")
            self._publish_status("auto_calibrate:started")
            last_cmd_joints = home_joints.copy() if home_joints is not None else None

            strict_replay = bool(
                getattr(self, "replay_strict", True)
                and getattr(self, "_last_candidate_source", "perturb") == "replay"
            )
            if strict_replay:
                logger.info("严格回放模式开启：按 JSON 原顺序逐点执行，忽略步长/状态同步/工作空间跳过")

            for i, (pos, ori, target_joints) in enumerate(candidate_poses):
                if self._auto_stop:
                    logger.info("自动标定被用户中止")
                    self._publish_status("auto_calibrate:stopped")
                    return

                if len(self.robot_poses) >= self.max_samples:
                    logger.info(f"已采集 {len(self.robot_poses)} 个样本，达到上限")
                    break

                if last_cmd_joints is not None:
                    step_deg = max_joint_step_deg(last_cmd_joints, target_joints)
                    if step_deg > self.max_joint_step_deg:
                        if strict_replay:
                            logger.warning(
                                f"  关节步长大({step_deg:.1f}°>{self.max_joint_step_deg:.1f}°)，严格回放仍执行"
                            )
                        else:
                            logger.warning(
                                f"  关节步长过大({step_deg:.1f}°>{self.max_joint_step_deg:.1f}°)，跳过此位姿"
                            )
                            continue

                logger.info(
                    f"[{i+1}/{total}] 移动到 "
                    f"({pos[0]:.3f}, {pos[1]:.3f}, {pos[2]:.3f})m, "
                    f"ori=({np.degrees(ori[0]):.1f}, {np.degrees(ori[1]):.1f}, {np.degrees(ori[2]):.1f})°"
                )

                # 用 move_to_joints 直接走预计算的关节角（小扰动，无需 IK）
                try:
                    import io, contextlib
                    buf = io.StringIO()
                    with contextlib.redirect_stdout(buf):
                        ok = ctrl.move_to_joints(
                            np.degrees(target_joints).tolist(),
                            label=f"标定点 {i+1}",
                            vel_scale=self.auto_vel_scale,
                            accel_scale=self.auto_vel_scale,
                            confirm=False,
                            skip_validation=True,
                            stream_config=calib_stream_cfg,
                        )
                    output = buf.getvalue().strip()
                    if output:
                        for line in output.split('\n'):
                            logger.info(f"  [ctrl] {line}")
                except Exception as e:
                    logger.warning(f"  运动异常: {e}，跳过")
                    continue

                if not ok:
                    logger.warning("  运动失败，跳过此位姿")
                    continue
                last_cmd_joints = target_joints.copy()

                # 等待机械臂与相机链路稳定（可调 auto_post_move_settle_sec）
                time.sleep(max(0.0, float(self.auto_post_move_settle_sec)))

                # 清空 ArUco 历史，重新积累稳定帧
                with self._aruco_lock:
                    self._aruco_history.clear()

                # 等待 ArUco 稳定检测
                if not self._wait_aruco_stable(timeout=5.0):
                    logger.warning("  ArUco 未稳定检测到，跳过")
                    continue

                # 采样前必须等状态与目标同步；不同步时跳过，避免缓存关节角污染标定
                state_joints, min_delta_deg = self._get_state_synced_joints(target_joints)
                if state_joints is None:
                    if strict_replay:
                        logger.warning(
                            f"  状态未同步（最小偏差 {min_delta_deg:.1f}° > {self.state_sync_tol_deg:.1f}°），严格回放仍使用目标关节进行采样"
                        )
                        state_joints = np.asarray(target_joints, dtype=float)
                    else:
                        logger.warning(
                            f"  状态未同步（最小偏差 {min_delta_deg:.1f}° > {self.state_sync_tol_deg:.1f}°），跳过"
                        )
                        continue

                ok_auto, why_auto = self._collect_sample_with_fk(state_joints)
                if ok_auto:
                    self._publish_status(
                        f"auto_calibrate:collecting:{len(self.robot_poses)}/{self.max_samples}"
                    )
                else:
                    logger.warning(f"  自动采样跳过: {why_auto}")

            # 采集完成，计算标定
            n_samples = len(self.robot_poses)
            logger.info(f"遍历完成: {n_samples} 个有效样本")

            if n_samples < self.min_samples:
                logger.error(
                    f"样本数不足: {n_samples}/{self.min_samples}，标定失败"
                )
                self._save_sample_data(reason=f"auto_insufficient_samples:{n_samples}")
                self._publish_status(f"auto_calibrate:failed:insufficient_samples:{n_samples}")
                return

            logger.info(f"开始计算标定...")
            self._publish_status("auto_calibrate:computing")

            T_base_cam, T_tcp_marker, rmse, rot_rmse = solve_hand_eye_with_offset(
                self.robot_poses, self.camera_poses
            )

            logger.info(f"标定完成! 平移 RMSE = {rmse:.6f} m, 旋转 RMSE = {rot_rmse:.4f}°")
            self._save_calibration_result(T_base_cam, T_tcp_marker, rmse, rot_rmse, n_samples)
            self._save_sample_data(reason="auto_completed")
            self._publish_status(f"auto_calibrate:completed:rmse={rmse:.6f},rot_rmse={rot_rmse:.4f}")

        except Exception as e:
            self._save_sample_data(reason=f"auto_error:{e}")
            logger.error(f"自动标定异常: {e}")
            self._publish_status(f"auto_calibrate:error:{e}")
        finally:
            self._auto_workspace_ref = None

            # 恢复工具偏移设置
            ToolOffsetConfig.ENABLED = tool_offset_was_enabled

            # 恢复原来的 SDK 工具坐标系
            if saved_tool_frame is not None:
                try:
                    name, _, _ = saved_tool_frame
                    ctrl.robot.change_tool_frame(ctrl.arm_enum, name)
                    logger.info(f"已恢复 SDK 工具坐标系: {name}")
                except Exception:
                    logger.warning("恢复 SDK 工具坐标系失败")

            # 回到 home 位姿
            if home_joints is not None:
                logger.info("返回 home 位姿...")
                try:
                    ctrl.move_to_joints(
                        np.degrees(home_joints).tolist(),
                        label="回到 home",
                        vel_scale=self.auto_vel_scale,
                        accel_scale=self.auto_vel_scale,
                        confirm=False,
                        skip_validation=True,
                        stream_config=calib_stream_cfg,
                    )
                except Exception:
                    logger.warning("返回 home 失败")

            # 标定完成，自动关闭节点
            logger.info("标定流程结束，自动关闭节点...")
            ctrl.disconnect()
            self.robot_controller = None
            rclpy.shutdown()

    def _publish_status(self, status_text):
        """发布标定状态"""
        msg = String()
        msg.data = status_text
        self.status_pub.publish(msg)

    def _save_calibration_result(self, T_base_cam, T_tcp_marker, rmse, rot_rmse, n_samples):
        """保存标定结果到 YAML 文件"""
        cam_pos, cam_rpy = matrix_to_lbot_pose(T_base_cam)
        marker_pos, marker_rpy = matrix_to_lbot_pose(T_tcp_marker)
        cam_z_axis = T_base_cam[:3, 2]

        result = {
            "calibration_result": {
                "rotation_matrix": T_base_cam[:3, :3].tolist(),
                "translation_vector": T_base_cam[:3, 3].tolist(),
                "T_base_cam": T_base_cam.tolist(),
            },
            "calibration_info": {
                "method": "hand_eye_with_offset_rpy",
                "samples": n_samples,
                "rmse": float(rmse),
                "rot_rmse_deg": float(rot_rmse),
                "euler_convention": "RPY (ZYX intrinsic)",
                "tcp_pose_coord_mode": self.tcp_pose_coord_mode,
                "xcore_sdk_root": self.xcore_sdk_root,
            },
            "coordinate_convention": {
                "base": {
                    "x": "forward(+)",
                    "y": "left(+)",
                    "z": "up(+)",
                },
                "arm_local_sdk_native": {
                    "left": {
                        "x": "forward(+)",
                        "y": "down(+)",
                        "z": "left(+)",
                    },
                    "right": {
                        "x": "forward(+)",
                        "y": "up(+)",
                        "z": "right(+)",
                    },
                },
            },
            "T_base_cam": {
                "matrix": T_base_cam.tolist(),
                "rotation": T_base_cam[:3, :3].tolist(),
                "translation": T_base_cam[:3, 3].tolist(),
                "position": cam_pos.tolist(),
                "rpy_deg": np.degrees(cam_rpy).tolist(),
                "camera_z_axis": cam_z_axis.tolist(),
            },
            "T_tcp_marker": {
                "matrix": T_tcp_marker.tolist(),
                "rotation": T_tcp_marker[:3, :3].tolist(),
                "translation": T_tcp_marker[:3, 3].tolist(),
                "offset": marker_pos.tolist(),
                "rpy_deg": np.degrees(marker_rpy).tolist(),
            },
        }

        output_path = Path(self.output_file)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        with open(self.output_file, "w") as f:
            yaml.dump(result, f, sort_keys=False, default_flow_style=False)

        self.get_logger().info(f"结果已保存到: {self.output_file}")

    def destroy_node(self):
        """清理资源"""
        self._stop_manual_input_thread()
        self._disable_manual_drag()
        if self.robot_controller is not None:
            self.robot_controller.disconnect()
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    node = None
    try:
        node = HandEyeCalibrationNode()
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        if node is not None:
            node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
