#!/usr/bin/env python3
"""
固定六点 MoveCartesian 节点。

行为：
1) 先到预备点 (target_x, target_y, target_z + prep_height)。
2) 再到基础目标点 (target_x, target_y, target_z)。
3) 再依次到 point3 ~ point6。
4) 每两个点之间空等 point_wait_sec 秒。

每个目标点的运动策略：
- 先按 use_orientation 运动。
- 若 6-DOF 失败且 use_orientation=True，则回退到仅位置模式。
"""

import threading
import time

import rclpy
from geometry_msgs.msg import Pose
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node
from scipy.spatial.transform import Rotation as R

from dexbot_interfaces_mid.msg import ObjectStateArray
from dexbot_interfaces_low.srv import GetRobotState, GripperAction, MoveCartesian, MoveJoints
from .execution_plan import build_motion_sequence
from .perception_target import select_best_target_from_objects


def euler_to_pose(x, y, z, rx, ry, rz) -> Pose:
    """将 XYZ + 欧拉角(XYZ, 弧度) 转换为 geometry_msgs/Pose。"""
    pose = Pose()
    pose.position.x = float(x)
    pose.position.y = float(y)
    pose.position.z = float(z)
    quat = R.from_euler("xyz", [rx, ry, rz]).as_quat()  # 四元数顺序: [x, y, z, w]
    pose.orientation.x = quat[0]
    pose.orientation.y = quat[1]
    pose.orientation.z = quat[2]
    pose.orientation.w = quat[3]
    return pose


