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
    tcp_euler: tuple[float, float, float] = (0.0, 0.0, 0.0)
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
                    *r.tcp_position, *r.tcp_euler,
                    *r.aruco_position, *r.aruco_orientation,
                    *joints[:7],
                    int(r.is_stable),
                ])

    def compute_hand_eye(self) -> dict | None:
        if self.count < 6:
            return None

        N = self.count

        R_base2tcp = []
        t_base2tcp = []
        R_marker2cam = []
        t_marker2cam = []
        T_base_tcp = []
        T_cam_marker = []

        for rec in self._samples:
            rx, ry, rz = rec.tcp_euler
            R_bt = Rotation.from_euler("xyz", [rx, ry, rz]).as_matrix()
            t_bt = np.array(rec.tcp_position, dtype=float).reshape(3, 1)
            R_base2tcp.append(R_bt)
            t_base2tcp.append(t_bt)

            T_bt_mat = np.eye(4)
            T_bt_mat[:3, :3] = R_bt
            T_bt_mat[:3, 3] = t_bt.flatten()
            T_base_tcp.append(T_bt_mat)

            q = rec.aruco_orientation
            R_cm = Rotation.from_quat([q[0], q[1], q[2], q[3]]).as_matrix()
            t_cm = np.array(rec.aruco_position, dtype=float).reshape(3, 1)

            T_cm_mat = np.eye(4)
            T_cm_mat[:3, :3] = R_cm
            T_cm_mat[:3, 3] = t_cm.flatten()
            T_cam_marker.append(T_cm_mat)

            R_m2c = R_cm.T
            t_m2c = -R_m2c @ t_cm
            R_marker2cam.append(R_m2c)
            t_marker2cam.append(t_m2c)

        try:
            R_g2m, t_g2m = cv2.calibrateHandEye(
                R_base2tcp, t_base2tcp,
                R_marker2cam, t_marker2cam,
            )
        except cv2.error:
            return None

        T_g2m = np.eye(4)
        T_g2m[:3, :3] = R_g2m
        T_g2m[:3, 3] = t_g2m.flatten()
        inv_T_g2m = np.linalg.inv(T_g2m)

        T_cb_list = []
        for i in range(N):
            T_cb = T_cam_marker[i] @ inv_T_g2m @ np.linalg.inv(T_base_tcp[i])
            T_cb_list.append(T_cb)

        R_cb_mean = np.mean([T[:3, :3] for T in T_cb_list], axis=0)
        u, _, vt = np.linalg.svd(R_cb_mean)
        R_cb_mean = u @ vt
        t_cb_mean = np.mean([T[:3, 3] for T in T_cb_list], axis=0)

        T_cb = np.eye(4)
        T_cb[:3, :3] = R_cb_mean
        T_cb[:3, 3] = t_cb_mean
        T_bc = np.linalg.inv(T_cb)

        pos_errors = []
        rot_errors = []
        for i in range(N):
            T_pred = T_cb @ T_base_tcp[i] @ T_g2m
            pos_err = np.linalg.norm(T_pred[:3, 3] - T_cam_marker[i][:3, 3])
            pos_errors.append(pos_err)

            R_diff = T_pred[:3, :3].T @ T_cam_marker[i][:3, :3]
            cos_angle = np.clip((np.trace(R_diff) - 1.0) / 2.0, -1.0, 1.0)
            rot_err = np.arccos(cos_angle)
            rot_errors.append(rot_err)

        pos_rmse = float(np.sqrt(np.mean(np.array(pos_errors) ** 2)))
        rot_rmse = float(np.sqrt(np.mean(np.array(rot_errors) ** 2)))

        return {
            "T_base_cam": T_bc.tolist(),
            "rmse_mm": pos_rmse * 1000.0,
            "rmse_deg": rot_rmse * 180.0 / np.pi,
            "samples_used": self.count,
        }
