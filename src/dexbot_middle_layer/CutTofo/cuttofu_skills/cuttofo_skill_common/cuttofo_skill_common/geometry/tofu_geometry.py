from __future__ import annotations

import numpy as np
from scipy.spatial.transform import Rotation


# ── 坐标系约定 ─────────────────────────────────────────
# xCore (AR5): Base X→(前), Y↑(上), Z→(右)
# 法兰归零与 base 同向
# arm 在 +Z 侧（右侧）
#
# 核心约束:
#   刀脊 = tcp_Y = v 方向（沿豆腐右边棱边）
#   刀面法线 = tcp_Z，与 XZ 平面夹角 = plane_angle
#   v: 在 XZ 平面内，v · base_X+ > 0（锐角约束）
#   l: ⊥ v，在 XZ 平面内，l · base_Z- > 0（朝左偏移）
# ────────────────────────────────────────────────────────


def reconstruct_corners(
    pos: np.ndarray, quat: np.ndarray, extents: np.ndarray
) -> np.ndarray:
    """OBB 中心 + 四元数 + 尺寸 → 8 个 base 系角点."""
    half = np.asarray(extents, dtype=float) / 2.0
    signs = np.array([
        [-1, -1, -1],
        [+1, -1, -1],
        [+1, +1, -1],
        [-1, +1, -1],
        [-1, -1, +1],
        [+1, -1, +1],
        [+1, +1, +1],
        [-1, +1, +1],
    ], dtype=float)
    corners_local = signs * half
    R = Rotation.from_quat(quat).as_matrix()
    return corners_local @ R.T + np.asarray(pos, dtype=float)


def extract_top_corners(corners_8: np.ndarray) -> np.ndarray:
    """8 角点 → 按业务定义排序后的顶面 4 点 A/B/C/D.

    A, B 是 base Z 最大侧的两个顶点，A→B 方向保证 X 分量为正；
    C, D 是另一侧顶点，同样按 X 方向排序。这样 visualizer 标注的
    A/B 与 compute_edge_dir()/compute_tcp_target_from_corners() 的定义一致。
    """
    indices = np.argsort(corners_8[:, 1])[-4:]
    top = corners_8[indices]

    by_z = top[np.argsort(top[:, 2])]
    left = by_z[:2]
    right = by_z[2:]

    left = left[np.argsort(left[:, 0])]
    right = right[np.argsort(right[:, 0])]

    A, B = right[0], right[1]
    C, D = left[0], left[1]
    return np.vstack([A, B, C, D])


def compute_edge_dir(corners_4: np.ndarray) -> np.ndarray:
    """顶面 4 角点 → 右边棱边方向向量（归一化，XZ 平面内，与 base_X+ 锐角）.

    A, B = Z 最大的 2 个顶点（右边棱边端点）
    v = AB 方向，投影到 XZ 平面，保证 v.x > 0
    """
    sorted_idx = np.argsort(corners_4[:, 2])
    A = corners_4[sorted_idx[-2]]  # Z 第二大（次右）
    B = corners_4[sorted_idx[-1]]  # Z 最大（最右）

    # v = AB 方向，取使 X 分量 > 0 的方向
    v_raw = B - A if B[0] > A[0] else A - B

    # 投影到 XZ 平面（Y 分量置零）
    edge_dir = np.array([v_raw[0], 0.0, v_raw[2]])
    norm = np.linalg.norm(edge_dir)
    if norm < 1e-12 or abs(edge_dir[0] / norm) < 1e-6:
        # 退化情况：AB 边平行于 Z 轴（v.x ≈ 0），无法满足锐角约束，回退默认
        return np.array([1.0, 0.0, 0.0])
    return edge_dir / norm


