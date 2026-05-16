"""
Vision Utilities - Placeholder Implementation
==============================================

TODO: Replace with actual vision processing utilities.

This is a placeholder that provides the expected interface for development
and testing of the ROS2 perception pipeline.

Expected functions:
- get_pose_from_mask(mask, depth_image, intrinsics): Estimate 6D pose from mask and depth
- compute_object_center(mask, depth_image): Compute 3D center point
- fit_oriented_bounding_box(points): Fit OBB to point cloud

Author: Dexrob Team
Date: 2026-02
"""

import numpy as np
from scipy.spatial.transform import Rotation as R
import logging

logger = logging.getLogger(__name__)


def get_pose_from_mask(mask, depth_image, K, T_base_cam, depth_scale=1.0):
    """
    Estimate 6D pose of object from segmentation mask and depth image.

    Args:
        mask (np.ndarray): Binary segmentation mask, shape (H, W)
        depth_image (np.ndarray): Depth image in mm, shape (H, W)
        K (np.ndarray): Camera intrinsic matrix (3x3)
        T_base_cam (np.ndarray): Camera-to-base transform (4x4)
        depth_scale (float): Scale factor for depth values

    Returns:
        tuple: (pose_base, corners, extents_3d, angle_rad)
            - pose_base (np.ndarray): 4x4 pose matrix in base frame
            - corners (np.ndarray): OBB 3D bounding box corners (8x3)
            - extents_3d (np.ndarray): Sorted extents [major, mid, minor] in meters
            - angle_rad (float): Rotation angle in radians
    """
    logger.debug(
        "PLACEHOLDER get_pose_from_mask (replace with actual pose estimation for production)"
    )

    if mask is None or depth_image is None:
        logger.error("[PLACEHOLDER] Invalid input: mask or depth_image is None")
        return None, None, None, None

    K_eff = np.array(K, dtype=float).copy()

    # 如果 mask 和 depth 尺寸不匹配，resize mask 以匹配 depth，同时缩放内参。
    # 正确配置下应使用 aligned_depth_to_color，mask/depth/K 三者同分辨率；
    # 这里保留 fallback，避免尺寸不一致时反投影继续系统性偏移。
    if mask.shape[:2] != depth_image.shape[:2]:
        import cv2
        mask_h, mask_w = mask.shape[:2]
        depth_h, depth_w = depth_image.shape[:2]
        sx = depth_w / float(mask_w)
        sy = depth_h / float(mask_h)
        logger.warning(
            f"[PLACEHOLDER] Mask size {mask.shape[:2]} != Depth size {depth_image.shape[:2]}, "
            f"resizing mask to match depth and scaling K by ({sx:.3f}, {sy:.3f})"
        )
        mask = cv2.resize(mask, (depth_image.shape[1], depth_image.shape[0]))
        K_eff[0, 0] *= sx
        K_eff[0, 2] *= sx
        K_eff[1, 1] *= sy
        K_eff[1, 2] *= sy

    # Bilateral filter 平滑深度噪声，保留豆腐边缘锐度
    import cv2
    depth_image = cv2.bilateralFilter(
        depth_image.astype(np.float32), d=5, sigmaColor=20, sigmaSpace=20
    )

    mask_pixels = np.where(mask > 0)
    if len(mask_pixels[0]) == 0:
        logger.warning("[PLACEHOLDER] Empty mask, cannot estimate pose")
        return None, None, None, None

    fx = K_eff[0, 0]
    fy = K_eff[1, 1]
    cx = K_eff[0, 2]
    cy = K_eff[1, 2]

    y_coords, x_coords = mask_pixels
    depths = depth_image[y_coords, x_coords] * depth_scale / 1000.0

    valid_mask = (depths > 0.1) & (depths < 2.0)
    if np.sum(valid_mask) < 10:
        logger.warning("[PLACEHOLDER] Insufficient valid depth points")
        return None, None, None, None

    x_coords = x_coords[valid_mask]
    y_coords = y_coords[valid_mask]
    depths = depths[valid_mask]

    points_3d = np.zeros((len(depths), 3))
    points_3d[:, 0] = (x_coords - cx) * depths / fx
    points_3d[:, 1] = (y_coords - cy) * depths / fy
    points_3d[:, 2] = depths

    # 基于 MAD 的离群点剔除（比均值+标准差更鲁棒）
    median = np.median(points_3d, axis=0)
    mad = np.median(np.abs(points_3d - median), axis=0)
    mad = np.maximum(mad, 1e-6)  # 防止除零
    mad_scores = np.max(np.abs(points_3d - median) / mad, axis=1)
    inlier_mask = mad_scores < 3.5  # 3.5 MAD ≈ 3σ
    if np.sum(inlier_mask) >= 10:
        points_3d = points_3d[inlier_mask]

    position = np.mean(points_3d, axis=0)

    centered_points = points_3d - position

    if len(centered_points) >= 3:
        cov = np.cov(centered_points.T)
        eigenvalues, eigenvectors = np.linalg.eigh(cov)
        # eigh 返回升序，翻转为降序
        eigenvalues = eigenvalues[::-1]
        eigenvectors = eigenvectors[:, ::-1]

        if np.linalg.det(eigenvectors) < 0:
            eigenvectors[:, 2] *= -1

        rotation_matrix = eigenvectors
        angle_rad = np.arctan2(rotation_matrix[1, 0], rotation_matrix[0, 0])
    else:
        rotation_matrix = np.eye(3)
        eigenvalues = np.ones(3)
        angle_rad = 0.0

    pose_cam = np.eye(4)
    pose_cam[:3, :3] = rotation_matrix
    pose_cam[:3, 3] = position

    # 投影到主轴坐标系计算 OBB extent（而非 AABB）
    projected = centered_points @ rotation_matrix
    proj_min = np.min(projected, axis=0)
    proj_max = np.max(projected, axis=0)
    extents_3d = proj_max - proj_min

    # OBB 角点（主轴坐标系下计算后变换回相机系）
    corners_local = np.array([
        [proj_min[0], proj_min[1], proj_min[2]],
        [proj_max[0], proj_min[1], proj_min[2]],
        [proj_max[0], proj_max[1], proj_min[2]],
        [proj_min[0], proj_max[1], proj_min[2]],
        [proj_min[0], proj_min[1], proj_max[2]],
        [proj_max[0], proj_min[1], proj_max[2]],
        [proj_max[0], proj_max[1], proj_max[2]],
        [proj_min[0], proj_max[1], proj_max[2]],
    ])
    corners = corners_local @ rotation_matrix.T + position

    # 将位姿和点云从相机坐标系变换到基坐标系
    if T_base_cam is not None:
        pose_base = T_base_cam @ pose_cam
        ones = np.ones((corners.shape[0], 1))
        corners_h = np.hstack([corners, ones])
        corners = (T_base_cam @ corners_h.T).T[:, :3]

        points_h = np.hstack([points_3d, np.ones((points_3d.shape[0], 1))])
        points_base = (T_base_cam @ points_h.T).T[:, :3]
    else:
        pose_base = pose_cam
        points_base = points_3d

    # 业务用顶面角点：直接从 base 点云估计，而不是由 PCA OBB 二次反推。
    # xCore/right-arm base: X 前, Y 上, Z 右。
    # Y 用顶面高分位估计；X/Z 边界用完整目标点云估计，避免顶面筛选
    # 把低一点的左侧边缘点排除后导致 AB 向 +Z 内缩。
    y_cut = np.percentile(points_base[:, 1], 80.0)
    top_points = points_base[points_base[:, 1] >= y_cut]
    if top_points.shape[0] < 10:
        top_points = points_base

    x_min, x_max = np.percentile(points_base[:, 0], [1.0, 99.0])
    z_min, z_max = np.percentile(points_base[:, 2], [1.0, 99.0])
    top_y = float(np.percentile(top_points[:, 1], 90.0))
    top_corners_base = np.array([
        [x_min, top_y, z_min],
        [x_max, top_y, z_min],
        [x_min, top_y, z_max],
        [x_max, top_y, z_max],
    ], dtype=float)

    logger.debug(
        f"[PLACEHOLDER] Estimated pose: pos={pose_base[:3, 3]}, "
        f"angle={np.degrees(angle_rad):.1f}°, extents={extents_3d}"
    )

    return pose_base, top_corners_base, extents_3d, angle_rad


