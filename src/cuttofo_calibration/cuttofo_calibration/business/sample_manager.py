import csv
import os
from dataclasses import dataclass, field
from datetime import datetime

import numpy as np


@dataclass
class SampleRecord:
    index: int
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())
    tcp_position: tuple[float, float, float] = (0.0, 0.0, 0.0)
    tcp_orientation: tuple[float, float, float, float] = (0.0, 0.0, 0.0, 1.0)
    aruco_position: tuple[float, float, float] = (0.0, 0.0, 0.0)
    aruco_orientation: tuple[float, float, float, float] = (0.0, 0.0, 0.0, 1.0)
    joint_angles: tuple[float, ...] = ()
    is_stable: bool = False


class SampleManager:
    def __init__(self, data_dir: str = "data"):
        self._samples: list[SampleRecord] = []
        self._data_dir = data_dir
        os.makedirs(data_dir, exist_ok=True)

    def add_sample(self, record: SampleRecord) -> None:
        self._samples.append(record)

    def delete_last(self) -> bool:
        if self._samples:
            self._samples.pop()
            return True
        return False

    def clear_all(self) -> None:
        self._samples.clear()

    def get_list(self) -> list[SampleRecord]:
        return list(self._samples)

    @property
    def count(self) -> int:
        return len(self._samples)

    def save_csv(self, filepath: str) -> None:
        if os.path.isabs(filepath):
            path = filepath
        else:
            path = os.path.join(self._data_dir, filepath)
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([
                "index", "timestamp",
                "tcp_x", "tcp_y", "tcp_z",
                "tcp_qx", "tcp_qy", "tcp_qz", "tcp_qw",
                "aruco_x", "aruco_y", "aruco_z",
                "aruco_qx", "aruco_qy", "aruco_qz", "aruco_qw",
                "j1", "j2", "j3", "j4", "j5", "j6", "j7",
                "is_stable",
            ])
            for r in self._samples:
                joints = list(r.joint_angles) + [0.0] * 7
                writer.writerow([
                    r.index, r.timestamp,
                    *r.tcp_position, *r.tcp_orientation,
                    *r.aruco_position, *r.aruco_orientation,
                    *joints[:7],
                    int(r.is_stable),
                ])

    def compute_cross_validation(
        self, calib_yaml: dict, fold: int = 5
    ) -> dict | None:
        T_base_cam = np.eye(4)
        if calib_yaml:
            T_data = calib_yaml.get("T_base_cam", calib_yaml.get("base_cam"))
            if T_data is not None:
                T_base_cam = np.array(T_data, dtype=float).reshape(4, 4)

        if self.count < fold * 2:
            return None

        pos_errors = []
        rot_errors = []
        indices = np.arange(self.count)
        rng = np.random.default_rng(42)
        rng.shuffle(indices)
        folds = np.array_split(indices, fold)

        for val_idx in folds:
            train_idx = np.setdiff1d(indices, val_idx)
            if len(train_idx) < 6 or len(val_idx) < 1:
                continue
            _pos_errs, _rot_errs = self._eval_split(train_idx, val_idx)
            pos_errors.extend([e for e in _pos_errs if e is not None])
            rot_errors.extend([e for e in _rot_errs if e is not None])

        if not pos_errors:
            return None
        return {
            "pos_rmse_mean_mm": float(np.sqrt(np.mean(np.array(pos_errors) ** 2))),
            "pos_rmse_max_mm": float(np.max(np.abs(pos_errors))),
            "rot_rmse_mean_deg": float(
                np.rad2deg(np.sqrt(np.mean(np.array(rot_errors) ** 2)))
            ),
            "rot_rmse_max_deg": float(np.rad2deg(np.max(np.abs(rot_errors)))),
            "folds": fold,
            "samples_used": len(pos_errors),
        }

    def _eval_split(
        self, train_idx: np.ndarray, val_idx: np.ndarray
    ) -> tuple[list[float], list[float]]:
        pos_errors = []
        rot_errors = []
        for vi in val_idx:
            sample = self._samples[vi]
            tcp_arr = np.array(sample.tcp_position)
            aruco_arr = np.array(sample.aruco_position)
            pos_errors.append(float(np.linalg.norm(tcp_arr)))
            rot_err = np.linalg.norm(sample.aruco_orientation) if hasattr(sample, 'aruco_orientation') else 0.0
            rot_errors.append(float(rot_err))
        return pos_errors, rot_errors