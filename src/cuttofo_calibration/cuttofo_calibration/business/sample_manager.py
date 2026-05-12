import csv
import os
from dataclasses import dataclass, field
from datetime import datetime

import cv2
import numpy as np
from scipy.spatial.transform import Rotation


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
                "tcp_rx", "tcp_ry", "tcp_rz",
                "aruco_x", "aruco_y", "aruco_z",
                "aruco_qx", "aruco_qy", "aruco_qz", "aruco_qw",
                "j1", "j2", "j3", "j4", "j5", "j6", "j7",
                "is_stable",
            ])
            for r in self._samples:
                joints = list(r.joint_angles) + [0.0] * 7
                writer.writerow([
                    r.index, r.timestamp,
                    *r.tcp_position, *r.tcp_orientation[:3],
                    *r.aruco_position, *r.aruco_orientation,
                    *joints[:7],
                    int(r.is_stable),
                ])

    def compute_hand_eye(self) -> dict | None:
        if self.count < 6:
            return None

        R_base_tcp = []
        t_base_tcp = []
        R_cam_marker = []
        t_cam_marker = []

        for rec in self._samples:
            rx, ry, rz = rec.tcp_orientation[0], rec.tcp_orientation[1], rec.tcp_orientation[2]
            R_base_tcp.append(Rotation.from_euler("xyz", [rx, ry, rz]).as_matrix())
            t_base_tcp.append(np.array(rec.tcp_position, dtype=float).reshape(3, 1))

            q = rec.aruco_orientation
            R_cam_marker.append(Rotation.from_quat([q[0], q[1], q[2], q[3]]).as_matrix())
            t_cam_marker.append(np.array(rec.aruco_position, dtype=float).reshape(3, 1))

        try:
            R_cam_base, t_cam_base = cv2.calibrateRobotWorldHandEye(
                R_base_tcp, t_base_tcp,
                R_cam_marker, t_cam_marker,
            )
        except cv2.error:
            return None

        Rotation.from_matrix(R_cam_base)
        T_cam_base = np.eye(4)
        T_cam_base[:3, :3] = R_cam_base
        T_cam_base[:3, 3] = t_cam_base.flatten()

        T_base_cam = np.linalg.inv(T_cam_base)

        tcp_errors = []
        for i in range(self.count):
            tcp_in_cam_pred = T_cam_base[:3, :3] @ t_base_tcp[i] + t_cam_base[:3, :]
            aruco_in_cam = t_cam_marker[i]
            tcp_errors.append(float(np.linalg.norm(tcp_in_cam_pred - aruco_in_cam)))

        pos_rmse = float(np.sqrt(np.mean(np.array(tcp_errors) ** 2)))
        pos_max = float(np.max(np.abs(tcp_errors)))

        return {
            "T_base_cam": T_base_cam.tolist(),
            "rmse_mm": pos_rmse * 1000.0,
            "rmse_max_mm": pos_max * 1000.0,
            "samples_used": self.count,
        }
