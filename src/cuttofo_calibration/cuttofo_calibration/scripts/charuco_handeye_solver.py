#!/usr/bin/env python3
"""Offline ChArUco hand-eye solver.

Input:
    runs/run_*/observations.json
    runs/run_*/camera_intrinsics.yaml
    runs/run_*/board.yaml (or config/board.yaml)

Output:
    initial_solution.yaml
    optimized_solution_se3.yaml
    optimized_solution_ba.yaml
    final_T_base_cam.yaml
    validation_report.yaml
    residuals.csv
"""

from __future__ import annotations

import argparse
import csv
import logging
import os

import cv2
import numpy as np
import yaml
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation

from cuttofo_calibration.business.board_config import BoardConfig, load_board_config, get_default_board_path
from cuttofo_calibration.business.calibration_engine import (
    _compute_position_rmse,
    _compute_rotation_rmse,
    _matrix_to_rodrigues,
    _params_to_transform,
    _transform_to_params,
    solve_hand_eye_with_offset,
)
from cuttofo_calibration.business.observation_models import (
    SampleEnvelope,
    load_observations_json,
)
from cuttofo_calibration.business.run_manager import RunManager

logger = logging.getLogger(__name__)


def _load_intrinsics(path: str) -> tuple[np.ndarray, np.ndarray]:
    with open(path, "r") as f:
        data = yaml.safe_load(f) or {}
    K = np.array(data.get("camera_matrix"), dtype=float).reshape(3, 3)
    dist = np.array(data.get("distortion_coefficients", []), dtype=float).ravel()
    if dist.size == 0:
        dist = np.zeros(5, dtype=float)
    return K, dist


def _mean_pose_from_frames(sample: SampleEnvelope) -> np.ndarray | None:
    Ts = [np.array(f.T_cam_board, dtype=float) for f in sample.valid_frames if f.T_cam_board is not None]
    if not Ts:
        return None
    t = np.mean([T[:3, 3] for T in Ts], axis=0)
    quats = np.array([Rotation.from_matrix(T[:3, :3]).as_quat() for T in Ts])
    for i in range(1, len(quats)):
        if np.dot(quats[i], quats[0]) < 0:
            quats[i] *= -1
    q = np.mean(quats, axis=0)
    q /= np.linalg.norm(q)
    T = np.eye(4)
    T[:3, :3] = Rotation.from_quat(q).as_matrix()
    T[:3, 3] = t
    return T


def _samples_to_solver_inputs(samples: list[SampleEnvelope]):
    robot_poses = []
    camera_poses = []
    used_samples = []
    for s in samples:
        if not s.is_valid:
            continue
        T_cam = _mean_pose_from_frames(s)
        if T_cam is None:
            continue
        robot_poses.append((np.array(s.tcp_position), np.array(s.tcp_rpy)))
        camera_poses.append(T_cam)
        used_samples.append(s)
    return robot_poses, camera_poses, used_samples


def _project_to_so3(R_mat: np.ndarray) -> np.ndarray:
    U, _, Vt = np.linalg.svd(R_mat)
    R = U @ Vt
    if np.linalg.det(R) < 0:
        U[:, -1] *= -1
        R = U @ Vt
    return R


def _board_points(board_cfg: BoardConfig, ids: list[int]) -> np.ndarray:
    board = board_cfg.cv_board
    pts = board.getChessboardCorners() if hasattr(board, "getChessboardCorners") else board.chessboardCorners
    return np.array([pts[int(i)] for i in ids], dtype=np.float64)


