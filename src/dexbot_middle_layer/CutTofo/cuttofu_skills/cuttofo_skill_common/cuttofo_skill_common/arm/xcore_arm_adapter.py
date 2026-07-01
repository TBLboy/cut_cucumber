from __future__ import annotations

import logging
import time
from typing import List, Optional, Tuple

import numpy as np
import rclpy
from rclpy.node import Node
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as R

from dexbot_interfaces_low.srv import (
    ComputeIK,
    EnableArm,
    GetRobotState,
    MoveCartesian,
    MoveJointSequence,
    MoveJoints,
    MoveRtCartesianPath,
)
from cuttofo_skill_common.config.loader import get_arm_config, get_urdf_path
from cuttofo_skill_common.kinematics.offline_urdf_kinematics import OfflineURDFKinematics

logger = logging.getLogger(__name__)
_SAFETY_MARGIN_RAD = np.deg2rad(15.0)


def _wait_node_future(node: Node, future, timeout_sec: float) -> bool:
    """Wait for a service future without spin_until_future_complete.

    Action/callback threads must not call spin_until_future_complete on a
    MultiThreadedExecutor (deadlocks the second goal). The node's main spin()
    thread completes async service responses.
    """
    deadline = time.monotonic() + max(0.0, float(timeout_sec))
    while rclpy.ok() and time.monotonic() < deadline:
        if future.done():
            return True
        time.sleep(0.01)
    return bool(future.done())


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
        self._move_cartesian_cli = node.create_client(
            MoveCartesian, f"{base_ns}/robot/move_cartesian"
        )
        self._enable_arm_cli = node.create_client(EnableArm, f"{base_ns}/robot/enable_arm")
        self._compute_ik_cli = node.create_client(ComputeIK, "/dexbot/motion/compute_ik")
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
        cart_ok = self._move_cartesian_cli.wait_for_service(timeout_sec=timeout)
        enable_ok = self._enable_arm_cli.wait_for_service(timeout_sec=timeout)
        ik_ok = self._compute_ik_cli.wait_for_service(timeout_sec=timeout)
        self._move_joint_sequence_available = bool(seq_ok)
        if not ik_ok:
            self._node.get_logger().warn(
                "ComputeIK service unavailable; online IK will be disabled"
            )
        if not state_ok or not joints_ok or not rt_ok or not cart_ok or not enable_ok:
            self._node.get_logger().error(
                "xCore services unavailable: get_state=%s move_joints=%s "
                "move_joint_sequence=%s move_rt=%s move_cartesian=%s enable=%s",
                state_ok,
                joints_ok,
                seq_ok,
                rt_ok,
                cart_ok,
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
        if not _wait_node_future(self._node, future, 5.0):
            self._node.get_logger().error(
                f"enable_arm({enable}) timed out on {self._enable_arm_cli.srv_name}"
            )
            return False
        resp = future.result()
        if resp is None or not resp.success:
            detail = getattr(resp, "message", "") if resp is not None else "no response"
            self._node.get_logger().error(
                f"enable_arm({enable}) failed on {self._enable_arm_cli.srv_name}: {detail}"
            )
            return False
        return True

    def _call_get_state(self):
        req = GetRobotState.Request()
        future = self._get_state_cli.call_async(req)
        if not _wait_node_future(self._node, future, 2.0):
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

    def get_tcp_pose(self) -> Tuple[Optional[np.ndarray], Optional[np.ndarray]]:
        """TCP position (m) and quaternion xyzw in base frame (translational tcp_offset only)."""
        flange_pos, eul = self.get_flange_pose()
        if flange_pos is None or eul is None:
            return None, None
        fx, fy, fz = flange_pos
        rot = R.from_euler("xyz", eul)
        tcp_pos = np.array([fx, fy, fz], dtype=float) + rot.apply(self._tcp_offset)
        return tcp_pos, rot.as_quat().astype(float)

    def flange_pose6_from_tcp_goal(
        self,
        tcp_pos: np.ndarray,
        tcp_quat: np.ndarray,
    ) -> Optional[list[float]]:
        """Map a base-frame TCP goal (fixed orientation) to flange xyz + euler for RT/MoveJ."""
        try:
            rot = R.from_quat(np.asarray(tcp_quat, dtype=float).reshape(4))
            flange_pos = np.asarray(tcp_pos, dtype=float).reshape(3) - rot.apply(self._tcp_offset)
            eul = rot.as_euler("xyz")
            return [
                float(flange_pos[0]),
                float(flange_pos[1]),
                float(flange_pos[2]),
                float(eul[0]),
                float(eul[1]),
                float(eul[2]),
            ]
        except (ValueError, TypeError):
            return None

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
        if not _wait_node_future(self._node, future, 60.0):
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
        if not _wait_node_future(self._node, future, timeout_s):
            return None
        return future.result()

    def move_cartesian(
        self,
        target_pose,
        *,
        speed: float = 0.2,
        use_orientation: bool = True,
        label: str = "cucumber_hold",
        timeout_s: float = 120.0,
        target_is_flange: bool = False,
    ) -> bool:
        if not self._connected:
            return False
        req = MoveCartesian.Request()
        req.target_pose = target_pose
        req.speed = float(speed)
        req.use_orientation = bool(use_orientation)
        move_label = str(label)
        if target_is_flange and not move_label.startswith("FLANGE::"):
            move_label = f"FLANGE::{move_label}"
        req.label = move_label
        req.z_floor = 0.0
        req.skip_validation = False
        future = self._move_cartesian_cli.call_async(req)
        if not _wait_node_future(self._node, future, timeout_s):
            return False
        resp = future.result()
        return resp is not None and resp.success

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

    def compute_ik(
        self,
        target_pos: np.ndarray,
        target_R: np.ndarray,
        seed_joints: np.ndarray,
        pos_tolerance: float = 0.005,
        ori_tolerance: float = 0.003,
        timeout_s: float = 10.0,
    ) -> Tuple[bool, Optional[np.ndarray]]:
        """Solve IK via the controller's ComputeIK service (hardware-calibrated FK).

        Args:
            target_pos: Flange position (3,) in base frame.
            target_R: 3x3 rotation matrix for flange orientation.
            seed_joints: Seed joint angles (7,) in radians.
            pos_tolerance: Position tolerance in meters.
            ori_tolerance: Orientation tolerance in radians.
            timeout_s: Service call timeout.

        Returns:
            (success, joints) — joints is (7,) ndarray on success, None on failure.
        """
        if not self._connected:
            return False, None
        if not self._compute_ik_cli.service_is_ready():
            self._node.get_logger().error("compute_ik service not ready")
            return False, None

        req = ComputeIK.Request()
        # Build target_pose (geometry_msgs/Pose): position + quaternion xyzw
        req.target_pose.position.x = float(target_pos[0])
        req.target_pose.position.y = float(target_pos[1])
        req.target_pose.position.z = float(target_pos[2])
        quat = R.from_matrix(target_R).as_quat()  # xyzw
        req.target_pose.orientation.x = float(quat[0])
        req.target_pose.orientation.y = float(quat[1])
        req.target_pose.orientation.z = float(quat[2])
        req.target_pose.orientation.w = float(quat[3])
        req.seed_state = list(map(float, seed_joints))
        req.position_tolerance = float(pos_tolerance)
        req.orientation_tolerance = float(ori_tolerance)

        future = self._compute_ik_cli.call_async(req)
        if not _wait_node_future(self._node, future, timeout_s):
            self._node.get_logger().error("compute_ik service call timed out")
            return False, None

        resp = future.result()
        if resp is None or not resp.success or len(resp.joint_positions) == 0:
            detail = getattr(resp, "message", "") if resp is not None else "no response"
            self._node.get_logger().warn(f"compute_ik failed: {detail}")
            return False, None

        return True, np.array(resp.joint_positions)
