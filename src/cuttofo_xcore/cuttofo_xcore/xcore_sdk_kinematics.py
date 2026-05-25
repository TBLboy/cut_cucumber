from __future__ import annotations

import math
from typing import Sequence

import numpy as np
from scipy.spatial.transform import Rotation as R

from dexbot_bottom_layer.lbot_catch.arm_api.Python.lbot.lbot_api import LbotArm
from dexbot_bottom_layer.lbot_catch.arm_api.Python.lbot.lbot_robot_xcore import XCoreLbotRobot


XMATE_ER_PRO_LIMITS_RAD = np.array([
    (math.radians(-178.0), math.radians(178.0)),
    (math.radians(-120.0), math.radians(120.0)),
    (math.radians(-178.0), math.radians(178.0)),
    (math.radians(-60.0), math.radians(145.0)),
    (math.radians(-178.0), math.radians(178.0)),
    (math.radians(-60.0), math.radians(60.0)),
    (math.radians(-60.0), math.radians(60.0)),
], dtype=float)


class XcoreSdkKinematics:
    """xCore SDK-backed kinematics adapter used by prepare-pose search.

    The public surface intentionally matches the subset of OfflineURDFKinematics
    used by prepare_pose_selector: fk_matrix(q) and joint_bounds().
    """

    def __init__(self, robot_ip: str, local_ip: str = "", robot_class: str = "xMateErProRobot"):
        self.robot_ip = str(robot_ip).strip()
        self.local_ip = str(local_ip).strip()
        self.robot_class = str(robot_class).strip() or "xMateErProRobot"
        self._robot = XCoreLbotRobot(self.robot_ip)
        if self.local_ip:
            self._robot._local_ip = self.local_ip
        self._robot._robot_class_pref = self.robot_class
        if not self._robot.connect(timeout=10.0):
            raise RuntimeError(
                f"Failed to connect xCore SDK kinematics robot at {self.robot_ip}: {self._robot.get_last_error()}"
            )

    def close(self) -> None:
        try:
            self._robot.disconnect()
        except Exception:
            pass

    def joint_bounds(self) -> tuple[np.ndarray, np.ndarray]:
        limits = self._read_soft_limits()
        if limits is None:
            limits = XMATE_ER_PRO_LIMITS_RAD
        lower = np.asarray(limits[:, 0], dtype=float)
        upper = np.asarray(limits[:, 1], dtype=float)
        return lower, upper

    def fk_matrix(self, q: Sequence[float]) -> np.ndarray:
        joints = np.asarray(q, dtype=float).reshape(-1)
        if joints.size != 7:
            raise ValueError(f"Expected 7 joints, got {joints.size}")
        fk = self._robot.compute_forward_kinematics(LbotArm.RIGHT_ARM, joints.tolist())
        if fk is None:
            raise RuntimeError(f"xCore SDK FK failed: {self._robot.get_last_error()}")
        pos, eul = fk
        mat = np.eye(4, dtype=float)
        mat[:3, :3] = R.from_euler("xyz", [float(eul.x), float(eul.y), float(eul.z)]).as_matrix()
        mat[:3, 3] = [float(pos.x), float(pos.y), float(pos.z)]
        return mat

    def _read_soft_limits(self) -> np.ndarray | None:
        sdk_robot = getattr(self._robot, "_robot", None)
        xcore = getattr(self._robot, "_xcore", None)
        if sdk_robot is None or xcore is None or not hasattr(sdk_robot, "getSoftLimit"):
            return None
        try:
            ec = {}
            values = xcore.PyTypeVectorArrayDouble2()
            sdk_robot.getSoftLimit(values, ec)
            if self._ec_has_error(ec):
                return None
            raw = np.asarray(values.content(), dtype=float)
            if raw.ndim != 2 or raw.shape[1] < 2 or raw.shape[0] < 7:
                return None
            return raw[:7, :2]
        except Exception:
            return None

    @staticmethod
    def _ec_has_error(ec) -> bool:
        if not isinstance(ec, dict):
            return False
        val = ec.get("ec", ec.get("code", 0))
        try:
            return int(val) != 0
        except Exception:
            return bool(val)
