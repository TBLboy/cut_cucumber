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
_NRT_MAX_STALLS = 3
_TCP_VERIFY_SLACK_M = 2.5e-4
_TRANSIT_AXIS_ARRIVAL_M = 0.04
_TRANSIT_IK_RETRY_MAX_M = 0.055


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
        hand_o6_torque: float = 100.0,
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
        self._hand_o6_torque = float(hand_o6_torque)
        self._lock = threading.Lock()
        self._robot: Optional[XCoreLbotRobot] = None
        self._o6_hand = None
        self._tcp_quat_lock: Optional[np.ndarray] = None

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
        self._tcp_quat_lock = None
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

    def set_tcp_orientation_lock(self, quat: np.ndarray | None) -> None:
        """Lock TCP orientation for subsequent move_position_only / NRT (None = use live TCP)."""
        if quat is None:
            self._tcp_quat_lock = None
            return
        self._tcp_quat_lock = np.asarray(quat, dtype=float).reshape(4)

    def tcp_quat_from_joints(self, joints_rad: Sequence[float]) -> Optional[np.ndarray]:
        """FK TCP orientation (xyzw) for a joint vector — e.g. 左臂初始点2."""
        if self._robot is None:
            return None
        fk = self._robot.compute_forward_kinematics(self._arm, list(map(float, joints_rad)))
        if fk is None:
            return None
        pos, euler = fk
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
        return R.from_euler(
            "xyz", [float(euler.x), float(euler.y), float(euler.z)]
        ).as_quat().astype(np.float64)

    def _locked_tcp_quat(self) -> Optional[np.ndarray]:
        if self._tcp_quat_lock is not None:
            return np.asarray(self._tcp_quat_lock, dtype=float).reshape(4)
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

    def move_tcp_transit(
        self,
        x: float,
        y: float,
        z: float,
        *,
        speed: Optional[float] = None,
        quat: np.ndarray | None = None,
        require_progress: bool = True,
    ) -> bool:
        """Transit MoveJ (no forced IK). Fails if TCP does not advance toward goal."""
        if self._robot is None:
            return False
        vel = self._vel if speed is None else max(0.02, float(speed))
        dist_before = self._tcp_dist_to_goal(x, y, z)
        if quat is not None:
            q = np.asarray(quat, dtype=float).reshape(4)
        else:
            q = self._locked_tcp_quat()
        if q is None:
            self._error("no TCP orientation for transit")
            return False
        self._info(
            f"MoveJ transit TCP ({x:.3f},{y:.3f},{z:.3f}) err≈{(dist_before or 0)*1000:.0f}mm"
        )
        ok = move_tcp_fixed_orientation(
            self._robot,
            self._arm,
            float(x),
            float(y),
            float(z),
            float(q[0]),
            float(q[1]),
            float(q[2]),
            float(q[3]),
            speed=vel,
            accel=self._accel,
            block=True,
            ik_pos_tol_m=self._ik_tol,
            verify_movej=False,
        )
        if not ok:
            self._error(
                f"MoveJ transit failed at ({x:.3f},{y:.3f},{z:.3f}): "
                f"{self._robot.get_last_error()}"
            )
            return False
        self.refresh_state()
        dist_after = self._tcp_dist_to_goal(x, y, z)
        if dist_before is None or dist_after is None:
            return True
        self._info(
            f"transit TCP err {dist_before*1000:.0f}→{dist_after*1000:.0f}mm"
        )
        if dist_after <= self._ik_tol + _TCP_VERIFY_SLACK_M:
            return True
        if require_progress and dist_after >= dist_before - _NRT_MIN_PROGRESS_M:
            if dist_after <= _TRANSIT_IK_RETRY_MAX_M:
                self._info(
                    f"transit near goal ({dist_after*1000:.0f}mm), retry with IK"
                )
                if self._move_tcp_ik_finish(
                    x, y, z, q, speed=vel, dist_before_m=dist_after
                ):
                    return True
            self._error(
                f"transit stall (no progress toward goal): "
                f"{dist_before*1000:.0f}→{dist_after*1000:.0f}mm"
            )
            return False
        return True

    def _move_tcp_ik_finish(
        self,
        x: float,
        y: float,
        z: float,
        quat: np.ndarray,
        *,
        speed: float,
        dist_before_m: float,
    ) -> bool:
        """MoveJ+IK 补完最后一段（仅用于 transit 临近目标且 MoveJ 卡住时）。"""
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
            speed=speed,
            accel=self._accel,
            block=True,
            ik_pos_tol_m=self._ik_tol,
            verify_movej=True,
        )
        if not ok:
            return False
        self.refresh_state()
        dist_after = self._tcp_dist_to_goal(x, y, z)
        if dist_after is None:
            return True
        self._info(
            f"IK finish TCP err {dist_before_m*1000:.0f}→{dist_after*1000:.0f}mm"
        )
        return bool(
            dist_after <= max(self._ik_tol, _TRANSIT_AXIS_ARRIVAL_M) + _TCP_VERIFY_SLACK_M
            or dist_after < dist_before_m - _NRT_MIN_PROGRESS_M
        )

    def _move_tcp_transit(
        self,
        x: float,
        y: float,
        z: float,
        *,
        speed: Optional[float] = None,
        require_progress: bool = True,
    ) -> bool:
        return self.move_tcp_transit(
            x, y, z, speed=speed, require_progress=require_progress
        )

    def _move_tcp_goal_locked_ori(
        self,
        x: float,
        y: float,
        z: float,
        *,
        speed: Optional[float] = None,
    ) -> bool:
        """Strict: MoveJ→TCP 验证→calcIk+MoveAbsJ（verify_movej=True）。"""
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
        """Subdivided MoveJ toward a base-frame TCP goal (fixed current TCP orientation).

        Each segment is planned from the **current** TCP toward the goal (not a fixed
        start→goal line), so undershoot from MoveJ does not skew later waypoints.
        """
        target = np.array([float(x), float(y), float(z)], dtype=float)
        step = max(0.03, float(max_step_m))
        max_iters = max(2, int(math.ceil(12.0 / step)))  # guard ~12 m total travel

        tcp_pos, _ = self.read_tcp_pose()
        if tcp_pos is None:
            self._error("move_position_only: no current TCP pose")
            return False
        dist0 = float(np.linalg.norm(target - np.asarray(tcp_pos, dtype=float)))
        if dist0 > step:
            self._info(
                f"NRT subdivide {dist0*1000:.0f}mm toward goal "
                f"(~{step*1000:.0f}mm/step, greedy from current TCP)"
            )

        stalls = 0
        for _ in range(max_iters):
            tcp_pos, _ = self.read_tcp_pose()
            if tcp_pos is None:
                self._error("move_position_only: lost TCP pose")
                return False
            start = np.asarray(tcp_pos, dtype=float)
            delta = target - start
            dist = float(np.linalg.norm(delta))
            if dist <= self._ik_tol + _TCP_VERIFY_SLACK_M:
                return True
            if dist <= step:
                ok = self._move_tcp_transit(
                    float(target[0]), float(target[1]), float(target[2]), speed=speed
                )
            else:
                frac = min(1.0, step / dist)
                mid = start + delta * frac
                ok = self._move_tcp_transit(
                    float(mid[0]), float(mid[1]), float(mid[2]), speed=speed
                )
            if ok:
                stalls = 0
            else:
                stalls += 1
                if stalls >= _NRT_MAX_STALLS:
                    return False
        self._error("move_position_only: exceeded max NRT iterations")
        return False

    def move_position_only_single_axis(
        self,
        axis: str,
        target_value: float,
        *,
        speed: Optional[float] = None,
        max_step_m: float = _NRT_MAX_STEP_M,
        pin_other_axes_to_start: bool = False,
    ) -> bool:
        """Move primarily along one base-frame axis.

        By default the non-drive axes follow **current** TCP each segment (helps long X moves).
        With ``pin_other_axes_to_start=True``, X/Z stay at the pose where the move began
        (use for base-frame -Y retract so MoveJ does not wander in X/Z).
        """
        axis_key = str(axis).strip().lower()
        axis_idx = {"x": 0, "y": 1, "z": 2}.get(axis_key)
        if axis_idx is None:
            self._error(f"move_position_only_single_axis: bad axis {axis!r}")
            return False

        tcp_pos, _ = self.read_tcp_pose()
        if tcp_pos is None:
            self._error("move_position_only_single_axis: no current TCP pose")
            return False
        start0 = np.asarray(tcp_pos, dtype=float).reshape(3)
        target_axis = float(target_value)
        axis_tol = max(self._ik_tol, _TRANSIT_AXIS_ARRIVAL_M)
        if float(abs(start0[axis_idx] - target_axis)) < _NRT_MIN_PROGRESS_M:
            return True

        other_mode = "pinned at start" if pin_other_axes_to_start else "follow current TCP"
        self._info(
            f"NRT single-axis {axis_key.upper()}: "
            f"{start0[axis_idx]:.4f} → {target_axis:.4f} m "
            f"(~{max(0.03, float(max_step_m))*1000:.0f}mm/step, {other_mode})"
        )
        step = max(0.03, float(max_step_m))
        axis_span = float(abs(target_axis - start0[axis_idx]))
        max_iters = max(2, min(40, int(math.ceil(axis_span / step)) + 4))
        stalls = 0
        for _ in range(max_iters):
            tcp_pos, _ = self.read_tcp_pose()
            if tcp_pos is None:
                self._error("move_position_only_single_axis: lost TCP pose")
                return False
            cur = np.asarray(tcp_pos, dtype=float).reshape(3)
            cur_axis = float(cur[axis_idx])
            if float(abs(cur_axis - target_axis)) <= axis_tol:
                return True
            remaining = target_axis - cur_axis
            step_axis = math.copysign(min(step, abs(remaining)), remaining)
            mid = cur.copy()
            if pin_other_axes_to_start:
                for j in range(3):
                    if j != axis_idx:
                        mid[j] = float(start0[j])
            mid[axis_idx] = cur_axis + step_axis
            if abs(remaining) <= step:
                mid[axis_idx] = target_axis
            if self.move_tcp_transit(
                float(mid[0]), float(mid[1]), float(mid[2]), speed=speed
            ):
                stalls = 0
            else:
                stalls += 1
            if stalls >= _NRT_MAX_STALLS:
                if float(abs(cur_axis - target_axis)) <= axis_tol:
                    self._info(
                        f"single-axis {axis_key.upper()} within {axis_tol*1000:.0f}mm "
                        f"tol at {cur_axis:.4f}"
                    )
                    return True
                self._error(
                    f"single-axis {axis_key.upper()} stalled at "
                    f"{cur_axis:.4f} (goal {target_axis:.4f})"
                )
                return False
        self._error("move_position_only_single_axis: exceeded max iterations")
        return False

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

    def tcp_goal_error_m(self, wx: float, wy: float, wz: float) -> Optional[float]:
        """Euclidean TCP position error to goal (m), or None if pose unreadable."""
        if self._robot is None:
            return None
        self.refresh_state()
        return tcp_position_error_m(
            self._robot, self._arm, float(wx), float(wy), float(wz)
        )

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

    def _tcp_quat_from_flange_quat(
        self, flange_quat_xyzw: Sequence[float]
    ) -> Optional[np.ndarray]:
        """TCP base orientation (xyzw) implied by a taught flange orientation."""
        if self._robot is None:
            return None
        q = np.asarray(flange_quat_xyzw, dtype=float).reshape(4)
        eul = R.from_quat(q).as_euler("xyz")
        flange_pos, _ = self.get_flange_pose()
        if flange_pos is None:
            fx, fy, fz = 0.0, 0.0, 0.0
        else:
            fx, fy, fz = flange_pos
        tcp_pe = self._robot.flange_pose_to_tcp_base_pose(
            float(fx),
            float(fy),
            float(fz),
            float(eul[0]),
            float(eul[1]),
            float(eul[2]),
        )
        if tcp_pe is None:
            return None
        _, tcp_eul = tcp_pe
        return (
            R.from_euler(
                "xyz",
                [float(tcp_eul.x), float(tcp_eul.y), float(tcp_eul.z)],
            )
            .as_quat()
            .astype(np.float64)
        )

    def precheck_tcp_fixed_orientation(
        self,
        wx: float,
        wy: float,
        wz: float,
        orientation_quat_xyzw: Sequence[float],
        *,
        label: str = "",
    ) -> Tuple[bool, str]:
        """IK-only check: TCP goal with pour orientation from taught flange quat."""
        tag = str(label or "precheck").strip()
        if self._robot is None:
            return False, f"{tag}: robot not connected"

        tcp_quat = self._tcp_quat_from_flange_quat(orientation_quat_xyzw)
        if tcp_quat is None:
            return False, f"{tag}: flange→TCP orientation failed"

        resolved = self._robot.tcp_goal_base_to_flange_pose(
            float(wx),
            float(wy),
            float(wz),
            float(tcp_quat[0]),
            float(tcp_quat[1]),
            float(tcp_quat[2]),
            float(tcp_quat[3]),
        )
        if resolved is None:
            return False, f"{tag}: tcp_goal_base_to_flange_pose failed"

        pos, eul = resolved
        js = self.get_joints(force_fresh=False)
        if js is not None and len(js) >= 7:
            initial = list(map(float, js[:7]))
        else:
            initial = list(map(float, self._q_home))
        q_tgt = self._robot.compute_inverse_kinematics(
            self._arm, pos, eul, initial_joints=initial
        )
        if q_tgt is None or len(q_tgt) < 7:
            err = self.last_error or "compute_inverse_kinematics failed"
            return False, f"{tag}: IK failed ({err})"

        fk = self._robot.compute_forward_kinematics(
            self._arm, list(map(float, q_tgt[:7]))
        )
        if fk is None:
            return False, f"{tag}: FK verify failed"
        fk_pos, fk_eul = fk
        tcp_pe = self._robot.flange_pose_to_tcp_base_pose(
            float(fk_pos.x),
            float(fk_pos.y),
            float(fk_pos.z),
            float(fk_eul.x),
            float(fk_eul.y),
            float(fk_eul.z),
        )
        if tcp_pe is None:
            return False, f"{tag}: FK→TCP verify failed"
        tcp_pos, _ = tcp_pe
        err = float(
            np.linalg.norm(
                np.array(
                    [
                        float(tcp_pos.x) - wx,
                        float(tcp_pos.y) - wy,
                        float(tcp_pos.z) - wz,
                    ]
                )
            )
        )
        if err > self._ik_tol:
            return (
                False,
                f"{tag}: TCP err {err * 1000:.1f}mm > tol {self._ik_tol * 1000:.1f}mm",
            )
        return True, f"{tag}: OK (TCP err {err * 1000:.1f}mm)"

    def move_to_approach_with_orientation(
        self,
        wx: float,
        wy: float,
        wz: float,
        orientation_quat_xyzw: Sequence[float],
        *,
        speed: Optional[float] = None,
    ) -> bool:
        """Move to TCP pour goal with fixed orientation from taught flange quat."""
        tcp_quat = self._tcp_quat_from_flange_quat(orientation_quat_xyzw)
        if tcp_quat is None:
            self._error("move_to_approach: flange→TCP orientation failed")
            return False
        self._info(
            f"Approach pour TCP ({wx:.3f},{wy:.3f},{wz:.3f}) "
            "with taught flange orientation"
        )
        self.set_tcp_orientation_lock(tcp_quat)
        try:
            return self._move_tcp_goal_locked_ori(
                float(wx), float(wy), float(wz), speed=speed
            )
        finally:
            self.set_tcp_orientation_lock(None)

    def run_sequence(
        self,
        spec: dict,
        *,
        cancel_check: Callable[[], bool] | None = None,
        speed: Optional[float] = None,
        step_callback: Callable[[str, float, float, float, float | None], None] | None = None,
    ) -> bool:
        assert self._robot is not None
        vel = self._vel if speed is None else max(0.02, float(speed))
        return run_follow_sequence(
            self._robot,
            self._arm,
            spec,
            speed=vel,
            accel=self._accel,
            block=True,
            ik_pos_tol_m=self._ik_tol,
            cancel_check=cancel_check,
            step_callback=step_callback,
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

    def set_o6_pose(self, degrees_csv: str, torque: float | None = None) -> bool:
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
        target_torque = self._hand_o6_torque if torque is None else float(torque)
        with self._lock:
            if not self._ensure_o6():
                return False
            try:
                if hasattr(self._o6_hand, "torque"):
                    self._o6_hand.torque.set_torques([target_torque] * 6)
                self._o6_hand.angle.set_angles(vals)
                if self._hand_o6_settle > 0.0:
                    time.sleep(self._hand_o6_settle)
                return True
            except Exception as exc:
                self._error(f"O6 grasp command failed: {exc}")
                return False

    def close_o6(self, degrees_csv: str) -> bool:
        return self.set_o6_pose(degrees_csv)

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

    def send_hand_grasp_command(self, joints: List[int]) -> bool:
        """
        Send grasp command to left hand (灵巧手).
        
        Args:
            joints: List of 6 joint angles [j0, j1, j2, j3, j4, j5]
                   Example: [0, 57, 100, 100, 100, 100]
        
        Returns:
            True if command sent successfully, False otherwise
        """
        if self._hand_o6 is None:
            self._error("O6 hand not initialized")
            return False
        
        try:
            if len(joints) != 6:
                self._error(f"Expected 6 joint angles, got {len(joints)}")
                return False
            
            # Convert to list of floats
            angles = [float(j) for j in joints]
            
            self._info(f"Sending hand grasp command: {angles}")
            
            # Set torques to maximum for grasping
            target_torque = 100.0
            if hasattr(self._o6_hand, "torque"):
                self._o6_hand.torque.set_torques([target_torque] * 6)
            
            # Send angle command
            self._o6_hand.angle.set_angles(angles)
            
            # Wait for hand to settle
            if self._hand_o6_settle > 0.0:
                time.sleep(self._hand_o6_settle)
            
            self._info(f"Hand grasp command completed: {angles}")
            return True
            
        except Exception as exc:
            self._error(f"Failed to send hand grasp command: {exc}")
            return False
