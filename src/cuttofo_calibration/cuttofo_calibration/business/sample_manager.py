import csv
import json
import logging
import os
from dataclasses import dataclass, field
from datetime import datetime

import cv2
import numpy as np
from scipy.spatial.transform import Rotation

logger = logging.getLogger(__name__)

SAMPLES_JSON = "samples.json"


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

    def to_dict(self) -> dict:
        return {
            "index": self.index,
            "timestamp": self.timestamp,
            "tcp_position": list(self.tcp_position),
            "tcp_euler": list(self.tcp_euler),
            "aruco_position": list(self.aruco_position),
            "aruco_orientation": list(self.aruco_orientation),
            "joint_angles": list(self.joint_angles),
            "is_stable": self.is_stable,
        }

    @classmethod
    def from_dict(cls, d: dict) -> "SampleRecord":
        return cls(
            index=d["index"],
            timestamp=d.get("timestamp", ""),
            tcp_position=tuple(d.get("tcp_position", [0, 0, 0])),
            tcp_euler=tuple(d.get("tcp_euler", [0, 0, 0])),
            aruco_position=tuple(d.get("aruco_position", [0, 0, 0])),
            aruco_orientation=tuple(d.get("aruco_orientation", [0, 0, 0, 1])),
            joint_angles=tuple(d.get("joint_angles", [])),
            is_stable=d.get("is_stable", False),
        )