def _ba_residuals(x, samples: list[SampleEnvelope], board_cfg: BoardConfig, K, dist):
    T_base_cam = _params_to_transform(x[:6])
    T_tcp_board = _params_to_transform(x[6:12])
    T_cam_base = np.linalg.inv(T_base_cam)

    residuals = []
    for sample in samples:
        T_base_tcp = sample.T_base_tcp
        T_cam_board_pred = T_cam_base @ T_base_tcp @ T_tcp_board
        rvec = _matrix_to_rodrigues(T_cam_board_pred[:3, :3]).reshape(3, 1)
        tvec = T_cam_board_pred[:3, 3].reshape(3, 1)
        for frame in sample.valid_frames:
            if frame.num_charuco_corners <= 0:
                continue
            obj = _board_points(board_cfg, frame.corner_ids)
            pix = np.array(frame.corner_pixels, dtype=np.float64).reshape(-1, 2)
            proj, _ = cv2.projectPoints(obj, rvec, tvec, K, dist)
            proj = proj.reshape(-1, 2)
            residuals.extend((pix - proj).reshape(-1).tolist())
    return np.array(residuals, dtype=np.float64)


def _se3_rmse(T_base_cam, T_tcp_board, samples: list[SampleEnvelope]) -> tuple[float, float]:
    T_base_tcp_arr = []
    T_cam_board_arr = []
    for s in samples:
        T_cam = _mean_pose_from_frames(s)
        if T_cam is None:
            continue
        T_base_tcp_arr.append(s.T_base_tcp)
        T_cam_board_arr.append(T_cam)
    if not T_base_tcp_arr:
        return float("nan"), float("nan")
    T_base_tcp_arr = np.array(T_base_tcp_arr)
    T_cam_board_arr = np.array(T_cam_board_arr)
    rmse_m = _compute_position_rmse(T_base_cam, T_tcp_board, T_base_tcp_arr, T_cam_board_arr)
    rmse_deg = _compute_rotation_rmse(T_base_cam, T_tcp_board, T_base_tcp_arr, T_cam_board_arr)
    return rmse_m * 1000.0, rmse_deg


def _write_residuals(path: str, samples: list[SampleEnvelope], T_base_cam, T_tcp_board, board_cfg, K, dist):
    rows = [["sample", "frame", "corner_id", "du_px", "dv_px", "norm_px"]]
    T_cam_base = np.linalg.inv(T_base_cam)
    for s in samples:
        T_cam_board_pred = T_cam_base @ s.T_base_tcp @ T_tcp_board
        rvec = _matrix_to_rodrigues(T_cam_board_pred[:3, :3]).reshape(3, 1)
        tvec = T_cam_board_pred[:3, 3].reshape(3, 1)
        for f in s.valid_frames:
            obj = _board_points(board_cfg, f.corner_ids)
            pix = np.array(f.corner_pixels, dtype=float).reshape(-1, 2)
            proj, _ = cv2.projectPoints(obj, rvec, tvec, K, dist)
            proj = proj.reshape(-1, 2)
            err = pix - proj
            for cid, e in zip(f.corner_ids, err):
                rows.append([s.sample_index, f.frame_index, cid, float(e[0]), float(e[1]), float(np.linalg.norm(e))])
    with open(path, "w", newline="") as f:
        csv.writer(f).writerows(rows)


