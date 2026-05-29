"""Direct xCore SDK arm executor (no ROS control-node services)."""

from __future__ import annotations

import math
import os
import threading
import time
from dataclasses import dataclass
from typing import Callable, List, Optional, Sequence, Tuple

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

from cuttofo_skill_common.arm.xcore_direct_motion import (
    move_tcp_fixed_orientation,
    run_follow_sequence,
    tcp_position_error_m,
)
from cuttofo_skill_common.arm.xcore_sdk_paths import (
    default_xcore_sdk_root,
    ensure_linkerbot_sdk_on_path,
    resolve_linkerbot_sdk_src,
)
from cuttofo_skill_common.config.loader import get_arm_config

_NRT_MAX_STEP_M = 0.08
_NRT_MIN_PROGRESS_M = 0.005


def arm_from_type(arm_type: str) -> LbotArm:
    s = (arm_type or "").strip().lower()
    if s in ("right", "r", "1"):
        return LbotArm.RIGHT_ARM
    return LbotArm.LEFT_ARM


@dataclass
class RtPathResult:
    success: bool
    message: str
    executed_steps: int = 0
    elapsed_s: float = 0.0


class XcoreDirectExecutor:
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
        use_tool0_only: bool = False,
        vel_scale: float = 0.15,
        accel_scale: float = 0.15,
        ik_pos_tol_m: float = 0.012,
        hand_o6_enable: bool = False,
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
        self._use_tool0_only = bool(use_tool0_only)
        self._tcp_offset = np.array(
            [tool_offset_x, tool_offset_y, tool_offset_z], dtype=float
        )
        arm_side = "left" if self._arm == LbotArm.LEFT_ARM else "right"
        arm_cfg = get_arm_config(arm_side)
        self._q_home = np.deg2rad(arm_cfg.get("q_home_deg", [0.0] * 7))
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

    @property
    def last_error(self) -> str:
        if self._robot is None:
            return ""
        return str(self._robot.get_last_error() or "")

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
        if self._use_tool0_only:
            return bool(self._robot.change_tool_frame(self._arm, "tool0"))
        pos = LbotPosition(self._tx, self._ty, self._tz)
        eul = LbotEuler(self._tr, self._tp, self._tw)
        if not self._robot.set_tool_frame(self._arm, self._tool_name, pos, eul):
            return False
        return bool(self._robot.change_tool_frame(self._arm, self._tool_name))

    def refresh_state(self) -> bool:
        if self._robot is None:
            return False
        query_joints = getattr(self._robot, "_query_joint_positions", None)
        query_pose = getattr(self._robot, "_query_cartesian_pose", None)
        update_cache = getattr(self._robot, "_update_cache", None)
        if not callable(query_joints) or not callable(query_pose) or not callable(update_cache):
            return False
        joints = query_joints()
        pose = query_pose()
        if joints is None or pose is None:
            return False
        update_cache(joints, pose)
        return True

    def _locked_tcp_quat(self) -> Optional[np.ndarray]:
        _, tcp_quat = self.read_tcp_pose()
        if tcp_quat is not None:
            return np.asarray(tcp_quat, dtype=float).reshape(4)
        _, eul = self.get_flange_pose(force_fresh=True)
        if eul is None:
            return None
        return R.from_euler("xyz", eul).as_quat()

    def _tcp_dist_to_goal(self, x: float, y: float, z: float) -> Optional[float]:
        if self._robot is None:
            return None
        return tcp_position_error_m(self._robot, self._arm, float(x), float(y), float(z))

    def _move_tcp_goal_locked_ori(
        self,
        x: float,
        y: float,
        z: float,
        *,
        speed: Optional[float] = None,
    ) -> bool:
        """与 handle_approach 相同：MoveJ→验证→calcIk+MoveAbsJ（verify_movej=True）。"""
        if self._robot is None:
            return False
        vel = self._vel if speed is None else max(0.02, float(speed))
        dist_before = self._tcp_dist_to_goal(x, y, z)
        quat = self._locked_tcp_quat()
        if quat is None:
            self._error("no current TCP pose")
            return False
        self._info(
            f"MoveJ chain TCP ({x:.3f},{y:.3f},{z:.3f}) err≈{(dist_before or 0)*1000:.0f}mm"
        )
        ok = move_tcp_fixed_orientation(
            self._robot,
            self._arm,
            float(x),
            float(y),
            float(z),
            float(quat[0]),
            float(quat[1]),
            float(quat[2]),
            float(quat[3]),
            speed=vel,
            accel=self._accel,
            block=True,
            ik_pos_tol_m=self._ik_tol,
            verify_movej=True,
        )
        if not ok:
            self._error(
                f"MoveJ/calcIk chain failed at ({x:.3f},{y:.3f},{z:.3f}): "
                f"{self._robot.get_last_error()}"
            )
            return False
        self.refresh_state()
        dist_after = self._tcp_dist_to_goal(x, y, z)
        if (
            dist_before is not None
            and dist_after is not None
            and dist_after < dist_before - _NRT_MIN_PROGRESS_M
        ):
            self._info(
                f"segment ok TCP err {dist_before*1000:.0f}→{dist_after*1000:.0f}mm"
            )
            return True
        self._error(
            f"segment finished but TCP err unchanged "
            f"({dist_before*1000:.0f}→{(dist_after if dist_after is not None else dist_before)*1000:.0f}mm)"
        )
        return False

    def move_position_only(
        self,
        x: float,
        y: float,
        z: float,
        *,
        speed: Optional[float] = None,
        max_step_m: float = _NRT_MAX_STEP_M,
    ) -> bool:
        """Subdivided MoveJ toward a base-frame TCP goal (fixed current TCP orientation)."""
        tcp_pos, _ = self.read_tcp_pose()
        if tcp_pos is None:
            self._error("move_position_only: no current TCP pose")
            return False
        start = np.array(tcp_pos, dtype=float)
        target = np.array([float(x), float(y), float(z)], dtype=float)
        dist = float(np.linalg.norm(target - start))
        step = max(0.03, float(max_step_m))

        if dist <= step:
            return self._move_tcp_goal_locked_ori(x, y, z, speed=speed)

        n_seg = max(2, int(math.ceil(dist / step)))
        self._info(f"NRT subdivide {dist*1000:.0f}mm → {n_seg} segments (~{step*1000:.0f}mm/step)")
        for i in range(1, n_seg + 1):
            mid = start + (target - start) * (float(i) / float(n_seg))
            if not self._move_tcp_goal_locked_ori(
                float(mid[0]), float(mid[1]), float(mid[2]), speed=speed
            ):
                return False
        return True

    def move_position_only_sequence(
        self,
        positions: Sequence[np.ndarray],
        *,
        speed: Optional[float] = None,
    ) -> bool:
        for i, pos in enumerate(positions):
            p = np.asarray(pos, dtype=float).reshape(3)
            if not self.move_position_only(
                float(p[0]),
                float(p[1]),
                float(p[2]),
                speed=speed,
            ):
                self._error(f"position_only waypoint {i}/{len(positions)} failed")
                return False
        return True

    def build_locked_flange_waypoints(
        self,
        positions: Sequence[np.ndarray],
    ) -> Optional[List[List[float]]]:
        _, eul = self.get_flange_pose(force_fresh=True)
        if eul is None:
            return None
        quat = R.from_euler("xyz", eul).as_quat()
        waypoints: List[List[float]] = []
        for p_in in positions:
            p = np.asarray(p_in, dtype=float).reshape(3)
            if self._robot is not None and float(np.linalg.norm(self._tcp_offset)) > 1e-9:
                pose6 = self.flange_pose6_from_tcp_goal(p, quat)
                if pose6 is None:
                    return None
                waypoints.append(pose6)
            else:
                waypoints.append(
                    [float(p[0]), float(p[1]), float(p[2]), float(eul[0]), float(eul[1]), float(eul[2])]
                )
        return waypoints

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

    def get_joints(self, *, force_fresh: bool = False) -> Optional[np.ndarray]:
        if self._robot is None:
            return None
        if force_fresh:
            self.refresh_state()
        js = self._robot.get_joint_positions(self._arm)
        if js is None or len(js) < 7:
            return None
        return np.array(js[:7], dtype=float)

    def get_flange_pose(
        self,
        *,
        force_fresh: bool = False,
    ) -> Tuple[Optional[Tuple[float, float, float]], Optional[Tuple[float, float, float]]]:
        if self._robot is None:
            return None, None
        if force_fresh:
            self.refresh_state()
        pose = self._robot.get_cartesian_pose(self._arm)
        if pose is None:
            return None, None
        pos, euler = pose
        return (
            (float(pos.x), float(pos.y), float(pos.z)),
            (float(euler.x), float(euler.y), float(euler.z)),
        )

    def flange_pose6_from_tcp_goal(
        self,
        tcp_pos: np.ndarray,
        tcp_quat: np.ndarray,
    ) -> Optional[List[float]]:
        if self._robot is None:
            return None
        quat = np.asarray(tcp_quat, dtype=float).reshape(4)
        pos = np.asarray(tcp_pos, dtype=float).reshape(3)
        resolved = self._robot.tcp_goal_base_to_flange_pose(
            float(pos[0]),
            float(pos[1]),
            float(pos[2]),
            float(quat[0]),
            float(quat[1]),
            float(quat[2]),
            float(quat[3]),
        )
        if resolved is None:
            return None
        flange_pos, eul = resolved
        return [
            float(flange_pos.x),
            float(flange_pos.y),
            float(flange_pos.z),
            float(eul.x),
            float(eul.y),
            float(eul.z),
        ]

    def tcp_flange_waypoints(
        self,
        tcp_positions: Sequence[np.ndarray],
        tcp_quat: np.ndarray,
    ) -> Optional[List[List[float]]]:
        waypoints: List[List[float]] = []
        for tcp_pos in tcp_positions:
            pose6 = self.flange_pose6_from_tcp_goal(tcp_pos, tcp_quat)
            if pose6 is None:
                return None
            waypoints.append(pose6)
        return waypoints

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
        *,
        speed: Optional[float] = None,
    ) -> bool:
        assert self._robot is not None
        vel = self._vel if speed is None else max(0.02, float(speed))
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
            speed=vel,
            accel=self._accel,
            block=True,
            ik_pos_tol_m=self._ik_tol,
        )

    def move_tcp_sequence(
        self,
        tcp_positions: Sequence[np.ndarray],
        tcp_quat: np.ndarray,
        *,
        speed: Optional[float] = None,
    ) -> bool:
        quat = np.asarray(tcp_quat, dtype=float).reshape(4)
        for pos in tcp_positions:
            p = np.asarray(pos, dtype=float).reshape(3)
            if not self.move_tcp(
                float(p[0]),
                float(p[1]),
                float(p[2]),
                float(quat[0]),
                float(quat[1]),
                float(quat[2]),
                float(quat[3]),
                speed=speed,
            ):
                return False
        return True

    def move_rt_cartesian_path(
        self,
        waypoints_pose6: List[Sequence[float]],
        *,
        duration_s: float = 0.0,
        speed_scale: float = 1.0,
        max_linear_velocity: float = 0.0,
        max_acceleration: float = 0.0,
        max_angular_velocity: float = 0.0,
        use_impedance: bool = False,
        stiffness: Optional[Sequence[float]] = None,
        timeout_s: Optional[float] = None,
    ) -> RtPathResult:
        assert self._robot is not None
        try:
            result = self._robot.move_rt_cartesian_path(
                waypoints_pose6,
                duration_s,
                speed_scale=speed_scale,
                max_linear_velocity=max_linear_velocity,
                max_acceleration=max_acceleration,
                max_angular_velocity=max_angular_velocity,
                use_impedance=use_impedance,
                stiffness=stiffness,
                timeout_s=timeout_s,
            )
        except Exception as exc:
            return RtPathResult(success=False, message=str(exc))
        return RtPathResult(
            success=bool(result.get("ok", False)),
            message=str(result.get("message", "") or ""),
            executed_steps=int(result.get("executed_steps", 0)),
            elapsed_s=float(result.get("elapsed_s", 0.0)),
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

    def move_to_joints(self, joints_rad: Sequence[float], speed: Optional[float] = None) -> bool:
        assert self._robot is not None
        vel = self._vel if speed is None else max(0.02, float(speed))
        ok = self._robot.move_to_joint_target(
            self._arm, list(map(float, joints_rad)), speed=vel, accel=self._accel, block=True
        )
        if not ok:
            self._error(f"MoveAbsJ failed: {self._robot.get_last_error()}")
        else:
            self.refresh_state()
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