def compute_tcp_target_from_corners(
    corners_4: np.ndarray,
    offset_a: float = 0.03,
    vertical_offset: float = 0.03,
    offset_x: float = 0.0,
) -> np.ndarray:
    """7 步几何算法: 顶面 4 角点 → TCP 目标点.

    Step 1: top_y = mean(corners_4[:, 1])
    Step 2: A, B = Z 最大的 2 个顶点（右边棱边）
    Step 3: v = AB 方向，投影 XZ，保证 v.x > 0
    Step 4: l 是 AB 在 XZ 平面内的垂线，选择 l.z < 0（朝 base Z-）
    Step 5: D = (A + B) / 2
    Step 6: D' = D + offset_a * l
    Step 7: TCP = [D'.x + offset_x, top_y + vertical_offset, D'.z]
    """
    # Step 1
    top_y = float(np.mean(corners_4[:, 1]))

    # Step 2: A, B = Z 最大的 2 个顶点（右边棱边）
    sorted_idx = np.argsort(corners_4[:, 2])
    A = corners_4[sorted_idx[-2]]  # Z 第二大（次右）
    B = corners_4[sorted_idx[-1]]  # Z 最大（最右）

    # Step 3: v = AB 方向，投影 XZ，保证 v.x > 0
    v_raw = B - A if B[0] > A[0] else A - B
    v = np.array([v_raw[0], 0.0, v_raw[2]])
    v_norm = np.linalg.norm(v)
    if v_norm < 1e-12 or abs(v[0] / v_norm) < 1e-6:
        # 退化情况：AB 边平行于 Z 轴，回退默认
        v = np.array([1.0, 0.0, 0.0])
    else:
        v = v / v_norm

    # Step 4: l 是 AB 的水平垂线；选择朝 base Z- 的方向。
    l = np.array([-v[2], 0.0, v[0]])
    if l[2] > 0.0:
        l = -l

    # Step 5: D = 右边棱边中点
    D = (A + B) / 2.0

    # Step 6: D' = D + offset_a * l（朝左/base Z- 偏移）
    D_prime = D + offset_a * l

    # Step 7: TCP = [D'.x + offset_x, top_y + vertical_offset, D'.z]
    return np.array([D_prime[0] + float(offset_x), top_y + vertical_offset, D_prime[2]])


def build_target_rotation_from_constraints(plane_angle_deg: float = 40.0) -> np.ndarray:
    """默认刀姿态（edge_align=false）: 刀脊 = base_X, 刀面倾斜 α 度.

    等价于 build_rotation_with_edge_dir(α, [1, 0, 0])

    约束:
        tcp_Y = [1, 0, 0] = base_X（刀脊朝前）
        tcp_Z 与 XZ 平面夹角 = α
    """
    alpha = np.deg2rad(plane_angle_deg)
    s = np.sin(alpha)
    c = np.cos(alpha)

    # tcp_Y = [1, 0, 0]（刀脊 = base_X）
    # n = cross(tcp_Y, Y_up) = [0, 0, 1]（姿态构造用水平法向）
    # tcp_Z = cos(α)·n - sin(α)·Y_up = [0, -sinα, cosα]
    # tcp_X = cross(tcp_Y, tcp_Z) = [0, -cosα, -sinα]
    x_axis = np.array([0.0, -c, -s])
    y_axis = np.array([1.0, 0.0, 0.0])
    z_axis = np.array([0.0, -s, c])

    return np.column_stack([x_axis, y_axis, z_axis])


def build_rotation_with_edge_dir(
    plane_angle_deg: float, edge_dir: np.ndarray
) -> np.ndarray:
    """边对齐刀姿态（edge_align=true）: 刀脊 = edge_dir, 刀面倾斜 α 度.

    约束:
        tcp_Y = v = edge_dir（刀脊沿豆腐右边棱边）
        tcp_Z 与 XZ 平面夹角 = α

    推导:
        tcp_Y = [ex, 0, ez]
        n = cross(tcp_Y, Y_up) = [-ez, 0, ex]（姿态构造用水平法向，不等同于prepare偏移l）
        tcp_Z = cos(α)·n - sin(α)·Y_up = [-ez·cosα, -sinα, ex·cosα]
        tcp_X = cross(tcp_Y, tcp_Z) = [ez·sinα, -cosα, -ex·sinα]

    旋转矩阵 R = [tcp_X | tcp_Y | tcp_Z]:
        | ez·sinα      ex       -ez·cosα  |
        | -cosα        0        -sinα     |
        | -ex·sinα     ez        ex·cosα  |
    """
    alpha = np.deg2rad(plane_angle_deg)
    e = np.asarray(edge_dir, dtype=float).copy()
    e[1] = 0.0  # 投影到 XZ 平面
    norm = np.linalg.norm(e)
    if norm < 1e-12:
        e = np.array([1.0, 0.0, 0.0])
        norm = 1.0
    e /= norm
    ex = float(e[0])
    ez = float(e[2])

    s = np.sin(alpha)
    c = np.cos(alpha)

    # tcp_X = cross(tcp_Y, tcp_Z) = [ez·sinα, -cosα, -ex·sinα]
    tcp_x = np.array([ez * s, -c, -ex * s])
    # tcp_Y = edge_dir = [ex, 0, ez]（刀脊）
    tcp_y = np.array([ex, 0.0, ez])
    # tcp_Z = cos(α)·n - sin(α)·Y_up = [-ez·cosα, -sinα, ex·cosα]
    tcp_z = np.array([-ez * c, -s, ex * c])

    R = np.column_stack([tcp_x, tcp_y, tcp_z])
    return R


def rotation_to_euler(R_mat: np.ndarray, convention: str = "xyz") -> np.ndarray:
    """旋转矩阵 → 欧拉角 (XYZ 内旋)."""
    return Rotation.from_matrix(R_mat).as_euler(convention)