def compute_object_center(mask, depth_image, K, T_base_cam, depth_scale=1.0):
    """
    Compute 3D center point of object from mask and depth.

    Args:
        mask (np.ndarray): Binary segmentation mask
        depth_image (np.ndarray): Depth image in mm
        K (np.ndarray): Camera intrinsic matrix (3x3)
        T_base_cam (np.ndarray): Camera-to-base transform (4x4)
        depth_scale (float): Depth scale factor

    Returns:
        np.ndarray: 3D center point [x, y, z] in meters, or None if failed
    """
    result = get_pose_from_mask(mask, depth_image, K, T_base_cam, depth_scale)
    if result[0] is None:
        return None
    pose_mat = result[0]  # 4x4 变换矩阵
    return pose_mat[:3, 3]


def fit_oriented_bounding_box(points_3d):
    """
    Fit oriented bounding box to 3D point cloud.

    Args:
        points_3d (np.ndarray): 3D points, shape (N, 3)

    Returns:
        dict: OBB parameters containing:
            - center: Center point [x, y, z]
            - extents: Half-extents [dx, dy, dz]
            - rotation: Rotation matrix (3, 3)

    TODO: Implement actual OBB fitting algorithm.
    """
    if points_3d is None or len(points_3d) < 3:
        return None

    center = np.mean(points_3d, axis=0)
    centered = points_3d - center

    cov = np.cov(centered.T)
    eigenvalues, eigenvectors = np.linalg.eigh(cov)
    eigenvalues = eigenvalues[::-1]
    eigenvectors = eigenvectors[:, ::-1]

    if np.linalg.det(eigenvectors) < 0:
        eigenvectors[:, 2] *= -1

    projected = centered @ eigenvectors
    half_extents = (np.max(projected, axis=0) - np.min(projected, axis=0)) / 2.0

    return {
        "center": center.tolist(),
        "extents": half_extents.tolist(),
        "rotation": eigenvectors.tolist(),
    }
