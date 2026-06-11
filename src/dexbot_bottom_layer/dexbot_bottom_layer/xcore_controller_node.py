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
    /robot/move_cartesian (dexbot_interfaces_low/MoveCartesian): Move to cartesian pose
    /robot/move_joints (dexbot_interfaces_low/MoveJoints): Move to joint configuration
    /robot/gripper_action (dexbot_interfaces_low/GripperAction): Execute gripper action
    /robot/get_state (dexbot_interfaces_low/GetRobotState): Get current robot state

Author: Dexbot Team
Date: 2026-02
"""

import sys
import os
import time
import threading
import logging
import subprocess
import json
import ast
from typing import Optional


def _ipv4_assigned_on_host(ip: str) -> bool:
    ip = (ip or "").strip()
    if not ip:
        return False
    try:
        out = subprocess.run(
            ["ip", "-4", "-o", "addr", "show"],
            capture_output=True,
            text=True,
            timeout=2,
            check=False,
        ).stdout
        return any(f" {ip}/" in line for line in out.splitlines())
    except Exception:
        return False


def _detect_src_ip_for_robot(robot_ip: str) -> str:
    try:
        result = subprocess.run(
            ["ip", "route", "get", str(robot_ip).strip()],
            capture_output=True,
            text=True,
            timeout=2,
            check=False,
        )
        if result.returncode == 0:
            tokens = result.stdout.strip().split()
            for i, token in enumerate(tokens):
                if token == "src" and i + 1 < len(tokens):
                    return tokens[i + 1]
    except Exception:
        pass
    return ""


def _resolve_xcore_local_ip(configured: str, robot_ip: str, logger) -> str:
    """Use a bindable local IP for xCore RT/UDP (invalid config breaks RT only)."""
    configured = (configured or "").strip()
    if configured and _ipv4_assigned_on_host(configured):
        return configured
    detected = _detect_src_ip_for_robot(robot_ip)
    if configured and not _ipv4_assigned_on_host(configured):
        logger.warning(
            f"xcore_local_ip={configured!r} is not assigned on this host; "
            f"using {(detected or 'SDK auto-detect')!r} for RT/UDP "
            f"(robot_ip={robot_ip!r}). Set DEXBOT_LOCAL_IP or launch "
            "xcore_local_ip:=<your NIC IP>."
        )
    elif not configured and detected:
        logger.info(f"xcore_local_ip auto from route to {robot_ip!r}: {detected!r}")
    return detected
import numpy as np
import rclpy
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node
from scipy.spatial.transform import Rotation as R
from geometry_msgs.msg import PoseStamped, Pose
from sensor_msgs.msg import JointState
from std_srvs.srv import Trigger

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

from .xcore_controller.robot_controller import RobotController
from .lbot_catch.config import ToolOffsetConfig

from dexbot_interfaces_low.srv import (
    MoveCartesian,
    MoveJoints,
    MoveJointSequence,
    GripperAction,
    GetRobotState,
    EnableArm,
    EmergencyStop,
    StopMotion,
    ClearErrors,
    SetCollisionDetection,
    StartCartesianJog,
    StopCartesianJog,
    StartRtFollow,
    StopRtFollow,
    OptimizeJointComfort,
    StartRtCartesianStream,
    StopRtCartesianStream,
    MoveRtCartesianSegment,
    MoveRtCartesianPath,
)
from dexbot_interfaces_low.msg import RtCartesianStreamStatus

# 默认与 dex-rob01 现场一致；仍可用 ros2 run ... --ros-args -p ... 覆盖
_XCORE_NODE_DIR = os.path.dirname(os.path.abspath(__file__))
_DEFAULT_O6_GRIPPER_YAML = os.path.normpath(
    os.path.join(_XCORE_NODE_DIR, "..", "..", "config", "O6_positions.yaml")
)


class RobotControllerNode(Node):
    """
    ROS2 wrapper for lbot_planner RobotController.

    Maintains a single RobotController instance and exposes its methods
    as ROS2 services for use by higher-level orchestration nodes.
    """

    def __init__(self):
        super().__init__("robot_controller_node")
        # 允许 /robot/move_joints 阻塞等待期间仍处理 /robot/stop_motion 等（与 GUI STOP 对齐）
        self._cb_group = ReentrantCallbackGroup()

        # Declare parameters（默认：现场 xMateErPro + O6 + 固定网段；可用 -p 覆盖）
        # robot_ip 的默认值遵循单一真相源：优先读取环境变量 DEXBOT_ROBOT_IP，
        # fallback 到 192.168.2.84。集中修改请见 config/robot_defaults.env。
        self.declare_parameter(
            "robot_ip", os.environ.get("DEXBOT_ROBOT_IP", "192.168.2.84")
        )
        self.declare_parameter("arm_type", "right")
        self.declare_parameter(
            "auto_confirm", True
        )  # Skip user confirmations in ROS2 mode
        self.declare_parameter("gripper_config", _DEFAULT_O6_GRIPPER_YAML)
        self.declare_parameter("enable_tool_offset", True)
        self.declare_parameter("hand_can_interface", "can0")
        self.declare_parameter("hand_can_interface_type", "socketcan")
        self.declare_parameter("hand_model", "o6")
        self.declare_parameter("enable_internal_hand", True)
        self.declare_parameter("arm_backend", "xcore")
        self.declare_parameter(
            "xcore_sdk_root", ""
        )
        self.declare_parameter("xcore_robot_class", "xMateErProRobot")
        self.declare_parameter("xcore_local_ip", "")
        self.declare_parameter("xcore_use_stream", False)
        self.declare_parameter("xcore_rt_follow", False)
        self.declare_parameter("xcore_calibrate_force_before_rt_path", True)
        self.declare_parameter("joint_bank_file", "")
        self.declare_parameter("joint_state_pub_hz", 50.0)
        self.declare_parameter("cartesian_pose_pub_hz", 50.0)

        # Get parameters
        robot_ip = self.get_parameter("robot_ip").value
        arm_type = self.get_parameter("arm_type").value
        auto_confirm = self.get_parameter("auto_confirm").value
        gripper_config = self.get_parameter("gripper_config").value
        enable_tool_offset = bool(self.get_parameter("enable_tool_offset").value)
        hand_can_interface = self.get_parameter("hand_can_interface").value
        hand_can_interface_type = self.get_parameter("hand_can_interface_type").value
        hand_model = self.get_parameter("hand_model").value
        enable_internal_hand = bool(
            self.get_parameter("enable_internal_hand").value
        )
        arm_backend = str(self.get_parameter("arm_backend").value)
        xcore_sdk_root = str(self.get_parameter("xcore_sdk_root").value)
        xcore_robot_class = str(self.get_parameter("xcore_robot_class").value)
        xcore_local_ip = _resolve_xcore_local_ip(
            str(self.get_parameter("xcore_local_ip").value),
            str(robot_ip),
            self.get_logger(),
        )
        xcore_use_stream = bool(self.get_parameter("xcore_use_stream").value)
        xcore_rt_follow = bool(self.get_parameter("xcore_rt_follow").value)
        xcore_calibrate_force_before_rt_path = bool(
            self.get_parameter("xcore_calibrate_force_before_rt_path").value
        )
        joint_state_pub_hz = float(self.get_parameter("joint_state_pub_hz").value)
        cartesian_pose_pub_hz = float(self.get_parameter("cartesian_pose_pub_hz").value)
        self.arm_type = str(arm_type).strip().lower()
        self._bank_file = str(self.get_parameter("joint_bank_file").value).strip()

        self._cartjog_stop = threading.Event()
        self._cartjog_thread = None
        self._rtfollow_stop = threading.Event()
        self._rtfollow_thread = None
        self._motion_srv_lock = threading.RLock()
        self._motion_srv_active = ""
        self._rt_cart_stream_lock = threading.RLock()
        self._rt_cart_stream_active = False
        self._rt_cart_stream_last_pose = None
        self._rt_cart_stream_last_msg_time = 0.0
        self._rt_cart_stream_timeout_ms = 150
        self._rt_cart_stream_thread = None
        self._rt_cart_stream_stop_evt = threading.Event()
        self._joint_state_pub = self.create_publisher(JointState, "/joint_states", 10)
        self._cartesian_pose_pub = self.create_publisher(PoseStamped, "/robot/cartesian_pose", 10)
        self._rt_cart_stream_status_pub = self.create_publisher(
            RtCartesianStreamStatus, "/robot/rt_cartesian_stream/status", 10
        )
        self._rt_cart_stream_pose_sub = self.create_subscription(
            PoseStamped,
            "/robot/rt_cartesian_stream/target_pose",
            self.rt_cartesian_stream_target_callback,
            10,
            callback_group=self._cb_group,
        )
        self._joint_state_timer = None
        self._rt_cart_stream_status_timer = None
        self._joint_names = [f"joint_{i+1}" for i in range(7)]

        self.get_logger().info(
            f"Initializing robot controller: {robot_ip}, arm={arm_type}"
        )

        # Arm backend selection (default: xcore)
        os.environ["DEXBOT_ARM_BACKEND"] = arm_backend
        if xcore_sdk_root.strip():
            os.environ["DEXBOT_XCORE_SDK_ROOT"] = xcore_sdk_root.strip()
        if xcore_robot_class.strip():
            os.environ["DEXBOT_XCORE_ROBOT_CLASS"] = xcore_robot_class.strip()
        if xcore_local_ip.strip():
            os.environ["DEXBOT_XCORE_LOCAL_IP"] = xcore_local_ip.strip()
        os.environ["DEXBOT_XCORE_USE_STREAM"] = "1" if xcore_use_stream else "0"
        os.environ["DEXBOT_XCORE_RT_FOLLOW"] = "1" if xcore_rt_follow else "0"
        os.environ["DEXBOT_XCORE_CALIBRATE_FORCE_BEFORE_RT_PATH"] = (
            "1" if xcore_calibrate_force_before_rt_path else "0"
        )

        # Initialize RobotController
        self.controller = RobotController(ip=robot_ip, arm=self.arm_type)
        self.controller._auto_confirm = auto_confirm
        self.controller._hand_can_interface = str(hand_can_interface)
        self.controller._hand_can_interface_type = str(hand_can_interface_type)
        self.controller._hand_model = str(hand_model)
        ToolOffsetConfig.ENABLED = enable_tool_offset
        self._enable_tool_offset = ToolOffsetConfig.ENABLED
        self.get_logger().info(
            f"Tool offset enabled: {ToolOffsetConfig.ENABLED}"
        )
        self.get_logger().info(
            "GetState pose semantic: "
            + ("grasp_point(native)" if self._enable_tool_offset else "flange(native)")
        )
        self.get_logger().info(
            f"Hand CAN config: if={hand_can_interface}, type={hand_can_interface_type}"
        )
        self.get_logger().info(f"Hand model: {hand_model}")
        self.get_logger().info(
            f"Arm backend: {arm_backend} "
            f"(xcore_class={xcore_robot_class}, xcore_local_ip={xcore_local_ip or 'auto'})"
        )
        self.get_logger().info(
            f"xCore motion mode: use_stream={xcore_use_stream}, rt_follow={xcore_rt_follow}"
        )
        self.get_logger().info(
            "State topics publish rate: "
            f"joint_states={joint_state_pub_hz:.1f}Hz, "
            f"cartesian_pose={cartesian_pose_pub_hz:.1f}Hz"
        )
        self.get_logger().info(
            "Cartesian coord frame: SDK native (no arm_local/base remap)"
        )
        self._plan_seed_joints = None

        # Connect to robot
        if not self.controller.connect(timeout=10.0):
            self.get_logger().error("Failed to connect to robot")
            raise RuntimeError("Robot connection failed")

        # 使用 launch 参数指定的灵巧手动作 YAML 重载默认配置（可禁用）
        if enable_internal_hand:
            self.controller.init_hand(yaml_file=str(gripper_config))
            self.get_logger().info("Internal hand control enabled (/robot/gripper_action)")
        else:
            self.get_logger().info("Internal hand control disabled (use /hand/* services)")

        self.get_logger().info("Robot connected successfully")
        self._wait_joint_state_ready(timeout_sec=3.0)
        # 定频发布 joint_states（GUI/调试订阅用）
        js_hz = max(1.0, float(joint_state_pub_hz))
        cp_hz = max(1.0, float(cartesian_pose_pub_hz))
        self._joint_state_timer = self.create_timer(
            1.0 / js_hz, self._publish_joint_state, callback_group=self._cb_group
        )
        self._cartesian_pose_timer = self.create_timer(
            1.0 / cp_hz, self._publish_cartesian_pose, callback_group=self._cb_group
        )
        self._rt_cart_stream_status_timer = self.create_timer(
            0.1,
            self._publish_rt_cartesian_stream_status,
            callback_group=self._cb_group,
        )

        # Create services
        self.move_cartesian_srv = self.create_service(
            MoveCartesian,
            "/robot/move_cartesian",
            self.move_cartesian_callback,
            callback_group=self._cb_group,
        )

        self.move_joints_srv = self.create_service(
            MoveJoints,
            "/robot/move_joints",
            self.move_joints_callback,
            callback_group=self._cb_group,
        )

        self.move_joint_sequence_srv = self.create_service(
            MoveJointSequence,
            "/robot/move_joint_sequence",
            self.move_joint_sequence_callback,
            callback_group=self._cb_group,
        )

        self.gripper_action_srv = self.create_service(
            GripperAction,
            "/robot/gripper_action",
            self.gripper_action_callback,
            callback_group=self._cb_group,
        )

        self.get_state_srv = self.create_service(
            GetRobotState,
            "/robot/get_state",
            self.get_state_callback,
            callback_group=self._cb_group,
        )

        self.enable_arm_srv = self.create_service(
            EnableArm,
            "/robot/enable_arm",
            self.enable_arm_callback,
            callback_group=self._cb_group,
        )
        self.emergency_stop_srv = self.create_service(
            EmergencyStop,
            "/robot/emergency_stop",
            self.emergency_stop_callback,
            callback_group=self._cb_group,
        )
        self.stop_motion_srv = self.create_service(
            StopMotion,
            "/robot/stop_motion",
            self.stop_motion_callback,
            callback_group=self._cb_group,
        )
        self.clear_errors_srv = self.create_service(
            ClearErrors,
            "/robot/clear_errors",
            self.clear_errors_callback,
            callback_group=self._cb_group,
        )
        self.calibrate_force_sensor_srv = self.create_service(
            Trigger,
            "/robot/calibrate_force_sensor",
            self.calibrate_force_sensor_callback,
            callback_group=self._cb_group,
        )
        self.collision_srv = self.create_service(
            SetCollisionDetection,
            "/robot/set_collision_detection",
            self.set_collision_detection_callback,
            callback_group=self._cb_group,
        )

        self.start_cartjog_srv = self.create_service(
            StartCartesianJog,
            "/robot/start_cartesian_jog",
            self.start_cartesian_jog_callback,
            callback_group=self._cb_group,
        )
        self.stop_cartjog_srv = self.create_service(
            StopCartesianJog,
            "/robot/stop_cartesian_jog",
            self.stop_cartesian_jog_callback,
            callback_group=self._cb_group,
        )
        self.start_rtfollow_srv = self.create_service(
            StartRtFollow,
            "/robot/start_rt_follow",
            self.start_rt_follow_callback,
            callback_group=self._cb_group,
        )
        self.stop_rtfollow_srv = self.create_service(
            StopRtFollow,
            "/robot/stop_rt_follow",
            self.stop_rt_follow_callback,
            callback_group=self._cb_group,
        )
        self.start_rt_cart_stream_srv = self.create_service(
            StartRtCartesianStream,
            "/robot/start_rt_cartesian_stream",
            self.start_rt_cartesian_stream_callback,
            callback_group=self._cb_group,
        )
        self.stop_rt_cart_stream_srv = self.create_service(
            StopRtCartesianStream,
            "/robot/stop_rt_cartesian_stream",
            self.stop_rt_cartesian_stream_callback,
            callback_group=self._cb_group,
        )
        # 推荐路径：单段 RT 笛卡尔运动（预规划 + 1kHz 线性插值，与 slice cut 段一致）
        self.move_rt_cart_seg_srv = self.create_service(
            MoveRtCartesianSegment,
            "/robot/move_rt_cartesian_segment",
            self.move_rt_cartesian_segment_callback,
            callback_group=self._cb_group,
        )
        self.move_rt_cart_path_srv = self.create_service(
            MoveRtCartesianPath,
            "/robot/move_rt_cartesian_path",
            self.move_rt_cartesian_path_callback,
            callback_group=self._cb_group,
        )
        self.comfort_srv = self.create_service(
            OptimizeJointComfort,
            "/robot/optimize_joint_comfort",
            self.optimize_joint_comfort_callback,
            callback_group=self._cb_group,
        )

        self.get_logger().info("Robot controller node initialized")

    def _publish_joint_state(self) -> None:
        """发布 /joint_states（radians）。尽量不阻塞主控制。"""
        try:
            joints = None
            try:
                joints = self.controller.get_joint_readout_rad()
                if joints is None:
                    joints = self.controller.get_current_joints()
            except Exception:
                joints = None
            if joints is None:
                return
            arr = np.array(joints, dtype=float).reshape(-1).tolist()
            if len(arr) != 7:
                return
            msg = JointState()
            msg.header.stamp = self.get_clock().now().to_msg()
            msg.name = list(self._joint_names)
            msg.position = [float(x) for x in arr]
            self._joint_state_pub.publish(msg)
        except Exception:
            pass

    def _publish_cartesian_pose(self) -> None:
        """发布 /robot/cartesian_pose（flangeInBase, PoseStamped）。

        数据源优先级（为了达到与 `/joint_states` 同频 ~50Hz）:
          1) 底层 robot.get_cartesian_pose()：直接读 xCore 后台 100Hz UDP pump 缓存的 TCP pose，
             无任何计算；与 /joint_states 源自同一个缓存对象，时间一致。
          2) 退路：用 joints + FK（仅在底层位姿缓存缺失时触发，计算开销大）。
        """
        try:
            msg: Optional[PoseStamped] = None

            robot = getattr(self.controller, "robot", None)
            if robot is not None:
                pose = None
                try:
                    arm_enum = getattr(self.controller, "arm_enum", None)
                    pose = robot.get_cartesian_pose(arm_enum)
                except Exception:
                    pose = None
                if pose is not None:
                    try:
                        pos, euler = pose
                        m = PoseStamped()
                        m.header.stamp = self.get_clock().now().to_msg()
                        m.header.frame_id = "flangeInBase"
                        m.pose.position.x = float(pos.x)
                        m.pose.position.y = float(pos.y)
                        m.pose.position.z = float(pos.z)
                        quat = R.from_euler(
                            "xyz",
                            [float(euler.x), float(euler.y), float(euler.z)],
                        ).as_quat()
                        m.pose.orientation.x = float(quat[0])
                        m.pose.orientation.y = float(quat[1])
                        m.pose.orientation.z = float(quat[2])
                        m.pose.orientation.w = float(quat[3])
                        msg = m
                    except Exception:
                        msg = None

            if msg is None:
                joints = self.controller.get_joint_readout_rad()
                if joints is None:
                    joints = self.controller.get_current_joints()
                current_pose = None
                if joints is not None:
                    jarr = np.array(joints, dtype=float).reshape(-1)
                    if jarr.size == 7:
                        try:
                            current_pose = self.controller.get_pose_from_joints_fk(jarr)
                        except Exception:
                            current_pose = None
                if current_pose is None:
                    current_pose = self.controller.get_current_pose()
                if current_pose is None or len(current_pose) < 6:
                    return
                m = PoseStamped()
                m.header.stamp = self.get_clock().now().to_msg()
                m.header.frame_id = "flangeInBase"
                m.pose.position.x = float(current_pose[0])
                m.pose.position.y = float(current_pose[1])
                m.pose.position.z = float(current_pose[2])
                quat = R.from_euler("xyz", current_pose[3:6]).as_quat()
                m.pose.orientation.x = float(quat[0])
                m.pose.orientation.y = float(quat[1])
                m.pose.orientation.z = float(quat[2])
                m.pose.orientation.w = float(quat[3])
                msg = m

            if msg is not None:
                self._cartesian_pose_pub.publish(msg)
        except Exception:
            pass

    def _pose6_to_pose_msg(self, pose6):
        msg = Pose()
        if pose6 is None or len(pose6) < 6:
            msg.orientation.w = 1.0
            return msg
        msg.position.x = float(pose6[0])
        msg.position.y = float(pose6[1])
        msg.position.z = float(pose6[2])
        quat = R.from_euler("xyz", [float(pose6[3]), float(pose6[4]), float(pose6[5])]).as_quat()
        msg.orientation.x = float(quat[0])
        msg.orientation.y = float(quat[1])
        msg.orientation.z = float(quat[2])
        msg.orientation.w = float(quat[3])
        return msg

    def _pose_stamped_to_pose6(self, msg: PoseStamped):
        quat = [
            float(msg.pose.orientation.x),
            float(msg.pose.orientation.y),
            float(msg.pose.orientation.z),
            float(msg.pose.orientation.w),
        ]
        euler = R.from_quat(quat).as_euler("xyz")
        return [
            float(msg.pose.position.x),
            float(msg.pose.position.y),
            float(msg.pose.position.z),
            float(euler[0]),
            float(euler[1]),
            float(euler[2]),
        ]

    def _sync_rt_cartesian_stream_flags(self, state=None):
        if state is None:
            robot = getattr(self.controller, "robot", None)
            getter = getattr(robot, "get_rt_cartesian_stream_state", None)
            state = getter() if callable(getter) else {}
        with self._rt_cart_stream_lock:
            self._rt_cart_stream_active = bool(state.get("active", False))
            self._rt_cart_stream_last_pose = state.get("target_pose")
            if self._rt_cart_stream_active:
                self._rt_cart_stream_last_msg_time = time.time()
            self._rt_cart_stream_timeout_ms = int(
                state.get("timeout_ms", self._rt_cart_stream_timeout_ms)
            )
        return state

    def _is_rt_cartesian_stream_active(self) -> bool:
        with self._rt_cart_stream_lock:
            return bool(self._rt_cart_stream_active)

    def _stop_cartesian_jog_internal(self):
        self._cartjog_stop.set()
        t = self._cartjog_thread
        if t is not None and t.is_alive():
            t.join(timeout=1.0)
        self._cartjog_thread = None

    def _stop_rt_follow_internal(self):
        self._rtfollow_stop.set()
        t = self._rtfollow_thread
        if t is not None and t.is_alive():
            t.join(timeout=1.0)
        self._rtfollow_thread = None

    def _enter_motion_service(self, name: str):
        with self._motion_srv_lock:
            active = str(getattr(self, "_motion_srv_active", "") or "")
            if active:
                return False, active
            self._motion_srv_active = str(name)
            return True, ""

    def _leave_motion_service(self, name: str):
        with self._motion_srv_lock:
            if str(getattr(self, "_motion_srv_active", "")) == str(name):
                self._motion_srv_active = ""

    def _can_start_rt_cartesian_stream(self):
        t = self._cartjog_thread
        if t is not None and t.is_alive():
            return False, "cartesian_jog_active"
        t = self._rtfollow_thread
        if t is not None and t.is_alive():
            return False, "rt_follow_active"
        active_motion = str(getattr(self, "_motion_srv_active", "") or "")
        if active_motion:
            return False, f"motion_service_active:{active_motion}"
        if self._rt_cart_stream_active:
            return False, "rt_cartesian_stream_active"
        return True, ""

    def _publish_rt_cartesian_stream_status(self):
        try:
            robot = getattr(self.controller, "robot", None)
            getter = getattr(robot, "get_rt_cartesian_stream_state", None)
            if not callable(getter):
                return
            state = getter()
            if state.get("active") and state.get("timed_out"):
                stopper = getattr(robot, "stop_rt_cartesian_stream", None)
                if callable(stopper):
                    stopper(
                        status="timeout",
                        message=(
                            "RT cartesian stream pose setpoint timeout: "
                            f"{state.get('last_target_age_ms', 0.0):.1f} ms"
                        ),
                    )
                    state = getter()
            state = self._sync_rt_cartesian_stream_flags(state)
            msg = RtCartesianStreamStatus()
            msg.header.stamp = self.get_clock().now().to_msg()
            msg.header.frame_id = "flangeInBase"
            msg.active = bool(state.get("active", False))
            msg.state = str(state.get("status", "inactive"))
            msg.use_impedance = bool(state.get("use_impedance", False))
            msg.position_only = bool(state.get("position_only", False))
            msg.timed_out = bool(state.get("timed_out", False))
            msg.timeout_ms = int(state.get("timeout_ms", 0))
            msg.last_target_age_ms = float(state.get("last_target_age_ms", 0.0))
            msg.target_pose = self._pose6_to_pose_msg(state.get("target_pose"))
            msg.message = str(state.get("message", ""))
            self._rt_cart_stream_status_pub.publish(msg)
        except Exception:
            pass

    def rt_cartesian_stream_target_callback(self, msg: PoseStamped):
        try:
            active = self._is_rt_cartesian_stream_active()
            if not active:
                if not getattr(self, "_rt_target_drop_logged", False):
                    self.get_logger().warn("[RT_TARGET] dropped: stream not active")
                    self._rt_target_drop_logged = True
                return
            self._rt_target_drop_logged = False
            frame_id = str(getattr(msg.header, "frame_id", "") or "").strip()
            if frame_id != "flangeInBase":
                self.get_logger().warn(
                    f"[RT_TARGET] dropped: frame_id='{frame_id}', expected flangeInBase"
                )
                return
            robot = getattr(self.controller, "robot", None)
            updater = getattr(robot, "update_rt_cartesian_target", None)
            if not callable(updater):
                self.get_logger().warn("[RT_TARGET] dropped: no updater")
                return
            pose6 = self._pose_stamped_to_pose6(msg)
            ok = updater(pose6)
            if not getattr(self, "_rt_target_count", 0):
                self._rt_target_count = 0
            self._rt_target_count += 1
            if self._rt_target_count <= 3 or self._rt_target_count % 100 == 0:
                self.get_logger().info(
                    f"[RT_TARGET] #{self._rt_target_count} pose6={[round(v,4) for v in pose6]} ok={ok}"
                )
            if ok:
                with self._rt_cart_stream_lock:
                    self._rt_cart_stream_last_pose = pose6
                    self._rt_cart_stream_last_msg_time = time.time()
        except Exception as e:
            self.get_logger().error(f"[RT_TARGET] exception: {e}")

    def start_rt_cartesian_stream_callback(self, request, response):
        try:
            self.get_logger().info("[RT_STREAM] start_rt_cartesian_stream_callback called")
            self._refresh_runtime_modes_from_params()
            robot = getattr(self.controller, "robot", None)
            if robot is None:
                response.success = False
                response.message = "robot not ready"
                self.get_logger().error("[RT_STREAM] robot not ready")
                return response
            self._stop_cartesian_jog_internal()
            self._stop_rt_follow_internal()
            allowed, reason = self._can_start_rt_cartesian_stream()
            if not allowed:
                response.success = False
                response.message = reason
                self.get_logger().error(f"[RT_STREAM] not allowed: {reason}")
                return response
            starter = getattr(robot, "start_rt_cartesian_stream", None)
            if not callable(starter):
                response.success = False
                response.message = "backend does not support RT cartesian stream"
                self.get_logger().error("[RT_STREAM] backend no support")
                return response
            self.get_logger().info(f"[RT_STREAM] calling starter(timeout_ms={request.timeout_ms}, impedance={request.use_impedance})")
            ok = bool(
                starter(
                    timeout_ms=int(request.timeout_ms),
                    use_impedance=bool(request.use_impedance),
                    position_only=bool(request.position_only),
                    stiffness=list(request.stiffness),
                    desired_force=list(request.desired_force),
                )
            )
            state = self._sync_rt_cartesian_stream_flags()
            response.success = ok
            last_err = getattr(robot, "get_last_error", lambda: "failed")()
            response.message = (
                str(state.get("message", "")) or "started"
                if ok
                else last_err
            )
            self.get_logger().info(f"[RT_STREAM] result ok={ok}, message={response.message}, last_err={last_err}")
            return response
        except Exception as e:
            import traceback
            self.get_logger().error(f"[RT_STREAM] exception: {e}")
            traceback.print_exc()
            response.success = False
            response.message = str(e)
            return response

    def stop_rt_cartesian_stream_callback(self, _request, response):
        try:
            robot = getattr(self.controller, "robot", None)
            stopper = getattr(robot, "stop_rt_cartesian_stream", None)
            if not callable(stopper):
                response.success = False
                response.message = "backend does not support RT cartesian stream"
                return response
            ok = bool(stopper())
            state = self._sync_rt_cartesian_stream_flags()
            response.success = ok
            response.message = str(state.get("message", "")) or ("stopped" if ok else "failed")
            return response
        except Exception as e:
            response.success = False
            response.message = str(e)
            return response

    def move_rt_cartesian_segment_callback(self, request, response):
        """单段 RT 笛卡尔运动（推荐路径）。

        - 阻塞直到段执行完成或超时
        - 完成后把当前真实关节同步到 controller._last_target_joints，避免下次 get_state 出现"已重同步"误报
        """
        try:
            self._refresh_runtime_modes_from_params()
            robot = getattr(self.controller, "robot", None)
            mover = getattr(robot, "move_rt_cartesian_segment", None)
            if not callable(mover):
                response.success = False
                response.message = "backend does not support move_rt_cartesian_segment"
                response.executed_steps = 0
                response.elapsed_s = 0.0
                return response

            pose = request.target_pose
            quat = (
                float(pose.orientation.x),
                float(pose.orientation.y),
                float(pose.orientation.z),
                float(pose.orientation.w),
            )
            try:
                if abs(quat[0]) + abs(quat[1]) + abs(quat[2]) + abs(quat[3]) < 1e-6:
                    raise ValueError("zero quaternion")
                euler = R.from_quat(quat).as_euler("xyz")
            except Exception:
                euler = (0.0, 0.0, 0.0)
            target_pose6 = [
                float(pose.position.x),
                float(pose.position.y),
                float(pose.position.z),
                float(euler[0]),
                float(euler[1]),
                float(euler[2]),
            ]

            stiffness_in = list(request.stiffness) if request.stiffness else None
            self.get_logger().info(
                f"[RT_SEG] request: pose6={[round(v,4) for v in target_pose6]} "
                f"duration_s={request.duration_s:.3f} speed_scale={request.speed_scale:.3f} "
                f"max_lin_v={request.max_linear_velocity:.3f} use_impedance={bool(request.use_impedance)}"
            )

            result = mover(
                target_pose6,
                duration_s=float(request.duration_s),
                speed_scale=float(request.speed_scale),
                max_linear_velocity=float(request.max_linear_velocity),
                max_angular_velocity=float(request.max_angular_velocity),
                use_impedance=bool(request.use_impedance),
                stiffness=stiffness_in,
            )

            response.success = bool(result.get("ok", False))
            response.message = str(result.get("message", "") or "")
            response.executed_steps = int(result.get("executed_steps", 0))
            response.elapsed_s = float(result.get("elapsed_s", 0.0))

            try:
                final_joints = result.get("final_joints_rad")
                if final_joints is not None:
                    arm_enum = getattr(self.controller, "arm_enum", None)
                    cache = getattr(self.controller, "_last_target_joints", None)
                    if arm_enum is not None and isinstance(cache, dict):
                        cache[arm_enum] = np.array(list(final_joints), dtype=float)
            except Exception as e:
                self.get_logger().debug(f"[RT_SEG] sync last_target_joints ignored: {e}")

            self.get_logger().info(
                f"[RT_SEG] done: success={response.success} "
                f"steps={response.executed_steps} elapsed={response.elapsed_s:.2f}s "
                f"msg={response.message}"
            )
            return response
        except Exception as e:
            self.get_logger().error(f"[RT_SEG] exception: {e}")
            response.success = False
            response.message = str(e)
            response.executed_steps = 0
            response.elapsed_s = 0.0
            return response

    def move_rt_cartesian_path_callback(self, request, response):
        """多路点连续 RT 笛卡尔（单条折线、中间路点不停）。"""
        try:
            self._refresh_runtime_modes_from_params()
            robot = getattr(self.controller, "robot", None)
            mover = getattr(robot, "move_rt_cartesian_path", None)
            if not callable(mover):
                response.success = False
                response.message = "backend does not support move_rt_cartesian_path"
                response.executed_steps = 0
                response.elapsed_s = 0.0
                return response

            waypoints = list(request.waypoints)
            if not waypoints:
                response.success = False
                response.message = "waypoints 为空"
                response.executed_steps = 0
                response.elapsed_s = 0.0
                return response

            pose6_list: list[list[float]] = []
            for pose in waypoints:
                quat = (
                    float(pose.orientation.x),
                    float(pose.orientation.y),
                    float(pose.orientation.z),
                    float(pose.orientation.w),
                )
                try:
                    if abs(quat[0]) + abs(quat[1]) + abs(quat[2]) + abs(quat[3]) < 1e-6:
                        raise ValueError("zero quaternion")
                    euler = R.from_quat(quat).as_euler("xyz")
                except Exception:
                    euler = (0.0, 0.0, 0.0)
                pose6_list.append(
                    [
                        float(pose.position.x),
                        float(pose.position.y),
                        float(pose.position.z),
                        float(euler[0]),
                        float(euler[1]),
                        float(euler[2]),
                    ]
                )

            stiffness_in = list(request.stiffness) if request.stiffness else None
            self.get_logger().info(
                f"[RT_PATH] request: n={len(pose6_list)} duration_s={request.duration_s:.3f} "
                f"speed_scale={request.speed_scale:.3f}"
            )

            result = mover(
                pose6_list,
                duration_s=float(request.duration_s),
                speed_scale=float(request.speed_scale),
                max_linear_velocity=float(request.max_linear_velocity),
                max_acceleration=float(request.max_acceleration),
                max_angular_velocity=float(request.max_angular_velocity),
                use_impedance=bool(request.use_impedance),
                stiffness=stiffness_in,
            )

            response.success = bool(result.get("ok", False))
            response.message = str(result.get("message", "") or "")
            response.executed_steps = int(result.get("executed_steps", 0))
            response.elapsed_s = float(result.get("elapsed_s", 0.0))

            try:
                final_joints = result.get("final_joints_rad")
                if final_joints is not None:
                    arm_enum = getattr(self.controller, "arm_enum", None)
                    cache = getattr(self.controller, "_last_target_joints", None)
                    if arm_enum is not None and isinstance(cache, dict):
                        cache[arm_enum] = np.array(list(final_joints), dtype=float)
            except Exception as e:
                self.get_logger().debug(f"[RT_PATH] sync last_target_joints ignored: {e}")

            self.get_logger().info(
                f"[RT_PATH] done: success={response.success} "
                f"steps={response.executed_steps} elapsed={response.elapsed_s:.2f}s"
            )
            return response
        except Exception as e:
            self.get_logger().error(f"[RT_PATH] exception: {e}")
            response.success = False
            response.message = str(e)
            response.executed_steps = 0
            response.elapsed_s = 0.0
            return response

    def enable_arm_callback(self, request, response):
        try:
            self._refresh_runtime_modes_from_params()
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
            self._refresh_runtime_modes_from_params()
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

    def stop_motion_callback(self, _request, response):
        """暂停当前运动（不断电）；GUI STOP 默认走此路径。"""
        try:
            self._refresh_runtime_modes_from_params()
            robot = getattr(self.controller, "robot", None)
            if robot is None:
                response.success = False
                response.message = "robot not ready"
                return response
            fn = getattr(robot, "stop_motion_pause", None)
            if not callable(fn):
                response.success = False
                response.message = "stop_motion_pause not supported by backend"
                return response
            ok = bool(fn())
            self._sync_rt_cartesian_stream_flags()
            response.success = ok
            response.message = (
                "motion paused (no power off)" if ok else getattr(robot, "get_last_error", lambda: "failed")()
            )
            return response
        except Exception as e:
            response.success = False
            response.message = str(e)
            return response

    def clear_errors_callback(self, _request, response):
        try:
            self._refresh_runtime_modes_from_params()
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
            self._refresh_runtime_modes_from_params()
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

    # ---------- Cartesian jog ----------
    def stop_cartesian_jog_callback(self, _request, response):
        try:
            self._stop_cartesian_jog_internal()
            response.success = True
            response.message = "stopped"
            return response
        except Exception as e:
            response.success = False
            response.message = str(e)
            return response

    def start_cartesian_jog_callback(self, request, response):
        try:
            if self._is_rt_cartesian_stream_active():
                response.success = False
                response.message = "rt_cartesian_stream_active"
                return response
            # stop existing
            self._stop_cartesian_jog_internal()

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

    # ---------- RT follow (bank-based) ----------
    def stop_rt_follow_callback(self, _request, response):
        try:
            self._stop_rt_follow_internal()
            response.success = True
            response.message = "stopped"
            return response
        except Exception as e:
            response.success = False
            response.message = str(e)
            return response

    def _load_bank(self):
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
            if self._is_rt_cartesian_stream_active():
                response.success = False
                response.message = "rt_cartesian_stream_active"
                return response
            # stop existing
            self._stop_rt_follow_internal()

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
                response.message = f"bank empty (set param joint_bank_file)"
                return response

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

    # ---------- Joint comfort ----------
    def optimize_joint_comfort_callback(self, request, response):
        try:
            # 基于当前末端位姿，用 IK 搜索更“远离限位”的关节解
            pose = self.controller.get_current_pose()
            cur = self.controller.get_current_joints()
            if pose is None or cur is None:
                response.success = False
                response.message = "no pose/joints"
                return response

            margins = list(request.margins_deg)
            if len(margins) != 7:
                margins = [10.0] * 7
            margins_rad = np.radians(np.array(margins, dtype=float))

            fk_func = self.controller.make_fk_func()
            if fk_func is None:
                response.success = False
                response.message = "fk not available"
                return response
            ik = WeightedIK(fk_func)

            # 生成候选 seed：当前 + 随机
            rng = np.random.default_rng()
            from .lbot_catch.config import JOINT_LIMITS_RAD as JL

            def clip(q):
                out = np.array(q, dtype=float)
                for i, (lo, hi) in enumerate(JL):
                    lo2 = lo + float(margins_rad[i])
                    hi2 = hi - float(margins_rad[i])
                    if lo2 >= hi2:
                        lo2, hi2 = lo, hi
                    out[i] = np.clip(out[i], lo2, hi2)
                return out

            def min_dist_deg(q):
                md = float("inf")
                for i, (lo, hi) in enumerate(JL):
                    d = min(q[i] - lo, hi - q[i])
                    d2 = np.degrees(d) - float(margins[i])
                    md = min(md, d2)
                return float(md)

            best = cur.copy()
            best_md = min_dist_deg(best)
            before = best_md
            iters = 0

            seeds = [cur.copy()]
            for _ in range(8):
                s = rng.uniform([lo for lo, hi in JL], [hi for lo, hi in JL])
                seeds.append(clip(s))

            target_pose = np.array(pose, dtype=float)
            for s in seeds:
                q = ik.solve(
                    target_pose,
                    clip(s),
                    mode="balanced",
                    max_iter=int(request.max_iterations) if int(request.max_iterations) > 0 else 80,
                    pos_tolerance=float(request.pose_tolerance_m) if float(request.pose_tolerance_m) > 0 else 0.003,
                    ori_tolerance=float(request.pose_tolerance_rad) if float(request.pose_tolerance_rad) > 0 else np.radians(5.0),
                )
                iters = max(iters, int(getattr(ik, "stats", {}).get("iterations", 0)) if hasattr(ik, "stats") else iters)
                if q is None:
                    continue
                q = clip(q)
                md = min_dist_deg(q)
                if md > best_md + 0.5:
                    best = q
                    best_md = md

            moved = False
            if bool(request.move) and best_md > before + 0.5:
                speed = float(request.speed)
                ok = self.controller.move_to_joints(
                    np.degrees(best),
                    vel_scale=(speed if speed > 0 else 0.4),
                    accel_scale=(speed if speed > 0 else 0.4),
                    confirm=False,
                    skip_validation=True,
                    label="optimize_joint_comfort",
                )
                moved = bool(ok)

            response.success = True
            response.message = "ok" + (" (moved)" if moved else "")
            response.min_distance_before_deg = float(before)
            response.min_distance_after_deg = float(best_md)
            response.all_satisfied = bool(best_md >= 0.0)
            response.iterations = int(iters)
            return response
        except Exception as e:
            response.success = False
            response.message = str(e)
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

    def _refresh_runtime_modes_from_params(self):
        """在回调入口刷新可热更新参数（当前仅工具偏移开关）。"""
        tool_offset = bool(self.get_parameter("enable_tool_offset").value)

        if tool_offset == self._enable_tool_offset:
            return

        self._enable_tool_offset = tool_offset
        ToolOffsetConfig.ENABLED = tool_offset

        self.get_logger().info(
            f"Runtime mode updated: enable_tool_offset={self._enable_tool_offset}"
        )

    def _read_live_pose_xyz_for_log(self):
        """读取当前末端位置（用于运动中进度日志）。"""
        try:
            pose = self.controller.get_current_pose()
            if pose is None:
                return None
            return float(pose[0]), float(pose[1]), float(pose[2])
        except Exception:
            return None

    def _motion_progress_log_loop(self, stop_event: threading.Event, label: str):
        """在运动执行期间周期输出实时位姿。"""
        while not stop_event.wait(timeout=1.0):
            xyz = self._read_live_pose_xyz_for_log()
            if xyz is None:
                self.get_logger().info(f"{label}: 实时位姿读取中...")
                continue
            self.get_logger().info(
                f"{label}: 实时XYZ=({xyz[0]:.3f},{xyz[1]:.3f},{xyz[2]:.3f})"
            )

    def move_cartesian_callback(self, request, response):
        """
        Execute cartesian motion.

        Supports:
        - Position-only motion (orientation free)
        - Full 6-DOF motion (position + orientation)
        """
        motion_entered = False
        try:
            self._refresh_runtime_modes_from_params()
            if self._is_rt_cartesian_stream_active():
                response.success = False
                response.message = "RT cartesian stream active; stop it before move_cartesian"
                return response
            motion_entered, active_motion = self._enter_motion_service("move_cartesian")
            if not motion_entered:
                response.success = False
                response.message = f"motion service already active: {active_motion}"
                return response
            req_label = request.label if request.label else ""
            input_is_flange = req_label.startswith("FLANGE::")
            if input_is_flange:
                req_label = req_label[len("FLANGE::") :]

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
            raw_position = (
                request.target_pose.position.x,
                request.target_pose.position.y,
                request.target_pose.position.z,
            )
            position = (
                float(raw_position[0]),
                float(raw_position[1]),
                float(raw_position[2]),
            )

            # 姿态提示始终解析：
            # - use_orientation=True: 作为 6-DOF 约束
            # - use_orientation=False: 仅用于工具偏移换算方向提示
            quat_input = [
                request.target_pose.orientation.x,
                request.target_pose.orientation.y,
                request.target_pose.orientation.z,
                request.target_pose.orientation.w,
            ]
            quat = [float(v) for v in quat_input]
            euler = R.from_quat(quat).as_euler("xyz")
            orientation = tuple(euler)
            orientation_arg = orientation

            # 对 position-only 场景，若传入单位四元数(0,0,0,1)，
            # 视为“未提供姿态提示”，让下层使用当前姿态做工具偏移换算，
            # 避免把默认姿态误当真实提示导致目标点偏移异常。
            if not request.use_orientation:
                is_identity_quat = (
                    abs(quat_input[0]) < 1e-9
                    and abs(quat_input[1]) < 1e-9
                    and abs(quat_input[2]) < 1e-9
                    and abs(quat_input[3] - 1.0) < 1e-9
                )
                if is_identity_quat:
                    orientation_arg = None

            # Execute motion
            if request.use_orientation:
                self.get_logger().info(
                    f"Moving to cartesian: pos={position}, ori={orientation}"
                    + (" [flangeInBase]" if input_is_flange else "")
                )
            else:
                self.get_logger().info(
                    f"Moving to cartesian: pos={position}, ori_hint={orientation}"
                    + (" [flangeInBase]" if input_is_flange else "")
                )

            plan_only = False
            plan_key = None
            if req_label.startswith("PLAN::"):
                plan_only = True
                plan_key = req_label.split("::", 1)[1].strip()
                self.get_logger().info(
                    f"Planning only (cache): key={plan_key}"
                )

            spd_raw = request.speed if request.speed > 0 else 0.4
            spd = max(0.05, min(float(spd_raw), 1.0))
            accel = max(0.05, min(spd, 0.4))
            self.get_logger().info(
                "调用 move_to_cartesian: "
                f"position_only={not request.use_orientation}, "
                f"speed={spd:.3f}, accel={accel:.3f}"
            )
            import time as _time
            _t0 = _time.time()
            progress_stop = None
            progress_thread = None
            progress_label = req_label if req_label else "move_cartesian"
            if not plan_only:
                progress_stop = threading.Event()
                progress_thread = threading.Thread(
                    target=self._motion_progress_log_loop,
                    args=(progress_stop, progress_label),
                    daemon=True,
                )
                progress_thread.start()
            def _run_cartesian(vel: float, acc: float) -> bool:
                return self.controller.move_to_cartesian(
                    position=position,
                    orientation=orientation_arg,
                    position_only=(not request.use_orientation),
                    vel_scale=vel,
                    accel_scale=acc,
                    label=req_label if req_label else None,
                    z_floor=request.z_floor if request.z_floor != 0.0 else None,
                    skip_validation=request.skip_validation,
                    plan_only=plan_only,
                    plan_key=plan_key,
                    start_joints_override=self._plan_seed_joints if plan_only else None,
                    input_is_flange=input_is_flange,
                )

            try:
                success = _run_cartesian(spd, accel)
                if (not success) and (not plan_only) and (spd > 0.30):
                    retry_spd = max(0.18, min(spd * 0.72, 0.34))
                    retry_accel = max(0.05, min(retry_spd, 0.45))
                    self.get_logger().warn(
                        "首次笛卡尔执行失败，自动降速重试: "
                        f"{spd:.3f}->{retry_spd:.3f}, "
                        f"accel {accel:.3f}->{retry_accel:.3f}"
                    )
                    success = _run_cartesian(retry_spd, retry_accel)
            finally:
                if progress_stop is not None:
                    progress_stop.set()
                if progress_thread is not None:
                    progress_thread.join(timeout=0.2)
            _elapsed = _time.time() - _t0

            if plan_only and success:
                seed = self.controller._last_target_joints.get(self.controller.arm_enum)
                if seed is not None:
                    self._plan_seed_joints = np.array(seed, dtype=float)

            self.get_logger().info(
                f"move_to_cartesian 返回: success={success}, 耗时={_elapsed:.1f}s"
            )

            response.success = success
            if success:
                response.message = "Motion completed"
            else:
                backend_err = ""
                try:
                    if (
                        self.controller is not None
                        and self.controller.robot is not None
                        and hasattr(self.controller.robot, "get_last_error")
                    ):
                        backend_err = str(self.controller.robot.get_last_error() or "").strip()
                except Exception:
                    backend_err = ""
                response.message = (
                    f"Motion failed: {backend_err}" if backend_err else "Motion failed"
                )

        except Exception as e:
            self.get_logger().error(f"Cartesian motion failed: {e}")
            response.success = False
            response.message = f"Error: {str(e)}"
        finally:
            if motion_entered:
                self._leave_motion_service("move_cartesian")

        return response

    def move_joints_callback(self, request, response):
        """Execute joint space motion."""
        motion_entered = False
        try:
            if self._is_rt_cartesian_stream_active():
                response.success = False
                response.message = "RT cartesian stream active; stop it before move_joints"
                return response
            motion_entered, active_motion = self._enter_motion_service("move_joints")
            if not motion_entered:
                response.success = False
                response.message = f"motion service already active: {active_motion}"
                return response
            # Convert radians to degrees (RobotController expects degrees)
            target_joints_deg = np.degrees(request.target_joints)

            self.get_logger().info(f"Moving to joints: {target_joints_deg}")

            spd_raw = request.speed if request.speed > 0 else 0.4
            spd = max(0.05, min(float(spd_raw), 1.0))
            accel = max(0.05, min(spd, 0.4))
            # 预运动/预热等小幅安全运动跳过奇异性验证
            if request.label:
                label_lower = request.label.lower()
                skip_val = (
                    request.label.startswith('pre_motion') or
                    ('prewarm' in label_lower)
                )
            else:
                skip_val = False
            def _run_joints(vel: float, acc: float) -> bool:
                return self.controller.move_to_joints(
                    target_joints_deg=target_joints_deg,
                    label=request.label if request.label else None,
                    vel_scale=vel,
                    accel_scale=acc,
                    skip_validation=skip_val,
                )

            success = _run_joints(spd, accel)
            if (not success) and (spd > 0.30):
                retry_spd = max(0.18, min(spd * 0.72, 0.34))
                retry_accel = max(0.05, min(retry_spd, 0.45))
                self.get_logger().warn(
                    "首次关节执行失败，自动降速重试: "
                    f"{spd:.3f}->{retry_spd:.3f}, "
                    f"accel {accel:.3f}->{retry_accel:.3f}"
                )
                success = _run_joints(retry_spd, retry_accel)

            response.success = success
            if success:
                response.message = "Motion completed"
            else:
                backend_err = ""
                try:
                    if (
                        self.controller is not None
                        and self.controller.robot is not None
                        and hasattr(self.controller.robot, "get_last_error")
                    ):
                        backend_err = str(self.controller.robot.get_last_error() or "").strip()
                except Exception:
                    backend_err = ""
                response.message = (
                    f"Motion failed: {backend_err}" if backend_err else "Motion failed"
                )

        except Exception as e:
            self.get_logger().error(f"Joint motion failed: {e}")
            response.success = False
            response.message = f"Error: {str(e)}"
        finally:
            if motion_entered:
                self._leave_motion_service("move_joints")

        return response

    def move_joint_sequence_callback(self, request, response):
        """Execute a queued joint-space sequence."""
        motion_entered = False
        try:
            if self._is_rt_cartesian_stream_active():
                response.success = False
                response.message = "RT cartesian stream active; stop it before move_joint_sequence"
                return response
            motion_entered, active_motion = self._enter_motion_service("move_joint_sequence")
            if not motion_entered:
                response.success = False
                response.message = f"motion service already active: {active_motion}"
                return response

            flat = list(request.target_joints_flat)
            if len(flat) == 0 or len(flat) % 7 != 0:
                response.success = False
                response.message = "target_joints_flat must contain 7*N values"
                return response
            # Request uses radians, matching MoveJoints.srv. RobotController expects degrees.
            target_joint_sequence_deg = [
                np.degrees(flat[i:i + 7]) for i in range(0, len(flat), 7)
            ]

            spd_raw = request.speed if request.speed > 0 else 0.4
            spd = max(0.05, min(float(spd_raw), 1.0))
            accel = max(0.05, min(spd, 0.4))
            zone_mm = max(0, int(request.zone_mm))

            self.get_logger().info(
                f"Moving joint sequence: points={len(target_joint_sequence_deg)} speed={spd:.3f} zone_mm={zone_mm} "
                f"final_deg={np.round(target_joint_sequence_deg[-1], 1).tolist()}"
            )

            success = self.controller.move_joint_sequence(
                target_joint_sequence_deg=target_joint_sequence_deg,
                label=request.label if request.label else None,
                vel_scale=spd,
                accel_scale=accel,
                zone_mm=zone_mm,
            )

            response.success = success
            if success:
                response.message = "Motion completed"
            else:
                backend_err = ""
                try:
                    if (
                        self.controller is not None
                        and self.controller.robot is not None
                        and hasattr(self.controller.robot, "get_last_error")
                    ):
                        backend_err = str(self.controller.robot.get_last_error() or "").strip()
                except Exception:
                    backend_err = ""
                response.message = (
                    f"Motion failed: {backend_err}" if backend_err else "Motion failed"
                )
        except Exception as e:
            self.get_logger().error(f"Joint sequence motion failed: {e}")
            response.success = False
            response.message = f"Error: {str(e)}"
        finally:
            if motion_entered:
                self._leave_motion_service("move_joint_sequence")

        return response

    def gripper_action_callback(self, request, response):
        """Execute gripper action."""
        try:
            action_name = request.action_name

            self.get_logger().info(f"Executing gripper action: {action_name}")
            cmd, payload = self._parse_gripper_command(action_name)

            if cmd == "action":
                success = self.controller.hand_action(str(payload))
                response.success = success
                response.message = (
                    f"Action '{payload}' completed"
                    if success
                    else (
                        f"Action '{payload}' failed: {self._describe_hand_failure()}"
                        if self._describe_hand_failure()
                        else f"Action '{payload}' failed"
                    )
                )
            elif cmd == "position":
                success = self.controller.hand_set_position(payload)
                response.success = success
                response.message = (
                    "Position command completed"
                    if success
                    else (
                        f"Position command failed: {self._describe_hand_failure()}"
                        if self._describe_hand_failure()
                        else "Position command failed"
                    )
                )
            elif cmd == "velocity":
                success = self.controller.hand_set_velocity(payload)
                response.success = success
                response.message = (
                    "Velocity command completed"
                    if success
                    else (
                        f"Velocity command failed: {self._describe_hand_failure()}"
                        if self._describe_hand_failure()
                        else "Velocity command failed"
                    )
                )
            elif cmd == "effort":
                success = self.controller.hand_set_effort(payload)
                response.success = success
                response.message = (
                    "Effort command completed"
                    if success
                    else (
                        f"Effort command failed: {self._describe_hand_failure()}"
                        if self._describe_hand_failure()
                        else "Effort command failed"
                    )
                )
            elif cmd == "snapshot":
                snapshot = self.controller.hand_get_snapshot()
                response.success = snapshot is not None
                response.message = (
                    json.dumps(snapshot, ensure_ascii=False)
                    if snapshot is not None
                    else "Snapshot unavailable"
                )
            elif cmd == "list_actions":
                actions = self.controller.hand_list_actions()
                response.success = True
                response.message = json.dumps(actions, ensure_ascii=False)
            else:
                response.success = False
                response.message = f"Unsupported gripper command: {cmd}"

        except Exception as e:
            self.get_logger().error(f"Gripper action failed: {e}")
            response.success = False
            response.message = f"Error: {str(e)}"

        return response

    @staticmethod
    def _parse_gripper_command(action_name: str):
        """解析 gripper action 字符串命令。

        支持格式：
        - 兼容旧行为：`张开` / `抓取草莓2.0`（默认当作 action）
        - `action:<动作名>`
        - `position:[10个值]`
        - `velocity:[10个值]`
        - `effort:[10个值]`
        - `snapshot`
        - `list_actions`
        """
        text = (action_name or "").strip()
        if not text:
            raise ValueError("Empty gripper action")

        lowered = text.lower()
        if lowered == "snapshot":
            return "snapshot", None
        if lowered == "list_actions":
            return "list_actions", None

        if ":" not in text:
            return "action", text

        head, tail = text.split(":", 1)
        cmd = head.strip().lower()
        payload = tail.strip()

        if cmd == "action":
            return "action", payload

        if cmd in ("position", "velocity", "effort"):
            try:
                values = json.loads(payload)
            except json.JSONDecodeError:
                # 兼容 Python 风格列表字符串（例如单引号）
                values = ast.literal_eval(payload)
            if not isinstance(values, list):
                raise ValueError(f"{cmd} payload must be list")
            return cmd, values

        # 未知前缀时，退回旧行为（将整段当动作名）
        return "action", text

    def _describe_hand_failure(self) -> str:
        """返回手爪失败原因，便于上层快速定位。"""
        hand = getattr(self.controller, "hand", None)
        if hand is None:
            try:
                enabled = bool(self.get_parameter("enable_internal_hand").value)
            except Exception:
                enabled = True
            if not enabled:
                return "internal hand disabled (set enable_internal_hand:=true)"
            return "hand controller not initialized (check CAN/model/config)"

        if hasattr(hand, "describe_status"):
            try:
                detail = str(hand.describe_status() or "").strip()
                if detail:
                    return detail
            except Exception:
                pass

        detail = str(getattr(hand, "last_error", "") or "").strip()
        return detail

    def get_state_callback(self, request, response):
        """Get current robot state."""
        try:
            self._refresh_runtime_modes_from_params()

            # 关节：优先 UDP/API 直读，避免「过时 UDP → 回退缓存」导致 Record 与真机不一致
            current_joints = self.controller.get_joint_readout_rad()
            if current_joints is None:
                current_joints = self.controller.get_current_joints()
            if current_joints is not None:
                response.joint_positions = current_joints.tolist()
            else:
                response.joint_positions = []

            # 与 RT Cartesian path 同源：优先使用 SDK 原生 flangeInBase/posture。
            # Phase3/5 以当前法兰位姿为相对运动 anchor；若这里优先 FK，
            # 会和 RT path 内部 posture(flangeInBase) anchor 不一致，导致首段大跳。
            current_pose = self.controller.get_current_pose()
            if current_joints is not None:
                jarr = np.array(current_joints, dtype=float).reshape(-1)
                if current_pose is None and jarr.size == 7:
                    try:
                        current_pose = self.controller.get_pose_from_joints_fk(jarr)
                    except Exception:
                        current_pose = None

            # 统一状态接口语义：始终返回 flangeInBase 位姿。
            if current_pose is not None:
                response.cartesian_pose.position.x = float(current_pose[0])
                response.cartesian_pose.position.y = float(current_pose[1])
                response.cartesian_pose.position.z = float(current_pose[2])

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

    def calibrate_force_sensor_callback(self, request, response):
        """Calibrate xCore force/torque sensor zero while the arm is stationary."""
        _ = request
        try:
            self._refresh_runtime_modes_from_params()
            self.get_logger().info("Calibrating force/torque sensor zero...")
            ok = self.controller.calibrate_force_sensor()
            response.success = bool(ok)
            response.message = "force sensor calibrated" if ok else "force sensor calibration failed"
            if ok:
                self.get_logger().info("Force/torque sensor calibration complete")
            else:
                self.get_logger().error(response.message)
        except Exception as e:
            response.success = False
            response.message = f"Error: {e}"
            self.get_logger().error(f"Force sensor calibration failed: {e}")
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
    executor = None
    try:
        node = RobotControllerNode()
        executor = MultiThreadedExecutor()
        executor.add_node(node)
        executor.spin()
    except KeyboardInterrupt:
        pass
    except Exception as e:
        print(f"Error: {e}")
    finally:
        if executor is not None:
            try:
                executor.shutdown()
            except Exception:
                pass
        if node is not None:
            node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
