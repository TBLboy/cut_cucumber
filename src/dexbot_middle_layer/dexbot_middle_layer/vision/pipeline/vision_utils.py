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

_PLACEHOLDER_WARN_EMITTED = False


def _mask_to_bool(m: np.ndarray) -> np.ndarray:
    """二值 mask → bool。兼容 SAM 的 0/255、pose_estimator 传入的 0/1、以及 bool / float。"""
    if m.dtype == bool or m.dtype == np.bool_:
        return np.asarray(m, dtype=bool)
    if np.issubdtype(m.dtype, np.floating):
        return m > 0.5
    mx = float(np.max(m)) if m.size else 0.0
    if mx <= 1.0:
        return m > 0
    return m > 127


def _align_mask_to_depth(mask, depth_image: np.ndarray) -> np.ndarray:
    """将二值 mask 缩放到与 depth 相同 (H,W)，避免索引越界。"""
    dh, dw = int(depth_image.shape[0]), int(depth_image.shape[1])
    m = np.squeeze(np.asarray(mask))
    if m.ndim != 2:
        raise ValueError(f"mask must be 2D after squeeze, got shape {m.shape}")
    mh, mw = m.shape[0], m.shape[1]
    mb = _mask_to_bool(m)
    if mh == dh and mw == dw:
        return mb
    try:
        import cv2

        m8 = mb.astype(np.uint8) * 255
        resized = cv2.resize(m8, (dw, dh), interpolation=cv2.INTER_NEAREST)
        return resized > 127
    except ImportError:
        sr = np.minimum(
            (np.arange(dh, dtype=np.float64) * mh / max(dh, 1)).astype(np.intp),
            max(mh - 1, 0),
        )
        sc = np.minimum(
            (np.arange(dw, dtype=np.float64) * mw / max(dw, 1)).astype(np.intp),
            max(mw - 1, 0),
        )
        return mb[np.ix_(sr, sc)]
    except Exception as e:
        raise ValueError(
            f"mask shape {m.shape} != depth {(dh, dw)} and resize failed: {e}"
        ) from e


