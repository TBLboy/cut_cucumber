#!/usr/bin/env python3
"""
MuJoCo ↔ ROS2 bridge for AR5 dual arm simulation.

Provides xCore-compatible service servers so the cuttofu skill stack
can control the simulated left arm transparently.

Service servers (left arm):
    /arm_l/robot/get_state           → GetRobotState
    /arm_l/robot/move_joints         → MoveJoints
    /arm_l/robot/move_joint_sequence → MoveJointSequence
    /arm_l/robot/move_rt_cartesian_path → MoveRtCartesianPath
    /arm_l/robot/enable_arm          → EnableArm

Published topics:
    /joint_states   (sensor_msgs/JointState)
    /tofu_state     (cuttofo_lbot_interfaces/TofuState) — mock for testing

Usage:
    python3 mujoco_bridge_node.py
    # or via launch:
    ros2 launch cuttofo_skill_cucumber_hold mujoco_bridge.launch.py
"""

import os
import sys
import time
import threading
import math
from typing import Optional

import numpy as np
from scipy.spatial.transform import Rotation as R

import rclpy
from rclpy.node import Node
from rclpy.callback_groups import ReentrantCallbackGroup

import mujoco

from sensor_msgs.msg import JointState
from geometry_msgs.msg import Pose, Point, Quaternion, Vector3
from std_msgs.msg import Header

from dexbot_interfaces_low.srv import (
    EnableArm, GetRobotState, MoveJoints, MoveJointSequence, MoveRtCartesianPath,
)
from cuttofo_lbot_interfaces.msg import TofuState

# ── Paths ──────────────────────────────────────────────────────────────────
HERE = os.path.dirname(os.path.abspath(__file__))
URDF_PATH = os.path.join(HERE, "AR5_dual_W4C1C1.urdf")

# Joint names (must match URDF)
LEFT_JOINT_NAMES = [
    "AR5-5_07L-W4C1C1_joint_1", "AR5-5_07L-W4C1C1_joint_2",
    "AR5-5_07L-W4C1C1_joint_3", "AR5-5_07L-W4C1C1_joint_4",
    "AR5-5_07L-W4C1C1_joint_5", "AR5-5_07L-W4C1C1_joint_6",
    "AR5-5_07L-W4C1C1_joint_7",
]
RIGHT_JOINT_NAMES = [
    "AR5-5_07R-W4C1C1_joint_1", "AR5-5_07R-W4C1C1_joint_2",
    "AR5-5_07R-W4C1C1_joint_3", "AR5-5_07R-W4C1C1_joint_4",
    "AR5-5_07R-W4C1C1_joint_5", "AR5-5_07R-W4C1C1_joint_6",
    "AR5-5_07R-W4C1C1_joint_7",
]

LEFT_TIP_LINK = "AR5-5_07L-W4C1C1_link7"
RIGHT_TIP_LINK = "AR5-5_07R-W4C1C1_link7"

# Left arm base offset from world (right base) from URDF: xyz="0 0.55 0"
LEFT_BASE_OFFSET = np.array([0.0, 0.55, 0.0])