class SampleManager:
    def __init__(self, data_dir: str = "data"):
        self._samples: list[SampleRecord] = []
        self._data_dir = data_dir
        os.makedirs(data_dir, exist_ok=True)
        self._json_path = os.path.join(data_dir, SAMPLES_JSON)

    def add_sample(self, record: SampleRecord) -> None:
        self._samples.append(record)
        logger.info("记录采样 #%d: tcp_pos=(%.4f, %.4f, %.4f) tcp_eul=(%.4f, %.4f, %.4f) "
                     "aruco_pos=(%.4f, %.4f, %.4f) aruco_quat=(%.4f, %.4f, %.4f, %.4f) stable=%s",
                     record.index,
                     *record.tcp_position, *record.tcp_euler,
                     *record.aruco_position, *record.aruco_orientation,
                     record.is_stable)
        self._auto_save()

    def delete_last(self) -> bool:
        if self._samples:
            rec = self._samples.pop()
            logger.info("删除采样 #%d", rec.index)
            self._auto_save()
            return True
        return False

    def clear_all(self) -> None:
        n = len(self._samples)
        self._samples.clear()
        logger.info("清除全部 %d 个采样", n)
        self._auto_save()

    def clear_saved(self) -> None:
        self._samples.clear()
        if os.path.exists(self._json_path):
            os.remove(self._json_path)
            logger.info("已删除保存文件: %s", self._json_path)
        self._auto_save()

    def get_list(self) -> list[SampleRecord]:
        return list(self._samples)

    @property
    def count(self) -> int:
        return len(self._samples)

    def load(self) -> int:
        if not os.path.exists(self._json_path):
            logger.info("无保存文件，从空开始: %s", self._json_path)
            return 0
        try:
            with open(self._json_path, "r") as f:
                data = json.load(f)
            records = [SampleRecord.from_dict(d) for d in data.get("samples", [])]
            self._samples = records
            logger.info("加载 %d 个保存采样: %s", len(records), self._json_path)
            return len(records)
        except Exception:
            logger.exception("加载采样失败: %s", self._json_path)
            return 0

    def _auto_save(self) -> None:
        data = {
            "timestamp": datetime.now().isoformat(),
            "arm_side": None,
            "samples": [r.to_dict() for r in self._samples],
        }
        try:
            with open(self._json_path, "w") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            logger.debug("自动保存 %d 个采样到 %s", len(self._samples), self._json_path)
        except Exception:
            logger.exception("自动保存失败: %s", self._json_path)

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
        logger.info("CSV 已导出: %s (%d 行)", path, len(self._samples))

    def compute_hand_eye(self) -> dict | None:
        if self.count < 6:
            logger.warning("采样不足 (%d < 6)，无法计算", self.count)
            return None

        N = self.count
        logger.info("开始手眼标定计算，共 %d 个采样", N)

        R_base_tcp = []
        t_base_tcp = []
        R_cam_marker = []
        t_cam_marker = []
        T_base_tcp = []
        T_cam_marker = []

        for i, rec in enumerate(self._samples):
            rx, ry, rz = rec.tcp_euler
            R_bt = Rotation.from_euler("xyz", [rx, ry, rz]).as_matrix()
            t_bt = np.array(rec.tcp_position, dtype=float).reshape(3, 1)
            R_base_tcp.append(R_bt)
            t_base_tcp.append(t_bt)

            T_bt_mat = np.eye(4)
            T_bt_mat[:3, :3] = R_bt
            T_bt_mat[:3, 3] = t_bt.flatten()
            T_base_tcp.append(T_bt_mat)

            logger.debug("  采样 #%d: tcp_pos=(%.6f, %.6f, %.6f) tcp_eul=(%.6f, %.6f, %.6f)",
                         i, *rec.tcp_position, *rec.tcp_euler)

            q = rec.aruco_orientation
            R_cm = Rotation.from_quat([q[0], q[1], q[2], q[3]]).as_matrix()
            t_cm = np.array(rec.aruco_position, dtype=float).reshape(3, 1)
            R_cam_marker.append(R_cm)
            t_cam_marker.append(t_cm)

            T_cm_mat = np.eye(4)
            T_cm_mat[:3, :3] = R_cm
            T_cm_mat[:3, 3] = t_cm.flatten()
            T_cam_marker.append(T_cm_mat)

            logger.debug("  采样 #%d: aruco_pos=(%.6f, %.6f, %.6f) aruco_quat=(%.6f, %.6f, %.6f, %.6f)",
                         i, *rec.aruco_position, *rec.aruco_orientation)

        try:
            R_bc, t_bc, R_tm, t_tm = cv2.calibrateRobotWorldHandEye(
                R_base_tcp, t_base_tcp,     # A_i = T_base_tcp (TCP in base)
                R_cam_marker, t_cam_marker, # B_i = T_cam_marker (marker in camera)
            )
        except cv2.error as e:
            logger.error("calibrateRobotWorldHandEye 失败: %s", e)
            return None

        T_base_cam = np.eye(4)
        T_base_cam[:3, :3] = R_bc
        T_base_cam[:3, 3] = t_bc.flatten()

        T_tcp_marker = np.eye(4)
        T_tcp_marker[:3, :3] = R_tm
        T_tcp_marker[:3, 3] = t_tm.flatten()

        logger.info("T_base_cam 平移=(%.6f, %.6f, %.6f) 单位=m",
                     T_base_cam[0, 3], T_base_cam[1, 3], T_base_cam[2, 3])
        logger.info("T_tcp_marker 偏移=(%.6f, %.6f, %.6f) 单位=m",
                     T_tcp_marker[0, 3], T_tcp_marker[1, 3], T_tcp_marker[2, 3])

        # Reprojection: verify A_i * X = Y * B_i
        # lhs = T_base_tcp_i @ T_base_cam
        # rhs = T_tcp_marker @ T_cam_marker_i
        # error = ||lhs - rhs||
        pos_errors = []
        rot_errors = []
        for i in range(N):
            lhs = T_base_tcp[i] @ T_base_cam
            rhs = T_tcp_marker @ T_cam_marker[i]

            pos_err = np.linalg.norm(lhs[:3, 3] - rhs[:3, 3])
            pos_errors.append(pos_err)

            R_diff = lhs[:3, :3].T @ rhs[:3, :3]
            cos_angle = np.clip((np.trace(R_diff) - 1.0) / 2.0, -1.0, 1.0)
            rot_err = np.arccos(cos_angle)
            rot_errors.append(rot_err)

            logger.debug("  重投影 #%d: pos_err=%.6f m, rot_err=%.4f deg",
                         i, pos_err, np.rad2deg(rot_err))

        pos_rmse = float(np.sqrt(np.mean(np.array(pos_errors) ** 2)))
        rot_rmse = float(np.sqrt(np.mean(np.array(rot_errors) ** 2)))

        logger.info("标定完成: pos_rmse=%.4f m, rot_rmse=%.4f deg, samples=%d",
                     pos_rmse, np.rad2deg(rot_rmse), N)

        return {
            "T_base_cam": T_base_cam.tolist(),
            "T_tcp_marker": T_tcp_marker.tolist(),
            "rmse_mm": pos_rmse * 1000.0,
            "rmse_deg": np.rad2deg(rot_rmse),
            "samples_used": self.count,
        }