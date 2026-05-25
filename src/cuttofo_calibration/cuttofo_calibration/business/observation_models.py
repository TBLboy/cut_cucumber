"""
Frame / sample / run observation data models for hand-eye calibration.

Data structures:

    FrameObservation      -- one camera frame's ChArUco detection result
    SampleEnvelope        -- all frames + robot pose for one calibration sample
    AggregatedObservation -- per-sample aggregated board pose (for SE(3) solver)
"""

from __future__ import annotations

import json
import os
from dataclasses import dataclass, field

import numpy as np


# ---------------------------------------------------------------------------
# FrameObservation
# ---------------------------------------------------------------------------

@dataclass
class FrameObservation:
    """A single frame's ChArUco detection result."""
    frame_index: int = 0
    timestamp_sec: float = 0.0
    num_charuco_corners: int = 0
    corner_ids: list[int] = field(default_factory=list)   # (M,) int
    corner_pixels: list[list[float]] = field(default_factory=list)  # (M, 2)
    pnp_reprojection_error_px: float = -1.0
    T_cam_board: list[list[float]] | None = None  # 4x4, optional

    @property
    def is_valid(self) -> bool:
        return self.num_charuco_corners > 0

    @property
    def corners_np(self) -> np.ndarray:
        """(M, 2) ndarray of pixel corners."""
        return np.array(self.corner_pixels, dtype=float) if self.corner_pixels else np.empty((0, 2))

    def obj_corners_np(self, board_cfg) -> np.ndarray:
        """(M, 3) object-space corners for this frame's detected IDs."""
        if not self.corner_ids:
            return np.empty((0, 3))
        board = board_cfg.cv_board
        if hasattr(board, 'getChessboardCorners'):
            pts = board.getChessboardCorners()
        else:
            pts = board.chessboardCorners
        return np.array([pts[int(i)] for i in self.corner_ids], dtype=float)

    def to_dict(self) -> dict:
        return {
            "frame_index": self.frame_index,
            "timestamp_sec": self.timestamp_sec,
            "num_charuco_corners": self.num_charuco_corners,
            "corner_ids": self.corner_ids,
            "corner_pixels": self.corner_pixels,
            "pnp_reprojection_error_px": self.pnp_reprojection_error_px,
            "T_cam_board": self.T_cam_board,
        }

    @classmethod
    def from_dict(cls, d: dict) -> FrameObservation:
        return cls(
            frame_index=d.get("frame_index", 0),
            timestamp_sec=d.get("timestamp_sec", 0.0),
            num_charuco_corners=d.get("num_charuco_corners", 0),
            corner_ids=d.get("corner_ids", []),
            corner_pixels=d.get("corner_pixels", []),
            pnp_reprojection_error_px=d.get("pnp_reprojection_error_px", -1.0),
            T_cam_board=d.get("T_cam_board"),
        )


# ---------------------------------------------------------------------------
# SampleEnvelope
# ---------------------------------------------------------------------------

@dataclass
class SampleEnvelope:
    """All observations for one robot pose (one calibration sample)."""
    sample_index: int = 0
    tcp_position: tuple[float, float, float] = (0.0, 0.0, 0.0)
    tcp_rpy: tuple[float, float, float] = (0.0, 0.0, 0.0)
    joint_angles: tuple[float, ...] = ()
    frames: list[FrameObservation] = field(default_factory=list)
    frames_total: int = 0
    frames_used: int = 0

    @property
    def valid_frames(self) -> list[FrameObservation]:
        """Frames that pass the sample-level quality gate (num_corners >= 12,
        pnp_reproj <= 0.60). Keep this consistent with board_config defaults."""
        return [f for f in self.frames
                if f.num_charuco_corners >= 12 and f.pnp_reprojection_error_px <= 0.60]

    @property
    def T_base_tcp(self) -> np.ndarray:
        """4x4 homogeneous transform from TCP to robot base."""
        from scipy.spatial.transform import Rotation
        T = np.eye(4)
        T[:3, :3] = Rotation.from_euler("xyz", self.tcp_rpy).as_matrix()
        T[:3, 3] = np.array(self.tcp_position)
        return T

    @property
    def is_valid(self) -> bool:
        """True if this sample has enough usable frames (>= 10 valid)."""
        return len(self.valid_frames) >= 10

    def to_dict(self) -> dict:
        return {
            "sample_index": self.sample_index,
            "tcp_position": list(self.tcp_position),
            "tcp_rpy": list(self.tcp_rpy),
            "joint_angles": list(self.joint_angles),
            "frames_total": self.frames_total,
            "frames_used": self.frames_used,
            "frames": [f.to_dict() for f in self.frames],
        }

    @classmethod
    def from_dict(cls, d: dict) -> SampleEnvelope:
        return cls(
            sample_index=d.get("sample_index", 0),
            tcp_position=tuple(d.get("tcp_position", [0.0, 0.0, 0.0])),
            tcp_rpy=tuple(d.get("tcp_rpy", [0.0, 0.0, 0.0])),
            joint_angles=tuple(d.get("joint_angles", [])),
            frames_total=d.get("frames_total", 0),
            frames_used=d.get("frames_used", 0),
            frames=[FrameObservation.from_dict(f) for f in d.get("frames", [])],
        )


# ---------------------------------------------------------------------------
# AggregatedObservation  (for existing SE(3) solver compatibility)
# ---------------------------------------------------------------------------

@dataclass
class AggregatedObservation:
    """Per-sample summary: average board pose in camera frame.

    Bridges the gap between raw frame observations and the existing
    SE(3)-level solver (solve_hand_eye_with_offset) which expects one
    T_cam_marker per robot pose.
    """
    sample_index: int = 0
    T_base_tcp: np.ndarray = field(
        default_factory=lambda: np.eye(4, dtype=float))
    T_cam_board: np.ndarray = field(
        default_factory=lambda: np.eye(4, dtype=float))
    num_frames: int = 0
    mean_reproj_error_px: float = 0.0


# ---------------------------------------------------------------------------
# Observations database (read/write the aggregated observations.json)
# ---------------------------------------------------------------------------

def save_observations_json(
    filepath: str,
    samples: list[SampleEnvelope],
) -> None:
    """Save all samples as observations.json."""
    os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)
    data = {
        "samples_total": len(samples),
        "frames_total": sum(s.frames_total for s in samples),
        "frames_used": sum(s.frames_used for s in samples),
        "samples": [s.to_dict() for s in samples],
    }
    with open(filepath, "w") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def load_observations_json(filepath: str) -> list[SampleEnvelope]:
    """Load samples from observations.json."""
    with open(filepath, "r") as f:
        data = json.load(f)
    return [SampleEnvelope.from_dict(s) for s in data.get("samples", [])]
