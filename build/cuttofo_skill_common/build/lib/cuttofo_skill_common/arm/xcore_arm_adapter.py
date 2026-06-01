from __future__ import annotations

import logging
import time
from typing import List, Optional, Tuple

import numpy as np
import rclpy
from rclpy.node import Node
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as R

from dexbot_interfaces_low.srv import EnableArm, GetRobotState, MoveJointSequence, MoveJoints, MoveRtCartesianPath
from cuttofo_skill_common.config.loader import get_arm_config, get_urdf_path
from cuttofo_skill_common.kinematics.offline_urdf_kinematics import OfflineURDFKinematics

logger = logging.getLogger(__name__)
_SAFETY_MARGIN_RAD = np.deg2rad(15.0)


class XcoreArmAdapter:
    def __init__(self, node: Node, namespace: str = "/arm_r", arm_side: str = "right"):
        self._node = node
        base_ns = namespace.rstrip("/")
        arm_cfg = get_arm_config(arm_side)
        self._arm_side = arm_cfg["side"]
        self._urdf_path = get_urdf_path(arm_cfg)
        self._joint_names = list(arm_cfg["urdf"]["joint_names"])
        self._base_link = arm_cfg["urdf"]["base_link"]
        self._tip_link = arm_cfg["urdf"]["tip_link"]
        self._q_home = np.deg2rad(arm_cfg["q_home_deg"])
        self._tcp_offset = np.array(arm_cfg.get("tcp_offset", [0.0, 0.0, 0.0]), dtype=float)

        self._get_state_cli = node.create_client(GetRobotState, f"{base_ns}/robot/get_state")
        self._move_joints_cli = node.create_client(MoveJoints, f"{base_ns}/robot/move_joints")
        self._move_joint_sequence_cli = node.create_client(
            MoveJointSequence, f"{base_ns}/robot/move_joint_sequence"
        )
        self._move_rt_cartesian_path_cli = node.create_client(
            MoveRtCartesianPath, f"{base_ns}/robot/move_rt_cartesian_path"
        )
        self._enable_arm_cli = node.create_client(EnableArm, f"{base_ns}/robot/enable_arm")
        self._kin: Optional[OfflineURDFKinematics] = None
        self._connected = False
        self._move_joint_sequence_available = False

    def connect(self, timeout: float = 10.0) -> bool:
        if self._connected:
            return True
        state_ok = self._get_state_cli.wait_for_service(timeout_sec=timeout)
        joints_ok = self._move_joints_cli.wait_for_service(timeout_sec=timeout)
        seq_ok = self._move_joint_sequence_cli.wait_for_service(timeout_sec=timeout)
        rt_ok = self._move_rt_cartesian_path_cli.wait_for_service(timeout_sec=timeout)
        enable_ok = self._enable_arm_cli.wait_for_service(timeout_sec=timeout)
        self._move_joint_sequence_available = bool(seq_ok)
        if not state_ok or not joints_ok or not rt_ok or not enable_ok:
            self._node.get_logger().error(
                "xCore services unavailable: get_state=%s move_joints=%s "
                "move_joint_sequence=%s move_rt=%s enable=%s",
                state_ok,
                joints_ok,
                seq_ok,
                rt_ok,
                enable_ok,
            )
            return False
        self._kin = OfflineURDFKinematics(
            urdf_path=self._urdf_path,
            active_joint_names=self._joint_names,
            base_link=self._base_link,
            tip_link=self._tip_link,
        )
        self._connected = True
        return True

    @property
    def connected(self) -> bool:
        return self._connected

    def enable_arm(self, enable: bool = True) -> bool:
        if not self._connected:
            return False
        req = EnableArm.Request()
        req.enable = enable
        future = self._enable_arm_cli.call_async(req)
        rclpy.spin_until_future_complete(self._node, future, timeout_sec=5.0)
        if not future.done():
            return False
        resp = future.result()
        return resp is not None and resp.success

    def _call_get_state(self):
        req = GetRobotState.Request()
        future = self._get_state_cli.call_async(req)
        rclpy.spin_until_future_complete(self._node, future, timeout_sec=2.0)
        if not future.done():
            return None
        resp = future.result()
        if resp is None or not resp.success:
            return None
        return resp

    def get_flange_pose(self):
        resp = self._call_get_state()
        if resp is None:
            return None, None
        p = resp.cartesian_pose.position
        q = resp.cartesian_pose.orientation
        quat = [float(q.x), float(q.y), float(q.z), float(q.w)]
        eul = tuple(float(v) for v in R.from_quat(quat).as_euler("xyz"))
        return (float(p.x), float(p.y), float(p.z)), eul

    def get_joints(self) -> Optional[np.ndarray]:
        resp = self._call_get_state()
        if resp is None:
            return None
        joints = list(resp.joint_positions)
        if len(joints) != 7:
            return None
        return np.array(joints)

    def compute_fk(self, joints: np.ndarray):
        if self._kin is None:
            return None
        T = self._kin.fk_matrix(joints)
        flange_pos = T[:3, 3]
        R_flange = T[:3, :3]
        tcp_pos = flange_pos + R_flange @ self._tcp_offset
        eul = tuple(float(v) for v in R.from_matrix(R_flange).as_euler("xyz"))
        return tuple(float(v) for v in tcp_pos), eul

    def move_to_joints(self, target_joints: np.ndarray, speed: float = 0.3, block: bool = True) -> bool:
        req = MoveJoints.Request()
        req.target_joints = list(map(float, target_joints))
        req.speed = float(speed)
        req.label = "tofu_skill_prepare"
        future = self._move_joints_cli.call_async(req)
        if not block:
            return True
        rclpy.spin_until_future_complete(self._node, future, timeout_sec=60.0)
        if not future.done():
            return False
        resp = future.result()
        return resp is not None and resp.success

    def move_rt_cartesian_path(
        self,
        waypoints,
        *,
        duration_s: float = 0.0,
        speed_scale: float = 1.0,
        max_linear_velocity: float = 0.05,
        max_acceleration: float = 0.35,
        max_angular_velocity: float = 0.5,
        use_impedance: bool = True,
        stiffness: Optional[list[float]] = None,
        timeout_s: float = 120.0,
    ):
        if not self._connected:
            return None
        req = MoveRtCartesianPath.Request()
        req.waypoints = list(waypoints)
        req.duration_s = float(duration_s)
        req.speed_scale = float(speed_scale)
        req.max_linear_velocity = float(max_linear_velocity)
        req.max_acceleration = float(max_acceleration)
        req.max_angular_velocity = float(max_angular_velocity)
        req.use_impedance = bool(use_impedance)
        req.stiffness = list(stiffness or []) if use_impedance else []
        future = self._move_rt_cartesian_path_cli.call_async(req)
        rclpy.spin_until_future_complete(self._node, future, timeout_sec=timeout_s)
        if not future.done():
            return None
        return future.result()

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
            max_error_deg = float(np.rad2deg(np.max(np.abs(current - target_joints))))
            if max_error_deg < tolerance_deg:
                return True, max_error_deg
            time.sleep(0.1)
        return False, max_error_deg
