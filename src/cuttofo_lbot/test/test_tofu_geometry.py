import numpy as np
import pytest
from scipy.spatial.transform import Rotation

from cuttofo_lbot.tofu_geometry import (
    reconstruct_corners,
    extract_top_corners,
    compute_edge_dir,
    compute_tcp_target_from_corners,
    build_target_rotation_from_constraints,
    build_rotation_with_edge_dir,
    rotation_to_euler,
)


class TestReconstructCorners:
    def test_identity_pose(self):
        pos = np.array([0.3, 0.1, 0.2])
        quat = np.array([0.0, 0.0, 0.0, 1.0])
        extents = np.array([0.06, 0.04, 0.08])
        corners = reconstruct_corners(pos, quat, extents)
        assert corners.shape == (8, 3)
        assert np.allclose(corners.mean(axis=0), pos, atol=1e-10)

    def test_rotated_90deg_z(self):
        pos = np.array([0.0, 0.0, 0.0])
        quat = Rotation.from_euler("z", np.pi / 2).as_quat()
        extents = np.array([0.10, 0.06, 0.04])
        corners = reconstruct_corners(pos, quat, extents)
        half_x = 0.05
        max_x = corners[:, 0].max()
        assert max_x < half_x + 1e-10


class TestExtractTopCorners:
    def test_returns_four(self):
        corners_8 = np.array([
            [0.0, 0.0, 0.0],
            [0.1, 0.0, 0.0],
            [0.1, 0.1, 0.0],
            [0.0, 0.1, 0.0],
            [0.0, 0.0, 0.1],
            [0.1, 0.0, 0.1],
            [0.1, 0.1, 0.1],
            [0.0, 0.1, 0.1],
        ])
        top = extract_top_corners(corners_8)
        assert top.shape == (4, 3)
        assert np.all(top[:, 2] > 0.05)

    def test_with_reconstructed(self):
        pos = np.array([0.3, 0.1, 0.2])
        quat = np.array([0.0, 0.0, 0.0, 1.0])
        extents = np.array([0.06, 0.04, 0.08])
        corners_8 = reconstruct_corners(pos, quat, extents)
        top = extract_top_corners(corners_8)
        assert top.shape == (4, 3)
        for c in top:
            assert c[2] > pos[2]


class TestComputeEdgeDir:
    def test_aligned_x(self):
        corners_4 = np.array([
            [0.27, 0.16, 0.12],
            [0.33, 0.16, 0.12],
            [0.33, 0.08, 0.12],
            [0.27, 0.08, 0.12],
        ])
        edge = compute_edge_dir(corners_4)
        assert abs(edge[2]) < 1e-10
        assert np.linalg.norm(edge) > 0.99

    def test_diagonal(self):
        corners_4 = np.array([
            [0.27, 0.16, 0.12],
            [0.33, 0.08, 0.12],
            [0.33, 0.16, 0.12],
            [0.27, 0.08, 0.12],
        ])
        edge = compute_edge_dir(corners_4)
        assert abs(edge[2]) < 1e-10


class TestComputeTcpTarget:
    def test_simple(self):
        corners_4 = np.array([
            [0.27, 0.16, 0.12],
            [0.33, 0.16, 0.12],
            [0.33, 0.08, 0.12],
            [0.27, 0.08, 0.12],
        ])
        tcp = compute_tcp_target_from_corners(corners_4, offset_a=0.03, vertical_offset=0.03)
        assert tcp.shape == (3,)
        assert tcp[2] > 0.12

    def test_offset_moves_laterally(self):
        corners_4 = np.array([
            [0.27, 0.16, 0.12],
            [0.33, 0.16, 0.12],
            [0.33, 0.08, 0.12],
            [0.27, 0.08, 0.12],
        ])
        tcp_a = compute_tcp_target_from_corners(corners_4, offset_a=0.0)
        tcp_b = compute_tcp_target_from_corners(corners_4, offset_a=0.03)
        lateral_shift = np.linalg.norm(tcp_b - tcp_a)
        assert lateral_shift > 0.01


class TestBuildTargetRotation:
    def test_default_90deg(self):
        R = build_target_rotation_from_constraints(90.0)
        assert R.shape == (3, 3)
        assert np.allclose(R @ R.T, np.eye(3), atol=1e-10)
        assert np.allclose(np.linalg.det(R), 1.0, atol=1e-10)

    def test_flange_x_is_base_x(self):
        R = build_target_rotation_from_constraints(40.0)
        x_axis = R[:, 0]
        assert np.allclose(x_axis, [1.0, 0.0, 0.0], atol=1e-10)

    def test_plane_angle_90_z_is_down(self):
        R = build_target_rotation_from_constraints(90.0)
        z_axis = R[:, 2]
        assert np.allclose(z_axis, [0.0, 0.0, -1.0], atol=1e-10)

    def test_plane_angle_0_z_in_xy_plane(self):
        R = build_target_rotation_from_constraints(0.0)
        z_axis = R[:, 2]
        assert abs(z_axis[2]) < 1e-10


class TestBuildRotationWithEdgeDir:
    def test_edge_dir_base_x_same_flange_x(self):
        R1 = build_target_rotation_from_constraints(40.0)
        edge_dir = np.array([1.0, 0.0, 0.0])
        R2 = build_rotation_with_edge_dir(40.0, edge_dir)
        assert np.allclose(R2[:, 0], R1[:, 0], atol=1e-7)

    def test_orthonormality(self):
        edge_dir = np.array([0.707, 0.707, 0.0])
        R = build_rotation_with_edge_dir(40.0, edge_dir)
        assert np.allclose(R @ R.T, np.eye(3), atol=1e-10)
        assert np.allclose(np.linalg.det(R), 1.0, atol=1e-10)

    def test_flange_x_equals_edge_dir(self):
        edge_dir = np.array([0.707, 0.707, 0.0])
        R = build_rotation_with_edge_dir(40.0, edge_dir)
        flange_x = R[:, 0]
        edge_dir_norm = edge_dir / np.linalg.norm(edge_dir)
        assert np.allclose(flange_x, edge_dir_norm, atol=1e-7)


class TestRotationToEuler:
    def test_roundtrip_default_zyx(self):
        R = build_target_rotation_from_constraints(40.0)
        eul = rotation_to_euler(R)
        R_back = Rotation.from_euler("ZYX", eul).as_matrix()
        assert np.allclose(R_back, R, atol=1e-10)

    def test_roundtrip_explicit_conv(self):
        R = build_target_rotation_from_constraints(40.0)
        eul = rotation_to_euler(R, "xyz")
        R_back = Rotation.from_euler("xyz", eul).as_matrix()
        assert np.allclose(R_back, R, atol=1e-10)