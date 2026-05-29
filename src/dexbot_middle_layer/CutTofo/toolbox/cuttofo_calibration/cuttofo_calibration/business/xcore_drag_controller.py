from __future__ import annotations

import logging
import os
import sys
from pathlib import Path
from typing import Optional, Tuple

logger = logging.getLogger(__name__)


def _setup_sdk_path():
    os.environ.setdefault("DEXBOT_ARM_BACKEND", "xcore")

    from cuttofo_calibration.business.ws_paths import find_ws_root

    ws_root = os.environ.get("DEXBOT_WS_ROOT", "").strip() or find_ws_root()
    src_root = Path(ws_root) / "src"
    bottom_layer = src_root / "dexbot_bottom_layer" / "dexbot_bottom_layer"
    xcore_sdk_root = bottom_layer / "xcoresdk_python-v0.5.1.ar_12"
    arm_api_python = bottom_layer / "lbot_catch" / "arm_api" / "Python"

    if xcore_sdk_root.is_dir():
        os.environ.setdefault("DEXBOT_XCORE_SDK_ROOT", str(xcore_sdk_root))

    sdk_linux = xcore_sdk_root / "Release" / "linux"
    if sdk_linux.is_dir():
        p = str(sdk_linux)
        if p not in sys.path:
            sys.path.insert(0, p)

    if arm_api_python.is_dir():
        p = str(arm_api_python)
        if p not in sys.path:
            sys.path.insert(0, p)


_setup_sdk_path()

import xCoreSDK_python as _xcore
from lbot.lbot_robot import LbotArm, LbotRobot


class XcoreDragController:
    def __init__(self, host: str = "192.168.2.84", arm: str = "right"):
        self._host = host
        self._arm = LbotArm.RIGHT_ARM if arm == "right" else LbotArm.LEFT_ARM
        self._robot: Optional[LbotRobot] = None
        self._is_drag = False
        self._connected = False

    def connect(self, timeout: float = 10.0) -> bool:
        if self._connected:
            return True
        robot = LbotRobot(self._host)
        try:
            ok = robot.connect(timeout=timeout)
        except Exception:
            logger.exception("connect failed")
            ok = False
        if ok:
            self._robot = robot
            self._connected = True
            logger.info("XcoreDragController connected to %s", self._host)
        else:
            logger.error("XcoreDragController connect failed to %s", self._host)
        return ok

    def disconnect(self):
        if self._robot is not None and self._connected:
            try:
                self._robot.disconnect()
            except Exception:
                pass
            self._connected = False
            self._is_drag = False
            logger.info("XcoreDragController disconnected")

    @property
    def connected(self) -> bool:
        return self._connected

    @property
    def is_drag(self) -> bool:
        return self._is_drag

    def enable_drag(self) -> bool:
        if not self._connected or self._robot is None:
            logger.error("Not connected")
            return False

        try:
            raw = self._robot._robot
            ec: dict = {}

            raw.setMotionControlMode(_xcore.MotionControlMode.NrtCommandMode, ec)
            raw.setOperateMode(_xcore.OperateMode.manual, ec)
            self._robot.enable_arm(self._arm, False)

            trials = [
                (_xcore.DragParameterSpace.cartesianSpace, _xcore.DragParameterType.freely, False),
                (_xcore.DragParameterSpace.cartesianSpace, _xcore.DragParameterType.freely, True),
                (_xcore.DragParameterSpace.jointSpace, _xcore.DragParameterType.freely, False),
                (_xcore.DragParameterSpace.jointSpace, _xcore.DragParameterType.freely, True),
            ]
            for space, drag_type, no_button in trials:
                trial_ec: dict = {}
                try:
                    raw.enableDrag(space, drag_type, trial_ec, no_button)
                    if trial_ec.get("ec", -1) == 0:
                        self._is_drag = True
                        logger.info("Drag enabled (space=%s, type=%s, button=%s)",
                                    space, drag_type, not no_button)
                        return True
                except Exception:
                    continue

            logger.error("enable_drag: all 4 trial combinations failed")
            return False
        except Exception:
            logger.exception("enable_drag failed")
            return False

    def disable_drag(self) -> bool:
        if not self._connected or self._robot is None:
            logger.error("Not connected")
            return False

        try:
            raw = self._robot._robot
            ec: dict = {}

            raw.disableDrag(ec)
            raw.setOperateMode(_xcore.OperateMode.automatic, ec)
            self._robot.enable_arm(self._arm, True)
            self._is_drag = False
            logger.info("Drag disabled, arm powered on")
            return True
        except Exception:
            logger.exception("disable_drag failed")
            return False

    def get_pose(
        self,
    ) -> Optional[Tuple[Tuple[float, float, float], Tuple[float, float, float]]]:
        if not self._connected or self._robot is None:
            return None
        try:
            pose = self._robot.get_cartesian_pose(self._arm)
            if pose is None:
                return None
            pos, eul = pose
            return (pos.x, pos.y, pos.z), (eul.x, eul.y, eul.z)
        except Exception:
            logger.exception("get_pose failed")
            return None

    def get_joints(self) -> Optional[Tuple[float, ...]]:
        if not self._connected or self._robot is None:
            return None
        try:
            joints = self._robot.get_joint_positions(self._arm)
            if joints is None:
                return None
            return tuple(float(j) for j in joints)
        except Exception:
            logger.exception("get_joints failed")
            return None