class MoveToXYZNode(Node):
    def __init__(self):
        super().__init__("move_to_xyz_node")

        # 从 launch/参数读取首个目标点
        self.declare_parameter("target_x", 0.30)
        self.declare_parameter("target_y", -0.38)
        self.declare_parameter("target_z", -0.20)
        self.declare_parameter("point3_x", 0.25)
        self.declare_parameter("point3_y", -0.20)
        self.declare_parameter("point3_z", -0.15)
        self.declare_parameter("point4_x", 0.25)
        self.declare_parameter("point4_y", -0.20)
        self.declare_parameter("point4_z", -0.20)
        self.declare_parameter("point5_x", 0.25)
        self.declare_parameter("point5_y", -0.35)
        self.declare_parameter("point5_z", -0.15)
        self.declare_parameter("point6_x", 0.25)
        self.declare_parameter("point6_y", -0.35)
        self.declare_parameter("point6_z", -0.20)

        # 下探到目标前的安全预备高度
        self.declare_parameter("prep_height", -0.10)
        self.declare_parameter("point_wait_sec", 1.0)
        self.declare_parameter("preplan_all_points", True)
        self.declare_parameter("enable_point_gripper_actions", True)
        self.declare_parameter("grasp_point_index", 4)
        self.declare_parameter("release_point_index", 6)
        self.declare_parameter("grasp_action_name", "半三内驱")
        self.declare_parameter("release_action_name", "张开")

        # 固定末端工具姿态（弧度）
        self.declare_parameter("rx", -0.9)
        self.declare_parameter("ry", -0.05)
        self.declare_parameter("rz", 2.0)

        # 若为 False：默认仅位置模式
        self.declare_parameter("use_orientation", False)
        # 感知覆盖：当开启时，用 /objects_with_pose 中的 orange 基坐标覆盖 target_x/y/z
        self.declare_parameter("use_perception_target", True)
        self.declare_parameter("perception_topic", "/objects_with_pose")
        self.declare_parameter("target_class", "orange")
        self.declare_parameter("target_min_confidence", 0.8)
        self.declare_parameter("perception_timeout_sec", 8.0)
        self.declare_parameter("perception_z_offset", 0.0)
        self.declare_parameter("visual_pick_only", True)

        # 运动与请求行为参数
        self.declare_parameter("speed", 0.12)
        self.declare_parameter("timeout", 180.0)
        self.declare_parameter("service_wait_timeout", 30.0)
        self.declare_parameter("skip_validation", False)
        self.declare_parameter("z_floor", -0.50)
        self.declare_parameter("retry_on_failure", True)
        self.declare_parameter("retry_on_timeout", False)
        self.declare_parameter("retry_speed_scale", 0.35)
        self.declare_parameter("retry_timeout_scale", 2.5)
        self.declare_parameter("retry_with_skip_validation", False)
        self.declare_parameter("enable_target_guard", True)
        self.declare_parameter("max_target_step_xy", 0.50)
        self.declare_parameter("max_target_step_z", 0.30)
        self.declare_parameter("reach_tolerance_m", 0.015)
        self.declare_parameter("post_failure_reach_wait", 6.0)
        self.declare_parameter("enable_prewarm", True)
        self.declare_parameter("prewarm_required", True)
        self.declare_parameter("prewarm_speed", 0.05)
        self.declare_parameter("prewarm_timeout", 25.0)
        self.declare_parameter("prewarm_j1_deg", 0.0)
        self.declare_parameter("prewarm_j2_deg", -18.0)
        self.declare_parameter("prewarm_j3_deg", 5.0)
        self.declare_parameter("prewarm_j4_deg", 22.0)
        self.declare_parameter("prewarm_j5_deg", 0.0)
        self.declare_parameter("prewarm_j6_deg", -20.0)
        self.declare_parameter("prewarm_j7_deg", 0.0)

        self.init_x = float(self.get_parameter("target_x").value)
        self.init_y = float(self.get_parameter("target_y").value)
        self.init_z = float(self.get_parameter("target_z").value)
        self.point3 = (
            float(self.get_parameter("point3_x").value),
            float(self.get_parameter("point3_y").value),
            float(self.get_parameter("point3_z").value),
        )
        self.point4 = (
            float(self.get_parameter("point4_x").value),
            float(self.get_parameter("point4_y").value),
            float(self.get_parameter("point4_z").value),
        )
        self.point5 = (
            float(self.get_parameter("point5_x").value),
            float(self.get_parameter("point5_y").value),
            float(self.get_parameter("point5_z").value),
        )
        self.point6 = (
            float(self.get_parameter("point6_x").value),
            float(self.get_parameter("point6_y").value),
            float(self.get_parameter("point6_z").value),
        )
        self.prep_height = float(self.get_parameter("prep_height").value)
        self.point_wait_sec = float(self.get_parameter("point_wait_sec").value)
        self.preplan_all_points = bool(
            self.get_parameter("preplan_all_points").value
        )
        self.enable_point_gripper_actions = bool(
            self.get_parameter("enable_point_gripper_actions").value
        )
        self.grasp_point_index = int(self.get_parameter("grasp_point_index").value)
        self.release_point_index = int(
            self.get_parameter("release_point_index").value
        )
        self.grasp_action_name = str(self.get_parameter("grasp_action_name").value)
        self.release_action_name = str(
            self.get_parameter("release_action_name").value
        )

        self.rx = float(self.get_parameter("rx").value)
        self.ry = float(self.get_parameter("ry").value)
        self.rz = float(self.get_parameter("rz").value)

        self.use_orientation = bool(self.get_parameter("use_orientation").value)
        self.use_perception_target = bool(
            self.get_parameter("use_perception_target").value
        )
        self.perception_topic = str(self.get_parameter("perception_topic").value)
        self.target_class = str(self.get_parameter("target_class").value)
        self.target_min_confidence = float(
            self.get_parameter("target_min_confidence").value
        )
        self.perception_timeout_sec = float(
            self.get_parameter("perception_timeout_sec").value
        )
        self.perception_z_offset = float(
            self.get_parameter("perception_z_offset").value
        )
        self.visual_pick_only = bool(
            self.get_parameter("visual_pick_only").value
        )
        self.speed = float(self.get_parameter("speed").value)
        self.timeout = float(self.get_parameter("timeout").value)
        self.service_wait_timeout = float(
            self.get_parameter("service_wait_timeout").value
        )
        self.skip_validation = bool(self.get_parameter("skip_validation").value)
        self.z_floor = float(self.get_parameter("z_floor").value)
        self.retry_on_failure = bool(self.get_parameter("retry_on_failure").value)
        self.retry_on_timeout = bool(self.get_parameter("retry_on_timeout").value)
        self.retry_speed_scale = float(self.get_parameter("retry_speed_scale").value)
        self.retry_timeout_scale = float(
            self.get_parameter("retry_timeout_scale").value
        )
        self.retry_with_skip_validation = bool(
            self.get_parameter("retry_with_skip_validation").value
        )
        self.enable_target_guard = bool(
            self.get_parameter("enable_target_guard").value
        )
        self.max_target_step_xy = float(
            self.get_parameter("max_target_step_xy").value
        )
        self.max_target_step_z = float(
            self.get_parameter("max_target_step_z").value
        )
        self.reach_tolerance_m = float(
            self.get_parameter("reach_tolerance_m").value
        )
        self.post_failure_reach_wait = float(
            self.get_parameter("post_failure_reach_wait").value
        )
        self.enable_prewarm = bool(self.get_parameter("enable_prewarm").value)
        self.prewarm_required = bool(self.get_parameter("prewarm_required").value)
        self.prewarm_speed = float(self.get_parameter("prewarm_speed").value)
        self.prewarm_timeout = float(self.get_parameter("prewarm_timeout").value)
        self.prewarm_joints_deg = [
            float(self.get_parameter("prewarm_j1_deg").value),
            float(self.get_parameter("prewarm_j2_deg").value),
            float(self.get_parameter("prewarm_j3_deg").value),
            float(self.get_parameter("prewarm_j4_deg").value),
            float(self.get_parameter("prewarm_j5_deg").value),
            float(self.get_parameter("prewarm_j6_deg").value),
            float(self.get_parameter("prewarm_j7_deg").value),
        ]
        self.prewarm_joints_rad = [
            float(v) * 3.141592653589793 / 180.0 for v in self.prewarm_joints_deg
        ]

        cb = ReentrantCallbackGroup()
        self.cli_move = self.create_client(
            MoveCartesian, "/robot/move_cartesian", callback_group=cb
        )
        self.cli_state = self.create_client(
            GetRobotState, "/robot/get_state", callback_group=cb
        )
        self.cli_move_joints = self.create_client(
            MoveJoints, "/robot/move_joints", callback_group=cb
        )
        self.cli_gripper = self.create_client(
            GripperAction, "/robot/gripper_action", callback_group=cb
        )

        self._target_lock = threading.Lock()
        self._target_event = threading.Event()
        self._latest_target = None
        self._target_logged_once = False
        if self.use_perception_target:
            self.create_subscription(
                ObjectStateArray,
                self.perception_topic,
                self._objects_callback,
                10,
                callback_group=cb,
            )

        self._last_call_timed_out = False
        self._last_fail_msg = ""
        self._th = threading.Thread(target=self._main, daemon=True)
        self._th.start()

    def _wait_for_service(self, cli, timeout_sec: float) -> bool:
        return cli.wait_for_service(timeout_sec=timeout_sec)

    def _wait_future(self, future, timeout=30.0) -> bool:
        done = threading.Event()
        future.add_done_callback(lambda _: done.set())
        return done.wait(timeout=timeout)

    def _wait_future_with_progress(
        self, future, timeout: float, label: str, log_interval: float = 2.0
    ) -> bool:
        """等待服务 future，并周期输出进度日志。"""
        done = threading.Event()
        future.add_done_callback(lambda _: done.set())

        start = time.time()
        next_log = start + log_interval
        while rclpy.ok():
            if done.wait(timeout=0.2):
                return True

            now = time.time()
            if now >= next_log:
                self.get_logger().info(
                    f"{label}: 请求进行中... 已耗时 {now - start:.1f}s"
                )
                next_log = now + log_interval

            if now - start >= timeout:
                return False

        return False

    def _objects_callback(self, msg: ObjectStateArray):
        best = select_best_target_from_objects(
            msg.objects, self.target_class, self.target_min_confidence
        )
        if best is None:
            return

        with self._target_lock:
            self._latest_target = best
        self._target_event.set()

        if not self._target_logged_once:
            x, y, z, conf = best
            self.get_logger().info(
                f"感知目标就绪: class={self.target_class}, conf={conf:.2f}, "
                f"xyz=({x:.3f},{y:.3f},{z:.3f})"
            )
            self._target_logged_once = True

    def _apply_perception_target_if_enabled(self) -> bool:
        if not self.use_perception_target:
            return True

        self.get_logger().info(
            f"等待感知目标: topic={self.perception_topic}, class={self.target_class}, "
            f"min_conf={self.target_min_confidence:.2f}, timeout={self.perception_timeout_sec:.1f}s"
        )
        if not self._target_event.wait(timeout=self.perception_timeout_sec):
            self.get_logger().error(
                "未在超时内收到有效感知目标，退出。"
            )
            return False

        with self._target_lock:
            target = self._latest_target
        if target is None:
            self.get_logger().error("感知事件已触发但目标为空，退出。")
            return False

        tx, ty, tz, conf = target
        self.init_x = float(tx)
        self.init_y = float(ty)
        self.init_z = float(tz + self.perception_z_offset)
        self.get_logger().info(
            f"使用感知覆盖目标: conf={conf:.2f}, "
            f"xyz=({self.init_x:.3f},{self.init_y:.3f},{self.init_z:.3f}) "
            f"(z_offset={self.perception_z_offset:+.3f})"
        )
        return True

    def _get_pose(self):
        state = self._get_state_snapshot()
        if state is None:
            return None
        return state["xyz"]

    def _get_state_snapshot(self):
        req = GetRobotState.Request()
        future = self.cli_state.call_async(req)
        if not self._wait_future(future, timeout=3.0):
            return None
        resp = future.result()
        if resp is None or not resp.success:
            return None
        p = resp.cartesian_pose.position
        return {
            "joints": list(resp.joint_positions),
            "xyz": (p.x, p.y, p.z),
        }

    def _post_reach_fk_check(self, target_x: float, target_y: float, target_z: float, tag: str):
        """到位后读取关节角与末端位置，输出 FK 位置误差（欧式距离）。"""
        state = self._get_state_snapshot()
        if state is None:
            self.get_logger().warn(f"[{tag}] FK验证失败：无法读取机器人状态。")
            return

        joints = state["joints"]
        actual_x, actual_y, actual_z = state["xyz"]
        dx = actual_x - target_x
        dy = actual_y - target_y
        dz = actual_z - target_z
        err = (dx * dx + dy * dy + dz * dz) ** 0.5

        if len(joints) == 7:
            joints_deg = [round(v * 180.0 / 3.141592653589793, 2) for v in joints]
            self.get_logger().info(f"[{tag}] 关节角(度)={joints_deg}")
        else:
            self.get_logger().warn(
                f"[{tag}] 关节角数量异常: {len(joints)} (期望 7)"
            )

        self.get_logger().info(
            f"[{tag}] FK验证: 实际XYZ=({actual_x:.4f},{actual_y:.4f},{actual_z:.4f}), "
            f"目标XYZ=({target_x:.4f},{target_y:.4f},{target_z:.4f}), "
            f"欧式误差={err * 1000.0:.3f}mm"
        )

    def _wait_until_reached(self, target_x: float, target_y: float, target_z: float, timeout: float, tag: str) -> bool:
        """服务失败后被动观察是否已到位（避免“返回失败但机械臂实际到位”漏报）。"""
        t0 = time.time()
        while rclpy.ok() and (time.time() - t0) < timeout:
            pose = self._get_pose()
            if pose is not None:
                dx = pose[0] - target_x
                dy = pose[1] - target_y
                dz = pose[2] - target_z
                err = (dx * dx + dy * dy + dz * dz) ** 0.5
                if err <= self.reach_tolerance_m:
                    self.get_logger().warn(
                        f"[{tag}] 请求返回失败，但末端已到目标附近: err={err * 1000.0:.2f}mm <= "
                        f"{self.reach_tolerance_m * 1000.0:.1f}mm，按成功处理。"
                    )
                    return True
            time.sleep(0.2)
        return False

    def _call_move(
        self,
        x,
        y,
        z,
        use_ori: bool,
        label: str,
        speed=None,
        timeout=None,
        skip_validation=None,
    ) -> bool:
        req = MoveCartesian.Request()
        req.target_pose = euler_to_pose(x, y, z, self.rx, self.ry, self.rz)
        req.use_orientation = use_ori
        req.speed = float(self.speed if speed is None else speed)
        req.label = label
        req.z_floor = float(self.z_floor)
        req.skip_validation = bool(
            self.skip_validation if skip_validation is None else skip_validation
        )

        self._last_call_timed_out = False
        self._last_fail_msg = ""
        future = self.cli_move.call_async(req)
        call_timeout = float(self.timeout if timeout is None else timeout)
        if not self._wait_future_with_progress(
            future, timeout=call_timeout, label=label
        ):
            self._last_call_timed_out = True
            self._last_fail_msg = "timeout"
            self.get_logger().error(f"{label}: 请求超时")
            return False

        resp = future.result()
        if resp is None:
            self._last_fail_msg = "no response"
            self.get_logger().error(f"{label}: 无响应")
            return False
        if not resp.success:
            self._last_fail_msg = str(resp.message)
            self.get_logger().warn(f"{label}: 执行失败: {resp.message}")
            return False

        self.get_logger().info(f"{label}: 执行成功")
        return True

    def _call_gripper_action(self, action_name: str, tag: str) -> bool:
        req = GripperAction.Request()
        req.action_name = action_name
        future = self.cli_gripper.call_async(req)
        if not self._wait_future_with_progress(
            future,
            timeout=20.0,
            label=f"[{tag}] gripper:{action_name}",
            log_interval=1.5,
        ):
            self.get_logger().error(f"[{tag}] 手爪动作超时: {action_name}")
            return False

        resp = future.result()
        if resp is None:
            self.get_logger().error(f"[{tag}] 手爪动作无响应: {action_name}")
            return False
        if not resp.success:
            self.get_logger().error(
                f"[{tag}] 手爪动作失败: {action_name}, message={resp.message}"
            )
            return False

        self.get_logger().info(f"[{tag}] 手爪动作成功: {action_name}")
        return True

    def _run_point_gripper_action(self, point_idx: int) -> bool:
        if not self.enable_point_gripper_actions:
            return True

        tag = f"P{point_idx}"
        if self.use_perception_target and self.visual_pick_only and point_idx == 2:
            self.get_logger().info(
                f"[{tag}] 单目标抓取模式：执行手爪动作: {self.grasp_action_name}"
            )
            return self._call_gripper_action(self.grasp_action_name, tag)

        if point_idx == self.grasp_point_index:
            self.get_logger().info(
                f"[{tag}] 到达抓取点，执行手爪动作: {self.grasp_action_name}"
            )
            return self._call_gripper_action(self.grasp_action_name, tag)

        if point_idx == self.release_point_index:
            self.get_logger().info(
                f"[{tag}] 到达释放点，执行手爪动作: {self.release_action_name}"
            )
            return self._call_gripper_action(self.release_action_name, tag)

        return True

    def _run_startup_prewarm(self) -> bool:
        if not self.enable_prewarm:
            self.get_logger().info("启动预热已禁用。")
            return True

        self.get_logger().info(
            "启动预热：等待 /robot/move_joints 服务..."
        )
        if not self._wait_for_service(
            self.cli_move_joints, timeout_sec=self.service_wait_timeout
        ):
            self.get_logger().error("启动预热：/robot/move_joints 服务不可用。")
            return False

        req = MoveJoints.Request()
        req.target_joints = self.prewarm_joints_rad
        req.speed = float(self.prewarm_speed)
        req.label = "pre_motion_prewarm_safe_joint_warmup"

        self.get_logger().info(
            "启动预热：在笛卡尔运动前执行一次安全关节预热。"
        )
        future = self.cli_move_joints.call_async(req)
        if not self._wait_future_with_progress(
            future, timeout=self.prewarm_timeout, label="[prewarm]"
        ):
            self.get_logger().error("启动预热超时。")
            return False

        resp = future.result()
        if resp is None:
            self.get_logger().error("启动预热失败：无响应。")
            return False
        if not resp.success:
            self.get_logger().error(f"启动预热失败：{resp.message}")
            return False

        self.get_logger().info("启动预热完成。")
        return True

    def _call_move_with_retry(self, x, y, z, use_ori: bool, label: str) -> bool:
        is_plan_label = label.startswith("PLAN::")
        if self._call_move(x, y, z, use_ori=use_ori, label=label):
            return True

        if not self.retry_on_failure:
            return False

        if self._last_call_timed_out and (not self.retry_on_timeout):
            self.get_logger().error(
                f"{label}: 上一次请求已超时，为避免运动重叠，跳过自动重试。"
            )
            return False

        retry_speed = max(0.03, min(self.speed * self.retry_speed_scale, self.speed))
        retry_timeout = max(
            self.timeout + 20.0,
            self.timeout * self.retry_timeout_scale,
        )
        reason = "timeout" if self._last_call_timed_out else self._last_fail_msg
        self.get_logger().warn(
            f"{label}: 以更低速度重试 speed={retry_speed:.3f}, "
            f"timeout={retry_timeout:.1f}s, 原因={reason}"
        )
        retry_label = label if is_plan_label else f"{label}_retry"
        if self._call_move(
            x,
            y,
            z,
            use_ori=use_ori,
            label=retry_label,
            speed=retry_speed,
            timeout=retry_timeout,
        ):
            return True

        if self.retry_with_skip_validation and not self.skip_validation:
            self.get_logger().warn(
                f"{label}: 开启 skip_validation=True 再次重试，speed={retry_speed:.3f}"
            )
            retry_skip_label = (
                label if is_plan_label else f"{label}_retry_skip_validation"
            )
            return self._call_move(
                x,
                y,
                z,
                use_ori=use_ori,
                label=retry_skip_label,
                speed=retry_speed,
                timeout=retry_timeout,
                skip_validation=True,
            )

        return False

    def _target_guard_check(self, x: float, y: float, z: float) -> bool:
        """拒绝过大的目标跳变，避免首步 IK 出现不安全翻转。"""
        if not self.enable_target_guard:
            return True

        curr = self._get_pose()
        self.get_logger().info(
            f"当前=({curr[0]:.3f},{curr[1]:.3f},{curr[2]:.3f}), "
            f"目标=({x:.3f},{y:.3f},{z:.3f})")
        if curr is None:
            self.get_logger().error(
                "目标保护：无法获取当前位姿，出于安全考虑拒绝该目标点。"
            )
            return False

        dx = x - curr[0]
        dy = y - curr[1]
        dz = z - curr[2]
        dxy = (dx * dx + dy * dy) ** 0.5
        adz = abs(dz)

        if dxy > self.max_target_step_xy or adz > self.max_target_step_z:
            self.get_logger().error(
                "目标保护拒绝："
                f"当前=({curr[0]:.3f},{curr[1]:.3f},{curr[2]:.3f}), "
                f"目标=({x:.3f},{y:.3f},{z:.3f}), "
                f"dxy={dxy:.3f}>{self.max_target_step_xy:.3f} 或 "
                f"|dz|={adz:.3f}>{self.max_target_step_z:.3f}。"
                "请先输入更近的中间点。"
            )
            return False

        return True

    def _move_to(self, x, y, z, point_idx: int) -> bool:
        tag = f"P{point_idx}"
        self.get_logger().info(f"[{tag}] 目标=({x:.3f},{y:.3f},{z:.3f})")

        ok = self._call_move_with_retry(
            x, y, z, use_ori=self.use_orientation, label=f"[{tag}] target"
        )

        if (not ok) and self.use_orientation:
            self.get_logger().warn(f"[{tag}] 6-DOF 失败，回退到仅位置模式。")
            ok = self._call_move_with_retry(
                x, y, z, use_ori=False, label=f"[{tag}] target_fallback"
            )

        if not ok:
            ok = self._wait_until_reached(
                x, y, z, timeout=self.post_failure_reach_wait, tag=tag
            )
        return ok

    def _reset_plan_cache(self) -> bool:
        return self._call_move(
            self.init_x,
            self.init_y,
            self.init_z,
            use_ori=False,
            label="PLAN_RESET",
            timeout=10.0,
        )

    def _plan_single_point(self, x, y, z, point_idx: int) -> bool:
        tag = f"P{point_idx}"
        plan_label = f"PLAN::{tag}"
        self.get_logger().info(f"[预规划 {tag}] 目标=({x:.3f},{y:.3f},{z:.3f})")

        ok = self._call_move_with_retry(
            x, y, z, use_ori=self.use_orientation, label=plan_label
        )
        if (not ok) and self.use_orientation:
            self.get_logger().warn(f"[预规划 {tag}] 6-DOF 失败，回退到仅位置模式。")
            ok = self._call_move_with_retry(
                x, y, z, use_ori=False, label=plan_label
            )
        return ok

    def _execute_planned_point(self, x, y, z, point_idx: int) -> bool:
        tag = f"P{point_idx}"
        exec_label = f"EXEC::{tag}"
        self.get_logger().info(f"[执行 {tag}] 执行已缓存轨迹")

        ok = self._call_move(
            x, y, z, use_ori=self.use_orientation, label=exec_label
        )
        if (
            (not ok)
            and self.retry_on_failure
            and (not self._last_call_timed_out or self.retry_on_timeout)
        ):
            retry_timeout = max(
                self.timeout + 20.0,
                self.timeout * self.retry_timeout_scale,
            )
            self.get_logger().warn(
                f"[执行 {tag}] 首次执行失败，重试一次（timeout={retry_timeout:.1f}s）"
            )
            ok = self._call_move(
                x,
                y,
                z,
                use_ori=self.use_orientation,
                label=exec_label,
                timeout=retry_timeout,
            )

        if not ok:
            ok = self._wait_until_reached(
                x, y, z, timeout=self.post_failure_reach_wait, tag=tag
            )
        return ok

    def _preplan_sequence(self, sequence) -> bool:
        self.get_logger().info(f"开始预规划全部点位，共 {len(sequence)} 点。")
        if not self._reset_plan_cache():
            self.get_logger().error("预规划缓存重置失败。")
            return False

        for idx, (x, y, z) in enumerate(sequence, start=1):
            if not rclpy.ok():
                return False
            if not self._plan_single_point(x, y, z, idx):
                self.get_logger().error(f"预规划失败：点位 {idx}")
                return False

        self.get_logger().info("全部点位预规划完成。")
        return True

    def _execute_sequence_from_plan(self, sequence) -> None:
        self.get_logger().info("开始按预规划轨迹统一执行。")
        for idx, (x, y, z) in enumerate(sequence, start=1):
            if not rclpy.ok():
                break

            ok = self._execute_planned_point(x, y, z, idx)
            if not ok:
                self.get_logger().error(f"点位 {idx} 执行失败，序列中止。")
                break

            time.sleep(0.2)
            self._post_reach_fk_check(x, y, z, tag=f"P{idx}")
            if not self._run_point_gripper_action(idx):
                self.get_logger().error(f"点位 {idx} 手爪动作失败，序列中止。")
                break

            if idx < len(sequence):
                self.get_logger().info(
                    f"点位 {idx} 完成，停留 {self.point_wait_sec:.1f}s 后执行下一点。"
                )
                time.sleep(max(0.0, self.point_wait_sec))

    def _execute_sequence_online(self, sequence) -> None:
        self.get_logger().info("开始在线逐点执行（每点实时规划）。")
        for idx, (x, y, z) in enumerate(sequence, start=1):
            if not rclpy.ok():
                break

            if not self._target_guard_check(x, y, z):
                self.get_logger().error(
                    f"点位 {idx} 被目标保护拦截，序列中止。"
                )
                break

            ok = self._move_to(x, y, z, idx)
            if not ok:
                self.get_logger().error(f"点位 {idx} 失败，序列中止。")
                break

            time.sleep(0.2)
            self._post_reach_fk_check(x, y, z, tag=f"P{idx}")
            if not self._run_point_gripper_action(idx):
                self.get_logger().error(f"点位 {idx} 手爪动作失败，序列中止。")
                break

            if idx < len(sequence):
                self.get_logger().info(
                    f"点位 {idx} 完成，停留 {self.point_wait_sec:.1f}s 后前往下一点。"
                )
                time.sleep(max(0.0, self.point_wait_sec))

    def _main(self):
        self.get_logger().info("等待 /robot/move_cartesian 服务...")
        if not self._wait_for_service(
            self.cli_move, timeout_sec=self.service_wait_timeout
        ):
            self.get_logger().error("服务不可用，退出。")
            rclpy.shutdown()
            return
        if self.enable_point_gripper_actions:
            self.get_logger().info("等待 /robot/gripper_action 服务...")
            if not self._wait_for_service(
                self.cli_gripper, timeout_sec=self.service_wait_timeout
            ):
                self.get_logger().error("手爪服务不可用，退出。")
                rclpy.shutdown()
                return
        if not self._run_startup_prewarm():
            if self.prewarm_required:
                self.get_logger().error(
                    "预热失败且 prewarm_required=True，出于安全考虑退出。"
                )
                rclpy.shutdown()
                return
            self.get_logger().warn(
                "预热失败，但 prewarm_required=False，继续执行。"
            )
        if not self._apply_perception_target_if_enabled():
            rclpy.shutdown()
            return

        visual_pick_mode = self.use_perception_target and self.visual_pick_only

        curr_pose = self._get_pose()
        sequence = build_motion_sequence(
            init_curr=(curr_pose[0],curr_pose[1],curr_pose[2]),
            init_xyz=(self.init_x, self.init_y, self.init_z),
            prep_height=self.prep_height,
            point3=self.point3,
            point4=self.point4,
            point5=self.point5,
            point6=self.point6,
            visual_pick_only=visual_pick_mode,
        )

        if visual_pick_mode:
            self.get_logger().info(
                "单目标抓取模式已启用：仅执行 [预抓取 -> 抓取] 两点。"
            )
            self._execute_sequence_online(sequence)
        elif self.preplan_all_points:
            if self._preplan_sequence(sequence):
                self._execute_sequence_from_plan(sequence)
            else:
                self.get_logger().error("预规划阶段失败，未执行轨迹。")
        else:
            self._execute_sequence_online(sequence)

        self.get_logger().info("固定点位序列结束。按 Ctrl+C 关闭节点。")
        while rclpy.ok():
            time.sleep(1.0)


def main(args=None):
    rclpy.init(args=args)
    node = MoveToXYZNode()
    executor = MultiThreadedExecutor()
    executor.add_node(node)
    try:
        executor.spin()
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
