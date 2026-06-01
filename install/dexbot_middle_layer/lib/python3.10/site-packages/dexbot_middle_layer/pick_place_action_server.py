#!/usr/bin/env python3
"""
Pick-Place Action Server - Task Orchestration
==============================================

ROS2 action server for pick-and-place tasks.
Coordinates perception, planning, and control nodes.

Actions:
    /pick_place (dexbot_interfaces_mid/PickPlace): Execute pick-place task

Optimizations:
    - 3.4 减少中间路点：APPROACHING 前检查当前高度，已在安全高度则跳过接近点运动
    - 2.4 IK 流水线化：后台线程预计算后续阶段 IK，运动时优先用关节角直接运动
    - 4.3 路点融合：lift→move_to_place 合并为直接横移（同高度时）

Author: Dexbot Team
Date: 2026-02
"""

import asyncio
import math
import uuid
from concurrent.futures import ThreadPoolExecutor, Future as ThreadFuture
from typing import Optional, Dict, List

import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer, CancelResponse, GoalResponse
from rclpy.callback_groups import ReentrantCallbackGroup
from enum import Enum
import yaml
import os
from ament_index_python.packages import get_package_share_directory

from dexbot_interfaces_mid.action import PickPlace
from dexbot_interfaces_mid.msg import ObjectStateArray, GraspResult
from dexbot_interfaces_low.srv import MoveCartesian, MoveJoints, GripperAction, GetRobotState, ComputeIK
from geometry_msgs.msg import Pose


class TaskState(Enum):
    """Pick-place task states."""

    IDLE = 0
    DETECTING = 1
    PLANNING_GRASP = 2
    PRE_MOTION = 3       # 预运动：避开桌边，到达安全初始位置
    APPROACHING = 4
    GRASPING = 5
    LIFTING = 6
    MOVING_TO_PLACE = 7
    PLACING = 8
    RETRACTING = 9
    COMPLETED = 10
    FAILED = 11


