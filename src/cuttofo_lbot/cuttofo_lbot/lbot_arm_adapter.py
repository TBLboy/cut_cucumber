from __future__ import annotations

import logging
import time
from typing import List, Optional, Tuple

import numpy as np

logger = logging.getLogger(__name__)

_LBOT_API_AVAILABLE = False
_LbotRobotFacade = None
_LbotArm = None
_LbotEuler = None
_LbotPosition = None

try:
    from dexbot_bottom_layer.lbot_catch.arm_api.Python.lbot.lbot_robot import \
        LbotRobot as _LbotRobotFacade
    from dexbot_bottom_layer.lbot_catch.arm_api.Python.lbot.lbot_api import (
        LbotArm as _LbotArm,
        LbotEuler as _LbotEuler,
        LbotPosition as _LbotPosition,
    )
    _LBOT_API_AVAILABLE = True
except ImportError:
    pass

if not _LBOT_API_AVAILABLE:
    try:
        from lbot.lbot_robot import LbotRobot as _LbotRobotFacade
        from lbot.lbot_api import LbotArm as _LbotArm, \
            LbotEuler as _LbotEuler, LbotPosition as _LbotPosition
        _LBOT_API_AVAILABLE = True
    except ImportError:
        pass

_JOINT_LIMITS_RAD = np.array([(-2.9671, 2.9671)] * 7)


class LbotArmAdapter:
    def __init__(self, host: str = "192.168.10.21", arm: str = "right"):
        if not _LBOT_API_AVAILABLE:
            raise RuntimeError(
                "Lbot SDK not available. Ensure dexbot_bottom_layer is installed "
                "and the workspace is sourced (source install/setup.bash)."
            )
        self._host = host
        self._arm = _LbotArm.RIGHT_ARM if arm == "right" else _LbotArm.LEFT_ARM
        self._robot: Optional[_LbotRobotFacade] = None
        self._connected = False

    def connect(self, timeout: float = 10.0) -> bool:
        if self._connected:
            return True
        if not _LBOT_API_AVAILABLE:
            logger.error("Lbot API not available")
            return False
        robot = _LbotRobotFacade(self._host)
        try:
            success = robot.connect(timeout=timeout)
        except Exception:
            logger.exception("Exception during Lbot connect")
            success = False
        if success:
            self._robot = robot
            self._connected = True
            logger.info("Connected to Lbot at %s", self._host)
        else:
            try:
                robot.disconnect()
            except Exception:
                pass
            logger.error("Failed to connect to Lbot at %s", self._host)
        return success

    def disconnect(self):
        if self._robot is not None and self._connected:
            self._robot.disconnect()
            self._connected = False
            logger.info("Disconnected from Lbot")

    def enable_arm(self, enable: bool = True) -> bool:
        if not self._connected or self._robot is None:
            logger.error("Not connected to Lbot")
            return False
        try:
            return self._robot.enable_arm(self._arm, enable)
        except Exception:
            logger.exception("Exception during enable_arm")
            return False

    @property
    def connected(self) -> bool:
        return self._connected

    def solve_ik(
        self,
        target_pos: np.ndarray,
        target_eul: np.ndarray,
        seed_joints: Optional[np.ndarray] = None,
        num_retries: int = 20,
    ) -> Optional[np.ndarray]:
        if not self._connected or self._robot is None:
            logger.error("Not connected to Lbot")
            return None

        pos = _LbotPosition(float(target_pos[0]), float(target_pos[1]), float(target_pos[2]))
        eul = _LbotEuler(float(target_eul[0]), float(target_eul[1]), float(target_eul[2]))

        if seed_joints is None:
            seed_joints = self._robot.get_joint_positions(self._arm)
        if seed_joints is None:
            seed_joints = np.zeros(7)

        joints = self._robot.compute_inverse_kinematics(
            self._arm, pos, eul, list(seed_joints)
        )
        if joints is not None:
            return np.array(joints)

        logger.info("Primary IK seed failed, trying %d random seeds", num_retries)
        rng = np.random.default_rng()
        lower = np.array([lo for lo, _hi in _JOINT_LIMITS_RAD])
        upper = np.array([hi for _lo, hi in _JOINT_LIMITS_RAD])

        for attempt in range(num_retries):
            random_seed = rng.uniform(lower, upper)
            joints = self._robot.compute_inverse_kinematics(
                self._arm, pos, eul, list(random_seed)
            )
            if joints is not None:
                logger.info("IK solved with random seed (attempt %d)", attempt + 1)
                return np.array(joints)

        logger.error("IK failed after %d retries", num_retries)
        return None

    def compute_fk(
        self, joints: np.ndarray
    ) -> Optional[Tuple[Tuple[float, ...], Tuple[float, ...]]]:
        if not self._connected or self._robot is None:
            logger.error("Not connected to Lbot")
            return None
        result = self._robot.compute_forward_kinematics(self._arm, list(joints))
        if result is None:
            return None
        pos, eul = result
        return (pos.x, pos.y, pos.z), (eul.x, eul.y, eul.z)

    def move_to_joints(
        self,
        target_joints: np.ndarray,
        speed: float = 0.3,
        accel: float = 0.5,
        block: bool = True,
    ) -> bool:
        if not self._connected or self._robot is None:
            logger.error("Not connected to Lbot")
            return False
        return self._robot.move_to_joint_target(
            self._arm, list(target_joints), speed, accel, block
        )

    def get_joints(self) -> Optional[np.ndarray]:
        if not self._connected or self._robot is None:
            return None
        result = self._robot.get_joint_positions(self._arm)
        if result is None:
            return None
        return np.array(result)

    def get_pose(self) -> Optional[Tuple[Tuple[float, ...], Tuple[float, ...]]]:
        if not self._connected or self._robot is None:
            return None
        result = self._robot.get_cartesian_pose(self._arm)
        if result is None:
            return None
        pos, eul = result
        return (pos.x, pos.y, pos.z), (eul.x, eul.y, eul.z)

    def verify_arrival(
        self,
        target_joints: np.ndarray,
        tolerance_deg: float = 2.0,
        timeout_s: float = 10.0,
    ) -> Tuple[bool, float]:
        start = time.time()
        max_error_deg = float("inf")
        while time.time() - start < timeout_s:
            current = self.get_joints()
            if current is None:
                time.sleep(0.1)
                continue
            error_rad = float(np.max(np.abs(current - target_joints)))
            max_error_deg = float(np.rad2deg(error_rad))
            if max_error_deg < tolerance_deg:
                return True, max_error_deg
            time.sleep(0.1)
        return False, max_error_deg