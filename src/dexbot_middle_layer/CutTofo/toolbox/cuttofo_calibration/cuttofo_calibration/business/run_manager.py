"""
Timestamped run directory manager.

Each call to start_run() creates a new directory under runs/
with the pattern run_YYYYMMDD_HHMMSS/, populating:

  runs/run_XXXX/
    config.yaml            # run-level metadata
    board.yaml             # board config snapshot
    camera_intrinsics.yaml # intrinsics used for this run
    raw_images/            # optional raw frame captures
    detections/            # per-frame ChArUco observation JSON
    robot_poses/           # per-frame T_base_tcp JSON
    observations.json      # aggregated frame observations
    initial_solution.yaml
    optimized_solution_se3.yaml
    optimized_solution_ba.yaml
    validation_report.yaml
    residuals.csv
    plots/
"""

from __future__ import annotations

import json
import logging
import os
import time
from dataclasses import asdict, dataclass
from datetime import datetime

import numpy as np
import yaml

logger = logging.getLogger(__name__)


def _make_serializable(obj):
    """Recursively convert numpy types to Python builtins for JSON/YAML."""
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    if isinstance(obj, (np.floating,)):
        return float(obj)
    if isinstance(obj, (np.integer,)):
        return int(obj)
    if isinstance(obj, dict):
        return {k: _make_serializable(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_make_serializable(v) for v in obj]
    return obj


@dataclass
class RunMeta:
    """Metadata stored at the top of every run directory."""
    run_id: str = ""
    created_at: str = ""
    board_type: str = "charuco"
    description: str = ""
    arm_side: str = "right"
    arm_ip: str = ""
    image_width: int = 640
    image_height: int = 480
    fps_target: int = 15

    samples_total: int = 0
    samples_used: int = 0
    frames_total: int = 0
    frames_used: int = 0

    @staticmethod
    def new(description: str = "", arm_side: str = "right", arm_ip: str = "") -> RunMeta:
        now = datetime.now()
        run_id = now.strftime("run_%Y%m%d_%H%M%S")
        return RunMeta(
            run_id=run_id,
            created_at=now.isoformat(),
            description=description,
            arm_side=arm_side,
            arm_ip=arm_ip,
        )


class RunManager:
    """Scoped run directory — create, write, read helper."""

    def __init__(self, runs_root: str | None = None):
        if runs_root is None:
            pkg_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
            runs_root = os.path.join(pkg_root, "runs")
        self._runs_root = runs_root
        self._run_dir: str | None = None
        self._meta: RunMeta | None = None

    # ---- properties ----
    @property
    def run_dir(self) -> str | None:
        return self._run_dir

    @property
    def meta(self) -> RunMeta | None:
        return self._meta

    # ---- run lifecycle ----
    def start_run(self, description: str = "", arm_side: str = "right",
                  arm_ip: str = "",
                  image_width: int = 640, image_height: int = 480,
                  fps_target: int = 15) -> str:
        """Create a new timestamped run directory. Returns run_dir."""
        self._meta = RunMeta.new(
            description=description,
            arm_side=arm_side,
            arm_ip=arm_ip,
        )
        self._meta.image_width = image_width
        self._meta.image_height = image_height
        self._meta.fps_target = fps_target

        self._run_dir = os.path.join(self._runs_root, self._meta.run_id)
        os.makedirs(self._run_dir, exist_ok=True)

        # sub-dirs
        for sub in ("raw_images", "detections", "robot_poses", "plots"):
            os.makedirs(os.path.join(self._run_dir, sub), exist_ok=True)

        self._save_meta()
        logger.info("Run started: %s", self._run_dir)
        return self._run_dir

    def _save_meta(self) -> None:
        if self._meta is None:
            return
        path = os.path.join(self._run_dir, "config.yaml")
        with open(path, "w") as f:
            yaml.safe_dump(_make_serializable(asdict(self._meta)), f,
                           default_flow_style=False, allow_unicode=True)

    # ---- helpers ----
    def _ensure_run(self) -> str:
        if self._run_dir is None:
            raise RuntimeError("No active run. Call start_run() first.")
        return self._run_dir

    def _write_json(self, filename: str, data: object) -> str:
        filepath = os.path.join(self._ensure_run(), filename)
        os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)
        with open(filepath, "w") as f:
            json.dump(_make_serializable(data), f, indent=2, ensure_ascii=False)
        return filepath

    def _write_yaml(self, filename: str, data: object) -> str:
        filepath = os.path.join(self._ensure_run(), filename)
        os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)
        with open(filepath, "w") as f:
            yaml.safe_dump(_make_serializable(data), f,
                           default_flow_style=False, allow_unicode=True)
        return filepath

    # ---- per-frame save ----
    def save_frame_detection(
        self, sample_index: int, frame_index: int, frame_data: dict,
    ) -> str:
        """Save a single ChArUco frame detection result.

        Args:
            sample_index: 0-based sample (pose) index.
            frame_index: global frame counter or intra-sample frame index.
            frame_data: dict with keys:
                timestamp, corner_ids, corner_pixels, num_corners,
                T_cam_board (optional), pnp_reproj_error_px
        """
        fname = f"S{sample_index:03d}_F{frame_index:03d}.json"
        return self._write_json(os.path.join("detections", fname), frame_data)

    def save_robot_pose(
        self, sample_index: int, tcp_pos: list[float], tcp_rpy: list[float],
        joints: list[float] | None = None,
    ):
        """Save T_base_tcp for a sample pose."""
        data = {
            "sample_index": sample_index,
            "tcp_position_m": tcp_pos,
            "tcp_rpy_rad": tcp_rpy,
            "joint_angles_rad": joints or [],
        }
        return self._write_json(
            os.path.join("robot_poses", f"pose_{sample_index:03d}.json"), data,
        )

    # ---- solution snapshot ----
    def save_initial_solution(self, T_base_cam: list, T_tcp_board: list,
                              method: str = "SHAH") -> str:
        """Save the initial hand-eye solution (Shah/Li step)."""
        data = {
            "method": method,
            "T_base_cam": T_base_cam,
            "T_tcp_board": T_tcp_board,
        }
        return self._write_yaml("initial_solution.yaml", data)

    def save_optimized_solution_se3(self, T_base_cam: list, T_tcp_board: list,
                                    rmse_mm: float, rot_rmse_deg: float,
                                    samples_used: int, samples_total: int) -> str:
        data = {
            "T_base_cam": T_base_cam,
            "T_tcp_board": T_tcp_board,
            "translation_rmse_mm": rmse_mm,
            "rotation_rmse_deg": rot_rmse_deg,
            "samples_used": samples_used,
            "samples_total": samples_total,
        }
        return self._write_yaml("optimized_solution_se3.yaml", data)

    def save_optimized_solution_ba(self, T_base_cam: list, T_tcp_board: list,
                                   translation_rmse_mm: float, rotation_rmse_deg: float,
                                   reprojection_rmse_px: float,
                                   samples_used: int, samples_total: int) -> str:
        data = {
            "T_base_cam": T_base_cam,
            "T_tcp_board": T_tcp_board,
            "translation_rmse_mm": translation_rmse_mm,
            "rotation_rmse_deg": rotation_rmse_deg,
            "reprojection_rmse_px": reprojection_rmse_px,
            "samples_used": samples_used,
            "samples_total": samples_total,
        }
        return self._write_yaml("optimized_solution_ba.yaml", data)

    def save_camera_intrinsics(self, K: list, dist: list,
                               reprojection_error_px: float = 0.0) -> str:
        data = {
            "camera_matrix": K,  # 3x3 list-of-lists
            "distortion_coefficients": dist,
            "reprojection_error_px": reprojection_error_px,
            "image_width": self._meta.image_width if self._meta else 640,
            "image_height": self._meta.image_height if self._meta else 480,
        }
        return self._write_yaml("camera_intrinsics.yaml", data)

    def save_final_T_base_cam(self, T: list) -> str:
        """Save the final deployment-ready T_base_cam."""
        return self._write_yaml("final_T_base_cam.yaml", {"T_base_cam": T})

    def save_validation_report(self, report: dict) -> str:
        return self._write_yaml("validation_report.yaml", report)

    def save_residuals_csv(self, rows: list[list]) -> str:
        import csv
        filepath = os.path.join(self._ensure_run(), "residuals.csv")
        with open(filepath, "w", newline="") as f:
            w = csv.writer(f)
            w.writerows(rows)
        return filepath

    # ---- board snapshot ----
    def save_board_snapshot(self, board_config) -> str:
        """Save the board config used for this run."""
        data = {
            "squares_x": board_config.squares_x,
            "squares_y": board_config.squares_y,
            "square_length_m": board_config.effective_square_length,
            "marker_length_m": board_config.effective_marker_length,
            "dictionary": board_config.dictionary,
        }
        return self._write_yaml("board.yaml", data)