def get_pose_from_mask(mask, depth_image, K, T_base_cam, depth_scale=1.0, corner_mode="aabb",
                 y_filter_percentile=80.0,
                 x_percentile_low=1.0, x_percentile_high=99.0,
                 z_percentile_low=1.0, z_percentile_high=99.0,
                 top_y_percentile=90.0):
    """
    Estimate 6D pose of object from segmentation mask and depth image.

    Args:
        mask (np.ndarray): Binary segmentation mask, shape (H, W)
        depth_image (np.ndarray): Depth image in mm, shape (H, W)
        K (np.ndarray): Camera intrinsic matrix (3x3)
        T_base_cam (np.ndarray): Camera-to-base transform (4x4)
        depth_scale (float): Scale factor for depth values
        corner_mode (str): "aabb" or "pca_constrained"
        y_filter_percentile (float): Percentile threshold for filtering top-surface points (default 80.0)
        x_percentile_low/x_percentile_high (float): X range percentile bounds (default 1.0/99.0)
        z_percentile_low/z_percentile_high (float): Z range percentile bounds (default 1.0/99.0)
        top_y_percentile (float): Percentile for top surface height (default 90.0)

    Returns:
        tuple: (pose_base, corners, extents_3d, angle_rad)
            - pose_base (np.ndarray): 4x4 pose matrix in base frame
            - corners (np.ndarray): OBB 3D bounding box corners (8x3)
            - extents_3d (np.ndarray): Sorted extents [major, mid, minor] in meters
            - angle_rad (float): Rotation angle in radians
    """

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

    # 业务用顶面角点：aabb 为稳定保底；pca_constrained 用 PCA 方向辅助旋转矩形。
    y_cut = np.percentile(points_base[:, 1], y_filter_percentile)
    top_points = points_base[points_base[:, 1] >= y_cut]
    if top_points.shape[0] < 10:
        top_points = points_base

    x_min, x_max = np.percentile(points_base[:, 0], [x_percentile_low, x_percentile_high])
    z_min, z_max = np.percentile(points_base[:, 2], [z_percentile_low, z_percentile_high])
    top_y = float(np.percentile(top_points[:, 1], top_y_percentile))

    def _aabb_corners_xz():
        return np.array([
            [x_min, z_min],
            [x_max, z_min],
            [x_min, z_max],
            [x_max, z_max],
        ], dtype=float)

    mode = str(corner_mode or "aabb").strip().lower()
    if mode in ("aabb", "axis_aligned", "axis-aligned", "legacy"):
        corners_xz = _aabb_corners_xz()
    else:
        if mode not in ("pca_constrained", "pca", "rotated"):
            logger.warning(f"Unknown corner_mode={corner_mode!r}; falling back to AABB")
        corners_xz = None

    if corners_xz is None:
        x_span = max(float(x_max - x_min), 1e-6)
        z_span = max(float(z_max - z_min), 1e-6)
        x_band = max(0.005, 0.08 * x_span)
        z_band = max(0.005, 0.08 * z_span)

        def _median_in_band(points, mask, value_col, fallback):
            band = points[mask]
            if band.shape[0] < 3:
                return float(fallback)
            return float(np.median(band[:, value_col]))

        z_at_x_min = _median_in_band(
            top_points,
            top_points[:, 0] <= x_min + x_band,
            2,
            (z_min + z_max) * 0.5,
        )
        z_at_x_max = _median_in_band(
            top_points,
            top_points[:, 0] >= x_max - x_band,
            2,
            (z_min + z_max) * 0.5,
        )
        x_at_z_min = _median_in_band(
            top_points,
            top_points[:, 2] <= z_min + z_band,
            0,
            (x_min + x_max) * 0.5,
        )
        x_at_z_max = _median_in_band(
            top_points,
            top_points[:, 2] >= z_max - z_band,
            0,
            (x_min + x_max) * 0.5,
        )

        def _extreme_obs(corners):
            xs = corners[:, 0]
            zs = corners[:, 1]
            ix_min = int(np.argmin(xs))
            ix_max = int(np.argmax(xs))
            iz_min = int(np.argmin(zs))
            iz_max = int(np.argmax(zs))
            return np.array([
                xs[ix_min] - x_min,
                xs[ix_max] - x_max,
                zs[iz_min] - z_min,
                zs[iz_max] - z_max,
                0.5 * (zs[ix_min] - z_at_x_min),
                0.5 * (zs[ix_max] - z_at_x_max),
                0.5 * (xs[iz_min] - x_at_z_min),
                0.5 * (xs[iz_max] - x_at_z_max),
            ], dtype=float)

        try:
            xz = top_points[:, [0, 2]]
            xz_centered = xz - np.mean(xz, axis=0)
            cov_xz = np.cov(xz_centered.T)
            eigvals_xz, eigvecs_xz = np.linalg.eigh(cov_xz)
            d0 = eigvecs_xz[:, int(np.argmax(eigvals_xz))]
            d0 = d0 / max(np.linalg.norm(d0), 1e-12)
            center_xz = np.array([(x_min + x_max) * 0.5, (z_min + z_max) * 0.5], dtype=float)
            ex = 0.5 * x_span
            ez = 0.5 * z_span
            candidates_xz = []

            for d in (d0, np.array([-d0[1], d0[0]], dtype=float)):
                d = d / max(np.linalg.norm(d), 1e-12)
                p = np.array([-d[1], d[0]], dtype=float)
                ax = abs(float(d[0]))
                az = abs(float(d[1]))
                denom = ax * ax - az * az
                if abs(denom) < 1e-4:
                    continue
                half_u = (ex * ax - ez * az) / denom
                half_v = (ez * ax - ex * az) / denom
                if half_u <= 0.0 or half_v <= 0.0:
                    continue
                corners = np.array([
                    center_xz + half_u * d + half_v * p,
                    center_xz + half_u * d - half_v * p,
                    center_xz - half_u * d + half_v * p,
                    center_xz - half_u * d - half_v * p,
                ], dtype=float)
                score = float(np.sum((_extreme_obs(corners) / max(x_span, z_span, 1e-6)) ** 2))
                candidates_xz.append((score, corners))

            if not candidates_xz:
                raise ValueError("no valid PCA-constrained rectangle candidate")
            corners_xz = min(candidates_xz, key=lambda item: item[0])[1]
        except Exception as exc:
            logger.warning(f"PCA-constrained corner fit failed, falling back to AABB: {exc}")
            corners_xz = _aabb_corners_xz()

    candidates = np.column_stack([
        corners_xz[:, 0],
        np.full(4, top_y, dtype=float),
        corners_xz[:, 1],
    ])

    by_z = candidates[np.argsort(candidates[:, 2])]
    cd = by_z[:2][np.argsort(by_z[:2, 0])]
    ab = by_z[2:][np.argsort(by_z[2:, 0])]
    top_corners_base = np.vstack([ab[0], ab[1], cd[0], cd[1]])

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
