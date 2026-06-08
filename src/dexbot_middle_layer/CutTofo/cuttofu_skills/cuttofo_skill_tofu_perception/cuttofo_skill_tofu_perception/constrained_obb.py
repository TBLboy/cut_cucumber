"""Tofu task vision: AABB and constrained_obb pose from mask + depth.

Migrated from verified cuttofo_xcore / dexbot_middle_layer vision_utils.
Used only by cuttofo_skill_tofu_perception (not the generic pose_estimator).
"""

import numpy as np
from scipy.spatial.transform import Rotation as R
from scipy.spatial import KDTree
import logging
import cv2

logger = logging.getLogger(__name__)

_PLACEHOLDER_WARN_EMITTED = False


def _mask_to_bool(m):
    if m.dtype == bool or m.dtype == np.bool_:
        return np.asarray(m, dtype=bool)
    if np.issubdtype(m.dtype, np.floating):
        return m > 0.5
    mx = float(np.max(m)) if m.size else 0.0
    if mx <= 1.0:
        return m > 0
    return m > 127


def _align_mask_to_depth(mask, depth_image):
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


def _downsample_depth_image(depth_image, factor):
    factor = max(1, int(factor))
    if factor <= 1:
        return depth_image.astype(np.float32)
    height, width = depth_image.shape[:2]
    small_w = max(1, width // factor)
    small_h = max(1, height // factor)
    reduced = cv2.resize(
        depth_image.astype(np.float32),
        (small_w, small_h),
        interpolation=cv2.INTER_AREA,
    )
    return cv2.resize(reduced, (width, height), interpolation=cv2.INTER_LINEAR)


def _fill_depth_holes(depth_image, kernel_size=3):
    kernel_size = max(0, int(kernel_size))
    if kernel_size <= 1:
        return depth_image
    valid_mask = depth_image > 0.0
    if not np.any(valid_mask):
        return depth_image
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (kernel_size, kernel_size))
    dilated = cv2.dilate(depth_image, kernel)
    filled = depth_image.copy()
    filled[~valid_mask] = dilated[~valid_mask]
    return filled


def preprocess_depth_for_obb(depth_image,
                             decimate_factor=1,
                             spatial_filter_d=5,
                             spatial_sigma_color=20.0,
                             spatial_sigma_space=20.0,
                             hole_fill_kernel=3):
    """Lightweight depth preprocessing chain for constrained OBB."""
    depth_filtered = _downsample_depth_image(depth_image, decimate_factor)
    depth_filtered = cv2.bilateralFilter(
        depth_filtered.astype(np.float32),
        d=max(1, int(spatial_filter_d)),
        sigmaColor=max(0.0, float(spatial_sigma_color)),
        sigmaSpace=max(0.0, float(spatial_sigma_space)),
    )
    return _fill_depth_holes(depth_filtered, kernel_size=hole_fill_kernel)


def _voxel_downsample(points, voxel_size):
    if voxel_size <= 0:
        return points
    # Compute voxel indices for each point
    voxel_indices = np.floor(points / voxel_size).astype(np.int64)
    # Use a structured view to find unique voxels
    # Convert to a 1D key using a hashable tuple
    # Efficient: use np.unique on a view of the structured array
    dtype = np.dtype([('x', voxel_indices.dtype), ('y', voxel_indices.dtype), ('z', voxel_indices.dtype)])
    structured = np.empty(len(voxel_indices), dtype=dtype)
    structured['x'] = voxel_indices[:, 0]
    structured['y'] = voxel_indices[:, 1]
    structured['z'] = voxel_indices[:, 2]
    unique, inverse, counts = np.unique(structured, return_inverse=True, return_counts=True)
    # For each unique voxel, pick one point (e.g., centroid of points in that voxel)
    # Sum points per voxel and divide by count
    sum_points = np.zeros((len(unique), 3), dtype=points.dtype)
    np.add.at(sum_points, inverse, points)
    downsampled = sum_points / counts[:, np.newaxis]
    return downsampled


def _statistical_outlier_removal(points, nb_neighbors=20, std_ratio=1.0):
    if len(points) < nb_neighbors + 1:
        return points
    tree = KDTree(points)
    # Query neighbors (including self? We want k+1 to exclude self)
    dists, indices = tree.query(points, k=nb_neighbors + 1)  # shape (N, k+1)
    # First neighbor is the point itself (distance 0)
    neighbor_dists = dists[:, 1:]  # exclude self
    mean_dists = neighbor_dists.mean(axis=1)
    global_mean = mean_dists.mean()
    global_std = mean_dists.std()
    threshold = global_mean + std_ratio * global_std
    inlier_mask = mean_dists < threshold
    return points[inlier_mask]


def _radius_outlier_removal(points, radius=0.01, nb_points=8):
    if len(points) == 0:
        return points
    tree = KDTree(points)
    # Count neighbors within radius (including self)
    neighbors = tree.query_ball_point(points, r=radius)
    counts = np.array([len(inds) for inds in neighbors])
    inlier_mask = counts >= nb_points
    return points[inlier_mask]


def _dbscan_largest_cluster(points, eps=0.01, min_samples=10):
    """Simple DBSCAN that returns mask of points belonging to the largest cluster.
    Points not in any cluster (noise) are excluded.
    """
    N = len(points)
    if N == 0:
        return np.zeros(0, dtype=bool)
    tree = KDTree(points)
    # Find all neighbors within eps for each point
    neighbor_lists = tree.query_ball_point(points, r=eps)
    # Build adjacency (undirected) - later we'll traverse
    visited = np.zeros(N, dtype=bool)
    clusters = []  # list of point index arrays
    # Stack-based DFS for connectivity
    for i in range(N):
        if visited[i]:
            continue
        visited[i] = True
        if len(neighbor_lists[i]) < min_samples:
            continue  # noise, not a core point
        # Start new cluster
        cluster = []
        stack = [i]
        while stack:
            cur = stack.pop()
            cluster.append(cur)
            for nb in neighbor_lists[cur]:
                if not visited[nb]:
                    visited[nb] = True
                    if len(neighbor_lists[nb]) >= min_samples:
                        stack.append(nb)
        clusters.append(np.array(cluster))
    if not clusters:
        return np.zeros(0, dtype=bool)
    # Pick largest cluster
    largest_idx = np.argmax([len(c) for c in clusters])
    largest_set = set(clusters[largest_idx])
    mask = np.array([i in largest_set for i in range(N)], dtype=bool)
    return mask


def clean_point_cloud(points, voxel_size=0.002, sor_nb_neighbors=20, sor_std_ratio=1.0,
                      ror_radius=0.01, ror_nb_points=8,
                      dbscan_eps=0.01, dbscan_min_points=10):
    """Apply cleaning pipeline: voxel downsample, SOR, ROR, DBSCAN (largest cluster)."""
    cleaned = np.asarray(points, dtype=float)
    n_in = len(cleaned)
    if n_in < 30:
        return cleaned
    # Sparse clouds (USB2 / small mask): heavy filtering collapses to too few points.
    if n_in < 200:
        return cleaned
    if voxel_size > 0:
        cleaned = _voxel_downsample(cleaned, voxel_size)
        if len(cleaned) < 30:
            logger.warning(f"After voxel downsample: only {len(cleaned)} points")
            return points
    if sor_nb_neighbors > 0 and sor_std_ratio > 0 and len(cleaned) > sor_nb_neighbors + 1:
        cleaned = _statistical_outlier_removal(cleaned, nb_neighbors=sor_nb_neighbors, std_ratio=sor_std_ratio)
        if len(cleaned) < 30:
            logger.warning(f"After SOR: only {len(cleaned)} points")
            return points
    if ror_radius > 0 and ror_nb_points > 0:
        cleaned = _radius_outlier_removal(cleaned, radius=ror_radius, nb_points=ror_nb_points)
        if len(cleaned) < 30:
            logger.warning(f"After ROR: only {len(cleaned)} points")
            return points
    if dbscan_eps > 0 and dbscan_min_points > 0:
        dbscan_mask = _dbscan_largest_cluster(cleaned, eps=dbscan_eps, min_samples=dbscan_min_points)
        cleaned = cleaned[dbscan_mask]
        if len(cleaned) < 30:
            logger.warning(f"After DBSCAN: only {len(cleaned)} points")
            return points
    return cleaned


def fit_constrained_obb_xz(points, margin=0.003, angle_step_deg=0.5, bounds_points=None,
                           bounds_top_keep_ratio=1.0, top_y_percentile=99.0,
                           bounds_u_percentile_low=2.0, bounds_u_percentile_high=98.0,
                           bounds_v_percentile_low=2.0, bounds_v_percentile_high=98.0,
                           enable_fixed_dims=False,
                           fixed_long_side=0.0,
                           fixed_short_side=0.0):
    """Fit yaw-only OBB to points (base frame). Returns pose (4x4), top corners (4x3), extents, angle_rad.
    Points: (N,3) in base frame (cleaned eroded fit points, for yaw search only).
    bounds_points: (M,3) in base frame (full-mask uncleaned points, for final box dimensions).
    bounds_top_keep_ratio: keep highest portion of bounds_points by base Y (default 1.0 = all).
    top_y_percentile: percentile of retained bounds points for top surface height (default 99.0).
    bounds_u_percentile_{low,high}: long-axis percentile bounds (default 2/98).
    bounds_v_percentile_{low,high}: short-axis percentile bounds (default 2/98).
    enable_fixed_dims: if True, override measured major/minor lengths with fixed dimensions.
    fixed_long_side: constrained long-side length in meters.
    fixed_short_side: constrained short-side length in meters.
    """
    if len(points) < 30:
        raise ValueError(f"Not enough points for OBB fitting: {len(points)}")
    if bounds_points is None:
        bounds_points = points
    bounds_points = np.asarray(bounds_points, dtype=float)
    if len(bounds_points) < 30:
        bounds_points = points

    # Y-filtering: keep only the highest portion of bounds points for top-footprint estimation.
    # Yaw estimation still uses the cleaned fit points (unchanged).
    ratio = max(0.01, min(1.0, float(bounds_top_keep_ratio)))
    if ratio < 1.0:
        y_vals = bounds_points[:, 1]
        y_threshold = np.percentile(y_vals, 100.0 * (1.0 - ratio))
        bounds_sub = bounds_points[y_vals >= y_threshold]
        if len(bounds_sub) >= 30:
            bounds_points = bounds_sub
        else:
            logger.debug(f"[constrained_obb] Y-filtered bounds too few ({len(bounds_sub)}), using full bounds")

    y_min = float(bounds_points[:, 1].min())
    y_max = float(np.percentile(bounds_points[:, 1], max(50.0, min(100.0, float(top_y_percentile)))))
    height = max(y_max - y_min, 0.0)

    # XZ points (fit points for yaw search)
    xz = points[:, [0, 2]]
    # Exhaustive yaw search
    best_area = None
    best_theta = 0.0
    best_u_span = None
    best_v_span = None
    best_u_min = None
    best_u_max = None
    best_v_min = None
    best_v_max = None
    # Precompute increments in radians
    step_rad = np.deg2rad(max(float(angle_step_deg), 1e-3))
    # We'll search 0 to pi (0-180°) exclusive of pi
    thetas = np.arange(0, np.pi, step_rad)
    for theta in thetas:
        cos = np.cos(theta)
        sin = np.sin(theta)
        u = xz[:, 0] * cos + xz[:, 1] * sin
        v = -xz[:, 0] * sin + xz[:, 1] * cos
        u_min = float(u.min())
        u_max = float(u.max())
        v_min = float(v.min())
        v_max = float(v.max())
        u_span = u_max - u_min
        v_span = v_max - v_min
        area = u_span * v_span
        if best_area is None or area < best_area:
            best_area = area
            best_theta = theta
            best_u_span = u_span
            best_v_span = v_span
            best_u_min = u_min
            best_u_max = u_max
            best_v_min = v_min
            best_v_max = v_max
    cos = np.cos(best_theta)
    sin = np.sin(best_theta)
    # Final bounds from possibly-Y-filtered bounds_points
    bounds_xz = bounds_points[:, [0, 2]]
    bounds_u = bounds_xz[:, 0] * cos + bounds_xz[:, 1] * sin
    bounds_v = -bounds_xz[:, 0] * sin + bounds_xz[:, 1] * cos
    
    bounds_u_raw_min = float(bounds_u.min())
    bounds_u_raw_max = float(bounds_u.max())
    bounds_v_raw_min = float(bounds_v.min())
    bounds_v_raw_max = float(bounds_v.max())
    u_span_raw = bounds_u_raw_max - bounds_u_raw_min
    v_span_raw = bounds_v_raw_max - bounds_v_raw_min
    
    u_lo_raw = max(0.0, min(100.0, float(bounds_u_percentile_low)))
    u_hi_raw = max(0.0, min(100.0, float(bounds_u_percentile_high)))
    v_lo_raw = max(0.0, min(100.0, float(bounds_v_percentile_low)))
    v_hi_raw = max(0.0, min(100.0, float(bounds_v_percentile_high)))
    
    if u_span_raw >= v_span_raw:
        u_lo, u_hi = u_lo_raw, u_hi_raw
        v_lo, v_hi = v_lo_raw, v_hi_raw
    else:
        u_lo, u_hi = v_lo_raw, v_hi_raw
        v_lo, v_hi = u_lo_raw, u_hi_raw
    
    if u_lo > u_hi:
        u_lo, u_hi = u_hi, u_lo
    if u_lo < u_hi and u_lo < 50.0:
        bounds_u_min, bounds_u_max = np.percentile(bounds_u, [u_lo, u_hi])
    else:
        bounds_u_min = float(bounds_u.min())
        bounds_u_max = float(bounds_u.max())
    if v_lo > v_hi:
        v_lo, v_hi = v_hi, v_lo
    if v_lo < v_hi and v_lo < 50.0:
        bounds_v_min, bounds_v_max = np.percentile(bounds_v, [v_lo, v_hi])
    else:
        bounds_v_min = float(bounds_v.min())
        bounds_v_max = float(bounds_v.max())
    bounds_u_span = bounds_u_max - bounds_u_min
    bounds_v_span = bounds_v_max - bounds_v_min

    # Determine major/minor from final bounds, while keeping yaw from cleaned fit points.
    if bounds_u_span >= bounds_v_span:
        major_len = bounds_u_span
        minor_len = bounds_v_span
        major_theta = best_theta
        e1 = np.array([np.cos(major_theta), 0, np.sin(major_theta)])
        e3 = np.array([-np.sin(major_theta), 0, np.cos(major_theta)])
    else:
        major_len = bounds_v_span
        minor_len = bounds_u_span
        major_theta = best_theta + np.pi/2  # rotate by 90°
        # Normalize angle to [0, 2π)
        major_theta = np.mod(major_theta, 2*np.pi)
        e1 = np.array([-np.sin(best_theta), 0, np.cos(best_theta)])
        e3 = np.array([-np.cos(best_theta), 0, -np.sin(best_theta)])  # keep [e1,e2,e3] right-handed
    if enable_fixed_dims:
        long_side = float(fixed_long_side)
        short_side = float(fixed_short_side)
        if long_side > 0.0 and short_side > 0.0:
            if short_side > long_side:
                long_side, short_side = short_side, long_side
            major_len = long_side
            minor_len = short_side
        else:
            logger.warning(
                "[constrained_obb] enable_fixed_dims=True but invalid fixed dims "
                f"(long={long_side:.4f}, short={short_side:.4f}); using measured dims"
            )
    e2 = np.array([0.0, 1.0, 0.0])
    # Pose rotation matrix
    R_obb = np.column_stack([e1, e2, e3])  # (3,3)

    # Center from fitted bounds (geometric center, not point mean)
    u_center = 0.5 * (bounds_u_min + bounds_u_max)
    v_center = 0.5 * (bounds_v_min + bounds_v_max)
    u_axis_xz = np.array([np.cos(best_theta), np.sin(best_theta)])
    v_axis_xz = np.array([-np.sin(best_theta), np.cos(best_theta)])
    center_xz = u_center * u_axis_xz + v_center * v_axis_xz
    center = np.array([center_xz[0], 0.5 * (y_min + y_max), center_xz[1]], dtype=float)
    # Apply margin: extend each half-extent by margin
    half_major = major_len / 2.0 + margin
    half_minor = minor_len / 2.0 + margin
    half_height = height / 2.0 + margin
    # Extents stay axis-consistent with R_obb columns: [major, height, minor].
    extents_unsorted = np.array([major_len + 2 * margin, height + 2 * margin, minor_len + 2 * margin])
    # Compute top corners (sy = +1)
    sx_vals = [-1.0, 1.0]  # along e1
    sz_vals = [-1.0, 1.0]  # along e3
    top_corners = []
    for sx in sx_vals:
        for sz in sz_vals:
            pt = center + sx * half_major * e1 + half_height * e2 + sz * half_minor * e3
            top_corners.append(pt)
    top_corners = np.array(top_corners)  # shape (4,3)
    # Order corners as: (max Z, min X), (max Z, max X), (min Z, min X), (min Z, max X)
    # Sort by z ascending then x ascending within same z group
    order = np.lexsort((top_corners[:,0], top_corners[:,2]))
    sorted_corners = top_corners[order]
    low = sorted_corners[:2]   # smallest Z
    high = sorted_corners[2:]  # largest Z
    # Within each pair, ensure sorted by X ascending (already from lexsort? yes because second key is x)
    # Stack as high[0], high[1], low[0], low[1]
    top_corners_ordered = np.vstack([high[0], high[1], low[0], low[1]])
    # Angle in radians
    angle_rad = np.arctan2(e1[2], e1[0])
    if angle_rad < 0:
        angle_rad += 2*np.pi
    # Pose matrix 4x4
    pose_base = np.eye(4)
    pose_base[:3, :3] = R_obb
    pose_base[:3, 3] = center
    return pose_base, top_corners_ordered, extents_unsorted, angle_rad


def get_pose_constrained_obb(mask, depth_image, K, T_base_cam, depth_scale=1.0,
                             mask_erode_px=5, obb_margin=0.003, obb_angle_step_deg=0.5,
                             obb_voxel_size=0.002, obb_sor_nb_neighbors=20, obb_sor_std_ratio=1.0,
                             obb_ror_radius=0.01, obb_ror_nb_points=8,
                             obb_dbscan_eps=0.01, obb_dbscan_min_points=10,
                             obb_depth_decimate_factor=1,
                             obb_depth_spatial_filter_d=5,
                             obb_depth_spatial_sigma_color=20.0,
                             obb_depth_spatial_sigma_space=20.0,
                             obb_depth_hole_fill_kernel=3,
                             obb_bounds_top_keep_ratio=0.8,
                             obb_top_y_percentile=99.0,
                             obb_bounds_u_percentile_low=2.0,
                             obb_bounds_u_percentile_high=98.0,
                             obb_bounds_v_percentile_low=2.0,
                             obb_bounds_v_percentile_high=98.0,
                             enable_fixed_dims=False,
                             fixed_long_side=0.0,
                             fixed_short_side=0.0):
    """Full pipeline for constrained OBB pose estimation."""
    # 1. Ensure mask matches depth size (same as existing)
    if mask is None or depth_image is None:
        logger.error("[constrained_obb] Invalid input: mask or depth_image is None")
        return None, None, None, None
    # Resize mask if needed (copy from get_pose_from_mask)
    K_eff = np.array(K, dtype=float).copy()
    if mask.shape[:2] != depth_image.shape[:2]:
        mask_h, mask_w = mask.shape[:2]
        depth_h, depth_w = depth_image.shape[:2]
        sx = depth_w / float(mask_w)
        sy = depth_h / float(mask_h)
        logger.warning(f"[constrained_obb] Mask size {mask.shape[:2]} != Depth size {depth_image.shape[:2]}, resizing mask and scaling K")
        mask = cv2.resize(mask, (depth_w, depth_h), interpolation=cv2.INTER_NEAREST)
        K_eff[0,0] *= sx
        K_eff[0,2] *= sx
        K_eff[1,1] *= sy
        K_eff[1,2] *= sy
    mask_full_bool = mask > 0

    # 2. Mask erosion (if specified). Eroded points are used to estimate yaw
    # robustly; full-mask points are used later for final box bounds.
    if mask_erode_px > 0:
        import cv2
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*mask_erode_px+1, 2*mask_erode_px+1))
        mask_eroded = cv2.erode(mask.astype(np.uint8), kernel)
    else:
        mask_eroded = mask
    mask_bool = mask_eroded > 0
    mask_pixels = np.where(mask_bool)
    if len(mask_pixels[0]) == 0:
        logger.warning("[constrained_obb] Empty mask after erosion")
        return None, None, None, None
    # 3. Depth preprocessing and backprojection
    depth_smoothed = preprocess_depth_for_obb(
        depth_image,
        decimate_factor=obb_depth_decimate_factor,
        spatial_filter_d=obb_depth_spatial_filter_d,
        spatial_sigma_color=obb_depth_spatial_sigma_color,
        spatial_sigma_space=obb_depth_spatial_sigma_space,
        hole_fill_kernel=obb_depth_hole_fill_kernel,
    )
    fx, fy = K_eff[0,0], K_eff[1,1]
    cx, cy = K_eff[0,2], K_eff[1,2]
    def _points_from_mask(mask_bool):
        y_coords, x_coords = np.where(mask_bool)
        depths = depth_smoothed[y_coords, x_coords] * depth_scale / 1000.0
        valid_mask = (depths > 0.1) & (depths < 2.0)
        if np.sum(valid_mask) < 10:
            return np.empty((0, 3), dtype=np.float64)
        x_coords = x_coords[valid_mask]
        y_coords = y_coords[valid_mask]
        depths = depths[valid_mask]
        points_3d = np.zeros((len(depths), 3), dtype=np.float64)
        points_3d[:,0] = (x_coords - cx) * depths / fx
        points_3d[:,1] = (y_coords - cy) * depths / fy
        points_3d[:,2] = depths
        return points_3d

    points_3d = _points_from_mask(mask_bool)
    bounds_points_3d = _points_from_mask(mask_full_bool)
    if len(points_3d) < 10:
        if len(bounds_points_3d) >= 10:
            logger.warning(
                "[constrained_obb] Eroded mask too sparse; using full mask for yaw fit"
            )
            points_3d = bounds_points_3d
        else:
            logger.warning("[constrained_obb] Insufficient valid depth points after eroded mask")
            return None, None, None, None
    if len(bounds_points_3d) < 30:
        logger.warning("[constrained_obb] Insufficient valid depth points for full-mask bounds; using eroded points")
        bounds_points_3d = points_3d

    # 4. Transform to base frame
    T = np.array(T_base_cam, dtype=float) if T_base_cam is not None else np.eye(4)
    if T.shape == (4,4):
        points_h = np.hstack([points_3d, np.ones((points_3d.shape[0],1))])
        points_base = (T @ points_h.T).T[:, :3]
        bounds_points_h = np.hstack([bounds_points_3d, np.ones((bounds_points_3d.shape[0],1))])
        bounds_points_base = (T @ bounds_points_h.T).T[:, :3]
    else:
        logger.error("T_base_cam must be 4x4 matrix")
        points_base = points_3d
        bounds_points_base = bounds_points_3d

    # 5. Point cloud cleaning
    cleaned = clean_point_cloud(points_base, voxel_size=obb_voxel_size,
                               sor_nb_neighbors=obb_sor_nb_neighbors, sor_std_ratio=obb_sor_std_ratio,
                               ror_radius=obb_ror_radius, ror_nb_points=obb_ror_nb_points,
                               dbscan_eps=obb_dbscan_eps, dbscan_min_points=obb_dbscan_min_points)
    if len(cleaned) < 30:
        if len(points_base) >= 30:
            logger.warning(
                f"[constrained_obb] Cleaning left {len(cleaned)} pts; "
                f"using raw backprojected cloud ({len(points_base)} pts)"
            )
            cleaned = points_base
        else:
            logger.warning(f"[constrained_obb] Not enough points after cleaning: {len(cleaned)}")
            return None, None, None, None
    # 6. Fit constrained OBB
    return fit_constrained_obb_xz(cleaned, margin=obb_margin, angle_step_deg=obb_angle_step_deg,
                                  bounds_points=bounds_points_base,
                                  bounds_top_keep_ratio=obb_bounds_top_keep_ratio,
                                  top_y_percentile=obb_top_y_percentile,
                                  bounds_u_percentile_low=obb_bounds_u_percentile_low,
                                  bounds_u_percentile_high=obb_bounds_u_percentile_high,
                                  bounds_v_percentile_low=obb_bounds_v_percentile_low,
                                  bounds_v_percentile_high=obb_bounds_v_percentile_high,
                                  enable_fixed_dims=enable_fixed_dims,
                                  fixed_long_side=fixed_long_side,
                                  fixed_short_side=fixed_short_side)