# ── IK solver ──────────────────────────────────────────────────────────────
class ArmIK:
    """Damped least-squares IK for a 7-DOF arm using MuJoCo Jacobians."""

    def __init__(self, model, data, joint_ids, body_id, tip_offset=np.zeros(3)):
        self._model = model
        self._data = data
        self._joint_ids = np.array(joint_ids, dtype=int)
        self._body_id = body_id
        self._tip_offset = tip_offset
        self._damping = 0.005
        self._max_iters = 500
        self._tolerance = 1e-3  # 1mm / ~0.06 deg

    def solve(self, target_pos, target_quat_xyzw, q0):
        """
        Solve IK: find joint angles that put the end-effector at target pose.

        Args:
            target_pos: [x, y, z] target position
            target_quat_xyzw: [x, y, z, w] target orientation
            q0: initial guess joint angles (7,)
        Returns:
            q_solution (7,) or None if failed
        """
        data = self._data
        model = self._model
        q = np.array(q0, dtype=float).copy()

        # Add small random perturbation to break potential singularities
        if np.max(np.abs(q)) < 0.001:
            q += np.random.uniform(-0.01, 0.01, size=7)

        # Target quaternion in wxyz order
        target_quat_wxyz = np.array([
            target_quat_xyzw[3], target_quat_xyzw[0],
            target_quat_xyzw[1], target_quat_xyzw[2]
        ])

        # Quaternion conjugate of target (inverse)
        target_neg = np.zeros(4)

        for iteration in range(self._max_iters):
            # Set joint positions
            for i, jid in enumerate(self._joint_ids):
                adr = model.jnt_qposadr[jid]
                data.qpos[adr] = q[i]

            # Forward kinematics
            mujoco.mj_forward(model, data)

            # Current end-effector pose
            body_pos = data.xpos[self._body_id].copy()
            body_mat = data.xmat[self._body_id].reshape(3, 3)
            ee_pos = body_pos + body_mat @ self._tip_offset

            # Position error
            pos_err = target_pos - ee_pos

            # Orientation error: compute q_err = q_des * q_cur^{-1},
            # then convert to angular velocity error
            ee_quat_wxyz = np.zeros(4)
            mujoco.mju_mat2Quat(ee_quat_wxyz, body_mat.ravel())

            # q_err = q_des * q_cur^{-1}
            q_cur_neg = np.zeros(4)
            mujoco.mju_negQuat(q_cur_neg, ee_quat_wxyz)
            q_err = np.zeros(4)
            mujoco.mju_mulQuat(q_err, target_quat_wxyz, q_cur_neg)

            # Convert to angular velocity error (mju_quat2Vel gives 2*log(q))
            err_orn = np.zeros(3)
            mujoco.mju_quat2Vel(err_orn, q_err, 1.0)

            error = np.concatenate([pos_err, err_orn])
            if np.linalg.norm(error) < self._tolerance:
                return q

            # Compute Jacobian (position + rotation)
            jacp = np.zeros((3, model.nv))
            jacr = np.zeros((3, model.nv))
            mujoco.mj_jacBody(model, data, jacp, jacr, self._body_id)
            # Extract arm joint columns and stack into 6x7
            jac_arm = np.zeros((6, 7))
            for j in range(7):
                dof_adr = model.jnt_dofadr[self._joint_ids[j]]
                jac_arm[:3, j] = jacp[:, dof_adr]
                jac_arm[3:, j] = jacr[:, dof_adr]

            # Damped least squares
            JT = jac_arm.T
            H = jac_arm @ JT + self._damping * np.eye(6)
            delta = JT @ np.linalg.solve(H, error)

            # Update with joint limit clamping
            q = q + delta
            for i, jid in enumerate(self._joint_ids):
                lo = model.jnt_range[jid, 0]
                hi = model.jnt_range[jid, 1]
                if lo < hi:
                    q[i] = max(lo, min(hi, q[i]))

        return None  # Failed to converge