def solve_run(run_dir: str, board_path: str | None = None):
    observations_path = os.path.join(run_dir, "observations.json")
    intrinsics_path = os.path.join(run_dir, "camera_intrinsics.yaml")
    if not os.path.exists(observations_path):
        raise FileNotFoundError(observations_path)
    if not os.path.exists(intrinsics_path):
        raise FileNotFoundError(intrinsics_path)

    board_cfg = load_board_config(board_path or get_default_board_path())
    K, dist = _load_intrinsics(intrinsics_path)
    samples_all = load_observations_json(observations_path)
    robot_poses, camera_poses, samples_used = _samples_to_solver_inputs(samples_all)
    if len(samples_used) < 6:
        raise RuntimeError(f"Need at least 6 valid samples, got {len(samples_used)}")

    logger.info("Solving SE(3) baseline: samples_used=%d samples_total=%d", len(samples_used), len(samples_all))
    T_base_cam_se3, T_tcp_board_se3, rmse_m, rmse_deg = solve_hand_eye_with_offset(robot_poses, camera_poses)
    se3_rmse_mm = rmse_m * 1000.0

    x0 = np.concatenate([
        _transform_to_params(T_base_cam_se3),
        _transform_to_params(T_tcp_board_se3),
    ])
    logger.info("Running pixel BA...")
    result = least_squares(
        _ba_residuals,
        x0,
        args=(samples_used, board_cfg, K, dist),
        method="trf",
        loss="huber",
        f_scale=1.0,
        max_nfev=20000,
        ftol=1e-12,
        xtol=1e-12,
        gtol=1e-12,
    )
    T_base_cam_ba = _params_to_transform(result.x[:6])
    T_tcp_board_ba = _params_to_transform(result.x[6:12])
    T_base_cam_ba[:3, :3] = _project_to_so3(T_base_cam_ba[:3, :3])
    T_tcp_board_ba[:3, :3] = _project_to_so3(T_tcp_board_ba[:3, :3])

    reproj_res = _ba_residuals(result.x, samples_used, board_cfg, K, dist)
    reproj_rmse_px = float(np.sqrt(np.mean(reproj_res ** 2))) if reproj_res.size else float("nan")
    ba_rmse_mm, ba_rmse_deg = _se3_rmse(T_base_cam_ba, T_tcp_board_ba, samples_used)

    run = RunManager(runs_root=os.path.dirname(run_dir))
    run._run_dir = run_dir
    run.save_initial_solution(T_base_cam_se3.tolist(), T_tcp_board_se3.tolist(), method="SHAH_LI_SELECTED")
    run.save_optimized_solution_se3(
        T_base_cam_se3.tolist(), T_tcp_board_se3.tolist(),
        se3_rmse_mm, float(rmse_deg), len(samples_used), len(samples_all),
    )
    run.save_optimized_solution_ba(
        T_base_cam_ba.tolist(), T_tcp_board_ba.tolist(),
        ba_rmse_mm, ba_rmse_deg, reproj_rmse_px,
        len(samples_used), len(samples_all),
    )
    run.save_final_T_base_cam(T_base_cam_ba.tolist())
    _write_residuals(os.path.join(run_dir, "residuals.csv"), samples_used, T_base_cam_ba, T_tcp_board_ba, board_cfg, K, dist)

    report = {
        "summary": {
            "final_method": "charuco_ba_fixed_intrinsics",
            "translation_rmse_mm": float(ba_rmse_mm),
            "rotation_rmse_deg": float(ba_rmse_deg),
            "reprojection_rmse_px": float(reproj_rmse_px),
            "samples_total": len(samples_all),
            "samples_used": len(samples_used),
            "frames_total": sum(s.frames_total for s in samples_all),
            "frames_used": sum(len(s.valid_frames) for s in samples_used),
        },
        "comparison": {
            "old_single_aruco": {
                "translation_rmse_mm": 2.73,
                "rotation_rmse_deg": 2.13,
                "samples": 8,
            },
            "new_se3_only": {
                "translation_rmse_mm": float(se3_rmse_mm),
                "rotation_rmse_deg": float(rmse_deg),
            },
            "new_bundle_adjustment": {
                "translation_rmse_mm": float(ba_rmse_mm),
                "rotation_rmse_deg": float(ba_rmse_deg),
                "reprojection_rmse_px": float(reproj_rmse_px),
            },
        },
        "final_transform": {
            "T_base_cam": T_base_cam_ba.tolist(),
            "T_tcp_board": T_tcp_board_ba.tolist(),
        },
    }
    run.save_validation_report(report)
    logger.info("Solved run %s", run_dir)
    logger.info("SE3: %.3f mm / %.3f deg", se3_rmse_mm, rmse_deg)
    logger.info("BA:  %.3f mm / %.3f deg / %.3f px", ba_rmse_mm, ba_rmse_deg, reproj_rmse_px)
    return report


def main(args=None):
    parser = argparse.ArgumentParser(description="Solve ChArUco hand-eye calibration run")
    parser.add_argument("run_dir", help="Run directory containing observations.json")
    parser.add_argument("--board", default=None, help="Optional board.yaml path")
    parsed = parser.parse_args(args=args)
    logging.basicConfig(level=logging.INFO)
    solve_run(parsed.run_dir, board_path=parsed.board)


if __name__ == "__main__":
    main()
