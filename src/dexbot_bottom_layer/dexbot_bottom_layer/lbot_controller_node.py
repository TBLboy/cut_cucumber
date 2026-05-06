#!/usr/bin/env python3
"""
Robot Controller Node - ROS2 Wrapper for lbot_planner RobotController
======================================================================

Wraps the complete RobotController class from lbot_planner as ROS2 services.
Provides high-level robot control including:
- Cartesian motion (position-only or full 6-DOF)
- Joint space motion
- Gripper control
- State queries

Services:
    /robot/move_cartesian (dexbot_interfaces/MoveCartesian): Move to cartesian pose
    /robot/move_joints (dexbot_interfaces/MoveJoints): Move to joint configuration
    /robot/gripper_action (dexbot_interfaces/GripperAction): Execute gripper action
    /robot/get_state (dexbot_interfaces/GetRobotState): Get current robot state

Author: Dexbot Team
Date: 2026-02
"""

import sys
import os
import time
import logging
import numpy as np
import rclpy
from rclpy.node import Node

# 配置 lbot_planner 的 Python logging 输出到文件
_log_dir = os.path.expanduser('~/dexbot/logs')
os.makedirs(_log_dir, exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(name)s] %(levelname)s: %(message)s',
    handlers=[
        logging.FileHandler(os.path.join(_log_dir, 'lbot_planner_ik.log'), mode='w'),
    ]
)

# from lbot_planner.robot_controller import RobotController
from .lbot_controller.robot_controller import RobotController
from .lbot_catch.config import ToolOffsetConfig

from dexbot_interfaces_low.srv import (
    MoveCartesian,
    MoveJoints,
    GripperAction,
    GetRobotState,
    EnableArm,
    EmergencyStop,
    ClearErrors,
    SetCollisionDetection,
    StartCartesianJog,
    StopCartesianJog,
    StartRtFollow,
    StopRtFollow,
    OptimizeJointComfort,
)
from geometry_msgs.msg import Pose
from std_msgs.msg import Float64MultiArray


