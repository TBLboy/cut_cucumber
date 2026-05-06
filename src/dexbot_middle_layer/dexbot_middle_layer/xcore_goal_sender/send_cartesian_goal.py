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

import math
import json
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
from .execution_plan import (
    build_heart_place_points_xz,
    build_motion_sequence,
)
from .perception_target import (
    extract_target_candidates,
    select_best_candidate,
)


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
        super().__init__("xcore_move_to_xyz_node")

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
        self.declare_parameter("enable_gripper_preflight", True)
        self.declare_parameter("grasp_point_index", 4)
        self.declare_parameter("release_point_index", 6)
        self.declare_parameter("enable_prepare_before_grasp", True)
        self.declare_parameter("prepare_action_name", "准备抓握")
        self.declare_parameter("grasp_action_name", "抓握")
        self.declare_parameter("release_action_name", "半抓握")

        # 固定末端工具姿态（弧度）
        self.declare_parameter("rx", -0.9)
        self.declare_parameter("ry", -0.05)
        self.declare_parameter("rz", 2.0)

        # 若为 False：默认仅位置模式
        self.declare_parameter("use_orientation", False)
        # 感知覆盖：当开启时，用 /objects_with_pose 中 SDK 原生坐标覆盖 target_x/y/z
        self.declare_parameter("use_perception_target", True)
        self.declare_parameter("perception_topic", "/objects_with_pose")
        self.declare_parameter("target_class", "orange")
        self.declare_parameter("target_min_confidence", 0.8)
        self.declare_parameter("perception_timeout_sec", 8.0)
        self.declare_parameter("perception_z_offset", 0.0)
        self.declare_parameter("arm_type", "left")
        self.declare_parameter("visual_pick_only", True)
        self.declare_parameter("enable_visual_pick_place_series", False)
        self.declare_parameter("place_point_count", 14)
        self.declare_parameter("place_heart_radius_m", 0.035)
        self.declare_parameter("place_center_use_first_pick_xz", True)
        self.declare_parameter("place_center_x", 0.50)
        self.declare_parameter("place_center_z", -0.06)
        self.declare_parameter("place_plane_follow_first_pick_y", True)
        self.declare_parameter("place_plane_y", 0.47)
        self.declare_parameter("place_plane_y_offset", 0.0)
        self.declare_parameter("place_transport_y_offset", 0.10)
        self.declare_parameter("place_approach_y_offset", 0.08)
        self.declare_parameter("place_release_wait_sec", 0.50)
        self.declare_parameter("placed_target_exclusion_radius_m", 0.06)
        self.declare_parameter("enable_visual_servo_closed_loop", True)
        self.declare_parameter("visual_servo_align_iters", 4)
        self.declare_parameter("visual_servo_grasp_iters", 2)
        self.declare_parameter("visual_servo_hover_z_offset", 0.10)
        self.declare_parameter("visual_servo_grasp_z_offset", 0.0)
        self.declare_parameter("visual_servo_lift_z", 0.08)
        self.declare_parameter("visual_servo_xy_tol", 0.008)
        self.declare_parameter("visual_servo_z_tol", 0.010)
        self.declare_parameter("visual_servo_target_timeout", 2.0)
        self.declare_parameter("visual_servo_settle_sec", 0.20)
        self.declare_parameter("visual_servo_grasp_wait_sec", 0.50)
        self.declare_parameter("visual_servo_require_fresh_target", True)
        self.declare_parameter("visual_servo_require_align_converged", True)
        self.declare_parameter("lock_target_after_first_detection", True)
        self.declare_parameter("freeze_perception_stream_after_lock", True)
        self.declare_parameter("force_orientation_in_visual_servo", False)

        # 运动与请求行为参数
        self.declare_parameter("speed", 0.38)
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
        self.declare_parameter("max_target_step_xy", 0.60)
        self.declare_parameter("max_target_step_z", 0.50)
        self.declare_parameter("reach_tolerance_m", 0.015)
        self.declare_parameter("post_failure_reach_wait", 6.0)
        self.declare_parameter("enable_prewarm", False)
        self.declare_parameter("prewarm_required", False)
        self.declare_parameter("prewarm_speed", 0.38)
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
        self.enable_gripper_preflight = bool(
            self.get_parameter("enable_gripper_preflight").value
        )
        self.grasp_point_index = int(self.get_parameter("grasp_point_index").value)
        self.release_point_index = int(
            self.get_parameter("release_point_index").value
        )
        self.enable_prepare_before_grasp = bool(
            self.get_parameter("enable_prepare_before_grasp").value
        )
        self.prepare_action_name = str(
            self.get_parameter("prepare_action_name").value
        ).strip()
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
        self.arm_type = str(self.get_parameter("arm_type").value).strip().lower()
        if self.arm_type not in ("left", "right"):
            self.arm_type = "right"
        self.visual_pick_only = bool(
            self.get_parameter("visual_pick_only").value
        )
        self.enable_visual_pick_place_series = bool(
            self.get_parameter("enable_visual_pick_place_series").value
        )
        self.place_point_count = max(
            1, int(self.get_parameter("place_point_count").value)
        )
        self.place_heart_radius_m = max(
            0.001, float(self.get_parameter("place_heart_radius_m").value)
        )
        self.place_center_use_first_pick_xz = bool(
            self.get_parameter("place_center_use_first_pick_xz").value
        )
        self.place_center_x = float(self.get_parameter("place_center_x").value)
        self.place_center_z = float(self.get_parameter("place_center_z").value)
        self.place_plane_follow_first_pick_y = bool(
            self.get_parameter("place_plane_follow_first_pick_y").value
        )
        self.place_plane_y = float(self.get_parameter("place_plane_y").value)
        self.place_plane_y_offset = float(
            self.get_parameter("place_plane_y_offset").value
        )
        self.place_transport_y_offset = max(
            0.01, float(self.get_parameter("place_transport_y_offset").value)
        )
        self.place_approach_y_offset = max(
            0.01, float(self.get_parameter("place_approach_y_offset").value)
        )
        self.place_release_wait_sec = max(
            0.0, float(self.get_parameter("place_release_wait_sec").value)
        )
        self.placed_target_exclusion_radius_m = max(
            0.0, float(self.get_parameter("placed_target_exclusion_radius_m").value)
        )
        self.enable_visual_servo_closed_loop = bool(
            self.get_parameter("enable_visual_servo_closed_loop").value
        )
        self.visual_servo_align_iters = max(
            1, int(self.get_parameter("visual_servo_align_iters").value)
        )
        self.visual_servo_grasp_iters = max(
            1, int(self.get_parameter("visual_servo_grasp_iters").value)
        )
        self.visual_servo_hover_z_offset = max(
            0.10, float(self.get_parameter("visual_servo_hover_z_offset").value)
        )
        self.visual_servo_grasp_z_offset = float(
            self.get_parameter("visual_servo_grasp_z_offset").value
        )
        self.visual_servo_lift_z = max(
            0.0, float(self.get_parameter("visual_servo_lift_z").value)
        )
        self.visual_servo_xy_tol = max(
            0.001, float(self.get_parameter("visual_servo_xy_tol").value)
        )
        self.visual_servo_z_tol = max(
            0.001, float(self.get_parameter("visual_servo_z_tol").value)
        )
        self.visual_servo_target_timeout = max(
            0.2, float(self.get_parameter("visual_servo_target_timeout").value)
        )
        self.visual_servo_settle_sec = max(
            0.0, float(self.get_parameter("visual_servo_settle_sec").value)
        )
        self.visual_servo_grasp_wait_sec = max(
            0.0, float(self.get_parameter("visual_servo_grasp_wait_sec").value)
        )
        self.visual_servo_require_fresh_target = bool(
            self.get_parameter("visual_servo_require_fresh_target").value
        )
        self.visual_servo_require_align_converged = bool(
            self.get_parameter("visual_servo_require_align_converged").value
        )
        self.lock_target_after_first_detection = bool(
            self.get_parameter("lock_target_after_first_detection").value
        )
        self.freeze_perception_stream_after_lock = bool(
            self.get_parameter("freeze_perception_stream_after_lock").value
        )
        self.force_orientation_in_visual_servo = bool(
            self.get_parameter("force_orientation_in_visual_servo").value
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
        self._latest_candidates = []
        self._latest_target_stamp = 0.0
        self._locked_target = None
        self._target_logged_once = False
        self._last_place_contact_xyz = None
        self._objects_sub = None
        if self.use_perception_target:
            self._objects_sub = self.create_subscription(
                ObjectStateArray,
                self.perception_topic,
                self._objects_callback,
                10,
                callback_group=cb,
            )

        self._last_call_timed_out = False
        self._last_fail_msg = ""
        self.get_logger().info(
            "目标保护参数: "
            f"enabled={self.enable_target_guard}, "
            f"max_target_step_xy={self.max_target_step_xy:.3f}, "
            f"max_target_step_z={self.max_target_step_z:.3f}"
        )
        self.get_logger().info(
            f"坐标语义: arm_type={self.arm_type}, 直接使用SDK原生坐标"
        )
        if self.enable_visual_pick_place_series:
            self.get_logger().info(
                "多橘子抓取放置模式已启用: "
                f"count={self.place_point_count}, "
                f"heart_radius={self.place_heart_radius_m:.3f}m, "
                f"place_transport_y_offset={self.place_transport_y_offset:.3f}m, "
                f"place_approach_y_offset={self.place_approach_y_offset:.3f}m"
            )
        self._th = threading.Thread(target=self._main, daemon=True)
        self._th.start()

    def _wait_for_service(self, cli, timeout_sec: float) -> bool:
        return cli.wait_for_service(timeout_sec=timeout_sec)

    def _wait_future(self, future, timeout=30.0) -> bool:
        done = threading.Event()
        future.add_done_callback(lambda _: done.set())
        return done.wait(timeout=timeout)

    def _wait_future_with_progress(
        self,
        future,
        timeout: float,
        label: str,
        log_interval: float = 2.0,
        include_pose: bool = False,
        target_xyz=None,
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
                msg = f"{label}: 请求进行中... 已耗时 {now - start:.1f}s"
                if include_pose:
                    pose = self._get_pose_quick(timeout=0.15)
                    if pose is not None:
                        msg += (
                            f", 当前XYZ=({pose[0]:.3f},{pose[1]:.3f},{pose[2]:.3f})"
                        )
                        if target_xyz is not None:
                            dx = float(pose[0]) - float(target_xyz[0])
                            dy = float(pose[1]) - float(target_xyz[1])
                            dz = float(pose[2]) - float(target_xyz[2])
                            err_xy = (dx * dx + dy * dy) ** 0.5
                            err_3d = (err_xy * err_xy + dz * dz) ** 0.5
                            msg += (
                                ", 目标误差="
                                f"xy:{err_xy * 1000.0:.1f}mm,"
                                f"z:{abs(dz) * 1000.0:.1f}mm,"
                                f"3d:{err_3d * 1000.0:.1f}mm"
                            )
                self.get_logger().info(msg)
                next_log = now + log_interval

            if now - start >= timeout:
                return False

        return False

    def _candidate_class_matches(self, obj_class: str) -> bool:
        obj_norm = (obj_class or "").strip().lower()
        target_norm = (self.target_class or "").strip().lower()
        if not target_norm or target_norm == "any":
            return True
        if not obj_norm:
            return False
        return (
            obj_norm == target_norm
            or target_norm in obj_norm
            or obj_norm in target_norm
        )

    def _extract_target_candidates(self, msg: ObjectStateArray):
        return extract_target_candidates(
            msg.objects,
            target_class=self.target_class,
            min_confidence=self.target_min_confidence,
        )

    def _select_best_candidate(self, candidates, excluded_xyz_list=None):
        return select_best_candidate(
            candidates,
            excluded_xyz_list=excluded_xyz_list,
            exclusion_radius_m=self.placed_target_exclusion_radius_m,
        )

    def _objects_callback(self, msg: ObjectStateArray):
        if self._locked_target is not None and self.freeze_perception_stream_after_lock:
            return

        candidates = self._extract_target_candidates(msg)
        best = self._select_best_candidate(candidates)
        if best is None:
            return

        raw_x = float(best["x"])
        raw_y = float(best["y"])
        raw_z = float(best["z"])
        conf = float(best["confidence"])
        area = float(best.get("selection_area", 0.0))
        mapped = (float(raw_x), float(raw_y), float(raw_z), conf)

        with self._target_lock:
            self._latest_candidates = [dict(c) for c in candidates]
            self._latest_target = mapped
            self._latest_target_stamp = time.time()
        self._target_event.set()

        if not self._target_logged_once:
            x, y, z, conf = mapped
            self.get_logger().info(
                f"感知目标就绪: class={self.target_class}, conf={conf:.2f}, "
                f"xyz=({x:.3f},{y:.3f},{z:.3f}), area={area:.0f}px "
                f"(已按已放置区域排除 + 面积最大优先, SDK原生坐标)"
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

    def _get_latest_target(
        self,
        timeout: float,
        require_fresh: bool,
        tag: str,
        excluded_xyz_list=None,
    ):
        """读取最新视觉目标，返回 (x, y, z, confidence) 或 None。"""
        if not self.use_perception_target:
            self.get_logger().error(f"[{tag}] 未开启 use_perception_target，无法进行视觉伺服。")
            return None

        if self._locked_target is not None and not excluded_xyz_list:
            tx, ty, tz, conf = self._locked_target
            self.get_logger().info(
                f"[{tag}] 使用已锁定目标: "
                f"class={self.target_class}, conf={conf:.2f}, "
                f"xyz=({tx:.3f},{ty:.3f},{tz:.3f})"
            )
            return self._locked_target

        if require_fresh:
            self._target_event.clear()

        t0 = time.time()
        wait_step = 0.2 if require_fresh else 0.05
        while rclpy.ok() and (time.time() - t0) < max(0.01, float(timeout)):
            self._target_event.wait(timeout=wait_step)
            with self._target_lock:
                candidates = [dict(c) for c in self._latest_candidates]
                best = self._select_best_candidate(
                    candidates, excluded_xyz_list=excluded_xyz_list
                )
                stamp = self._latest_target_stamp

            if best is not None:
                tx = float(best["x"])
                ty = float(best["y"])
                tz = float(best["z"])
                conf = float(best["confidence"])
                area = float(best.get("selection_area", 0.0))
                age = max(0.0, time.time() - float(stamp))
                self.get_logger().info(
                    f"[{tag}] 目标 class={self.target_class}, conf={conf:.2f}, "
                    f"xyz=({tx:.3f},{ty:.3f},{tz:.3f}), area={area:.0f}px, age={age:.2f}s"
                )
                return (tx, ty, tz, conf)
            time.sleep(0.05)

        self.get_logger().warn(
            f"[{tag}] 等待感知目标超时 ({timeout:.1f}s)"
        )
        return None

    def _check_pose_converged(self, target_xyz, tag: str) -> bool:
        pose = self._get_pose()
        if pose is None:
            self.get_logger().warn(f"[{tag}] 无法读取当前末端位姿，跳过收敛判断。")
            return False

        dx = pose[0] - float(target_xyz[0])
        dy = pose[1] - float(target_xyz[1])
        dz = pose[2] - float(target_xyz[2])
        # SDK 原生坐标下，当前抓取流程按 Y 轴作为接近/抬升方向。
        err_plane = (dx * dx + dz * dz) ** 0.5
        err_vertical = abs(dy)
        self.get_logger().info(
            f"[{tag}] 收敛检查: err_xz={err_plane * 1000.0:.2f}mm, "
            f"err_y={err_vertical * 1000.0:.2f}mm"
        )
        return (
            err_plane <= self.visual_servo_xy_tol
            and err_vertical <= self.visual_servo_z_tol
        )

    def _apply_hover_offset(self, x: float, y: float, z: float, offset: float):
        """SDK 原生坐标下，“上方”定义为沿 Y 负方向退开。"""
        return float(x), float(y - offset), float(z)

    def _apply_grasp_offset(self, x: float, y: float, z: float, offset: float):
        """抓取接近偏移同样沿 Y 轴生效，正值表示相对目标再向上方退开。"""
        return float(x), float(y - offset), float(z)

    def _apply_lift_offset(self, x: float, y: float, z: float, offset: float):
        """抓取后抬升沿 Y 负方向执行。"""
        return float(x), float(y - offset), float(z)

    def _clear_locked_target(self):
        self._locked_target = None

    def _resolve_place_points(self, first_target):
        tx, ty, tz, _ = first_target
        center_x = tx if self.place_center_use_first_pick_xz else self.place_center_x
        center_z = tz if self.place_center_use_first_pick_xz else self.place_center_z
        plane_y = (
            ty if self.place_plane_follow_first_pick_y else self.place_plane_y
        ) + self.place_plane_y_offset
        points = build_heart_place_points_xz(
            point_count=self.place_point_count,
            center_x=center_x,
            plane_y=plane_y,
            center_z=center_z,
            heart_radius_m=self.place_heart_radius_m,
        )
        self.get_logger().info(
            "已生成心形放置点: "
            f"count={len(points)}, center_x={center_x:.3f}, "
            f"plane_y={plane_y:.3f}, center_z={center_z:.3f}"
        )
        for idx, (px, py, pz) in enumerate(points, start=1):
            self.get_logger().info(
                f"[PLACE-PLAN] point[{idx:02d}] = ({px:.3f},{py:.3f},{pz:.3f})"
            )
        return points

    def _run_place_cycle(self, place_xyz, place_idx: int) -> bool:
        px, py, pz = (float(place_xyz[0]), float(place_xyz[1]), float(place_xyz[2]))
        self._last_place_contact_xyz = (px, py, pz)
        transport_y_offset = max(
            self.place_transport_y_offset, self.place_approach_y_offset
        )
        transport_x, transport_y, transport_z = self._apply_lift_offset(
            px, py, pz, transport_y_offset
        )
        app_x, app_y, app_z = self._apply_lift_offset(
            px, py, pz, self.place_approach_y_offset
        )
        self.get_logger().info(
            f"[PLACE-{place_idx:02d}] 放置流程开始: place=({px:.3f},{py:.3f},{pz:.3f}), "
            f"transport=({transport_x:.3f},{transport_y:.3f},{transport_z:.3f}), "
            f"approach=({app_x:.3f},{app_y:.3f},{app_z:.3f})"
        )

        if not self._move_to(
            transport_x,
            transport_y,
            transport_z,
            point_idx=400 + place_idx * 10 + 1,
        ):
            return False
        time.sleep(self.visual_servo_settle_sec)
        self._post_reach_fk_check(
            transport_x,
            transport_y,
            transport_z,
            tag=f"PLACE_{place_idx:02d}_TRANSPORT",
        )

        need_approach_step = (
            abs(app_x - transport_x) > 1e-9
            or abs(app_y - transport_y) > 1e-9
            or abs(app_z - transport_z) > 1e-9
        )
        if need_approach_step:
            if not self._move_to(
                app_x, app_y, app_z, point_idx=400 + place_idx * 10 + 2
            ):
                return False
            time.sleep(self.visual_servo_settle_sec)
            self._post_reach_fk_check(
                app_x, app_y, app_z, tag=f"PLACE_{place_idx:02d}_APP"
            )

        if not self._move_to(px, py, pz, point_idx=400 + place_idx * 10 + 3):
            return False
        time.sleep(self.visual_servo_settle_sec)
        self._post_reach_fk_check(px, py, pz, tag=f"PLACE_{place_idx:02d}")
        current_place_pose = self._get_pose()
        if current_place_pose is not None:
            self._last_place_contact_xyz = (
                float(current_place_pose[0]),
                float(current_place_pose[1]),
                float(current_place_pose[2]),
            )

        if self.enable_point_gripper_actions:
            if not self._call_gripper_action(
                self.release_action_name, f"PLACE-{place_idx:02d}-OPEN"
            ):
                return False
            time.sleep(self.place_release_wait_sec)

        if not self._move_to(
            transport_x,
            transport_y,
            transport_z,
            point_idx=400 + place_idx * 10 + 4,
        ):
            return False
        time.sleep(self.visual_servo_settle_sec)
        self._post_reach_fk_check(
            transport_x,
            transport_y,
            transport_z,
            tag=f"PLACE_{place_idx:02d}_RETRACT"
        )
        self.get_logger().info(f"[PLACE-{place_idx:02d}] 放置流程完成。")
        return True

    def _run_visual_servo_pick_closed_loop(
        self,
        initial_target=None,
        destroy_subscription_after_lock=None,
    ) -> bool:
        """SDK 原生坐标下视觉伺服闭环：对齐 -> 下探 -> 抓取 -> 抬升。"""
        self.get_logger().info(
            "闭环视觉伺服已启用（SDK原生坐标）：检测-对齐-下探-抓取-抬升。"
        )
        self.get_logger().info(
            "视觉伺服首段将先沿 Y 负方向退开 "
            f"{self.visual_servo_hover_z_offset * 100.0:.1f}cm。"
        )

        original_use_orientation = self.use_orientation
        if self.force_orientation_in_visual_servo and (not self.use_orientation):
            self.use_orientation = True
            self.get_logger().warn(
                "检测到 use_orientation=false。为避免工具偏移导致抓取点漂移，"
                "视觉伺服阶段已临时强制 use_orientation=true。"
            )

        try:
            if destroy_subscription_after_lock is None:
                destroy_subscription_after_lock = self.freeze_perception_stream_after_lock

            target = initial_target
            if target is None:
                target = self._get_latest_target(
                    timeout=self.perception_timeout_sec,
                    require_fresh=False,
                    tag="VS-INIT",
                )
            else:
                tx, ty, tz, conf = target
                self.get_logger().info(
                    f"[VS-INIT] 使用预选目标: class={self.target_class}, "
                    f"conf={conf:.2f}, xyz=({tx:.3f},{ty:.3f},{tz:.3f})"
                )
            if target is None:
                self.get_logger().error("视觉伺服启动失败：未获取到初始目标。")
                return False

            if self.lock_target_after_first_detection:
                tx, ty, tz, conf = target
                self._locked_target = target
                with self._target_lock:
                    self._latest_target = target
                    self._latest_target_stamp = time.time()
                self.get_logger().info(
                    "已锁定首个感知目标，后续运动将使用固定目标点: "
                    f"conf={conf:.2f}, xyz=({tx:.3f},{ty:.3f},{tz:.3f})"
                )
                if (
                    destroy_subscription_after_lock
                    and self._objects_sub is not None
                ):
                    self.destroy_subscription(self._objects_sub)
                    self._objects_sub = None
                    self.get_logger().info(
                        "已冻结感知订阅：后续运动不再接收新的目标更新。"
                    )

            if self.enable_point_gripper_actions:
                # 先张开，避免接近阶段误夹持
                if not self._call_gripper_action(self.release_action_name, "VS-OPEN"):
                    return False
            else:
                self.get_logger().warn("手爪动作已禁用，将仅执行视觉伺服运动不闭合抓取。")

            # 0) 强制首步：先到目标上方 >=10cm
            tx, ty, tz, _ = target
            initial_hover_offset = max(0.10, self.visual_servo_hover_z_offset)
            hover_x, hover_y, hover_z = self._apply_hover_offset(
                tx, ty + self.perception_z_offset, tz, initial_hover_offset
            )
            self.get_logger().info(
                "[VS-HOVER-INIT] 首步先沿 Y 负方向退开到目标上方: "
                f"target=({tx:.3f},{ty:.3f},{tz:.3f}), "
                f"hover=({hover_x:.3f},{hover_y:.3f},{hover_z:.3f}) "
                f"(y_offset=-{initial_hover_offset:.3f}m)"
            )
            if not self._target_guard_check(hover_x, hover_y, hover_z):
                return False
            if not self._move_to(hover_x, hover_y, hover_z, point_idx=90):
                return False
            time.sleep(self.visual_servo_settle_sec)
            self._post_reach_fk_check(hover_x, hover_y, hover_z, tag="VS_HOVER_INIT")

            # 1) 悬停对齐（高于目标）
            align_stable = 0
            for i in range(1, self.visual_servo_align_iters + 1):
                if not self.lock_target_after_first_detection:
                    nxt = self._get_latest_target(
                        timeout=self.visual_servo_target_timeout,
                        require_fresh=(self.visual_servo_require_fresh_target or i > 1),
                        tag=f"VS-ALIGN-{i}",
                    )
                    if nxt is not None:
                        target = nxt

                tx, ty, tz, _ = target
                hover_x, hover_y, hover_z = self._apply_hover_offset(
                    tx,
                    ty + self.perception_z_offset,
                    tz,
                    self.visual_servo_hover_z_offset,
                )
                if not self._target_guard_check(hover_x, hover_y, hover_z):
                    return False
                if not self._move_to(hover_x, hover_y, hover_z, point_idx=100 + i):
                    return False
                time.sleep(self.visual_servo_settle_sec)
                self._post_reach_fk_check(
                    hover_x, hover_y, hover_z, tag=f"VS_ALIGN_{i}"
                )

                if self._check_pose_converged(
                    (hover_x, hover_y, hover_z), tag=f"VS_ALIGN_{i}"
                ):
                    align_stable += 1
                else:
                    align_stable = 0
                if align_stable >= 1:
                    break

            if self.visual_servo_require_align_converged and align_stable < 1:
                self.get_logger().error(
                    "悬停对齐未收敛，已停止下探抓取（安全保护）。"
                )
                return False

            if (
                self.enable_point_gripper_actions
                and self.enable_prepare_before_grasp
                and self.prepare_action_name
            ):
                if not self._call_gripper_action(self.prepare_action_name, "VS-PREP"):
                    return False

            # 2) 抓取高度对齐（接近目标）
            grasp_stable = 0
            for i in range(1, self.visual_servo_grasp_iters + 1):
                if not self.lock_target_after_first_detection:
                    nxt = self._get_latest_target(
                        timeout=self.visual_servo_target_timeout,
                        require_fresh=self.visual_servo_require_fresh_target,
                        tag=f"VS-GRASP-{i}",
                    )
                    if nxt is not None:
                        target = nxt

                tx, ty, tz, _ = target
                grasp_x, grasp_y, grasp_z = self._apply_grasp_offset(
                    tx,
                    ty + self.perception_z_offset,
                    tz,
                    self.visual_servo_grasp_z_offset,
                )
                if not self._target_guard_check(grasp_x, grasp_y, grasp_z):
                    return False
                if not self._move_to(grasp_x, grasp_y, grasp_z, point_idx=200 + i):
                    return False
                time.sleep(self.visual_servo_settle_sec)
                self._post_reach_fk_check(
                    grasp_x, grasp_y, grasp_z, tag=f"VS_GRASP_{i}"
                )

                if self._check_pose_converged(
                    (grasp_x, grasp_y, grasp_z), tag=f"VS_GRASP_{i}"
                ):
                    grasp_stable += 1
                else:
                    grasp_stable = 0
                if grasp_stable >= 1:
                    break

            # 3) 抓取动作
            if self.enable_point_gripper_actions:
                if not self._call_gripper_action(self.grasp_action_name, "VS-GRIP"):
                    return False
                time.sleep(self.visual_servo_grasp_wait_sec)

            # 4) 抬升，避免拖拽
            curr = self._get_pose()
            if curr is None:
                self.get_logger().error("抓取后无法读取当前位姿，抬升失败。")
                return False
            lift_x, lift_y, lift_z = self._apply_lift_offset(
                curr[0], curr[1], curr[2], self.visual_servo_lift_z
            )
            if not self._target_guard_check(lift_x, lift_y, lift_z):
                return False
            if not self._move_to(lift_x, lift_y, lift_z, point_idx=299):
                return False
            self._post_reach_fk_check(lift_x, lift_y, lift_z, tag="VS_LIFT")

            self.get_logger().info("闭环视觉伺服抓取流程完成。")
            return True
        finally:
            self.use_orientation = original_use_orientation

    def _run_visual_pick_place_series(self) -> bool:
        placed_points = []
        place_points = None

        for idx in range(1, self.place_point_count + 1):
            self._clear_locked_target()
            target = self._get_latest_target(
                timeout=self.perception_timeout_sec,
                require_fresh=(idx > 1),
                tag=f"SERIES-PICK-{idx:02d}",
                excluded_xyz_list=placed_points,
            )
            if target is None:
                self.get_logger().error(
                    f"[SERIES] 第 {idx} 颗橘子未获取到有效目标，流程结束。"
                )
                return False

            if place_points is None:
                place_points = self._resolve_place_points(target)

            self.get_logger().info(
                f"[SERIES] 开始第 {idx}/{self.place_point_count} 颗橘子的抓取。"
            )
            if not self._run_visual_servo_pick_closed_loop(
                initial_target=target,
                destroy_subscription_after_lock=False,
            ):
                self.get_logger().error(f"[SERIES] 第 {idx} 颗橘子抓取失败。")
                return False

            place_xyz = place_points[idx - 1]
            self.get_logger().info(
                f"[SERIES] 开始第 {idx}/{self.place_point_count} 颗橘子的放置。"
            )
            if not self._run_place_cycle(place_xyz, idx):
                self.get_logger().error(f"[SERIES] 第 {idx} 颗橘子放置失败。")
                return False

            exclusion_xyz = self._last_place_contact_xyz or place_xyz
            placed_points.append(exclusion_xyz)
            self.get_logger().info(
                f"[SERIES] 已记录放置排除区域 point[{idx:02d}] = "
                f"({float(exclusion_xyz[0]):.3f},{float(exclusion_xyz[1]):.3f},{float(exclusion_xyz[2]):.3f}), "
                f"radius={self.placed_target_exclusion_radius_m:.3f}m"
            )
            self._clear_locked_target()
            self._target_event.clear()
            if idx < self.place_point_count:
                self.get_logger().info(
                    f"[SERIES] 第 {idx} 颗橘子已完成，等待 {self.point_wait_sec:.1f}s 后处理下一颗。"
                )
                time.sleep(max(0.0, self.point_wait_sec))

        self.get_logger().info(
            f"[SERIES] 已完成 {self.place_point_count} 颗橘子的抓取与心形放置。"
        )
        return True

    def _get_pose(self):
        state = self._get_state_snapshot()
        if state is None:
            return None
        return state["xyz"]

    def _get_pose_quick(self, timeout: float = 0.15):
        state = self._get_state_snapshot(timeout=timeout)
        if state is None:
            return None
        return state["xyz"]

    def _get_state_snapshot(self, timeout: float = 3.0):
        req = GetRobotState.Request()
        future = self.cli_state.call_async(req)
        if not self._wait_future(future, timeout=max(0.05, float(timeout))):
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
        if use_ori:
            req.target_pose = euler_to_pose(x, y, z, self.rx, self.ry, self.rz)
        else:
            # 位置模式下发送单位四元数，触发控制器“无姿态提示”分支，
            # 使用当前姿态进行工具偏移换算，避免姿态约束导致 IK 难解。
            pose = Pose()
            pose.position.x = float(x)
            pose.position.y = float(y)
            pose.position.z = float(z)
            pose.orientation.w = 1.0
            req.target_pose = pose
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
            future,
            timeout=call_timeout,
            label=label,
            include_pose=True,
            target_xyz=(float(x), float(y), float(z)),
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

    def _call_gripper_action(
        self, action_name: str, tag: str, timeout_sec: float = 20.0
    ) -> bool:
        req = GripperAction.Request()
        req.action_name = action_name
        future = self.cli_gripper.call_async(req)
        if not self._wait_future_with_progress(
            future,
            timeout=timeout_sec,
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

    def _run_startup_gripper_preflight(self) -> bool:
        if not self.enable_point_gripper_actions:
            return True
        if not self.enable_gripper_preflight:
            self.get_logger().info("手爪启动预检已禁用。")
            return True

        self.get_logger().info("启动预检：检查手爪 CAN 通道...")
        ok = self._call_gripper_action(
            action_name="snapshot",
            tag="GRIPPER-PRECHECK",
            timeout_sec=8.0,
        )
        if ok:
            actions = self._list_gripper_actions(timeout_sec=8.0)
            if actions is None:
                self.get_logger().warn(
                    "手爪启动预检：无法获取动作列表，跳过动作名校验。"
                )
                self.get_logger().info("手爪启动预检通过。")
                return True

            required_actions = []
            for name in (
                self.prepare_action_name if self.enable_prepare_before_grasp else "",
                self.grasp_action_name,
                self.release_action_name,
            ):
                action = str(name or "").strip()
                if action:
                    required_actions.append(action)
            missing = sorted(
                action
                for action in set(required_actions)
                if action not in actions
            )
            if missing:
                self.get_logger().error(
                    "手爪动作名校验失败：缺少动作 "
                    f"{missing}；当前已加载动作: {actions}。"
                )
                self.get_logger().error(
                    "请检查 robot_controller_node 的 hand_model 与 "
                    "gripper_config 是否匹配（例如 o6 + O6_positions.yaml，"
                    "l20lite + L10_positions.yaml）。"
                )
                return False

            self.get_logger().info("手爪启动预检通过。")
            return True

        self.get_logger().warn(
            "手爪启动预检失败。可能的原因："
            "\n  1) robot_controller_node 未启动；启动方式："
            "\n     ros2 launch dexbot_bringup dexrob_full.launch.py robot_ip:=192.168.2.84"
            "\n     （或先 `source config/robot_defaults.env` 后省略 robot_ip 参数）"
            "\n  2) CAN 口未启动；启动方式："
            "\n     sudo ip link set can0 up type can bitrate 1000000"
            "\n  3) 手爪硬件故障或断连。"
            "\n\n如果暂不需要手爪，可禁用预检："
            "\n  ros2 run dexbot_toolbox xcore_move_to_xyz_node enable_gripper_preflight:=false"
        )
        # 改为 warning 而非 error，允许程序继续运行（可选行为）
        # return False  # 取消注释以要求预检必须通过
        return True  # 允许程序在预检失败时继续运行

    def _list_gripper_actions(self, timeout_sec: float = 8.0):
        req = GripperAction.Request()
        req.action_name = "list_actions"
        future = self.cli_gripper.call_async(req)
        if not self._wait_future_with_progress(
            future,
            timeout=timeout_sec,
            label="[GRIPPER-LIST] list_actions",
            log_interval=1.5,
        ):
            self.get_logger().warn("获取手爪动作列表超时。")
            return None

        resp = future.result()
        if resp is None:
            self.get_logger().warn("获取手爪动作列表无响应。")
            return None
        if not resp.success:
            self.get_logger().warn(f"获取手爪动作列表失败: {resp.message}")
            return None

        try:
            actions = json.loads(resp.message)
            if not isinstance(actions, list):
                raise ValueError("not list")
            return [str(v) for v in actions]
        except Exception:
            self.get_logger().warn(
                f"解析手爪动作列表失败，raw={resp.message}"
            )
            return None

    def _run_point_gripper_action(self, point_idx: int) -> bool:
        if not self.enable_point_gripper_actions:
            return True

        tag = f"P{point_idx}"
        prepare_idx = max(1, self.grasp_point_index - 1)

        if self.enable_prepare_before_grasp and self.prepare_action_name:
            if self.use_perception_target and self.visual_pick_only and point_idx == 1:
                self.get_logger().info(
                    f"[{tag}] 单目标抓取模式：执行预抓取动作: {self.prepare_action_name}"
                )
                if not self._call_gripper_action(self.prepare_action_name, f"{tag}-PREP"):
                    return False
            elif point_idx == prepare_idx and prepare_idx < self.grasp_point_index:
                self.get_logger().info(
                    f"[{tag}] 抓取前一站执行预抓取动作: {self.prepare_action_name}"
                )
                if not self._call_gripper_action(self.prepare_action_name, f"{tag}-PREP"):
                    return False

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
        """拒绝过大的目标跳变，SDK 原生坐标下按 XZ 平面 + Y 竖直方向判断。"""
        if not self.enable_target_guard:
            return True

        curr = self._get_pose()
        if curr is None:
            self.get_logger().error(
                "目标保护：无法获取当前位姿，出于安全考虑拒绝该目标点。"
            )
            return False

        dx = x - curr[0]
        dy = y - curr[1]
        dz = z - curr[2]
        dplane = (dx * dx + dz * dz) ** 0.5
        ady = abs(dy)

        if dplane > self.max_target_step_xy or ady > self.max_target_step_z:
            self.get_logger().error(
                "目标保护拒绝："
                f"当前=({curr[0]:.3f},{curr[1]:.3f},{curr[2]:.3f}), "
                f"目标=({x:.3f},{y:.3f},{z:.3f}), "
                f"dxz={dplane:.3f}>{self.max_target_step_xy:.3f} 或 "
                f"|dy|={ady:.3f}>{self.max_target_step_z:.3f}。"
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
            if not self._run_startup_gripper_preflight():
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

        if visual_pick_mode:
            if self.enable_visual_pick_place_series:
                if not self.enable_visual_servo_closed_loop:
                    self.get_logger().error(
                        "多橘子抓取放置模式要求 enable_visual_servo_closed_loop=true。"
                    )
                elif not self._run_visual_pick_place_series():
                    self.get_logger().error("多橘子抓取放置流程失败。")
            elif self.enable_visual_servo_closed_loop:
                if not self._run_visual_servo_pick_closed_loop():
                    self.get_logger().error("闭环视觉伺服流程失败。")
            else:
                self.get_logger().info(
                    "单目标抓取模式已启用：执行单次感知点抓取（预抓取 -> 抓取）。"
                )
                sequence = build_motion_sequence(
                    init_xyz=(self.init_x, self.init_y, self.init_z),
                    prep_height=self.prep_height,
                    point3=self.point3,
                    point4=self.point4,
                    point5=self.point5,
                    point6=self.point6,
                    visual_pick_only=True,
                )
                self._execute_sequence_online(sequence)
            self.get_logger().info("视觉伺服流程结束。按 Ctrl+C 关闭节点。")
        elif self.preplan_all_points:
            sequence = build_motion_sequence(
                init_xyz=(self.init_x, self.init_y, self.init_z),
                prep_height=self.prep_height,
                point3=self.point3,
                point4=self.point4,
                point5=self.point5,
                point6=self.point6,
                visual_pick_only=False,
            )
            if self._preplan_sequence(sequence):
                self._execute_sequence_from_plan(sequence)
            else:
                self.get_logger().error("预规划阶段失败，未执行轨迹。")
        else:
            sequence = build_motion_sequence(
                init_xyz=(self.init_x, self.init_y, self.init_z),
                prep_height=self.prep_height,
                point3=self.point3,
                point4=self.point4,
                point5=self.point5,
                point6=self.point6,
                visual_pick_only=False,
            )
            self._execute_sequence_online(sequence)
            self.get_logger().info("固定点位序列结束。按 Ctrl+C 关闭节点。")

        if not visual_pick_mode and self.preplan_all_points:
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
