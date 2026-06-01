"""Direct xCore + O6 execution for phase-1 handle approach (no /follow topics)."""

from __future__ import annotations

import os
import threading
import time
from typing import Callable, List, Optional, Tuple

import numpy as np
from scipy.spatial.transform import Rotation as R

from dexbot_bottom_layer.lbot_catch.arm_api.Python.lbot.lbot_api import (
    LbotArm,
    LbotEuler,
    LbotPosition,
)
from dexbot_bottom_layer.lbot_catch.arm_api.Python.lbot.lbot_robot_xcore import (
    XCoreLbotRobot,
)

from cuttofo_skill_handle_approach.phase1_motion import move_tcp_fixed_orientation, run_follow_sequence
from cuttofo_skill_handle_approach.phase1_paths import (
    default_xcore_sdk_root,
    ensure_linkerbot_sdk_on_path,
    resolve_linkerbot_sdk_src,
)


def arm_from_type(arm_type: str) -> LbotArm:
    s = (arm_type or "").strip().lower()
    if s in ("right", "r", "1"):
        return LbotArm.RIGHT_ARM
    return LbotArm.LEFT_ARM


class Phase1RobotExecutor:
    def __init__(
        self,
        *,
        robot_ip: str,
        arm_type: str,
        xcore_sdk_root: str = "",
        xcore_local_ip: str = "",
        xcore_robot_class: str = "",
        linkerbot_sdk_src: str = "",
        tool_frame_name: str = "cut_tofo_tcp",
        tool_offset_x: float = 0.025,
        tool_offset_y: float = 0.0,
        tool_offset_z: float = 0.08,
        tool_offset_roll: float = 0.0,
        tool_offset_pitch: float = 0.0,
        tool_offset_yaw: float = 0.0,
        vel_scale: float = 0.15,
        accel_scale: float = 0.15,
        ik_pos_tol_m: float = 0.012,
        hand_o6_enable: bool = True,
        hand_can_interface: str = "can0",
        hand_can_interface_type: str = "socketcan",
        hand_o6_side: str = "left",
        hand_o6_settle_sec: float = 0.45,
        logger=None,
    ) -> None:
        self._log = logger
        self._robot_ip = robot_ip.strip()
        self._arm_type = arm_type
        self._arm = arm_from_type(arm_type)
        self._xcore_sdk_root = (xcore_sdk_root or default_xcore_sdk_root()).strip()
        self._linkerbot_src = linkerbot_sdk_src.strip()
        self._vel = max(0.02, float(vel_scale))
        self._accel = max(0.02, float(accel_scale))
        self._ik_tol = max(1e-4, float(ik_pos_tol_m))
        self._tool_name = tool_frame_name.strip()
        self._tx, self._ty, self._tz = tool_offset_x, tool_offset_y, tool_offset_z
        self._tr, self._tp, self._tw = tool_offset_roll, tool_offset_pitch, tool_offset_yaw
        self._hand_o6_enable = bool(hand_o6_enable)
        self._hand_can_if = hand_can_interface.strip()
        self._hand_can_if_type = hand_can_interface_type.strip()
        self._hand_o6_side = hand_o6_side.strip().lower()
        self._hand_o6_settle = max(0.0, float(hand_o6_settle_sec))
        self._lock = threading.Lock()
        self._robot: Optional[XCoreLbotRobot] = None
        self._o6_hand = None

        if xcore_sdk_root:
            os.environ["DEXBOT_XCORE_SDK_ROOT"] = self._xcore_sdk_root
        if xcore_local_ip:
            os.environ["DEXBOT_XCORE_LOCAL_IP"] = xcore_local_ip.strip()
        if xcore_robot_class:
            os.environ["DEXBOT_XCORE_ROBOT_CLASS"] = xcore_robot_class.strip()

    def _info(self, msg: str) -> None:
        if self._log is not None:
            self._log.info(msg)

    def _error(self, msg: str) -> None:
        if self._log is not None:
            self._log.error(msg)

    def connect(self) -> bool:
        if self._robot is not None:
            return True
        self._robot = XCoreLbotRobot(self._robot_ip)
        self._info(f"Connecting xCore {self._robot_ip} arm={self._arm_type} …")
        if not self._robot.connect():
            self._error(f"Robot connect failed: {self._robot.get_last_error()}")
            self._robot = None
            return False
        if not self._apply_tool_frame():
            self._error("Tool frame setup failed")
            return False
        lb_src = resolve_linkerbot_sdk_src(self._xcore_sdk_root, self._linkerbot_src)
        ensure_linkerbot_sdk_on_path(lb_src)
        if self._hand_o6_enable:
            self._info(f"linkerbot SDK: {lb_src}")
        return True

    def disconnect(self) -> None:
        if self._o6_hand is not None:
            try:
                self._o6_hand.close()
            except Exception:
                pass
            self._o6_hand = None
        if self._robot is not None:
            try:
                self._robot.disconnect()
            except Exception:
                pass
            self._robot = None

    def _apply_tool_frame(self) -> bool:
        assert self._robot is not None
        pos = LbotPosition(self._tx, self._ty, self._tz)
        eul = LbotEuler(self._tr, self._tp, self._tw)
        if not self._robot.set_tool_frame(self._arm, self._tool_name, pos, eul):
            return False
        return bool(self._robot.change_tool_frame(self._arm, self._tool_name))

    def read_tcp_pose(self) -> Tuple[Optional[np.ndarray], Optional[np.ndarray]]:
        if self._robot is None:
            return None, None
        pose = self._robot.get_cartesian_pose(self._arm)
        if pose is None:
            return None, None
        pos, euler = pose
        conv = getattr(self._robot, "flange_pose_to_tcp_base_pose", None)
        if callable(conv):
            tcp_pe = conv(
                float(pos.x),
                float(pos.y),
                float(pos.z),
                float(euler.x),
                float(euler.y),
                float(euler.z),
            )
            if tcp_pe is not None:
                pos, euler = tcp_pe
        p = np.array([float(pos.x), float(pos.y), float(pos.z)], dtype=np.float64)
        q = R.from_euler(
            "xyz", [float(euler.x), float(euler.y), float(euler.z)]
        ).as_quat()
        return p, q.astype(np.float64)

    def run_sequence(
        self,
        spec: dict,
        *,
        cancel_check: Callable[[], bool] | None = None,
    ) -> bool:
        assert self._robot is not None
        return run_follow_sequence(
            self._robot,
            self._arm,
            spec,
            speed=self._vel,
            accel=self._accel,
            block=True,
            ik_pos_tol_m=self._ik_tol,
            cancel_check=cancel_check,
        )

    def move_tcp(
        self,
        wx: float,
        wy: float,
        wz: float,
        qx: float,
        qy: float,
        qz: float,
        qw: float,
    ) -> bool:
        assert self._robot is not None
        return move_tcp_fixed_orientation(
            self._robot,
            self._arm,
            wx,
            wy,
            wz,
            qx,
            qy,
            qz,
            qw,
            speed=self._vel,
            accel=self._accel,
            block=True,
            ik_pos_tol_m=self._ik_tol,
        )

    def _ensure_o6(self) -> bool:
        if self._o6_hand is not None:
            return True
        try:
            from linkerbot import O6  # type: ignore

            self._o6_hand = O6(
                side=self._hand_o6_side,
                interface_name=self._hand_can_if,
                interface_type=self._hand_can_if_type,
            )
            return True
        except Exception as exc:
            self._error(f"O6 connect failed: {exc}")
            return False

    def close_o6(self, degrees_csv: str) -> bool:
        if not self._hand_o6_enable:
            return True
        parts = [p.strip() for p in str(degrees_csv or "").split(",") if p.strip()]
        if len(parts) != 6:
            self._error("O6 expects 6 comma-separated degrees")
            return False
        try:
            vals = [float(x) for x in parts]
        except ValueError:
            self._error("O6 degrees not numeric")
            return False
        with self._lock:
            if not self._ensure_o6():
                return False
            try:
                self._o6_hand.angle.set_angles(vals)
                if self._hand_o6_settle > 0.0:
                    time.sleep(self._hand_o6_settle)
                return True
            except Exception as exc:
                self._error(f"O6 set_angles failed: {exc}")
                return False

    def move_abs_joints_rad(self, joints_rad_csv: str) -> bool:
        joints = self._parse_joints_rad(joints_rad_csv)
        if joints is None:
            return False
        assert self._robot is not None
        ok = self._robot.move_to_joint_target(
            self._arm, joints, speed=self._vel, accel=self._accel, block=True
        )
        if not ok:
            self._error(f"MoveAbsJ failed: {self._robot.get_last_error()}")
        return bool(ok)

    @staticmethod
    def _parse_joints_rad(raw: str) -> Optional[List[float]]:
        parts = [
            p.strip()
            for p in str(raw or "").replace(";", ",").split(",")
            if p.strip()
        ]
        if len(parts) != 7:
            return None
        try:
            return [float(x) for x in parts]
        except ValueError:
            return None