class RobotControllerNode(Node):
    """
    ROS2 wrapper for lbot_planner RobotController.

    Maintains a single RobotController instance and exposes its methods
    as ROS2 services for use by higher-level orchestration nodes.
    """

    def __init__(self):
        super().__init__("lbot_controller_node")

        # Declare parameters
        # robot_ip 的默认值遵循单一真相源：优先读取环境变量 DEXBOT_ROBOT_IP，
        # fallback 到 192.168.2.84。集中修改请见 config/robot_defaults.env。
        self.declare_parameter(
            "robot_ip", os.environ.get("DEXBOT_ROBOT_IP", "192.168.2.84")
        )
        self.declare_parameter("arm_type", "right")
        self.declare_parameter("auto_confirm", True)  # Skip user confirmations in ROS2 mode
        self.declare_parameter("gripper_config", "L10_positions.yaml")
        self.declare_parameter("enable_tool_offset", True)
        self.declare_parameter("joint_bank_file", "")

        # Get parameters
        robot_ip = self.get_parameter("robot_ip").value
        arm_type = self.get_parameter("arm_type").value
        auto_confirm = self.get_parameter("auto_confirm").value
        gripper_config = self.get_parameter("gripper_config").value
        enable_tool_offset = bool(self.get_parameter("enable_tool_offset").value)
        self._bank_file = str(self.get_parameter("joint_bank_file").value).strip()
        import threading
        self._cartjog_stop = threading.Event()
        self._cartjog_thread = None
        self._rtfollow_stop = threading.Event()
        self._rtfollow_thread = None

        self.get_logger().info(
            f"Initializing robot controller: {robot_ip}, arm={arm_type}"
        )

        # Initialize RobotController
        self.controller = RobotController(ip=robot_ip, arm=arm_type)
        self.controller._auto_confirm = auto_confirm
        ToolOffsetConfig.ENABLED = enable_tool_offset
        self.get_logger().info(
            f"Tool offset enabled: {ToolOffsetConfig.ENABLED}"
        )
        self._plan_seed_joints = None

        # Connect to robot
        if not self.controller.connect(timeout=10.0):
            self.get_logger().error("Failed to connect to robot")
            raise RuntimeError("Robot connection failed")

        self.get_logger().info("Robot connected successfully")
        self._wait_joint_state_ready(timeout_sec=3.0)

        # Create services
        self.move_cartesian_srv = self.create_service(
            MoveCartesian, "/robot/move_cartesian", self.move_cartesian_callback
        )

        self.move_joints_srv = self.create_service(
            MoveJoints, "/robot/move_joints", self.move_joints_callback
        )

        self.gripper_action_srv = self.create_service(
            GripperAction, "/robot/gripper_action", self.gripper_action_callback
        )

        self.get_state_srv = self.create_service(
            GetRobotState, "/robot/get_state", self.get_state_callback
        )

        self.enable_arm_srv = self.create_service(
            EnableArm, "/robot/enable_arm", self.enable_arm_callback
        )
        self.emergency_stop_srv = self.create_service(
            EmergencyStop, "/robot/emergency_stop", self.emergency_stop_callback
        )
        self.clear_errors_srv = self.create_service(
            ClearErrors, "/robot/clear_errors", self.clear_errors_callback
        )
        self.collision_srv = self.create_service(
            SetCollisionDetection, "/robot/set_collision_detection", self.set_collision_detection_callback
        )

        self.start_cartjog_srv = self.create_service(
            StartCartesianJog, "/robot/start_cartesian_jog", self.start_cartesian_jog_callback
        )
        self.stop_cartjog_srv = self.create_service(
            StopCartesianJog, "/robot/stop_cartesian_jog", self.stop_cartesian_jog_callback
        )
        self.start_rtfollow_srv = self.create_service(
            StartRtFollow, "/robot/start_rt_follow", self.start_rt_follow_callback
        )
        self.stop_rtfollow_srv = self.create_service(
            StopRtFollow, "/robot/stop_rt_follow", self.stop_rt_follow_callback
        )
        self.comfort_srv = self.create_service(
            OptimizeJointComfort, "/robot/optimize_joint_comfort", self.optimize_joint_comfort_callback
        )

        self.get_logger().info("Robot controller node initialized")

    def enable_arm_callback(self, request, response):
        try:
            robot = getattr(self.controller, "robot", None)
            arm = getattr(self.controller, "arm_enum", None)
            if robot is None or arm is None:
                response.success = False
                response.message = "robot not ready"
                return response
            ok = bool(robot.enable_arm(arm, bool(request.enable)))
            response.success = ok
            msg = "enabled" if bool(request.enable) else "disabled"
            response.message = msg if ok else getattr(robot, "get_last_error", lambda: "failed")()
            return response
        except Exception as e:
            response.success = False
            response.message = str(e)
            return response

    def emergency_stop_callback(self, request, response):
        try:
            robot = getattr(self.controller, "robot", None)
            arm = getattr(self.controller, "arm_enum", None)
            if robot is None or arm is None:
                response.success = False
                response.message = "robot not ready"
                return response
            ok = bool(robot.emergency_stop(arm, bool(request.enable)))
            response.success = ok
            response.message = (
                "estop" if bool(request.enable) else "recovered"
            ) if ok else getattr(robot, "get_last_error", lambda: "failed")()
            return response
        except Exception as e:
            response.success = False
            response.message = str(e)
            return response

    def clear_errors_callback(self, _request, response):
        try:
            robot = getattr(self.controller, "robot", None)
            if robot is None:
                response.success = False
                response.message = "robot not ready"
                return response
            ok = bool(robot.clear_errors())
            response.success = ok
            response.message = "cleared" if ok else getattr(robot, "get_last_error", lambda: "failed")()
            return response
        except Exception as e:
            response.success = False
            response.message = str(e)
            return response

    def set_collision_detection_callback(self, request, response):
        try:
            robot = getattr(self.controller, "robot", None)
            if robot is None:
                response.success = False
                response.message = "robot not ready"
                return response
            if bool(request.enable):
                sens = list(request.sensitivity) if getattr(request, "sensitivity", None) else None
                fallback = float(request.fallback) if float(getattr(request, "fallback", 0.0)) > 0 else 0.01
                behaviour = (request.behaviour or "").strip() or None
                ok = bool(robot.enable_collision_detection(sens, fallback=fallback, behaviour=behaviour))
            else:
                ok = bool(robot.disable_collision_detection())
            response.success = ok
            response.message = "ok" if ok else getattr(robot, "get_last_error", lambda: "failed")()
            return response
        except Exception as e:
            response.success = False
            response.message = str(e)
            return response

    def stop_cartesian_jog_callback(self, _request, response):
        try:
            self._cartjog_stop.set()
            t = self._cartjog_thread
            if t is not None and t.is_alive():
                t.join(timeout=1.0)
            self._cartjog_thread = None
            response.success = True
            response.message = "stopped"
            return response
        except Exception as e:
            response.success = False
            response.message = str(e)
            return response

    def start_cartesian_jog_callback(self, request, response):
        try:
            self._cartjog_stop.set()
            t = self._cartjog_thread
            if t is not None and t.is_alive():
                t.join(timeout=1.0)
            self._cartjog_thread = None

            axis = str(request.axis).strip().lower()
            if axis not in ("x", "y", "z"):
                response.success = False
                response.message = f"bad axis: {axis}"
                return response
            direction = 1 if int(request.direction) >= 0 else -1
            step_m = float(request.step_mm) / 1000.0 * float(direction)
            hz = max(1.0, float(request.rate_hz))
            use_ori = bool(request.use_orientation)
            speed = float(request.speed)
            z_floor = float(request.z_floor)

            self._cartjog_stop.clear()

            import numpy as np
            import time
            import threading

            def loop():
                dt = 1.0 / hz
                while not self._cartjog_stop.is_set():
                    try:
                        pose = self.controller.get_current_pose()
                        if pose is None:
                            time.sleep(dt)
                            continue
                        target = np.array(pose, dtype=float)
                        if axis == "x":
                            target[0] += step_m
                        elif axis == "y":
                            target[1] += step_m
                        else:
                            target[2] += step_m
                        if z_floor > 0.0 and target[2] < z_floor:
                            target[2] = z_floor

                        ok = self.controller.move_to_cartesian(
                            target,
                            use_orientation=use_ori,
                            vel_scale=(speed if speed > 0 else 0.3),
                            accel_scale=(speed if speed > 0 else 0.3),
                            confirm=False,
                            skip_validation=True,
                            label=f"cart_jog:{axis}{'+' if step_m > 0 else '-'}",
                        )
                        if not ok:
                            time.sleep(dt)
                        time.sleep(dt)
                    except Exception:
                        time.sleep(dt)

            self._cartjog_thread = threading.Thread(target=loop, daemon=True)
            self._cartjog_thread.start()

            response.success = True
            response.message = "started"
            return response
        except Exception as e:
            response.success = False
            response.message = str(e)
            return response

    def stop_rt_follow_callback(self, _request, response):
        try:
            self._rtfollow_stop.set()
            t = self._rtfollow_thread
            if t is not None and t.is_alive():
                t.join(timeout=1.0)
            self._rtfollow_thread = None
            response.success = True
            response.message = "stopped"
            return response
        except Exception as e:
            response.success = False
            response.message = str(e)
            return response

    def _load_bank(self):
        import json
        path = self._bank_file
        if not path:
            return {}
        try:
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
            return data if isinstance(data, dict) else {}
        except Exception:
            return {}

    def start_rt_follow_callback(self, request, response):
        try:
            self._rtfollow_stop.set()
            t = self._rtfollow_thread
            if t is not None and t.is_alive():
                t.join(timeout=1.0)
            self._rtfollow_thread = None

            seq = str(request.seq).strip()
            if not seq:
                response.success = False
                response.message = "empty seq"
                return response
            ids = []
            for part in seq.replace(" ", "").split(","):
                if not part:
                    continue
                if "-" in part:
                    a, b = part.split("-", 1)
                    ia = int(a)
                    ib = int(b)
                    step = 1 if ib >= ia else -1
                    ids.extend([str(i) for i in range(ia, ib + step, step)])
                else:
                    ids.append(str(int(part)))

            bank = self._load_bank()
            if not bank:
                response.success = False
                response.message = "bank empty (set param joint_bank_file)"
                return response

            import numpy as np
            import time
            import threading

            hz = max(1.0, float(request.hz))
            dt = 1.0 / hz
            speed = float(request.speed)
            self._rtfollow_stop.clear()

            def loop():
                for pid in ids:
                    if self._rtfollow_stop.is_set():
                        break
                    rec = bank.get(pid)
                    if not isinstance(rec, dict):
                        continue
                    joints = rec.get("joint_positions") or rec.get("joints") or rec.get("target_joints")
                    if not isinstance(joints, list) or len(joints) != 7:
                        continue
                    try:
                        req = np.array([float(x) for x in joints], dtype=float)
                        ok = self.controller.move_to_joints(
                            np.degrees(req),
                            vel_scale=(speed if speed > 0 else 0.4),
                            accel_scale=(speed if speed > 0 else 0.4),
                            confirm=False,
                            skip_validation=True,
                            label=f"rtfollow:{pid}",
                        )
                        if not ok:
                            time.sleep(dt)
                        time.sleep(dt)
                    except Exception:
                        time.sleep(dt)

            self._rtfollow_thread = threading.Thread(target=loop, daemon=True)
            self._rtfollow_thread.start()

            response.success = True
            response.message = f"started ({len(ids)} ids)"
            return response
        except Exception as e:
            response.success = False
            response.message = str(e)
            return response

    def optimize_joint_comfort_callback(self, request, response):
        # lbot_controller_node 目前不提供完整 comfort 优化，先复用 xcore 版本逻辑/接口
        response.success = False
        response.message = "not implemented in lbot_controller_node"
        response.min_distance_before_deg = 0.0
        response.min_distance_after_deg = 0.0
        response.all_satisfied = False
        response.iterations = 0
        return response

    def _wait_joint_state_ready(self, timeout_sec: float = 3.0) -> bool:
        """启动门禁：等待非空且稳定的关节状态，降低首段抖动风险。"""
        self.get_logger().info("Waiting for stable joint state...")
        t0 = time.time()
        prev = None
        stable_hits = 0
        while time.time() - t0 < timeout_sec:
            cur = self.controller.get_current_joints()
            if cur is None:
                stable_hits = 0
                prev = None
                time.sleep(0.1)
                continue

            if prev is not None:
                delta_deg = np.max(np.abs(np.degrees(cur - prev)))
                if delta_deg < 0.5:
                    stable_hits += 1
                else:
                    stable_hits = 0
            prev = cur

            if stable_hits >= 3:
                self.get_logger().info(
                    f"Stable joint state ready: {np.degrees(cur).round(1)}"
                )
                return True
            time.sleep(0.1)

        self.get_logger().warn(
            "Joint state not stable before timeout; continue with extra caution."
        )
        return False

    def move_cartesian_callback(self, request, response):
        """
        Execute cartesian motion.

        Supports:
        - Position-only motion (orientation free)
        - Full 6-DOF motion (position + orientation)
        """
        try:
            req_label = request.label if request.label else ""

            if req_label == "PLAN_RESET":
                self.controller.clear_planned_trajectories()
                self._plan_seed_joints = None
                response.success = True
                response.message = "Planned trajectory cache cleared"
                return response

            if req_label.startswith("EXEC::"):
                plan_key = req_label.split("::", 1)[1].strip()
                self.get_logger().info(f"Executing planned trajectory: key={plan_key}")
                success = self.controller.execute_planned_trajectory(plan_key)
                response.success = success
                response.message = (
                    f"Planned trajectory '{plan_key}' executed"
                    if success
                    else f"Planned trajectory '{plan_key}' failed"
                )
                return response

            # Extract position
            position = (
                request.target_pose.position.x,
                request.target_pose.position.y,
                request.target_pose.position.z,
            )

            # 姿态提示始终解析：
            # - use_orientation=True: 作为 6-DOF 约束
            # - use_orientation=False: 仅用于工具偏移换算方向提示
            from scipy.spatial.transform import Rotation as R

            quat = [
                request.target_pose.orientation.x,
                request.target_pose.orientation.y,
                request.target_pose.orientation.z,
                request.target_pose.orientation.w,
            ]
            euler = R.from_quat(quat).as_euler("xyz")
            orientation = tuple(euler)

            # Execute motion
            if request.use_orientation:
                self.get_logger().info(
                    f"Moving to cartesian: pos={position}, ori={orientation}"
                )
            else:
                self.get_logger().info(
                    f"Moving to cartesian: pos={position}, ori_hint={orientation}"
                )

            plan_only = False
            plan_key = None
            if req_label.startswith("PLAN::"):
                plan_only = True
                plan_key = req_label.split("::", 1)[1].strip()
                self.get_logger().info(
                    f"Planning only (cache): key={plan_key}"
                )

            spd = request.speed if request.speed > 0 else 0.4
            self.get_logger().info(
                f"调用 move_to_cartesian: position_only={not request.use_orientation}, speed={spd}"
            )

            import time as _time
            _t0 = _time.time()
            success = self.controller.move_to_cartesian(
                position=position,
                orientation=orientation,
                position_only=(not request.use_orientation),
                vel_scale=spd,
                accel_scale=min(spd, 0.6),
                label=request.label if request.label else None,
                z_floor=request.z_floor if request.z_floor != 0.0 else None,
                skip_validation=request.skip_validation,
                plan_only=plan_only,
                plan_key=plan_key,
                start_joints_override=self._plan_seed_joints if plan_only else None,
            )
            _elapsed = _time.time() - _t0

            if plan_only and success:
                seed = self.controller._last_target_joints.get(self.controller.arm_enum)
                if seed is not None:
                    self._plan_seed_joints = np.array(seed, dtype=float)

            self.get_logger().info(
                f"move_to_cartesian 返回: success={success}, 耗时={_elapsed:.1f}s"
            )

            response.success = success
            response.message = "Motion completed" if success else "Motion failed"

        except Exception as e:
            self.get_logger().error(f"Cartesian motion failed: {e}")
            response.success = False
            response.message = f"Error: {str(e)}"

        return response

    def move_joints_callback(self, request, response):
        """Execute joint space motion."""
        try:
            # Convert radians to degrees (RobotController expects degrees)
            target_joints_deg = np.degrees(request.target_joints)

            self.get_logger().info(f"Moving to joints: {target_joints_deg}")

            spd = request.speed if request.speed > 0 else 0.4
            # 预运动/预热等小幅安全运动跳过奇异性验证
            if request.label:
                label_lower = request.label.lower()
                skip_val = (
                    request.label.startswith('pre_motion') or
                    ('prewarm' in label_lower)
                )
            else:
                skip_val = False
            success = self.controller.move_to_joints(
                target_joints_deg=target_joints_deg,
                label=request.label if request.label else None,
                vel_scale=spd,
                accel_scale=min(spd, 0.6),
                skip_validation=skip_val,
            )

            response.success = success
            response.message = "Motion completed" if success else "Motion failed"

        except Exception as e:
            self.get_logger().error(f"Joint motion failed: {e}")
            response.success = False
            response.message = f"Error: {str(e)}"

        return response

    def gripper_action_callback(self, request, response):
        """Execute gripper action."""
        try:
            action_name = request.action_name

            self.get_logger().info(f"Executing gripper action: {action_name}")

            success = self.controller.hand_action(action_name)

            response.success = success
            response.message = (
                f"Action '{action_name}' completed"
                if success
                else f"Action '{action_name}' failed"
            )

        except Exception as e:
            self.get_logger().error(f"Gripper action failed: {e}")
            response.success = False
            response.message = f"Error: {str(e)}"

        return response

    def get_state_callback(self, request, response):
        """Get current robot state."""
        try:
            # Get current joints
            current_joints = self.controller.get_current_joints()
            if current_joints is not None:
                response.joint_positions = current_joints.tolist()
            else:
                response.joint_positions = []

            # 与 joint_positions 一致：优先 FK(当前关节)，避免两路 SDK 缓存不同步。
            current_pose = None
            if current_joints is not None:
                jarr = np.array(current_joints, dtype=float).reshape(-1)
                if jarr.size == 7:
                    try:
                        current_pose = self.controller.get_pose_from_joints_fk(jarr)
                    except Exception:
                        current_pose = None
            if current_pose is None:
                current_pose = self.controller.get_current_pose()

            if current_pose is not None:
                response.cartesian_pose.position.x = current_pose[0]
                response.cartesian_pose.position.y = current_pose[1]
                response.cartesian_pose.position.z = current_pose[2]

                # Convert euler to quaternion
                from scipy.spatial.transform import Rotation as R

                quat = R.from_euler("xyz", current_pose[3:6]).as_quat()
                response.cartesian_pose.orientation.x = quat[0]
                response.cartesian_pose.orientation.y = quat[1]
                response.cartesian_pose.orientation.z = quat[2]
                response.cartesian_pose.orientation.w = quat[3]

            response.success = True
            response.message = "State retrieved"

        except Exception as e:
            self.get_logger().error(f"Get state failed: {e}")
            response.success = False
            response.message = f"Error: {str(e)}"

        return response

    def destroy_node(self):
        """Clean up robot connection."""
        self.get_logger().info("Shutting down robot controller node")
        if self.controller is not None:
            self.controller.disconnect()
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)

    node = None
    try:
        node = RobotControllerNode()
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    except Exception as e:
        print(f"Error: {e}")
    finally:
        if node is not None:
            node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