class PickPlaceActionServer(Node):
    """
    ROS2 action server for pick-and-place orchestration.

    Implements a state machine that coordinates:
    - Object detection (perception)
    - Grasp planning (planning)
    - Trajectory execution (control)

    优化特性:
    - 3.4 减少中间路点：已在安全高度时跳过接近点运动
    - 2.4 IK 流水线化：后台线程预计算后续阶段 IK，运动时优先用关节角
    - 4.3 路点融合：lift→move_to_place 同高度时合并为一次运动
    """

    # 安全高度判断阈值（m），当前 z 与接近点 z 差值小于此值时认为已在安全高度
    SAFE_HEIGHT_TOLERANCE = 0.03

    def __init__(self):
        super().__init__("pick_place_action_server")

        self.get_logger().info("Initializing pick-place action server")

        self.declare_parameter("gripper_config", "config/gripper_actions.yaml")
        self.declare_parameter("default_fruit_type", "strawberry")
        self.declare_parameter("arm_type", "right")
        # 是否启用 IK 预计算（2.4）
        self.declare_parameter("enable_ik_pipeline", True)
        # 是否启用路点跳过（3.4）
        self.declare_parameter("enable_waypoint_skip", True)
        # 是否启用路点融合（4.3）— 默认关闭，lift 和 move_to_place 需分开执行
        self.declare_parameter("enable_waypoint_merge", False)
        # 预运动参数（默认值为右臂，左臂自动镜像 Y 轴）
        self.declare_parameter("ready_x", 0.30)
        self.declare_parameter("ready_y", -0.35)
        self.declare_parameter("ready_z", 0.0)
        self.declare_parameter("j2_swing_angle", -1.047)
        # 抓取阶段：目标上方悬停高度（m）
        self.declare_parameter("grasp_hover_height", 0.10)
        # 抓取顺序是否强制“先到上方再下放抓取”
        self.declare_parameter("force_approach_before_grasp", True)
        # 放置阶段：放置点上方悬停高度（m）
        self.declare_parameter("place_hover_height", 0.10)
        # 放置阶段：对输入 place_pose.z 的上抬补偿（m，正值更高）
        self.declare_parameter("place_z_offset", 0.02)
        # 放置阶段：从悬停点到放置点的最大允许下探距离（m）
        self.declare_parameter("place_max_descent", 0.09)
        # 放置阶段：Z 下限保护相对放置点的裕量（m）
        self.declare_parameter("place_z_floor_margin", 0.005)

        gripper_config_path = self.get_parameter("gripper_config").value
        self.default_fruit_type = self.get_parameter("default_fruit_type").value
        self._arm_type = self.get_parameter("arm_type").value
        self._enable_ik_pipeline = self.get_parameter("enable_ik_pipeline").value
        self._enable_waypoint_skip = self.get_parameter("enable_waypoint_skip").value
        self._enable_waypoint_merge = self.get_parameter("enable_waypoint_merge").value
        self._ready_x = self.get_parameter("ready_x").value
        self._ready_y = self.get_parameter("ready_y").value
        self._ready_z = self.get_parameter("ready_z").value
        self._j2_swing_angle = self.get_parameter("j2_swing_angle").value
        self._grasp_hover_height = max(
            0.03, float(self.get_parameter("grasp_hover_height").value)
        )
        self._force_approach_before_grasp = bool(
            self.get_parameter("force_approach_before_grasp").value
        )
        self._place_hover_height = max(
            0.03, float(self.get_parameter("place_hover_height").value)
        )
        self._place_z_offset = float(self.get_parameter("place_z_offset").value)
        self._place_max_descent = max(
            0.01, float(self.get_parameter("place_max_descent").value)
        )
        self._place_z_floor_margin = max(
            0.0, float(self.get_parameter("place_z_floor_margin").value)
        )

        # 左臂自动镜像：Y 轴取反，J2 外展角取反
        if self._arm_type == 'left':
            self._ready_y = -self._ready_y
            self._j2_swing_angle = -self._j2_swing_angle
            self.get_logger().info(
                f"左臂模式: ready_y={self._ready_y:.2f}, j2_swing={self._j2_swing_angle:.2f}"
            )

        self._load_gripper_config(gripper_config_path)

        self.current_state = TaskState.IDLE
        self.detected_objects = None

        # [2.4] IK 预计算线程池和缓存
        self._ik_executor = ThreadPoolExecutor(max_workers=2, thread_name_prefix='ik_precompute')
        self._ik_cache: Dict[str, ThreadFuture] = {}

        # Create subscribers
        self.objects_sub = self.create_subscription(
            ObjectStateArray, "/objects_with_pose", self.objects_callback, 10
        )

        # Create publishers for evaluation system (diagnostic output)
        self.grasp_result_pub = self.create_publisher(GraspResult, "/grasp/result", 10)

        # Create service clients for robot control
        self.move_cartesian_client = self.create_client(
            MoveCartesian, "/robot/move_cartesian"
        )
        self.gripper_action_client = self.create_client(
            GripperAction, "/robot/gripper_action"
        )
        # [3.4] 获取机器人当前状态，用于判断是否跳过接近点
        self.get_state_client = self.create_client(
            GetRobotState, "/robot/get_state"
        )
        # [2.4] IK 求解服务，用于预计算关节角
        self.compute_ik_client = self.create_client(
            ComputeIK, "/dexbot/motion/compute_ik"
        )
        # [2.4] 关节空间运动服务，用于直接发送预计算的关节角
        self.move_joints_client = self.create_client(
            MoveJoints, "/robot/move_joints"
        )

        # Wait for services（核心服务必须等待，辅助服务非阻塞）
        self.get_logger().info("Waiting for robot controller services...")
        self.move_cartesian_client.wait_for_service(timeout_sec=10.0)
        self.gripper_action_client.wait_for_service(timeout_sec=10.0)
        self.get_logger().info("Robot controller services available")

        # 辅助服务：非阻塞等待，不可用时降级到原有逻辑
        self._get_state_available = self.get_state_client.wait_for_service(timeout_sec=2.0)
        self._compute_ik_available = self.compute_ik_client.wait_for_service(timeout_sec=2.0)
        self._move_joints_available = self.move_joints_client.wait_for_service(timeout_sec=2.0)

        if not self._get_state_available:
            self.get_logger().warn("GetRobotState 服务不可用，路点跳过优化将禁用")
        if not self._compute_ik_available:
            self.get_logger().warn("ComputeIK 服务不可用，IK 预计算优化将禁用")
        if not self._move_joints_available:
            self.get_logger().warn("MoveJoints 服务不可用，IK 预计算优化将禁用")

        # Create action server
        self._callback_group = ReentrantCallbackGroup()
        self._action_server = ActionServer(
            self,
            PickPlace,
            "/pick_place",
            execute_callback=self.execute_callback,
            goal_callback=self.goal_callback,
            cancel_callback=self.cancel_callback,
            callback_group=self._callback_group,
        )

        self.get_logger().info(
            f"Pick-place action server initialized "
            f"(ik_pipeline={self._enable_ik_pipeline}, "
            f"waypoint_skip={self._enable_waypoint_skip}, "
            f"waypoint_merge={self._enable_waypoint_merge}, "
            f"grasp_hover={self._grasp_hover_height:.3f}m, "
            f"place_hover={self._place_hover_height:.3f}m, "
            f"place_z_offset={self._place_z_offset:.3f}m, "
            f"force_approach={self._force_approach_before_grasp})"
        )

    def _load_gripper_config(self, config_path):
        """Load gripper action configuration from YAML file."""
        try:
            if not os.path.isabs(config_path):
                pkg_share = get_package_share_directory("dexbot_middle_layer")
                config_path = os.path.join(pkg_share, config_path)

            if not os.path.exists(config_path):
                self.get_logger().warn(
                    f"Gripper config not found: {config_path}, using defaults"
                )
                self._use_default_gripper_config()
                return

            with open(config_path, "r") as f:
                config = yaml.safe_load(f)

            self.gripper_actions = config.get("gripper_actions", {})
            self.fruit_type_mapping = config.get("fruit_type_mapping", {})
            self.default_grasp_action = config.get("default_grasp", "抓取草莓2.0")

            self.get_logger().info(
                f"Loaded gripper config: {len(self.gripper_actions)} actions, "
                f"{len(self.fruit_type_mapping)} fruit types"
            )
        except Exception as e:
            self.get_logger().error(f"Failed to load gripper config: {e}")
            self._use_default_gripper_config()

    def _use_default_gripper_config(self):
        """Use default hardcoded gripper configuration."""
        self.gripper_actions = {
            "prepare": "准备抓握",
            "grasp_strawberry": "抓取草莓2.0",
            "open": "张开",
            "release": "半抓握",
        }
        self.fruit_type_mapping = {
            "strawberry": "grasp_strawberry",
            "unknown": "grasp_strawberry",
        }
        self.default_grasp_action = "抓取草莓2.0"

    def get_gripper_action(self, action_key, fruit_type=None):
        """
        Get gripper action name from configuration.

        Args:
            action_key: Action key (e.g., 'prepare', 'grasp_strawberry')
            fruit_type: Optional fruit type for automatic mapping

        Returns:
            str: Gripper action name
        """
        if fruit_type and fruit_type in self.fruit_type_mapping:
            action_key = self.fruit_type_mapping[fruit_type]
        if action_key in self.gripper_actions:
            return self.gripper_actions[action_key]

        # 关键动作缺失时不要回退到抓取动作，避免“prepare 被跳过”的错觉。
        if action_key == "prepare":
            self.get_logger().warn(
                "gripper_actions 缺少 'prepare'，回退为 '准备抓握'。"
            )
            return "准备抓握"
        if action_key == "release":
            self.get_logger().warn(
                "gripper_actions 缺少 'release'，回退为 '半抓握'。"
            )
            return "半抓握"
        if action_key == "open":
            self.get_logger().warn(
                "gripper_actions 缺少 'open'，回退为 '张开'。"
            )
            return "张开"

        return self.default_grasp_action

    def objects_callback(self, msg):
        """Store latest detected objects."""
        self.detected_objects = msg

    def goal_callback(self, goal_request):
        """Handle new goal requests."""
        if self.current_state != TaskState.IDLE:
            self.get_logger().warn("Already executing task, rejecting new goal")
            return GoalResponse.REJECT

        self.get_logger().info("Accepting new pick-place goal")
        return GoalResponse.ACCEPT

    def cancel_callback(self, goal_handle):
        """Handle cancellation requests."""
        self.get_logger().info("Received cancel request")
        return CancelResponse.ACCEPT

    # ==================== [2.4] IK 流水线化 ====================

    def _submit_ik_precompute(self, key: str, target_pose: Pose, seed_state: Optional[List[float]] = None):
        """
        提交 IK 预计算任务到后台线程池。

        Args:
            key: 缓存键名（如 'approach', 'grasp', 'lift' 等）
            target_pose: 目标位姿
            seed_state: 种子关节角（可选）
        """
        if not (self._enable_ik_pipeline and self._compute_ik_available and self._move_joints_available):
            return

        def _compute():
            """在后台线程中等待 ComputeIK 服务结果。"""
            req = ComputeIK.Request()
            req.target_pose = target_pose
            if seed_state:
                req.seed_state = seed_state
            req.position_tolerance = 0.002
            # 抓取阶段保持严格姿态；放置相关阶段放宽姿态容差以提升可达率。
            if key in ("grasp",):
                req.orientation_tolerance = 0.02
            elif key in ("approach", "lift"):
                req.orientation_tolerance = 0.04
            else:
                req.orientation_tolerance = 0.10

            future = self.compute_ik_client.call_async(req)
            # 轮询等待 future 完成（不能用 spin_until_future_complete，
            # 因为主线程已在 spin 同一个节点，重复 spin 会冲突）
            import time as _time
            deadline = _time.monotonic() + 2.0
            while not future.done() and _time.monotonic() < deadline:
                _time.sleep(0.01)

            if future.done() and future.result() is not None:
                resp = future.result()
                if resp.success and len(resp.joint_positions) > 0:
                    return list(resp.joint_positions)
            return None

        self._ik_cache[key] = self._ik_executor.submit(_compute)
        self.get_logger().debug(f"[IK 流水线] 提交预计算: {key}")

    async def _get_precomputed_ik(self, key: str, timeout: float = 0.5) -> Optional[List[float]]:
        """
        获取预计算的 IK 结果。

        Args:
            key: 缓存键名
            timeout: 最大等待时间（秒），超时则放弃预计算结果

        Returns:
            关节角列表，或 None（预计算失败/超时/未提交）
        """
        if key not in self._ik_cache:
            return None

        future = self._ik_cache.pop(key)
        if future.done():
            try:
                return future.result()
            except Exception:
                return None

        # 异步等待后台线程完成
        elapsed = 0.0
        while not future.done() and elapsed < timeout:
            await asyncio.sleep(0.02)
            elapsed += 0.02

        if future.done():
            try:
                return future.result()
            except Exception:
                return None

        self.get_logger().debug(f"[IK 流水线] 预计算超时: {key}，回退到笛卡尔运动")
        future.cancel()
        return None

    def _clear_ik_cache(self):
        """清空 IK 预计算缓存（任务结束时调用）。"""
        for key, future in self._ik_cache.items():
            future.cancel()
        self._ik_cache.clear()

    async def _move_with_precomputed_ik(
        self, key: str, target_pose: Pose, use_orientation: bool = True,
        speed: float = 0.2, label: str = '', z_floor: float = 0.0
    ) -> bool:
        """
        优先使用预计算的 IK 结果进行关节空间运动，失败则回退到笛卡尔运动。

        Args:
            key: IK 缓存键名
            target_pose: 目标位姿（回退用）
            use_orientation: 是否约束姿态
            speed: 速度因子
            label: 日志标签
            z_floor: Z 下限保护 (m)，0 表示不启用

        Returns:
            bool: 运动是否成功
        """
        joint_positions = await self._get_precomputed_ik(key)

        if joint_positions is not None:
            self.get_logger().info(f"[IK 流水线] 使用预计算关节角运动: {key}")
            success = await self.call_move_joints(joint_positions, speed=speed, label=label)
            if success:
                return True
            self.get_logger().warn(f"[IK 流水线] 关节运动失败，回退到笛卡尔运动: {key}")

        # 回退到笛卡尔运动
        return await self.call_move_cartesian(target_pose, use_orientation=use_orientation, speed=speed, z_floor=z_floor)

    # ==================== [3.4] 路点跳过判断 ====================

    async def call_get_state(self) -> Optional[Pose]:
        """
        查询机器人当前末端位姿。

        Returns:
            当前位姿 Pose，或 None（服务不可用/调用失败）
        """
        if not self._get_state_available:
            return None

        request = GetRobotState.Request()
        future = self.get_state_client.call_async(request)

        while not future.done():
            await asyncio.sleep(0.01)

        response = future.result()
        if response is not None and response.success:
            return response.cartesian_pose
        return None

    async def call_get_full_state(self):
        """
        查询机器人完整状态（关节角 + 末端位姿）。

        Returns:
            (joint_positions, cartesian_pose) 或 (None, None)
        """
        if not self._get_state_available:
            return None, None

        request = GetRobotState.Request()
        future = self.get_state_client.call_async(request)

        while not future.done():
            await asyncio.sleep(0.01)

        response = future.result()
        if response is not None and response.success:
            return list(response.joint_positions), response.cartesian_pose
        return None, None

    def _is_at_safe_height(self, current_pose: Pose, approach_pose: Pose) -> bool:
        """
        判断当前位姿是否已在接近点的安全高度附近。

        条件：z 方向差值小于阈值，且 xy 方向距离不太远（避免从远处直接下降）。
        """
        dz = abs(current_pose.position.z - approach_pose.position.z)
        dx = abs(current_pose.position.x - approach_pose.position.x)
        dy = abs(current_pose.position.y - approach_pose.position.y)
        xy_dist = math.sqrt(dx * dx + dy * dy)

        # z 方向已在安全高度，且 xy 距离在合理范围内（< 5cm）
        return dz < self.SAFE_HEIGHT_TOLERANCE and xy_dist < 0.05

    # ==================== 核心执行逻辑 ====================

    def execute_callback(self, goal_handle):
        """同步入口：创建事件循环运行异步逻辑。"""
        return asyncio.run(self._execute_callback_async(goal_handle))

    async def _execute_callback_async(self, goal_handle):
        """Execute pick-place task."""
        goal = goal_handle.request
        feedback_msg = PickPlace.Feedback()
        # 任务速度：支持外部 speed_scaling，做限幅以平衡效率和可达性稳定。
        task_speed = float(goal.speed_scaling) if goal.speed_scaling > 0.0 else 0.30
        task_speed = max(0.18, min(task_speed, 0.45))
        pre_motion_speed = max(0.16, min(task_speed * 0.75, 0.28))
        # 抓取阶段要求姿态精确，放置阶段优先可达性（仅位置约束）。
        pick_use_orientation = False
        place_use_orientation = False
        self.get_logger().info(
            f"任务速度配置: task_speed={task_speed:.3f}, "
            f"pre_motion_speed={pre_motion_speed:.3f}"
        )

        # Track start time for evaluation
        start_time = self.get_clock().now()

        self.get_logger().info(
            f"Starting pick-place task: pick from ({goal.grasp_candidate.grasp_pose.position.x:.3f}, "
            f"{goal.grasp_candidate.grasp_pose.position.y:.3f}, {goal.grasp_candidate.grasp_pose.position.z:.3f})"
        )

        try:
            # State 1: Object Detection
            self.current_state = TaskState.DETECTING
            feedback_msg.current_phase = "detecting"
            feedback_msg.progress = 0.1
            goal_handle.publish_feedback(feedback_msg)

            if not await self.wait_for_objects(timeout=5.0):
                raise RuntimeError("No objects detected")

            self.get_logger().info(
                f"Detected {len(self.detected_objects.objects)} objects"
            )

            # State 2: Grasp Planning
            self.current_state = TaskState.PLANNING_GRASP
            feedback_msg.current_phase = "planning_grasp"
            feedback_msg.progress = 0.2
            goal_handle.publish_feedback(feedback_msg)

            # 抓取策略：保留感知输出的位置，姿态使用标定验证的朝向
            grasp_pose = Pose()
            grasp_pose.position = goal.grasp_candidate.grasp_pose.position
            # 姿态：欧拉角 (rx=-0.9, ry=-0.05, rz=2.0)
            grasp_pose.orientation.x = -0.2159989137
            grasp_pose.orientation.y = -0.3780580781
            grasp_pose.orientation.z = 0.7515886310
            grasp_pose.orientation.w = 0.4955109369
            self.get_logger().info(
                f"Grasp plan: pos=({grasp_pose.position.x:.3f}, "
                f"{grasp_pose.position.y:.3f}, {grasp_pose.position.z:.3f}), "
                f"orientation=top-down"
            )

            # 预计算所有阶段的位姿
            approach_pose = Pose()
            approach_pose.position.x = grasp_pose.position.x
            approach_pose.position.y = grasp_pose.position.y
            approach_pose.position.z = grasp_pose.position.z + self._grasp_hover_height
            approach_pose.orientation = grasp_pose.orientation

            lift_pose = Pose()
            lift_pose.position.x = grasp_pose.position.x
            lift_pose.position.y = grasp_pose.position.y
            lift_pose.position.z = grasp_pose.position.z + self._grasp_hover_height
            lift_pose.orientation = grasp_pose.orientation

            # 放置目标安全修正：
            # 1) 先按 place_z_offset 整体上抬，防止末端探得过深
            # 2) 再限制“从悬停到下放”的最大下探量，避免贴桌硬碰
            place_pose = Pose()
            place_pose.position.x = goal.place_pose.position.x
            place_pose.position.y = goal.place_pose.position.y
            requested_place_z = goal.place_pose.position.z + self._place_z_offset
            min_place_z = requested_place_z + (
                self._place_hover_height - self._place_max_descent
            )
            place_pose.position.z = max(requested_place_z, min_place_z)
            place_pose.orientation = goal.place_pose.orientation
            if place_pose.position.z > requested_place_z + 1e-6:
                self.get_logger().warn(
                    "放置点下探过深，已自动上调: "
                    f"requested_z={requested_place_z:.3f} -> safe_z={place_pose.position.z:.3f}"
                )

            place_approach_pose = Pose()
            place_approach_pose.position.x = place_pose.position.x
            place_approach_pose.position.y = place_pose.position.y
            place_approach_pose.position.z = (
                place_pose.position.z + self._place_hover_height
            )
            place_approach_pose.orientation = place_pose.orientation

            # [2.4] 在规划阶段就提交所有已知位姿的 IK 预计算
            self._submit_ik_precompute('approach', approach_pose)
            self._submit_ik_precompute('grasp', grasp_pose)
            self._submit_ik_precompute('lift', lift_pose)
            self._submit_ik_precompute('place_approach', place_approach_pose)
            self._submit_ik_precompute('place', place_pose)
            self._submit_ik_precompute('retract', place_approach_pose)

            # ── PRE_MOTION: 预运动，避开桌边到达安全初始位置 ──
            # 机器人贴着桌边，直接笛卡尔运动中间轨迹会撞桌子（桌面 z≈-0.28m）
            # 策略：
            #   Step 1: 关节空间控制 J2 把手臂甩到外侧上方（避开桌面）
            #   Step 2: 笛卡尔运动到就绪位置
            self.current_state = TaskState.PRE_MOTION
            feedback_msg.current_phase = "pre_motion"
            feedback_msg.progress = 0.25
            goal_handle.publish_feedback(feedback_msg)

            # 就绪位姿：抓取点正上方 hover 高度（与 approach 相同）
            ready_pose = Pose()
            ready_pose.position.x = grasp_pose.position.x
            ready_pose.position.y = grasp_pose.position.y
            ready_pose.position.z = grasp_pose.position.z + self._grasp_hover_height
            ready_pose.orientation = grasp_pose.orientation

            # 查当前状态（关节角 + 末端位姿）
            current_joints, current_pose = await self.call_get_full_state()
            self.get_logger().info(
                f"[预运动] 状态查询: joints={'有' if current_joints is not None else '无'}, "
                f"pose={'有' if current_pose is not None else '无'}, "
                f"move_joints_available={self._move_joints_available}, "
                f"get_state_available={self._get_state_available}"
            )
            if current_joints is not None:
                self.get_logger().info(
                    f"[预运动] 当前关节角: {[f'{j:.3f}' for j in current_joints]}"
                )

            need_pre_motion = True
            if current_pose is not None:
                # 如果已经在就绪位置附近（10cm 内），跳过预运动
                dx = abs(current_pose.position.x - ready_pose.position.x)
                dy = abs(current_pose.position.y - ready_pose.position.y)
                dz = abs(current_pose.position.z - ready_pose.position.z)
                if dx < 0.10 and dy < 0.10 and dz < 0.10:
                    need_pre_motion = False
                    self.get_logger().info("[预运动] 已在就绪位置附近，跳过")

            if need_pre_motion:
                # 抓取点 z < -0.40m 时（桌面物体），需要先外展避开桌面
                need_swing = grasp_pose.position.z < -0.40 and self._move_joints_available
                if need_swing:
                    if current_joints is None:
                        current_joints, _ = await self.call_get_full_state()
                    if current_joints is not None:
                        swing_joints = list(current_joints)
                        swing_joints[1] = self._j2_swing_angle  # J2 外展到 60°
                        self.get_logger().info(
                            f"[预运动] 抓取点 z={grasp_pose.position.z:.3f} < -0.40，"
                            f"J2 外展到 {self._j2_swing_angle:.2f} rad 避开桌面"
                        )
                        if not await self.call_move_joints(
                            swing_joints, speed=pre_motion_speed, label='pre_motion_swing'
                        ):
                            raise RuntimeError("Failed to swing arm outward (J2)")
                        self.get_logger().info("[预运动] J2 外展完成，手臂已在桌面上方")

                # Step 2: 笛卡尔运动到就绪位置（跳过轨迹验证，起点可能在奇异构型）
                self.get_logger().info(
                    f"[预运动] 移动到就绪位置 ({ready_pose.position.x:.3f}, "
                    f"{ready_pose.position.y:.3f}, {ready_pose.position.z:.3f})"
                )
                if not await self.call_move_cartesian(
                    ready_pose,
                    use_orientation=pick_use_orientation,
                    speed=pre_motion_speed,
                    skip_validation=True,
                ):
                    raise RuntimeError("Failed to move to ready position")
                self.get_logger().info("[预运动] 已到达就绪位置")

            # [3.4] 查询当前位姿，判断是否需要接近点运动
            skip_approach = False
            if self._enable_waypoint_skip and not self._force_approach_before_grasp:
                current_pose = await self.call_get_state()
                if current_pose is not None and self._is_at_safe_height(current_pose, approach_pose):
                    skip_approach = True
                    self.get_logger().info("[路点跳过] 已在安全高度，跳过接近点运动")
            elif self._force_approach_before_grasp:
                self.get_logger().info("抓取流程: 强制执行目标上方接近点（不跳过）。")

            # State 3: Approaching
            self.current_state = TaskState.APPROACHING
            feedback_msg.current_phase = "approaching"
            feedback_msg.progress = 0.3
            goal_handle.publish_feedback(feedback_msg)

            if not skip_approach:
                if not await self._move_with_precomputed_ik(
                    'approach',
                    approach_pose,
                    use_orientation=pick_use_orientation,
                    speed=task_speed,
                ):
                    raise RuntimeError("Failed to move to approach position")
            else:
                # 跳过了接近点，丢弃预计算结果
                await self._get_precomputed_ik('approach', timeout=0.0)

            # State 4: Grasping
            self.current_state = TaskState.GRASPING
            feedback_msg.current_phase = "grasping"
            feedback_msg.progress = 0.5
            goal_handle.publish_feedback(feedback_msg)

            # 预抓取：在目标上方先执行准备抓握动作，再下放到抓取点
            prepare_action = self.get_gripper_action("prepare")
            self.get_logger().info(f"执行预抓取动作: {prepare_action}")
            if not await self.call_gripper_action(prepare_action):
                raise RuntimeError("Failed to prepare gripper")

            # Descend to grasp position
            if not await self._move_with_precomputed_ik(
                'grasp',
                grasp_pose,
                use_orientation=pick_use_orientation,
                speed=task_speed,
            ):
                raise RuntimeError("Failed to descend to grasp position")

            # Close gripper to grasp
            fruit_type = goal.grasp_candidate.template_id if goal.grasp_candidate.template_id else self.default_fruit_type
            grasp_action = self.get_gripper_action(None, fruit_type=fruit_type)
            if not await self.call_gripper_action(grasp_action):
                raise RuntimeError("Failed to grasp object")

            await self.sleep_async(0.5)  # Wait for grasp to stabilize

            # State 5: Lifting
            self.current_state = TaskState.LIFTING
            feedback_msg.current_phase = "lifting"
            feedback_msg.progress = 0.6
            goal_handle.publish_feedback(feedback_msg)

            # [4.3] 路点融合：lift 和 move_to_place 的高度相同时，合并为一次运动
            # lift_pose.z == grasp_pose.z + grasp_hover_height
            # 如果两者 z 相同，直接从 grasp 位置提升到 place_approach（跳过 lift 中间停顿）
            merge_lift_and_move = (
                self._enable_waypoint_merge
                and abs(lift_pose.position.z - place_approach_pose.position.z) < 0.01
            )

            # z_floor: 不允许轨迹点低于“放置目标点下方小裕量”，防止抖动下沉
            _z_floor = place_pose.position.z - self._place_z_floor_margin

            if merge_lift_and_move:
                self.get_logger().info("[路点融合] lift→move_to_place 合并为一次运动")
                # 丢弃 lift 的预计算结果，直接用 place_approach
                await self._get_precomputed_ik('lift', timeout=0.0)

                if not await self._move_with_precomputed_ik(
                    'place_approach',
                    place_approach_pose,
                    use_orientation=place_use_orientation,
                    speed=task_speed,
                    z_floor=_z_floor
                ):
                    raise RuntimeError("Failed to lift and move to place approach position")

                # 跳过 State 6，直接进入 State 7
                self.current_state = TaskState.MOVING_TO_PLACE
                feedback_msg.current_phase = "moving_to_place"
                feedback_msg.progress = 0.7
                goal_handle.publish_feedback(feedback_msg)
                self.get_logger().info("[路点融合] lift→move_to_place 已合并完成")
            else:
                # 原有逻辑：分两步执行
                if not await self._move_with_precomputed_ik(
                    'lift',
                    lift_pose,
                    use_orientation=pick_use_orientation,
                    speed=task_speed,
                    z_floor=_z_floor
                ):
                    raise RuntimeError("Failed to lift object")

                # State 6: Moving to Place
                self.current_state = TaskState.MOVING_TO_PLACE
                feedback_msg.current_phase = "moving_to_place"
                feedback_msg.progress = 0.7
                goal_handle.publish_feedback(feedback_msg)

                if not await self._move_with_precomputed_ik(
                    'place_approach',
                    place_approach_pose,
                    use_orientation=place_use_orientation,
                    speed=task_speed,
                    z_floor=_z_floor
                ):
                    raise RuntimeError("Failed to move to place approach position")

            # State 7: Placing
            self.current_state = TaskState.PLACING
            feedback_msg.current_phase = "placing"
            feedback_msg.progress = 0.8
            goal_handle.publish_feedback(feedback_msg)

            # Descend to place position
            if not await self._move_with_precomputed_ik(
                'place',
                place_pose,
                use_orientation=place_use_orientation,
                speed=task_speed,
                z_floor=_z_floor
            ):
                raise RuntimeError("Failed to descend to place position")

            # 在放置点执行释放动作（默认半抓握）
            release_action = self.get_gripper_action("release")
            if not await self.call_gripper_action(release_action):
                raise RuntimeError("Failed to release object")

            await self.sleep_async(0.5)  # Wait for release

            # State 8: Retracting
            self.current_state = TaskState.RETRACTING
            feedback_msg.current_phase = "retracting"
            feedback_msg.progress = 0.9
            goal_handle.publish_feedback(feedback_msg)

            # Retract to approach height
            if not await self._move_with_precomputed_ik(
                'retract',
                place_approach_pose,
                use_orientation=place_use_orientation,
                speed=task_speed,
            ):
                raise RuntimeError("Failed to retract")

            # Success
            self.current_state = TaskState.COMPLETED
            goal_handle.succeed()

            result = PickPlace.Result()
            result.success = True
            result.message = "Pick-place task completed successfully"

            # Publish grasp result for evaluation system
            self._publish_grasp_result(
                success=True,
                failure_type="NONE",
                start_time=start_time,
                target_pose=place_pose,
                actual_pose=place_pose,  # Placeholder: actual pose not available yet
                task_id=str(uuid.UUID(bytes=bytes(goal_handle.goal_id.uuid))),
                object_id=0,
            )

            self.get_logger().info("Pick-place task completed")
            return result

        except Exception as e:
            # 保存失败时的阶段状态，用于判断失败类型（设为 FAILED 之前）
            failed_at_state = self.current_state
            self.current_state = TaskState.FAILED
            self.get_logger().error(f"Pick-place task failed at {failed_at_state.name}: {e}")

            # Determine failure type based on the state when failure occurred
            failure_type = self._determine_failure_type(failed_at_state)

            # Publish grasp result for evaluation system
            self._publish_grasp_result(
                success=False,
                failure_type=failure_type,
                start_time=start_time,
                target_pose=goal.place_pose,
                actual_pose=Pose(),  # Empty pose for failure
                task_id=str(uuid.UUID(bytes=bytes(goal_handle.goal_id.uuid))),
                object_id=0,
            )

            goal_handle.abort()
            result = PickPlace.Result()
            result.success = False
            result.message = f"Task failed: {str(e)}"
            return result

        finally:
            self._clear_ik_cache()
            self.current_state = TaskState.IDLE

    # ==================== 服务调用辅助方法 ====================

    async def wait_for_objects(self, timeout: float = 5.0) -> bool:
        """Wait for object detection with timeout."""
        start_time = self.get_clock().now()

        while (self.get_clock().now() - start_time).nanoseconds / 1e9 < timeout:
            if (
                self.detected_objects is not None
                and len(self.detected_objects.objects) > 0
            ):
                return True
            await asyncio.sleep(0.1)

        return False

    async def sleep_async(self, duration: float):
        """Async sleep helper."""
        await asyncio.sleep(duration)

    async def call_move_cartesian(
        self, target_pose: Pose, use_orientation: bool = True, speed: float = 0.2,
        z_floor: float = 0.0, skip_validation: bool = False
    ) -> bool:
        """
        Call robot controller's move_cartesian service.

        Args:
            target_pose: geometry_msgs/Pose target
            use_orientation: Whether to constrain orientation
            speed: Speed factor (0.0-1.0)
            z_floor: Z floor limit (m), 0 means disabled
            skip_validation: Skip trajectory validation

        Returns:
            bool: True if motion succeeded
        """
        request = MoveCartesian.Request()
        request.target_pose = target_pose
        request.use_orientation = use_orientation
        request.speed = speed
        request.label = f"state_{self.current_state.name}"
        request.z_floor = z_floor
        request.skip_validation = skip_validation

        self.get_logger().info(
            f"Calling move_cartesian: pos=({target_pose.position.x:.3f}, "
            f"{target_pose.position.y:.3f}, {target_pose.position.z:.3f})"
        )

        future = self.move_cartesian_client.call_async(request)

        while not future.done():
            await asyncio.sleep(0.01)

        response = future.result()

        if response is None:
            self.get_logger().error("Move cartesian service returned None")
            return False

        if response.success:
            self.get_logger().info(f"Move cartesian succeeded: {response.message}")
        else:
            self.get_logger().error(f"Move cartesian failed: {response.message}")

        return response.success

    async def call_move_joints(
        self, joint_positions: List[float], speed: float = 0.2, label: str = ''
    ) -> bool:
        """
        [2.4] 关节空间运动服务调用，用于发送预计算的 IK 结果。

        Args:
            joint_positions: 7 个关节角（rad）
            speed: 速度因子 (0.0-1.0)
            label: 日志标签

        Returns:
            bool: 运动是否成功
        """
        if not self._move_joints_available:
            return False

        request = MoveJoints.Request()
        request.target_joints = joint_positions
        request.speed = speed
        request.label = label or f"state_{self.current_state.name}"

        self.get_logger().info(
            f"Calling move_joints: {[f'{j:.3f}' for j in joint_positions[:3]]}..."
        )

        future = self.move_joints_client.call_async(request)

        while not future.done():
            await asyncio.sleep(0.01)

        response = future.result()

        if response is None:
            self.get_logger().error("Move joints service returned None")
            return False

        if response.success:
            self.get_logger().info(f"Move joints succeeded: {response.message}")
        else:
            self.get_logger().error(f"Move joints failed: {response.message}")

        return response.success

    async def call_gripper_action(self, action_name: str) -> bool:
        """
        Call robot controller's gripper_action service.

        Args:
            action_name: Action name (e.g., "准备抓握", "抓取草莓2.0", "张开")

        Returns:
            bool: True if action succeeded
        """
        request = GripperAction.Request()
        request.action_name = action_name

        self.get_logger().info(f"Calling gripper_action: {action_name}")

        future = self.gripper_action_client.call_async(request)

        while not future.done():
            await asyncio.sleep(0.01)

        response = future.result()

        if response is None:
            self.get_logger().error(f"Gripper action service returned None for: {action_name}")
            return False

        if response.success:
            self.get_logger().info(f"Gripper action succeeded: {response.message}")
        else:
            self.get_logger().error(f"Gripper action failed: {response.message}")

        return response.success

    def _determine_failure_type(self, state):
        """Determine failure type based on task state."""
        if state in [TaskState.DETECTING, TaskState.PLANNING_GRASP]:
            return "MISSED"  # Failed before grasping
        elif state in [TaskState.APPROACHING, TaskState.GRASPING]:
            return "MISSED"  # Failed to grasp
        elif state in [TaskState.LIFTING, TaskState.MOVING_TO_PLACE]:
            return "DROP"  # Dropped during transport
        elif state in [TaskState.PLACING, TaskState.RETRACTING]:
            return "PLACEMENT"  # Placement failure
        else:
            return "MISSED"  # Default

    def _publish_grasp_result(
        self,
        success,
        failure_type,
        start_time,
        target_pose,
        actual_pose,
        task_id,
        object_id,
    ):
        """Publish grasp result for evaluation system."""
        msg = GraspResult()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.success = success
        msg.failure_type = failure_type
        msg.start_time = start_time.to_msg()
        msg.end_time = self.get_clock().now().to_msg()
        msg.target_pose = target_pose
        msg.actual_pose = actual_pose
        msg.task_id = task_id
        msg.object_id = object_id

        self.grasp_result_pub.publish(msg)

    def destroy_node(self):
        """清理线程池资源。"""
        self._clear_ik_cache()
        self._ik_executor.shutdown(wait=False)
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)

    node = None
    try:
        from rclpy.executors import MultiThreadedExecutor
        node = PickPlaceActionServer()
        executor = MultiThreadedExecutor(num_threads=4)
        executor.add_node(node)
        executor.spin()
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