# ── MuJoCo Bridge Node ─────────────────────────────────────────────────────
class MujocoBridgeNode(Node):
    def __init__(self):
        super().__init__("mujoco_bridge_node")

        # Load MuJoCo model with actuators
        self._model, self._data = self._build_model()

        # Joint ID maps
        self._left_joint_ids = self._get_joint_ids(LEFT_JOINT_NAMES)
        self._right_joint_ids = self._get_joint_ids(RIGHT_JOINT_NAMES)

        # Actuator map (joint name → actuator index)
        self._act_map = {}
        for a in range(self._model.nu):
            addr = self._model.name_actuatoradr[a]
            aname = self._model.names[addr:].decode("utf-8").split("\x00")[0]
            jname = aname.replace("_act", "")
            self._act_map[jname] = a

        # Body IDs for IK
        self._left_tip_id = mujoco.mj_name2id(self._model, mujoco.mjtObj.mjOBJ_BODY, LEFT_TIP_LINK)
        self._right_tip_id = mujoco.mj_name2id(self._model, mujoco.mjtObj.mjOBJ_BODY, RIGHT_TIP_LINK)

        # IK solvers
        self._left_ik = ArmIK(
            self._model, self._data, self._left_joint_ids,
            self._left_tip_id, tip_offset=np.array([0.0, 0.0, 0.097])
        )

        # State
        self._arm_enabled = True
        self._trajectory: Optional[np.ndarray] = None  # (N, 7) joint waypoints
        self._traj_index = 0
        self._traj_lock = threading.Lock()

        # Current targets for position servos
        self._targets = np.zeros(14)

        # Simulation timing
        self._sim_dt = 0.002
        self._model.opt.timestep = self._sim_dt
        self._model.opt.gravity[:] = [0, 0, -9.81]
        self._step_count = 0

        # Callback group for services (reentrant so blocking calls don't stall
        # the simulation timer)
        self._cb_group = ReentrantCallbackGroup()

        # ── Service servers (left arm) ──
        ns = "/arm_l/robot"
        self._srv_get_state = self.create_service(
            GetRobotState, f"{ns}/get_state", self._cb_get_state,
            callback_group=self._cb_group,
        )
        self._srv_move_joints = self.create_service(
            MoveJoints, f"{ns}/move_joints", self._cb_move_joints,
            callback_group=self._cb_group,
        )
        self._srv_move_joint_seq = self.create_service(
            MoveJointSequence, f"{ns}/move_joint_sequence", self._cb_move_joint_sequence,
            callback_group=self._cb_group,
        )
        self._srv_move_rt = self.create_service(
            MoveRtCartesianPath, f"{ns}/move_rt_cartesian_path", self._cb_move_rt,
            callback_group=self._cb_group,
        )
        self._srv_enable = self.create_service(
            EnableArm, f"{ns}/enable_arm", self._cb_enable_arm,
            callback_group=self._cb_group,
        )

        # ── Publishers ──
        self._joint_state_pub = self.create_publisher(JointState, "/joint_states", 10)
        self._tofu_state_pub = self.create_publisher(TofuState, "/tofu_state", 10)

        # ── Timers ──
        self._sim_timer = self.create_timer(self._sim_dt, self._sim_step)
        self._pub_timer = self.create_timer(0.02, self._publish_state)  # 50 Hz
        self._tofu_timer = self.create_timer(0.1, self._publish_tofu_state)  # 10 Hz

        # Initialize targets from current state
        self._init_targets()

        self.get_logger().info(
            f"MujocoBridge ready: {self._model.nbody} bodies, "
            f"{self._model.njnt} joints, {self._model.nu} actuators"
        )

    # ── Model construction ──────────────────────────────────────────────
    def _build_model(self):
        with open(URDF_PATH, "r") as f:
            urdf_str = f.read()

        spec = mujoco.MjSpec.from_string(urdf_str)
        kp = 500.0
        for j in spec.joints:
            if j.type == mujoco.mjtJoint.mjJNT_HINGE:
                spec.add_actuator(
                    name=j.name + "_act",
                    target=j.name,
                    trntype=mujoco.mjtTrn.mjTRN_JOINT,
                    gear=[1, 0, 0, 0, 0, 0],
                    gaintype=mujoco.mjtGain.mjGAIN_AFFINE,
                    gainprm=[kp, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                    biastype=mujoco.mjtBias.mjBIAS_AFFINE,
                    biasprm=[0, -kp, 0, 0, 0, 0, 0, 0, 0, 0],
                    ctrllimited=True,
                    ctrlrange=[-3.14, 3.14],
                )
        model = spec.compile()
        data = mujoco.MjData(model)
        return model, data

    def _get_joint_ids(self, names):
        ids = []
        for name in names:
            jid = mujoco.mj_name2id(self._model, mujoco.mjtObj.mjOBJ_JOINT, name)
            if jid < 0:
                self.get_logger().error(f"Joint '{name}' not found in model!")
            ids.append(jid)
        return ids

    def _init_targets(self):
        """Set arm to a non-singular home pose."""
        # Home position: [0, 30, 0, -60, 0, -45, 0] degrees
        home_deg = np.array([0.0, 30.0, 0.0, -60.0, 0.0, -45.0, 0.0])
        home_rad = np.deg2rad(home_deg)

        # Set left arm
        for i, jid in enumerate(self._left_joint_ids):
            adr = self._model.jnt_qposadr[jid]
            self._data.qpos[adr] = home_rad[i]
            self._targets[i] = home_rad[i]

        # Set right arm (mirror for left/right or same home)
        for i, jid in enumerate(self._right_joint_ids):
            adr = self._model.jnt_qposadr[jid]
            self._data.qpos[adr] = home_rad[i]
            self._targets[7 + i] = home_rad[i]

        # Forward kinematics to update all derived quantities
        mujoco.mj_forward(self._model, self._data)

        # Set actuator targets
        for name in self._act_map:
            self._data.ctrl[self._act_map[name]] = 0.0

    # ── Joint state helpers ─────────────────────────────────────────────
    def _get_left_joints(self):
        return np.array([
            self._data.qpos[self._model.jnt_qposadr[jid]]
            for jid in self._left_joint_ids
        ])

    def _get_right_joints(self):
        return np.array([
            self._data.qpos[self._model.jnt_qposadr[jid]]
            for jid in self._right_joint_ids
        ])

    def _get_left_cartesian(self):
        """Return (pos_xyz, quat_xyzw) of left TCP."""
        body_pos = self._data.xpos[self._left_tip_id]
        body_mat = self._data.xmat[self._left_tip_id].reshape(3, 3)
        tcp_offset = np.array([0.0, 0.0, 0.097])
        tcp_pos = body_pos + body_mat @ tcp_offset
        quat = np.zeros(4)
        mujoco.mju_mat2Quat(quat, body_mat.ravel())
        return tcp_pos, np.array([quat[1], quat[2], quat[3], quat[0]])  # xyzw

    def _set_joint_targets(self, left_targets, right_targets=None):
        """Set position servo targets for all actuators."""
        for i, name in enumerate(LEFT_JOINT_NAMES):
            if name in self._act_map:
                self._data.ctrl[self._act_map[name]] = left_targets[i]
        if right_targets is not None:
            for i, name in enumerate(RIGHT_JOINT_NAMES):
                if name in self._act_map:
                    self._data.ctrl[self._act_map[name]] = right_targets[i]

    # ── Simulation step ─────────────────────────────────────────────────
    def _sim_step(self):
        """Main physics step (called at 500 Hz)."""
        # Advance trajectory interpolation
        with self._traj_lock:
            if self._trajectory is not None and self._traj_index < len(self._trajectory):
                self._set_joint_targets(
                    left_targets=self._trajectory[self._traj_index],
                )
                self._traj_index += 1

        mujoco.mj_step(self._model, self._data)
        self._step_count += 1

    # ── Periodic publishers ─────────────────────────────────────────────
    def _publish_state(self):
        """Publish /joint_states at 50 Hz."""
        msg = JointState()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.name = LEFT_JOINT_NAMES + RIGHT_JOINT_NAMES
        left = self._get_left_joints()
        right = self._get_right_joints()
        msg.position = list(left) + list(right)
        self._joint_state_pub.publish(msg)

    def _publish_tofu_state(self):
        """Publish a mock /tofu_state for cucumber detection testing."""
        msg = TofuState()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = "world"

        # Mock cucumber position: in front of the robot, between arms
        # Right arm base frame: a cucumber roughly centered between arms
        # at x=0.35m forward, y=0.275m (midway between arms), z=0.15m height
        msg.pose.position.x = 0.35
        msg.pose.position.y = 0.275
        msg.pose.position.z = 0.15
        msg.pose.orientation.w = 1.0

        msg.extents = [0.04, 0.04, 0.15]
        msg.confidence = 0.95

        # top_corners: 4 corners of the cucumber top face
        # top_corners[1] is what cucumber_hold uses (far corner)
        cx, cy, cz = 0.35, 0.275, 0.15
        hw = 0.02  # half width
        msg.top_corners = [
            Point(x=cx - hw, y=cy - hw, z=cz),
            Point(x=cx + hw, y=cy - hw, z=cz),  # corner[1] — used by skill
            Point(x=cx + hw, y=cy + hw, z=cz),
            Point(x=cx - hw, y=cy + hw, z=cz),
        ]
        msg.edge_dir = Vector3(x=1.0, y=0.0, z=0.0)
        msg.tcp_target = msg.top_corners[1]
        msg.top_y = 0.275

        msg.health_state = TofuState.HEALTH_TRACKING
        msg.last_update_age = 0.01
        msg.stable_frames = 30
        msg.source_status = "mock"
        msg.is_valid = True
        msg.object_id = 1

        self._tofu_state_pub.publish(msg)

    # ── Service handlers ────────────────────────────────────────────────
    def _cb_get_state(self, request, response):
        left = self._get_left_joints()
        pos, quat_xyzw = self._get_left_cartesian()

        response.success = True
        response.message = "ok"
        response.joint_positions = [float(v) for v in left]

        pose = Pose()
        pose.position.x = float(pos[0])
        pose.position.y = float(pos[1])
        pose.position.z = float(pos[2])
        pose.orientation.x = float(quat_xyzw[0])
        pose.orientation.y = float(quat_xyzw[1])
        pose.orientation.z = float(quat_xyzw[2])
        pose.orientation.w = float(quat_xyzw[3])
        response.cartesian_pose = pose

        return response

    def _cb_enable_arm(self, request, response):
        self._arm_enabled = request.enable
        response.success = True
        response.message = f"arm {'enabled' if request.enable else 'disabled'}"
        return response

    def _cb_move_joints(self, request, response):
        if not self._arm_enabled:
            response.success = False
            response.message = "arm not enabled"
            return response

        target = np.array(request.target_joints, dtype=float)
        if len(target) != 7:
            response.success = False
            response.message = f"expected 7 joint targets, got {len(target)}"
            return response

        speed = float(request.speed) if request.speed > 0 else 0.3
        self.get_logger().info(f"move_joints: target={target.round(3)}, speed={speed}")

        # Generate trajectory from current to target
        current = self._get_left_joints()
        success = self._execute_joint_trajectory(current, target, speed)

        response.success = success
        response.message = "ok" if success else "move_timeout"
        return response

    def _cb_move_joint_sequence(self, request, response):
        flat = request.target_joints_flat
        if len(flat) % 7 != 0:
            response.success = False
            response.message = f"target_joints_flat length {len(flat)} not multiple of 7"
            return response

        n_points = len(flat) // 7
        waypoints = np.array(flat).reshape(n_points, 7)
        speed = float(request.speed) if request.speed > 0 else 0.3

        self.get_logger().info(f"move_joint_sequence: {n_points} points, speed={speed}")

        current = self._get_left_joints()
        for i, wp in enumerate(waypoints):
            success = self._execute_joint_trajectory(current, wp, speed)
            if not success:
                response.success = False
                response.message = f"failed at waypoint {i}"
                return response
            current = self._get_left_joints()

        response.success = True
        response.message = "ok"
        return response

    def _cb_move_rt(self, request, response):
        """Cartesian RT path with IK solving."""
        if not self._arm_enabled:
            response.success = False
            response.message = "arm not enabled"
            return response

        waypoints = request.waypoints
        if not waypoints:
            response.success = False
            response.message = "no waypoints"
            return response

        self.get_logger().info(
            f"move_rt_cartesian: {len(waypoints)} waypoints, "
            f"impedance={request.use_impedance}"
        )

        current_joints = self._get_left_joints()
        t0 = time.time()
        executed = 0

        for i, wp in enumerate(waypoints):
            target_pos = np.array([wp.position.x, wp.position.y, wp.position.z])
            target_quat = np.array([
                wp.orientation.x, wp.orientation.y,
                wp.orientation.z, wp.orientation.w
            ])

            # Solve IK
            q_sol = self._left_ik.solve(target_pos, target_quat, current_joints)
            if q_sol is None:
                response.success = False
                response.message = f"ik_failed_at_waypoint_{i}"
                response.executed_steps = executed
                response.elapsed_s = time.time() - t0
                self.get_logger().error(f"IK failed at waypoint {i}: pos={target_pos}")
                return response

            # Execute joint move
            speed = float(request.speed_scale) or 0.8
            success = self._execute_joint_trajectory(current_joints, q_sol, speed)
            if not success:
                response.success = False
                response.message = f"move_failed_at_waypoint_{i}"
                response.executed_steps = executed
                response.elapsed_s = time.time() - t0
                return response

            current_joints = self._get_left_joints()
            executed += 1

        elapsed = time.time() - t0
        response.success = True
        response.message = "rt_ok"
        response.executed_steps = executed
        response.elapsed_s = elapsed
        return response

    # ── Trajectory execution ────────────────────────────────────────────
    def _execute_joint_trajectory(self, start, target, speed=0.3):
        """
        Generate and execute a smooth joint trajectory from start to target.

        Returns True if arm reached target within tolerance.
        """
        max_joint_diff = np.max(np.abs(target - start))
        if max_joint_diff < 0.001:
            # Already at target
            return True

        # Duration scales with max joint displacement and speed
        duration = max(0.5, max_joint_diff / (0.5 * speed))  # at least 0.5s
        n_steps = int(duration / self._sim_dt)

        # Generate min-jerk-like trajectory
        traj = np.zeros((n_steps, 7))
        for i in range(n_steps):
            t_norm = (i + 1) / n_steps
            # Smooth step (5th order polynomial)
            alpha = 10 * t_norm**3 - 15 * t_norm**4 + 6 * t_norm**5
            traj[i] = start + alpha * (target - start)

        # Execute trajectory
        with self._traj_lock:
            self._trajectory = traj
            self._traj_index = 0

        # Wait for trajectory to complete
        timeout = duration * 2 + 2.0
        t_start = time.time()
        while time.time() - t_start < timeout:
            with self._traj_lock:
                if self._traj_index >= len(self._trajectory):
                    break
            time.sleep(0.01)

        # Clear trajectory
        with self._traj_lock:
            self._trajectory = None
            self._traj_index = 0

        # Set final target explicitly
        self._set_joint_targets(left_targets=target)

        # Verify arrival
        time.sleep(0.1)
        current = self._get_left_joints()
        max_err = np.max(np.abs(current - target))
        if max_err > 0.1:  # ~6 deg tolerance
            self.get_logger().warn(
                f"Joint move incomplete: max_err={np.rad2deg(max_err):.1f}deg"
            )
            return False
        return True


# ── Main ───────────────────────────────────────────────────────────────────
def main(args=None):
    rclpy.init(args=args)
    node = MujocoBridgeNode()

    from rclpy.executors import MultiThreadedExecutor
    executor = MultiThreadedExecutor(num_threads=4)
    executor.add_node(node)

    try:
        executor.spin()
    except KeyboardInterrupt:
        pass
    finally:
        executor.remove_node(node)
        node.destroy_node()
        executor.shutdown()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
