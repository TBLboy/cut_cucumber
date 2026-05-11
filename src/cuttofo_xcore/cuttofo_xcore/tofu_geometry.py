from __future__ import annotations

import numpy as np
from scipy.spatial.transform import Rotation


# ── 坐标系约定 ─────────────────────────────────────────
# xCore (AR5): Base Y↑(上), X→(前), Z→(右)
# 法兰归零与 base 同向
# ────────────────────────────────────────────────────────


def reconstruct_corners(
    pos: np.ndarray, quat: np.ndarray, extents: np.ndarray
) -> np.ndarray:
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
    indices = np.argsort(corners_8[:, 1])[-4:]
    return corners_8[indices]


def compute_edge_dir(corners_4: np.ndarray) -> np.ndarray:
    sorted_idx = np.argsort(corners_4[:, 2])
    A = corners_4[sorted_idx[-2]]
    B = corners_4[sorted_idx[-1]]
    v = B - A if B[0] > A[0] else A - B
    edge_dir = np.array([v[0], 0.0, v[2]])
    norm = np.linalg.norm(edge_dir)
    if norm < 1e-12:
        return np.array([1.0, 0.0, 0.0])
    return edge_dir / norm


def compute_tcp_target_from_corners(
    corners_4: np.ndarray,
    offset_a: float = 0.03,
    vertical_offset: float = 0.03,
) -> np.ndarray:
    top_y = float(np.mean(corners_4[:, 1]))

    sorted_idx = np.argsort(corners_4[:, 2])
    A = corners_4[sorted_idx[-2]]
    B = corners_4[sorted_idx[-1]]

    v = A - B if A[0] > B[0] else B - A

    l_raw = np.cross(v, np.array([0.0, 1.0, 0.0]))
    l_norm = np.linalg.norm(l_raw)
    if l_norm < 1e-12:
        l_raw = np.array([0.0, 0.0, -1.0])
        l_norm = 1.0
    # ── 接近方向：如果垂直方向指向 base Z+(右)，翻转为 -Z(左) ──
    # 这确保机械臂从左侧接近豆腐。如实际物理布置不同，需调整此处。
    if l_raw[2] > 0.0:
        l_raw = -l_raw
    l = l_raw / l_norm

    D = (A + B) / 2.0
    D_prime = D + offset_a * l

    return np.array([D_prime[0], top_y + vertical_offset, D_prime[2]])


def build_target_rotation_from_constraints(plane_angle_deg: float = 40.0) -> np.ndarray:
    alpha = np.deg2rad(plane_angle_deg)

    x_axis = np.array([0.0, -np.cos(alpha), -np.sin(alpha)])
    y_axis = np.array([1.0, 0.0, 0.0])
    z_axis = np.array([0.0, -np.sin(alpha), np.cos(alpha)])

    return np.column_stack([x_axis, y_axis, z_axis])


def build_rotation_with_edge_dir(
    plane_angle_deg: float, edge_dir: np.ndarray
) -> np.ndarray:
    alpha = np.deg2rad(plane_angle_deg)
    e = np.asarray(edge_dir, dtype=float).copy()
    e[1] = 0.0
    norm = np.linalg.norm(e)
    if norm < 1e-12:
        e = np.array([1.0, 0.0, 0.0])
        norm = 1.0
    e /= norm
    ex = float(e[0])
    ez = float(e[2])

    s = np.sin(alpha)
    c = np.cos(alpha)

    flange_x = np.array([ex, 0.0, ez])
    flange_y = np.array([-ez * s, c, ex * s])
    flange_z = np.array([-ez * c, -s, ex * c])

    R = np.column_stack([flange_x, flange_y, flange_z])
    for i in range(3):
        R[:, i] /= np.linalg.norm(R[:, i])
    return R


def rotation_to_euler(R_mat: np.ndarray, convention: str = "xyz") -> np.ndarray:
    return Rotation.from_matrix(R_mat).as_euler(convention)