def get_pose_from_mask(mask, depth_image, K, T_base_cam, depth_scale=1.0, corner_mode="aabb",
                   y_filter_percentile=80.0,
                   x_percentile_low=1.0, x_percentile_high=99.0,
                   z_percentile_low=1.0, z_percentile_high=99.0,
                   top_y_percentile=90.0,
                   # OBB parameters (used only when corner_mode == "constrained_obb")
                   mask_erode_px=5,
                    obb_margin=0.003,
                   obb_angle_step_deg=0.5,
                   obb_voxel_size=0.002,
                   obb_sor_nb_neighbors=20,
                   obb_sor_std_ratio=1.0,
                    obb_ror_radius=0.01,
                    obb_ror_nb_points=8,
                    obb_dbscan_eps=0.01,
                    obb_dbscan_min_points=10,
                    obb_depth_decimate_factor=1,
                    obb_depth_spatial_filter_d=5,
                    obb_depth_spatial_sigma_color=20.0,
                    obb_depth_spatial_sigma_space=20.0,
                    obb_depth_hole_fill_kernel=3,
                    obb_bounds_top_keep_ratio=0.8,
                    obb_top_y_percentile=99.0,
                    obb_bounds_u_percentile_low=2.0,
                    obb_bounds_u_percentile_high=98.0,
                    obb_bounds_v_percentile_low=2.0,
                    obb_bounds_v_percentile_high=98.0,
                    enable_fixed_dims=False,
                    fixed_long_side=0.0,
                    fixed_short_side=0.0):
    """
    Estimate 6D pose of object from segmentation mask and depth image.

    Args:
        mask (np.ndarray): Binary segmentation mask, shape (H, W)
        depth_image (np.ndarray): Depth image in mm, shape (H, W)
        K (np.ndarray): Camera intrinsic matrix (3x3)
        T_base_cam (np.ndarray): Camera-to-base transform (4x4)
        depth_scale (float): Scale factor for depth values
        corner_mode (str): "aabb" (legacy) or "constrained_obb" (yaw-only OBB)
        y_filter_percentile (float): Percentile threshold for filtering top-surface points (default 80.0)
        x_percentile_low/x_percentile_high (float): X range percentile bounds (default 1.0/99.0)
        z_percentile_low/z_percentile_high (float): Z range percentile bounds (default 1.0/99.0)
        top_y_percentile (float): Percentile for top surface height (default 90.0)
        mask_erode_px (int): Erosion radius for mask in pixels (default 5)
        obb_margin (float): Margin added to OBB extents in meters (default 0.003)
        obb_angle_step_deg (float): Angle step for exhaustive yaw search in degrees (default 0.5)
        obb_voxel_size (float): Voxel size for downsampling in meters (default 0.002)
        obb_sor_nb_neighbors (int): Number of neighbors for statistical outlier removal (default 20)
        obb_sor_std_ratio (float): Std ratio threshold for SOR (default 1.0)
        obb_ror_radius (float): Radius for radius outlier removal in meters (default 0.01)
        obb_ror_nb_points (int): Minimum neighbors within radius for ROR (default 8)
        obb_dbscan_eps (float): DBSCAN clustering epsilon in meters (default 0.01)
        obb_dbscan_min_points (int): Minimum points to form a DBSCAN cluster (default 10)
        obb_depth_decimate_factor (int): Optional depth decimation factor before filtering (default 1)
        obb_depth_spatial_filter_d (int): Bilateral filter diameter used as spatial smoothing proxy (default 5)
        obb_depth_spatial_sigma_color (float): Bilateral sigmaColor for depth smoothing (default 20.0)
        obb_depth_spatial_sigma_space (float): Bilateral sigmaSpace for depth smoothing (default 20.0)
        obb_depth_hole_fill_kernel (int): Morphological hole-fill kernel size for zero-depth gaps (default 3)
        obb_bounds_top_keep_ratio (float): Keep highest ratio of bounds points by base Y (default 0.8, 1.0=all)
        obb_top_y_percentile (float): Percentile for top surface height from retained bounds points (default 99.0)
        obb_bounds_u_percentile_low (float): U-axis lower percentile to resist outlier expansion (default 2.0)
        obb_bounds_u_percentile_high (float): U-axis upper percentile to resist outlier expansion (default 98.0)
        obb_bounds_v_percentile_low (float): V-axis lower percentile to resist outlier expansion (default 2.0)
        obb_bounds_v_percentile_high (float): V-axis upper percentile to resist outlier expansion (default 98.0)

    Returns:
        tuple: (pose_base, corners, extents_3d, angle_rad)
            - pose_base (np.ndarray): 4x4 pose matrix in base frame
            - corners (np.ndarray): OBB 3D bounding box corners (8x3)
            - extents_3d (np.ndarray): Sorted extents [major, height, minor] in meters
            - angle_rad (float): Yaw angle of OBB's major axis from base X, in radians
    """

    if mask is None or depth_image is None:
        logger.error("[PLACEHOLDER] Invalid input: mask or depth_image is None")
        return None, None, None, None

    mode = str(corner_mode or "aabb").strip().lower()
    if mode in ("constrained_obb", "obb", "yaw_obb"):
        obb_result = get_pose_constrained_obb(
            mask,
            depth_image,
            K,
            T_base_cam,
            depth_scale=depth_scale,
            mask_erode_px=mask_erode_px,
            obb_margin=obb_margin,
            obb_angle_step_deg=obb_angle_step_deg,
            obb_voxel_size=obb_voxel_size,
            obb_sor_nb_neighbors=obb_sor_nb_neighbors,
            obb_sor_std_ratio=obb_sor_std_ratio,
            obb_ror_radius=obb_ror_radius,
            obb_ror_nb_points=obb_ror_nb_points,
            obb_dbscan_eps=obb_dbscan_eps,
            obb_dbscan_min_points=obb_dbscan_min_points,
            obb_depth_decimate_factor=obb_depth_decimate_factor,
            obb_depth_spatial_filter_d=obb_depth_spatial_filter_d,
            obb_depth_spatial_sigma_color=obb_depth_spatial_sigma_color,
            obb_depth_spatial_sigma_space=obb_depth_spatial_sigma_space,
            obb_depth_hole_fill_kernel=obb_depth_hole_fill_kernel,
            obb_bounds_top_keep_ratio=obb_bounds_top_keep_ratio,
            obb_top_y_percentile=obb_top_y_percentile,
            obb_bounds_u_percentile_low=obb_bounds_u_percentile_low,
            obb_bounds_u_percentile_high=obb_bounds_u_percentile_high,
            obb_bounds_v_percentile_low=obb_bounds_v_percentile_low,
            obb_bounds_v_percentile_high=obb_bounds_v_percentile_high,
            enable_fixed_dims=enable_fixed_dims,
            fixed_long_side=fixed_long_side,
            fixed_short_side=fixed_short_side,
        )
        if obb_result[0] is not None:
            return obb_result
        logger.warning("[constrained_obb] Failed; falling back to legacy AABB/PCA path")
        mode = "aabb"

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
        mask = cv2.resize(mask, (depth_image.shape[1], depth_image.shape[0]), interpolation=cv2.INTER_NEAREST)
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

    if mode not in ("aabb", "axis_aligned", "axis-aligned", "legacy"):
        logger.warning(f"Unknown corner_mode={corner_mode!r}; using AABB")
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
