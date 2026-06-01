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
from cuttofo_xcore.offline_urdf_kinematics import OfflineURDFKinematics
from cuttofo_xcore.config_loader import get_arm_config, get_urdf_path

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

        self._get_state_cli = node.create_client(
            GetRobotState, f"{base_ns}/robot/get_state"
        )
        self._move_joints_cli = node.create_client(
            MoveJoints, f"{base_ns}/robot/move_joints"
        )
        self._move_joint_sequence_cli = node.create_client(
            MoveJointSequence, f"{base_ns}/robot/move_joint_sequence"
        )
        self._move_rt_cartesian_path_cli = node.create_client(
            MoveRtCartesianPath, f"{base_ns}/robot/move_rt_cartesian_path"
        )
        self._enable_arm_cli = node.create_client(
            EnableArm, f"{base_ns}/robot/enable_arm"
        )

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
                "xCore core services not available: get_state=%s move_joints=%s move_joint_sequence=%s move_rt_cartesian_path=%s enable_arm=%s",
                state_ok,
                joints_ok,
                seq_ok,
                rt_ok,
                enable_ok,
            )
            return False
        if not seq_ok:
            self._node.get_logger().warning(
                "Optional xCore service /robot/move_joint_sequence not available; staged prepare will fall back to single-step move_to_joints"
            )
        self._kin = OfflineURDFKinematics(
            urdf_path=self._urdf_path,
            active_joint_names=self._joint_names,
            base_link=self._base_link,
            tip_link=self._tip_link,
        )
        self._connected = True
        self._node.get_logger().info("Connected to xCore services at %s" % self._node.get_name())
        return True

    def disconnect(self):
        self._connected = False
        self._move_joint_sequence_available = False
        logger.info("Disconnected from xCore services")

    @property
    def connected(self) -> bool:
        return self._connected

    @property
    def move_joint_sequence_available(self) -> bool:
        return self._move_joint_sequence_available

    def enable_arm(self, enable: bool = True) -> bool:
        if not self._connected:
            self._node.get_logger().error("Not connected to xCore services")
            return False
        try:
            req = EnableArm.Request()
            req.enable = enable
            future = self._enable_arm_cli.call_async(req)
            rclpy.spin_until_future_complete(self._node, future, timeout_sec=5.0)
            if not future.done():
                self._node.get_logger().error("EnableArm timed out after 5.0s")
                return False
            resp = future.result()
            if resp is None or not resp.success:
                self._node.get_logger().error(f"EnableArm failed: {resp.message if resp else 'no response'}")
                return False
            return True
        except Exception:
            self._node.get_logger().exception("Exception during enable_arm")
            return False

    def _call_get_state(self) -> Optional[GetRobotState.Response]:
        req = GetRobotState.Request()
        future = self._get_state_cli.call_async(req)
        rclpy.spin_until_future_complete(self._node, future, timeout_sec=2.0)
        if not future.done():
            self._node.get_logger().error("GetRobotState timed out after 2.0s")
            return None
        resp = future.result()
        if resp is None or not resp.success:
            self._node.get_logger().error("GetRobotState failed")
            return None
        return resp

    def get_pose(self) -> Optional[Tuple[Tuple[float, ...], Tuple[float, ...]]]:
        """Get current TCP pose (flange + tcp_offset) in base frame."""
        resp = self._call_get_state()
        if resp is None:
            return None
        p = resp.cartesian_pose.position
        flange_pos = np.array([float(p.x), float(p.y), float(p.z)])

        q = resp.cartesian_pose.orientation
        quat = [float(q.x), float(q.y), float(q.z), float(q.w)]
        R_flange = R.from_quat(quat).as_matrix()
        eul = tuple(float(v) for v in R.from_quat(quat).as_euler("xyz"))

        # Apply TCP offset: tcp_pos = flange_pos + R_flange @ tcp_offset
        tcp_pos = flange_pos + R_flange @ self._tcp_offset
        pos = tuple(float(v) for v in tcp_pos)

        return pos, eul

    def get_flange_pose(self) -> Optional[Tuple[Tuple[float, ...], Tuple[float, ...]]]:
        """Get current flange pose in base frame."""
        resp = self._call_get_state()
        if resp is None:
            return None
        p = resp.cartesian_pose.position
        flange_pos = (float(p.x), float(p.y), float(p.z))

        q = resp.cartesian_pose.orientation
        quat = [float(q.x), float(q.y), float(q.z), float(q.w)]
        eul = tuple(float(v) for v in R.from_quat(quat).as_euler("xyz"))
        return flange_pos, eul

    def get_joints(self) -> Optional[np.ndarray]:
        resp = self._call_get_state()
        if resp is None:
            return None
        joints = list(resp.joint_positions)
        if len(joints) != 7:
            self._node.get_logger().error(
                f"GetRobotState returned {len(joints)} joints, expected 7"
            )
            return None
        return np.array(joints)

    def compute_fk(
        self, joints: np.ndarray
    ) -> Optional[Tuple[Tuple[float, ...], Tuple[float, ...]]]:
        """Compute TCP pose from joint angles (flange FK + tcp_offset)."""
        if self._kin is None:
            logger.error("OfflineURDFKinematics not initialized")
            return None
        T = self._kin.fk_matrix(joints)
        flange_pos = T[:3, 3]
        R_flange = T[:3, :3]
        # Apply TCP offset
        tcp_pos = flange_pos + R_flange @ self._tcp_offset
        pos = tuple(float(v) for v in tcp_pos)
        eul = tuple(float(v) for v in R.from_matrix(R_flange).as_euler("xyz"))
        return pos, eul

    def solve_ik(
        self,
        target_pos: np.ndarray,
        target_eul: np.ndarray,
        seed_joints: Optional[np.ndarray] = None,
        num_retries: int = 20,
        timeout_s: float = 30.0,
    ) -> Optional[np.ndarray]:
        """Solve IK for a TCP target pose.

        Args:
            target_pos: Desired TCP position in base frame (not flange).
            target_eul: Desired orientation (xyz euler, same for TCP and flange).
            seed_joints: Initial seed for IK solver.
            num_retries: Number of random seeds to try.
            timeout_s: Maximum time for IK solving (seconds).

        Returns:
            Joint angles that place the TCP at target_pos with target orientation,
            or None if no solution found.
        """
        if self._kin is None:
            logger.error("OfflineURDFKinematics not initialized")
            return None

        target_pos = np.asarray(target_pos, dtype=float)
        target_eul = np.asarray(target_eul, dtype=float)
        target_R = R.from_euler("xyz", target_eul).as_matrix()

        # Convert TCP target to flange target:
        # tcp_pos = flange_pos + R_flange @ tcp_offset
        # => flange_pos = tcp_pos - R_target @ tcp_offset
        flange_target_pos = target_pos - target_R @ self._tcp_offset

        lower, upper = self._kin.joint_bounds()
        lower_safe = lower + _SAFETY_MARGIN_RAD
        upper_safe = upper - _SAFETY_MARGIN_RAD
        joint_center = 0.5 * (lower_safe + upper_safe)
        half_range = 0.5 * (upper_safe - lower_safe)

        def _residual(q):
            T = self._kin.fk_matrix(q)
            pos = T[:3, 3]
            R_now = T[:3, :3]
            pos_err = pos - flange_target_pos
            rot_err = R.from_matrix(target_R.T @ R_now).as_rotvec()
            center_err = (q - joint_center) / half_range
            return np.concatenate([
                100.0 * pos_err,
                10.0 * rot_err,
                0.005 * center_err,
            ])

        if seed_joints is None:
            seed_joints = self.get_joints()
        if seed_joints is None:
            seed_joints = self._q_home.copy()

        seeds: List[np.ndarray] = [
            np.clip(seed_joints, lower_safe, upper_safe),
            np.clip(self._q_home, lower_safe, upper_safe),
            joint_center.copy(),
        ]
        rng = np.random.default_rng()
        for _ in range(max(num_retries, 80)):
            seeds.append(rng.uniform(lower_safe, upper_safe))

        t_start = time.time()
        for q_seed in seeds:
            if time.time() - t_start > timeout_s:
                logger.error("IK timeout after %.1fs", timeout_s)
                return None

            result = least_squares(
                _residual,
                q_seed,
                bounds=(lower_safe, upper_safe),
                max_nfev=2000,
                xtol=1e-10,
                ftol=1e-10,
                gtol=1e-10,
            )
            if not result.success:
                continue

            q = result.x
            T = self._kin.fk_matrix(q)
            pos = T[:3, 3]
            rot_err = float(
                np.linalg.norm(R.from_matrix(target_R.T @ T[:3, :3]).as_rotvec())
            )
            pos_err = float(np.linalg.norm(pos - flange_target_pos))

            if pos_err < 1e-4 and rot_err < np.deg2rad(0.1):
                return q

        logger.error("IK failed after %d attempts", len(seeds))
        return None

    def move_to_joints(
        self,
        target_joints: np.ndarray,
        speed: float = 0.3,
        block: bool = True,
    ) -> bool:
        req = MoveJoints.Request()
        req.target_joints = list(map(float, target_joints))
        req.speed = float(speed)
        req.label = "prepare_pose"

        future = self._move_joints_cli.call_async(req)
        if not block:
            # Non-blocking: return True immediately (fire-and-forget)
            return True
        rclpy.spin_until_future_complete(self._node, future, timeout_sec=60.0)
        if not future.done():
            self._node.get_logger().error("MoveJoints timed out after 60.0s")
            return False
        resp = future.result()
        if resp is None or not resp.success:
            self._node.get_logger().error(
                f"MoveJoints failed: {resp.message if resp else 'no response'}"
            )
            return False
        return True

    def move_joint_sequence(
        self,
        target_joints_sequence: list,
        speed: float = 0.3,
        zone_mm: int = 0,
        label: str = "prepare_pose",
    ) -> bool:
        if not self._move_joint_sequence_available:
            logger.warning("MoveJointSequence service unavailable")
            return False
        req = MoveJointSequence.Request()
        flat = []
        for joints in target_joints_sequence:
            flat.extend(list(map(float, joints)))
        req.target_joints_flat = flat
        req.speed = float(speed)
        req.zone_mm = int(zone_mm)
        req.label = label

        future = self._move_joint_sequence_cli.call_async(req)
        rclpy.spin_until_future_complete(self._node, future, timeout_sec=60.0)
        if not future.done():
            self._node.get_logger().error("MoveJointSequence timed out after 60.0s")
            return False
        resp = future.result()
        if resp is None or not resp.success:
            self._node.get_logger().error(
                f"MoveJointSequence failed: {resp.message if resp else 'no response'}"
            )
            return False
        return True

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
    ) -> MoveRtCartesianPath.Response | None:
        if not self._connected:
            logger.error("Not connected to xCore services")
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
            self._node.get_logger().error(
                f"MoveRtCartesianPath timed out after {timeout_s:.1f}s"
            )
            return None
        resp = future.result()
        if resp is None:
            self._node.get_logger().error("MoveRtCartesianPath returned no response")
            return None
        if not resp.success:
            self._node.get_logger().error(f"MoveRtCartesianPath failed: {resp.message}")
        return resp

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
