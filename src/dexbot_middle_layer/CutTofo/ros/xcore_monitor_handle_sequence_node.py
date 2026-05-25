#!/usr/bin/env python3
"""
链式刀把接近监控（简化版）：以刀把中心为主，按固定航点序列发布 ``/follow/target_pose``，
由 ``xcore_follow_tcp_chain_node`` 执行（允许 MoveL 斜线，航点为精确几何点）。

坐标系：全部为 ``Body_Base_link``。

航点顺序（xh,yh,zh 为锁定后的刀把中心，x0,y0,z0 为序列开始时的 TCP 位置）：
  全程 **仅平移**：目标 ``PoseStamped`` 的位置按下列点变化，**四元数固定为序列开始时
  当前 TCP 姿态**。**默认**订阅跟随节点 ``segment_done_topic``（``std_msgs/String``，形如
  ``{seq}:OK``），每发一条 ``target_pose`` 后**等待**本段执行结束（``OK``）再发下一航点，避免上一段未完成就叠下一段。
  序列线程启动时会**最多等待** ``sequence_start_tcp_wait_sec``（默认 3s）直至收到
  ``current_tcp_pose_topic`` 的首帧，避免锁定刀把瞬间尚无 TCP 而误报失败。
  若 ``wait_follow_segment_done_enable:=false``，则退回为航点间仅
  ``sleep(max(follow_min_interval_sec, post_reach_sleep_before_next_target_sec))``。
  **默认** ``follow_batch_sequence_enable:=true``：五步接近打包为 JSON 一次发
  ``/follow/execute_sequence``，跟随内连续执行（段间 ``follow_batch_inter_sleep_sec``），
  省去逐步 ``segment_done`` 往返与 ``post_reach_sleep``。
  1) (x0, yh−y_before, z0)
  2) (xh, yh−y_before, z0)
  3) (xh, yh−y_before, max(zh−z_before, z_floor))
  4) (xh, yh−y_before+y_step, z 同上)
  5) (xh, yh, max(zh, z_floor))

发布 ``target_pose`` 时会在 x/y/z 上分别叠加 ``target_x_compensation_m``（默认 −0.01 m，即 −1 cm）、
``target_y_compensation_m``（默认 0.01 m，即 +1 cm）、``target_z_compensation_m``，
用于标定或感知误差补偿。

**左右臂** ``arm_type``（默认 ``right``）：与跟随节点 ``arm_type`` 一致。``right`` 时 Y 接近航点用
``yh+y_before``、第四步为 ``yh+y_before−y_step``（相对左臂 ``yh−y_before`` / ``+y_step`` 镜像）。

**末端抓握（可选）**：若 ``post_sequence_o6_grasp_enable:=true``（默认 true）且
``wait_follow_segment_done_enable:=true``，五步到位后再向 ``hand_o6_degrees_topic`` 发
``std_msgs/String``（逗号分隔 6 个 0–100 角度，默认 ``0,80,0,0,0,0``），由
``xcore_follow_tcp_chain_node_movej``（``hand_o6_enable:=true``）经 linkerbot **O6** CAN 执行；
收到 ``segment_done`` 为 ``OK`` 后，再沿当前 TCP 平移 ``post_grasp_tcp_plus_y_m``（默认 0.08 m，
恒为正的距离）：**左臂**沿 **TCP +Y**，**右臂**沿 **TCP −Y**；姿态仍用 ``q_fix``。
回撤到位后，若 ``post_grasp_joint_home_enable:=true``（默认 true），经 ``/follow/move_abs_joints_rad``
发 7 关节弧度（``post_grasp_joint_home_rad_csv``）并等待 ``segment_done``。

默认**不按桌面估高度**：``table_masks_topic`` 留空时不订阅桌面 mask，``z_floor`` 取负无穷等价
（路径 z 仅由 TCP/刀把几何决定）。若需恢复桌面 Z 下限，可再设 ``table_masks_topic`` 等参数。

**感知订阅开关** ``perception_subscribe_enable``（默认 ``true``）：

- ``true``（当前推荐）：订阅 ``handle_objects_topic``（默认 ``/objects_with_pose``）、深度、
  内参与标定；从 ``pose_estimator_node`` 输出锁刀把中心（优先 mask+深度，否则 ``pose.position``），
  自动启动接近 + O6 + TCP±Y。**无需** ``cut_tofu_object_recognition_node``。
- ``false``（与识别节点配合）：阶段一仅来自 ``external_handle_goal_topic``；可开
  ``recognition_phase2_enable`` 接阶段二 JSON。

**刀把位置锁定**（仅 ``perception_subscribe_enable=true`` 且订阅 handle 时）：默认 ``multi_frame_lock_enabled:=false``，
识别到**一帧**有效刀把即启动接近序列；设为 ``true`` 时按 ``lock_min_samples``（默认 6）与 ``lock_max_std_m`` 多帧稳定后再运动。

**单次任务（默认开）**：``handle_sequence_single_shot_enable:=true`` 时，第一次接近+（可选）O6+TCP+Y
整段线程结束后**不再**响应刀把话题重新锁定；需再跑请重启监控节点或设该参数为 false。

**识别节点阶段二**：若 ``recognition_phase2_enable:=true``（默认 false），订阅 ``recognition_phase2_json_topic``
（默认 ``/task/recognition/phase2_json``，``std_msgs/String``）中 JSON 整包（字段 ``escape_joint5_rad``、
``obstacle``、``tofu``），由本节点**依次**向跟随发布 ``escape_joint5``、``ObstacleBox``、
``safety=OK`` + 豆腐 ``target_pose``（叠加与刀把序列相同的 x/y/z 补偿），并等待 ``segment_done``。

**阶段三（切割）**：``phase3_enable:=true``（默认 false）且 ``phase3_auto_after_phase2:=true`` 时，阶段二豆腐段
OK 后自动执行刀序（见 ``phase3_sequence_json_path``）；向识别发 ``height_stream_enable``，
订阅 ``tofu_mask_top_y`` 监测推刀/倒伏。阶段二 JSON 可 ``phase2_json_latch_enable`` 闩锁供
``/task/monitor/start_phase3`` 单独调试。

话题（``perception_subscribe_enable=true`` 时）：``handle_objects_topic``（默认 ``/objects_with_pose``）为**刀把**。
可选 ``table_masks_topic``：非空时仍可从桌面 mask+深度估 z 并发布 ``table_workspace_topic``。
"""

from __future__ import annotations

import json
import os
import threading
import time
from typing import Any, Dict, List, Optional, Tuple

import cv2
import numpy as np
import rclpy
import yaml
from cv_bridge import CvBridge
from dexbot_interfaces_mid.msg import ObjectState, ObjectStateArray, ObstacleBox, TableWorkspace
from geometry_msgs.msg import PoseStamped
from rcl_interfaces.msg import ParameterDescriptor
from rclpy.node import Node
from rclpy.qos import DurabilityPolicy, HistoryPolicy, QoSProfile, ReliabilityPolicy
from sensor_msgs.msg import CameraInfo, Image
from std_msgs.msg import Bool, Float64, String
from std_srvs.srv import Trigger

from scipy.spatial.transform import Rotation as R

from CutTofo.ros.cut_tofu_phase3_lib import (
    default_sequence_json_path,
    load_phase3_sequence,
    run_phase3_cutting,
)

_TCP_POSE_QOS = QoSProfile(
    reliability=ReliabilityPolicy.RELIABLE,
    durability=DurabilityPolicy.VOLATILE,
    history=HistoryPolicy.KEEP_LAST,
    depth=10,
)


_CUTTOFO_PKG_ROOT = os.path.normpath(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..")
)


def _default_calibration_file() -> str:
    """Resolve calibration file path relative to package root."""
    return os.path.join(
        _CUTTOFO_PKG_ROOT, "config", "calib_right", "calibration_result.yaml"
    )


def _split_keywords(v: str) -> List[str]:
    return [s.strip().lower() for s in str(v).split(",") if s.strip()]


class XcoreMonitorHandleSequenceNode(Node):
    def __init__(self) -> None:
        super().__init__("xcore_monitor_handle_sequence")

        self.declare_parameter("table_masks_topic", "")
        self.declare_parameter("handle_objects_topic", "/objects_with_pose")
        self.declare_parameter("depth_topic", "/camera/depth/image_raw")
        self.declare_parameter("camera_info_topic", "/camera/color/camera_info")
        self.declare_parameter("current_tcp_pose_topic", "/follow/current_tcp_pose")
        self.declare_parameter("target_topic", "/follow/target_pose")
        self.declare_parameter("safety_topic", "/follow/safety_status")
        self.declare_parameter("table_workspace_topic", "/follow/table_workspace")
        self.declare_parameter("table_workspace_publish_min_interval_sec", 0.5)
        self.declare_parameter("table_class_keywords", "table,desk,desktop")
        self.declare_parameter("handle_class_keywords", "wooden cleaver handle,handle,cleaver handle")
        self.declare_parameter("table_min_confidence", 0.15)
        self.declare_parameter("handle_min_confidence", 0.20)
        self.declare_parameter("depth_scale", 1.0)
        self.declare_parameter(
            "calibration_file",
            _default_calibration_file(),
        )
        self.declare_parameter("z_clearance_above_table_m", 0.05)
        self.declare_parameter(
            "arm_type",
            "right",
            ParameterDescriptor(
                description="left|right：右臂时 Y 接近航点相对刀把中心取反（yh+y_before 等），"
                "与 xcore_follow_tcp_chain_node_movej 的 arm_type 一致"
            ),
        )
        self.declare_parameter("y_before_handle_m", 0.13)  #原来是15
        self.declare_parameter("z_before_handle_m", 0.05)
        self.declare_parameter("y_step_after_z_m", 0.11)   #原来是13
        self.declare_parameter("lock_min_samples", 6)
        self.declare_parameter(
            "multi_frame_lock_enabled",
            False,
        )
        self.declare_parameter("lock_max_std_m", 0.004)
        self.declare_parameter("follow_min_interval_sec", 1.6)
        # 与 follow_min 取 max 作为相邻航点之间的 sleep；需 ≥ xcore_follow_tcp_chain_node* 的
        # min_move_interval_sec（默认 1.5），否则下一步会在跟随里被静默丢弃。
        self.declare_parameter("post_reach_sleep_before_next_target_sec", 1.55)
        self.declare_parameter("post_grasp_follow_sleep_sec", 0.0)
        self.declare_parameter("follow_segment_done_topic", "/follow/segment_done")
        self.declare_parameter("wait_follow_segment_done_enable", True)
        self.declare_parameter("wait_follow_segment_done_timeout_sec", 180.0)
        self.declare_parameter("wait_follow_segment_done_max_retries", 80)
        self.declare_parameter("tcp_stop_below_surface_margin_m", 0.03)
        self.declare_parameter("pre_target_ok_sleep_sec", 0.15)
        self.declare_parameter("capture_status_log_period_sec", 5.0)
        self.declare_parameter("post_sequence_o6_grasp_enable", True)
        self.declare_parameter("hand_o6_degrees_topic", "/follow/hand_o6_deg")
        self.declare_parameter("hand_o6_close_degrees_csv", "0,0,80,0,0,0")
        self.declare_parameter(
            "post_grasp_tcp_plus_y_m",
            0.35,
            ParameterDescriptor(
                description="O6 抓握后沿 TCP 平移距离(m，≥0)。左臂=+Y，右臂=−Y（由 arm_type 决定轴向）。"
            ),
        )
        self.declare_parameter("target_z_compensation_m", 0.01)
        self.declare_parameter("target_y_compensation_m", -0.02)
        self.declare_parameter("target_x_compensation_m", -0.03)
        self.declare_parameter(
            "sequence_start_tcp_wait_sec",
            3.0,
        )
        self.declare_parameter("handle_sequence_single_shot_enable", True)
        self.declare_parameter(
            "external_handle_goal_topic",
            "/task/handle_goal_body",
        )
        self.declare_parameter(
            "phase1_complete_topic",
            "/task/phase1_complete",
        )
        self.declare_parameter(
            "mission_reset_topic",
            "/task/reset_mission_latch",
        )
        self.declare_parameter("follow_batch_sequence_enable", True)
        self.declare_parameter(
            "follow_execute_sequence_topic",
            "/follow/execute_sequence",
        )
        self.declare_parameter("follow_batch_inter_sleep_sec", 0.05)
        self.declare_parameter("recognition_phase2_enable", False)
        self.declare_parameter(
            "recognition_phase2_json_topic",
            "/task/recognition/phase2_json",
        )
        self.declare_parameter(
            "follow_escape_joint5_topic",
            "/follow/escape_joint5_rad",
        )
        self.declare_parameter(
            "follow_obstacle_box_topic",
            "/follow/obstacle_box",
        )
        self.declare_parameter(
            "perception_subscribe_enable",
            True,
            ParameterDescriptor(
                description="true: 订阅 /objects_with_pose+深度+内参，自锁刀把（推荐，无需识别节点）；"
                "false: 阶段一来自 /task/handle_goal_body，可选阶段二 JSON"
            ),
        )
        self.declare_parameter("phase3_enable", False)
        self.declare_parameter("phase3_auto_after_phase2", True)
        self.declare_parameter(
            "phase3_skip_phase2_motion",
            False,
            ParameterDescriptor(
                description="true: 收到阶段二 JSON 仅闩锁不运动（刀已在悬停位时单独调试阶段三）"
            ),
        )
        self.declare_parameter("phase2_json_latch_enable", True)
        self.declare_parameter(
            "phase3_sequence_json_path",
            default_sequence_json_path(),
        )
        self.declare_parameter(
            "height_stream_enable_topic",
            "/task/cutting/height_stream_enable",
        )
        self.declare_parameter(
            "tofu_mask_top_y_topic",
            "/task/cutting/tofu_mask_top_y",
        )
        self.declare_parameter("mask_top_height_delta_stop_m", 0.015)
        self.declare_parameter("mask_top_fall_delta_stop_m", 0.02)
        self.declare_parameter("post_grasp_joint_home_enable", True)
        self.declare_parameter(
            "follow_move_abs_joints_topic",
            "/follow/move_abs_joints_rad",
        )
        self.declare_parameter(
            "post_grasp_joint_home_rad_csv",
            "0.6771874035628581,1.457569969100333,-1.8302559944183567,"
            "1.502017901325063,1.335380130230057,0.3556589584147424,0.7204762615021582",
            ParameterDescriptor(
                description="阶段一 O6 抓握并沿 TCP 回撤后 MoveAbsJ 的 7 关节弧度（J1–J7，逗号分隔）"
            ),
        )

        self._table_keywords = _split_keywords(
            str(self.get_parameter("table_class_keywords").value)
        )
        self._handle_keywords = _split_keywords(
            str(self.get_parameter("handle_class_keywords").value)
        )
        self._table_min_conf = float(self.get_parameter("table_min_confidence").value)
        self._handle_min_conf = float(self.get_parameter("handle_min_confidence").value)
        self._depth_scale = float(self.get_parameter("depth_scale").value)
        self._z_clear = max(0.0, float(self.get_parameter("z_clearance_above_table_m").value))
        arm_raw = str(self.get_parameter("arm_type").value).strip().lower()
        self._arm_type = "right" if arm_raw in ("right", "r", "1") else "left"
        self._y_before = max(0.0, float(self.get_parameter("y_before_handle_m").value))
        self._z_before = max(0.0, float(self.get_parameter("z_before_handle_m").value))
        self._y_step = max(0.0, float(self.get_parameter("y_step_after_z_m").value))
        lock_cfg = max(3, int(self.get_parameter("lock_min_samples").value))
        mf_raw = self.get_parameter("multi_frame_lock_enabled").value
        self._multi_frame_lock = (
            bool(mf_raw)
            if isinstance(mf_raw, bool)
            else str(mf_raw).strip().lower() in ("1", "true", "yes", "on")
        )
        self._lock_min_n = lock_cfg if self._multi_frame_lock else 1
        self._lock_max_std = max(1e-4, float(self.get_parameter("lock_max_std_m").value))
        self._follow_min_int = max(0.5, float(self.get_parameter("follow_min_interval_sec").value))
        self._post_reach_next_gap = max(
            0.0,
            float(self.get_parameter("post_reach_sleep_before_next_target_sec").value),
        )
        self._sequential_target_gap = max(self._follow_min_int, self._post_reach_next_gap)
        self._post_grasp_follow_sleep = max(
            0.0, float(self.get_parameter("post_grasp_follow_sleep_sec").value)
        )
        self._segment_done_topic = str(
            self.get_parameter("follow_segment_done_topic").value
        ).strip()
        wsd_raw = self.get_parameter("wait_follow_segment_done_enable").value
        self._wait_segment_done_enable = (
            bool(wsd_raw)
            if isinstance(wsd_raw, bool)
            else str(wsd_raw).strip().lower() in ("1", "true", "yes", "on")
        )
        self._wait_done_timeout = max(
            5.0, float(self.get_parameter("wait_follow_segment_done_timeout_sec").value)
        )
        self._wait_done_max_retries = max(
            1, int(self.get_parameter("wait_follow_segment_done_max_retries").value)
        )
        self._tcp_stop_margin = max(
            0.0, float(self.get_parameter("tcp_stop_below_surface_margin_m").value)
        )
        self._pre_ok_sleep = max(
            0.0, float(self.get_parameter("pre_target_ok_sleep_sec").value)
        )
        self._capture_log_period = max(
            1.0, float(self.get_parameter("capture_status_log_period_sec").value)
        )
        pg_raw = self.get_parameter("post_sequence_o6_grasp_enable").value
        self._post_sequence_o6_grasp_enable = (
            bool(pg_raw)
            if isinstance(pg_raw, bool)
            else str(pg_raw).strip().lower() in ("1", "true", "yes", "on")
        )
        self._hand_o6_degrees_topic = str(
            self.get_parameter("hand_o6_degrees_topic").value
        ).strip()
        self._hand_o6_close_csv = str(
            self.get_parameter("hand_o6_close_degrees_csv").value
        ).strip()
        self._post_grasp_tcp_plus_y_m = max(
            0.0, float(self.get_parameter("post_grasp_tcp_plus_y_m").value)
        )
        self._target_z_compensation_m = float(
            self.get_parameter("target_z_compensation_m").value
        )
        self._target_y_compensation_m = float(
            self.get_parameter("target_y_compensation_m").value
        )
        self._target_x_compensation_m = float(
            self.get_parameter("target_x_compensation_m").value
        )
        self._sequence_start_tcp_wait_sec = max(
            0.0, float(self.get_parameter("sequence_start_tcp_wait_sec").value)
        )
        ss_raw = self.get_parameter("handle_sequence_single_shot_enable").value
        self._single_shot_enabled = (
            bool(ss_raw)
            if isinstance(ss_raw, bool)
            else str(ss_raw).strip().lower() in ("1", "true", "yes", "on")
        )
        self._mission_done = False

        self._external_handle_topic = str(
            self.get_parameter("external_handle_goal_topic").value
        ).strip()
        self._phase1_complete_topic = str(
            self.get_parameter("phase1_complete_topic").value
        ).strip()
        self._mission_reset_topic = str(
            self.get_parameter("mission_reset_topic").value
        ).strip()
        bs_raw = self.get_parameter("follow_batch_sequence_enable").value
        self._follow_batch_sequence_enable = (
            bool(bs_raw)
            if isinstance(bs_raw, bool)
            else str(bs_raw).strip().lower() in ("1", "true", "yes", "on")
        )
        self._follow_execute_sequence_topic = str(
            self.get_parameter("follow_execute_sequence_topic").value
        ).strip()
        self._follow_batch_inter_sleep = max(
            0.0, float(self.get_parameter("follow_batch_inter_sleep_sec").value)
        )
        rp2_raw = self.get_parameter("recognition_phase2_enable").value
        self._recognition_phase2_enable = (
            bool(rp2_raw)
            if isinstance(rp2_raw, bool)
            else str(rp2_raw).strip().lower() in ("1", "true", "yes", "on")
        )
        self._recognition_phase2_json_topic = str(
            self.get_parameter("recognition_phase2_json_topic").value
        ).strip()
        self._follow_escape_joint5_topic = str(
            self.get_parameter("follow_escape_joint5_topic").value
        ).strip()
        self._follow_obstacle_box_topic = str(
            self.get_parameter("follow_obstacle_box_topic").value
        ).strip()

        ps_raw = self.get_parameter("perception_subscribe_enable").value
        self._perception_subscribe_enable = (
            bool(ps_raw)
            if isinstance(ps_raw, bool)
            else str(ps_raw).strip().lower() in ("1", "true", "yes", "on")
        )

        if self._perception_subscribe_enable:
            calib = str(self.get_parameter("calibration_file").value)
            self._T_base_cam = self._load_calibration(calib)
        else:
            self._T_base_cam = np.eye(4, dtype=np.float64)
            self.get_logger().info(
                "perception_subscribe_enable=false：不订阅相机/深度/objects，"
                "阶段一靠识别节点 external_handle_goal；标定未加载"
            )

        self._bridge = CvBridge()
        self._K: Optional[np.ndarray] = None
        self._depth: Optional[np.ndarray] = None
        self._tcp_pos: Optional[np.ndarray] = None
        self._tcp_quat: Optional[np.ndarray] = None  # xyzw
        self._table_z: Optional[float] = None
        self._table_xy_bounds: Optional[Tuple[float, float, float, float]] = None
        self._last_table_ws_pub = 0.0
        self._table_ws_min_int = max(
            0.1,
            float(self.get_parameter("table_workspace_publish_min_interval_sec").value),
        )

        self._handle_samples: List[np.ndarray] = []
        self._seq_lock = threading.Lock()
        self._follow_done_lock = threading.Lock()
        self._last_done_seq: int = 0
        self._last_done_tag: str = ""
        self._seq_running = False
        self._abort_seq = False
        self._last_capture_log_t = 0.0
        self._last_perception_wait_log_t = 0.0
        self._last_safety_out: str = ""
        self._phase2_exec_running = False
        self._phase2_exec_lock = threading.Lock()
        p3_raw = self.get_parameter("phase3_enable").value
        self._phase3_enable = (
            bool(p3_raw)
            if isinstance(p3_raw, bool)
            else str(p3_raw).strip().lower() in ("1", "true", "yes", "on")
        )
        p3a_raw = self.get_parameter("phase3_auto_after_phase2").value
        self._phase3_auto_after_phase2 = (
            bool(p3a_raw)
            if isinstance(p3a_raw, bool)
            else str(p3a_raw).strip().lower() in ("1", "true", "yes", "on")
        )
        p3s_raw = self.get_parameter("phase3_skip_phase2_motion").value
        self._phase3_skip_phase2_motion = (
            bool(p3s_raw)
            if isinstance(p3s_raw, bool)
            else str(p3s_raw).strip().lower() in ("1", "true", "yes", "on")
        )
        latch_raw = self.get_parameter("phase2_json_latch_enable").value
        self._phase2_json_latch_enable = (
            bool(latch_raw)
            if isinstance(latch_raw, bool)
            else str(latch_raw).strip().lower() in ("1", "true", "yes", "on")
        )
        self._phase3_sequence_path = str(
            self.get_parameter("phase3_sequence_json_path").value
        ).strip()
        self._height_stream_enable_topic = str(
            self.get_parameter("height_stream_enable_topic").value
        ).strip()
        self._mask_top_y_topic = str(
            self.get_parameter("tofu_mask_top_y_topic").value
        ).strip()
        self._mask_top_height_delta_stop_m = float(
            self.get_parameter("mask_top_height_delta_stop_m").value
        )
        self._mask_top_fall_delta_stop_m = float(
            self.get_parameter("mask_top_fall_delta_stop_m").value
        )
        pgh_raw = self.get_parameter("post_grasp_joint_home_enable").value
        self._post_grasp_joint_home_enable = (
            bool(pgh_raw)
            if isinstance(pgh_raw, bool)
            else str(pgh_raw).strip().lower() in ("1", "true", "yes", "on")
        )
        self._follow_move_abs_joints_topic = str(
            self.get_parameter("follow_move_abs_joints_topic").value
        ).strip()
        self._post_grasp_joint_home_rad_csv = str(
            self.get_parameter("post_grasp_joint_home_rad_csv").value
        ).strip()
        self._latched_phase2_bundle: Optional[Dict[str, Any]] = None
        self._phase2_latch_lock = threading.Lock()
        self._phase3_exec_running = False
        self._phase3_exec_lock = threading.Lock()
        self._mask_top_lock = threading.Lock()
        self._last_mask_top_y: Optional[float] = None
        self._last_mask_top_valid = False

        det = str(self.get_parameter("table_masks_topic").value).strip()
        htopic = str(self.get_parameter("handle_objects_topic").value).strip()
        depth_topic = str(self.get_parameter("depth_topic").value)
        cam_info = str(self.get_parameter("camera_info_topic").value)
        tcp_topic = str(self.get_parameter("current_tcp_pose_topic").value)
        tgt_topic = str(self.get_parameter("target_topic").value)
        safety_topic = str(self.get_parameter("safety_topic").value)
        tws = str(self.get_parameter("table_workspace_topic").value).strip()

        if self._perception_subscribe_enable:
            if not det and not htopic:
                raise RuntimeError(
                    "perception_subscribe_enable=true 时 table_masks_topic 与 "
                    "handle_objects_topic 不能同时为空"
                )
            if det and htopic and det == htopic:
                self.create_subscription(
                    ObjectStateArray, det, self._combined_objects_cb, 10
                )
            else:
                if det:
                    self.create_subscription(
                        ObjectStateArray, det, self._table_masks_cb, 10
                    )
                if htopic:
                    self.create_subscription(
                        ObjectStateArray, htopic, self._handle_objects_cb, 10
                    )
            self.create_subscription(Image, depth_topic, self._depth_cb, 10)
            self.create_subscription(
                CameraInfo, cam_info, self._camera_info_cb, 10
            )
        else:
            if not self._external_handle_topic:
                self.get_logger().warn(
                    "perception_subscribe_enable=false 且 external_handle_goal_topic 为空："
                    "无法从识别节点接收阶段一刀把目标，接近序列只能由其它入口触发（若有）"
                )

        self.create_subscription(PoseStamped, tcp_topic, self._tcp_cb, _TCP_POSE_QOS)
        self._target_pub = self.create_publisher(PoseStamped, tgt_topic, 10)
        self._sequence_pub = (
            self.create_publisher(
                String, self._follow_execute_sequence_topic, 10
            )
            if self._follow_batch_sequence_enable
            and self._follow_execute_sequence_topic
            else None
        )
        self._safety_pub = self.create_publisher(String, safety_topic, 10)
        self._table_ws_pub = self.create_publisher(TableWorkspace, tws, 10)
        self._hand_o6_pub = self.create_publisher(String, self._hand_o6_degrees_topic, 10)
        self._follow_escape_pub = (
            self.create_publisher(Float64, self._follow_escape_joint5_topic, 10)
            if self._follow_escape_joint5_topic
            else None
        )
        self._follow_obstacle_pub = (
            self.create_publisher(ObstacleBox, self._follow_obstacle_box_topic, 10)
            if self._follow_obstacle_box_topic
            else None
        )
        self._follow_move_abs_joints_pub = (
            self.create_publisher(
                String, self._follow_move_abs_joints_topic, 10
            )
            if self._follow_move_abs_joints_topic
            else None
        )
        self._phase1_complete_pub = (
            self.create_publisher(Bool, self._phase1_complete_topic, 10)
            if self._phase1_complete_topic
            else None
        )
        if self._wait_segment_done_enable:
            self.create_subscription(
                String, self._segment_done_topic, self._segment_done_cb, 10
            )
        if self._external_handle_topic:
            self.create_subscription(
                PoseStamped,
                self._external_handle_topic,
                self._external_handle_goal_cb,
                10,
            )
        if self._mission_reset_topic:
            self.create_subscription(
                Bool, self._mission_reset_topic, self._mission_reset_cb, 10
            )
        if self._recognition_phase2_enable and self._recognition_phase2_json_topic:
            self.create_subscription(
                String,
                self._recognition_phase2_json_topic,
                self._recognition_phase2_json_cb,
                10,
            )
        self._height_stream_pub = (
            self.create_publisher(Bool, self._height_stream_enable_topic, 10)
            if self._height_stream_enable_topic
            else None
        )
        if self._mask_top_y_topic:
            self.create_subscription(
                Float64,
                self._mask_top_y_topic,
                self._mask_top_y_cb,
                10,
            )
        self.create_service(
            Trigger, "/task/monitor/start_phase3", self._srv_start_phase3
        )

        self.create_timer(0.5, self._safety_tick)
        perc_info = (
            f"感知订阅开 table_masks={det or '(关)'}, handle={htopic or '(关)'}；"
            if self._perception_subscribe_enable
            else "感知订阅关（阶段一 ← 识别 /task/handle_goal_body）；"
        )
        self.get_logger().info(
            "xcore_monitor_handle_sequence：默认仅刀把（不按桌面估 z）；"
            f"{perc_info}"
            f"tcp={tcp_topic}, target={tgt_topic}, safety={safety_topic}, "
            f"table_ws={tws}；y_before={self._y_before} m, z_before={self._z_before} m, "
            f"y_step={self._y_step} m, z_clear={self._z_clear} m；"
            f"target_x_comp={self._target_x_compensation_m:.4f} m, "
            f"target_y_comp={self._target_y_compensation_m:.4f} m, "
            f"target_z_comp={self._target_z_compensation_m:.4f} m；"
            f"wait_segment_done={self._wait_segment_done_enable} "
            f"(topic={self._segment_done_topic}, tmo={self._wait_done_timeout}s)；"
            f"航点间间隔={self._sequential_target_gap}s（在 segment_done OK 后再 sleep）；"
            f"batch_sequence={self._follow_batch_sequence_enable}"
            + (
                f" topic={self._follow_execute_sequence_topic!r} "
                f"inter={self._follow_batch_inter_sleep:.3f}s"
                if self._follow_batch_sequence_enable
                and self._follow_execute_sequence_topic
                else ""
            )
            + "；"
            f"post_o6_grasp={self._post_sequence_o6_grasp_enable} "
            f"(hand_topic={self._hand_o6_degrees_topic}, "
            f"post_grasp={self._post_grasp_tcp_plus_y_m}m "
            f"沿{self._post_grasp_tcp_y_axis_label()})；"
            f"follow_min_int={self._follow_min_int}s, post_reach_gap={self._post_reach_next_gap}s, "
            f"post_grasp_follow_sleep={self._post_grasp_follow_sleep:.3f}s；"
            f"multi_frame_lock={self._multi_frame_lock} "
            f"(lock_min_n={self._lock_min_n}"
            + (f", lock_cfg={lock_cfg})" if self._multi_frame_lock else ")")
            + "；空闲时 safety=HOLD（跟随不执行 target）；锁定刀把跑航点时为 OK。"
            + f"；single_shot={self._single_shot_enabled}"
            + (
                f"；识别阶段二 JSON={self._recognition_phase2_json_topic!r}（enable={self._recognition_phase2_enable}）"
                if self._recognition_phase2_enable and self._recognition_phase2_json_topic
                else f"；识别阶段二 JSON=（关）"
            )
            + f"；phase3_enable={self._phase3_enable}, auto_after_phase2={self._phase3_auto_after_phase2}, "
            f"skip_phase2_motion={self._phase3_skip_phase2_motion}, seq={self._phase3_sequence_path!r}"
            + (
                f"；post_grasp_joint_home={self._post_grasp_joint_home_enable}"
                f" topic={self._follow_move_abs_joints_topic!r}"
                if self._post_grasp_joint_home_enable
                else "；post_grasp_joint_home=（关）"
            )
        )
        self.get_logger().info(
            "接近序列几何参数: "
            f"arm_type={self._arm_type}, "
            f"y_before_handle_m={self._y_before:.4f} m, "
            f"z_before_handle_m={self._z_before:.4f} m, "
            f"y_step_after_z_m={self._y_step:.4f} m, "
            f"post_grasp_tcp_plus_y_m={self._post_grasp_tcp_plus_y_m:.4f} m "
            f"({self._post_grasp_tcp_y_axis_label()}), "
            f"target_x_compensation_m={self._target_x_compensation_m:.4f} m, "
            f"target_y_compensation_m={self._target_y_compensation_m:.4f} m, "
            f"target_z_compensation_m={self._target_z_compensation_m:.4f} m"
        )
        self._publish_safety("HOLD")

    def _load_calibration(self, filepath: str) -> np.ndarray:
        if not os.path.exists(filepath):
            raise RuntimeError(f"标定文件不存在: {filepath}")
        with open(filepath, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
        if not isinstance(data, dict):
            raise RuntimeError("标定 YAML 格式错误")
        tbc = data.get("T_base_cam")
        t = None
        # Support multiple formats:
        #   Format A: T_base_cam: {matrix: [[...], ...]}
        #   Format B: T_base_cam: [[...], ...]
        #   Format C: calibration_result.rotation_matrix + translation_vector
        if isinstance(tbc, dict) and "matrix" in tbc:
            t = np.array(tbc["matrix"], dtype=float)
        elif tbc is not None:
            t = np.array(tbc, dtype=float)
        elif isinstance(data.get("calibration_result"), dict):
            cr = data["calibration_result"]
            if isinstance(cr.get("T_base_cam"), list):
                t = np.array(cr["T_base_cam"], dtype=float)
            elif "rotation_matrix" in cr and "translation_vector" in cr:
                R = np.array(cr["rotation_matrix"], dtype=float)
                tv = np.array(cr["translation_vector"], dtype=float).reshape(3)
                if R.shape == (3, 3):
                    t = np.eye(4, dtype=float)
                    t[:3, :3] = R
                    t[:3, 3] = tv
        if t is None:
            raise RuntimeError("标定 YAML 缺少可识别的 T_base_cam 字段")
        if t.shape != (4, 4):
            raise RuntimeError(f"T_base_cam 维度错误: {t.shape}")
        self.get_logger().info(f"已加载标定: {filepath}")
        return t

    def _publish_safety(self, status: str) -> None:
        m = String()
        m.data = str(status).strip().upper()
        if m.data == self._last_safety_out:
            return
        self._last_safety_out = m.data
        self._safety_pub.publish(m)

    def _camera_info_cb(self, msg: CameraInfo) -> None:
        self._K = np.array(msg.k, dtype=float).reshape(3, 3)

    def _depth_cb(self, msg: Image) -> None:
        try:
            self._depth = self._bridge.imgmsg_to_cv2(msg)
        except Exception as e:
            self.get_logger().warn(f"解析深度图失败: {e}")

    def _tcp_cb(self, msg: PoseStamped) -> None:
        with self._seq_lock:
            self._tcp_pos = np.array(
                [
                    float(msg.pose.position.x),
                    float(msg.pose.position.y),
                    float(msg.pose.position.z),
                ],
                dtype=np.float64,
            )
            self._tcp_quat = np.array(
                [
                    float(msg.pose.orientation.x),
                    float(msg.pose.orientation.y),
                    float(msg.pose.orientation.z),
                    float(msg.pose.orientation.w),
                ],
                dtype=np.float64,
            )

    def _pick_object(
        self,
        objects: List[ObjectState],
        keywords: List[str],
        min_confidence: float,
    ) -> Optional[ObjectState]:
        best = None
        best_score = -1.0
        for obj in objects:
            if float(obj.confidence) < min_confidence:
                continue
            label = (obj.class_id or "").lower()
            if keywords and not any(k in label for k in keywords):
                continue
            score = float(obj.confidence)
            if score > best_score:
                best_score = score
                best = obj
        return best

    def _decode_mask(self, obj: ObjectState) -> Optional[np.ndarray]:
        try:
            if int(obj.mask_image.width) < 8 or int(obj.mask_image.height) < 8:
                return None
            if len(obj.mask_image.data) < 64:
                return None
            mask = self._bridge.imgmsg_to_cv2(obj.mask_image, desired_encoding="mono8")
        except Exception:
            return None
        if mask is None:
            return None
        if mask.dtype != np.uint8:
            mask = mask.astype(np.uint8)
        return mask

    def _pose_position_base(self, obj: ObjectState) -> Optional[np.ndarray]:
        px = float(obj.pose.position.x)
        py = float(obj.pose.position.y)
        pz = float(obj.pose.position.z)
        if abs(px) + abs(py) + abs(pz) < 1e-5:
            return None
        return np.array([px, py, pz], dtype=np.float64)

    def _local_depth_median(
        self,
        depth_same_as_mask: np.ndarray,
        mask: np.ndarray,
        u: int,
        v: int,
        win: int = 7,
    ) -> Optional[float]:
        h, w = mask.shape[:2]
        x0, x1 = max(0, u - win), min(w, u + win + 1)
        y0, y1 = max(0, v - win), min(h, v + win + 1)
        depth_roi = depth_same_as_mask[y0:y1, x0:x1].astype(np.float32)
        mask_roi = mask[y0:y1, x0:x1] > 0
        values = depth_roi[mask_roi] * self._depth_scale / 1000.0
        values = values[(values > 0.05) & (values < 3.0)]
        if values.size < 3:
            return None
        return float(np.median(values))

    def _pixels_to_base(
        self, xs: np.ndarray, ys: np.ndarray, depths_m: np.ndarray
    ) -> Optional[np.ndarray]:
        if self._K is None:
            return None
        fx, fy = self._K[0, 0], self._K[1, 1]
        cx, cy = self._K[0, 2], self._K[1, 2]
        x_cam = (xs.astype(np.float64) - cx) * depths_m / fx
        y_cam = (ys.astype(np.float64) - cy) * depths_m / fy
        pts_cam = np.stack([x_cam, y_cam, depths_m, np.ones_like(depths_m)], axis=1)
        return (self._T_base_cam @ pts_cam.T).T[:, :3]

    def _log_perception_wait_throttled(self, detail: str) -> None:
        nowt = time.monotonic()
        if nowt - self._last_perception_wait_log_t < 5.0:
            return
        self._last_perception_wait_log_t = nowt
        depth_t = str(self.get_parameter("depth_topic").value)
        cam_t = str(self.get_parameter("camera_info_topic").value)
        self.get_logger().warn(
            f"{detail}；depth={'有' if self._depth is not None else '无'} "
            f"(topic={depth_t!r}), camera_info={'有' if self._K is not None else '无'} "
            f"(topic={cam_t!r})。RealSense 请 remap 到 "
            "/camera/camera/aligned_depth_to_color/image_raw 与 "
            "/camera/camera/color/camera_info"
        )

    def _depth_resized_to_mask(self, mask_h: int, mask_w: int) -> Optional[np.ndarray]:
        if self._depth is None:
            return None
        dh, dw = int(self._depth.shape[0]), int(self._depth.shape[1])
        if dh == mask_h and dw == mask_w:
            return self._depth
        return cv2.resize(self._depth, (mask_w, mask_h), interpolation=cv2.INTER_NEAREST)

    def _estimate_handle_center_base(self, obj: ObjectState) -> Optional[np.ndarray]:
        """优先 mask+深度；若无有效 mask 则用 ``pose.position``（``/objects_with_pose``）。"""
        pp = self._pose_position_base(obj)
        mask = self._decode_mask(obj)
        if mask is None:
            return pp
        ys, xs = np.where(mask > 0)
        if len(xs) < 20:
            return pp
        dmap = self._depth_resized_to_mask(mask.shape[0], mask.shape[1])
        if dmap is None:
            return pp
        u, v = int(np.mean(xs)), int(np.mean(ys))
        depth_m = self._local_depth_median(dmap, mask, u, v, win=7)
        if depth_m is None:
            return pp
        pt = self._pixels_to_base(np.array([u]), np.array([v]), np.array([depth_m]))
        return None if pt is None else pt[0]

    def _estimate_table(self, obj: ObjectState) -> None:
        mask = self._decode_mask(obj)
        if mask is None:
            return
        dmap = self._depth_resized_to_mask(mask.shape[0], mask.shape[1])
        if dmap is None:
            return
        ys, xs = np.where(mask > 0)
        if len(xs) < 200:
            return
        stride = max(1, len(xs) // 1200)
        xs = xs[::stride]
        ys = ys[::stride]
        depths_m = dmap[ys, xs].astype(np.float32) * self._depth_scale / 1000.0
        valid = (depths_m > 0.05) & (depths_m < 3.0)
        if np.count_nonzero(valid) < 50:
            return
        xs, ys, depths_m = xs[valid], ys[valid], depths_m[valid]
        points_base = self._pixels_to_base(xs, ys, depths_m)
        if points_base is None or points_base.shape[0] < 30:
            return
        self._table_z = float(np.median(points_base[:, 2]))
        self._table_xy_bounds = (
            float(np.percentile(points_base[:, 0], 5)),
            float(np.percentile(points_base[:, 0], 95)),
            float(np.percentile(points_base[:, 1], 5)),
            float(np.percentile(points_base[:, 1], 95)),
        )
        self._maybe_publish_table_workspace()

    def _maybe_publish_table_workspace(self) -> None:
        if self._table_z is None or self._table_xy_bounds is None:
            return
        now_sec = self.get_clock().now().nanoseconds / 1e9
        if (
            self._last_table_ws_pub > 0.0
            and now_sec - self._last_table_ws_pub < self._table_ws_min_int
        ):
            return
        x_min, x_max, y_min, y_max = self._table_xy_bounds
        msg = TableWorkspace()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = "Body_Base_link"
        msg.valid = True
        msg.table_surface_z_m = float(self._table_z)
        msg.x_min_m = float(x_min)
        msg.x_max_m = float(x_max)
        msg.y_min_m = float(y_min)
        msg.y_max_m = float(y_max)
        self._table_ws_pub.publish(msg)
        self._last_table_ws_pub = now_sec

    def _publish_target_xyz_quat(
        self,
        x: float,
        y: float,
        z: float,
        qx: float,
        qy: float,
        qz: float,
        qw: float,
    ) -> None:
        msg = PoseStamped()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = "Body_Base_link"
        cx, cy, cz = self._compensated_xyz(x, y, z)
        msg.pose.position.x = cx
        msg.pose.position.y = cy
        msg.pose.position.z = cz
        msg.pose.orientation.x = float(qx)
        msg.pose.orientation.y = float(qy)
        msg.pose.orientation.z = float(qz)
        msg.pose.orientation.w = float(qw)
        self._target_pub.publish(msg)

    def _compensated_xyz(
        self, x: float, y: float, z: float
    ) -> Tuple[float, float, float]:
        return (
            float(x) + self._target_x_compensation_m,
            float(y) + self._target_y_compensation_m,
            float(z) + self._target_z_compensation_m,
        )

    def _build_follow_sequence_payload(
        self,
        steps: List[Tuple[np.ndarray, str]],
        q_fix: Tuple[float, float, float, float],
    ) -> Dict[str, Any]:
        waypoints: List[Dict[str, Any]] = []
        for p, label in steps:
            cx, cy, cz = self._compensated_xyz(float(p[0]), float(p[1]), float(p[2]))
            waypoints.append(
                {
                    "x": cx,
                    "y": cy,
                    "z": cz,
                    "label": str(label),
                }
            )
        return {
            "schema": "xcore_follow_sequence_v1",
            "quat": [float(q_fix[0]), float(q_fix[1]), float(q_fix[2]), float(q_fix[3])],
            "inter_sleep_sec": float(self._follow_batch_inter_sleep),
            "waypoints": waypoints,
        }

    def _publish_follow_sequence_and_wait(self, payload: Dict[str, Any]) -> bool:
        if self._sequence_pub is None:
            self.get_logger().error("follow_execute_sequence 发布器未配置")
            return False
        n_wp = len(payload.get("waypoints", []))
        self.get_logger().info(
            f"批量下发接近序列 → {self._follow_execute_sequence_topic!r} "
            f"({n_wp} 航点, inter_sleep={payload.get('inter_sleep_sec')})"
        )
        attempts = 0
        while True:
            attempts += 1
            if attempts > self._wait_done_max_retries:
                self.get_logger().error("批量序列等待/重试次数超限")
                return False
            with self._follow_done_lock:
                prev_seq = self._last_done_seq
            self._publish_safety("OK")
            time.sleep(self._pre_ok_sleep)
            m = String()
            m.data = json.dumps(payload, ensure_ascii=False)
            self._sequence_pub.publish(m)
            if not self._wait_segment_done_enable:
                est = max(0.0, float(n_wp)) * 12.0
                if est > 0.0:
                    time.sleep(est)
                return True
            ok, tag = self._wait_follow_segment_done(prev_seq)
            if ok:
                return True
            if tag == "SKIP_interval":
                time.sleep(self._follow_min_int)
                continue
            if tag == "SKIP_busy":
                time.sleep(0.05)
                continue
            if tag in ("SKIP_safety", "abort"):
                return False
            self.get_logger().error(f"批量序列跟随失败: {tag}")
            return False

    def _publish_ok_then_target(
        self,
        x: float,
        y: float,
        z: float,
        qx: float,
        qy: float,
        qz: float,
        qw: float,
    ) -> None:
        self._publish_safety("OK")
        time.sleep(self._pre_ok_sleep)
        self._publish_target_xyz_quat(x, y, z, qx, qy, qz, qw)

    def _segment_done_cb(self, msg: String) -> None:
        raw = (msg.data or "").strip()
        parts = raw.split(":", 1)
        if len(parts) != 2:
            return
        try:
            seq = int(parts[0])
        except ValueError:
            return
        tag = parts[1].strip()
        with self._follow_done_lock:
            if seq <= self._last_done_seq:
                return
            self._last_done_seq = seq
            self._last_done_tag = tag

    def _wait_follow_segment_done(self, prev_seq: int) -> Tuple[bool, str]:
        """等待 ``/follow/segment_done`` 中 seq 大于 ``prev_seq`` 的一条。"""
        t0 = time.monotonic()
        while time.monotonic() - t0 < self._wait_done_timeout:
            if self._abort_seq:
                return False, "abort"
            with self._follow_done_lock:
                if self._last_done_seq > prev_seq:
                    tag = self._last_done_tag
                    return (tag == "OK", tag)
            time.sleep(0.02)
        self.get_logger().warn(
            f"等待 follow segment_done 超时 ({self._wait_done_timeout}s, prev_seq={prev_seq})"
        )
        return False, "timeout"

    def _mission_reset_cb(self, msg: Bool) -> None:
        if not msg.data:
            return
        with self._seq_lock:
            self._mission_done = False
            self._handle_samples.clear()
        self.get_logger().info(
            f"已清除 mission 闩锁（{self._mission_reset_topic}）；可再次锁定刀把或外部目标"
        )

    def _latch_phase2_bundle(self, bundle: Dict[str, Any]) -> None:
        if not self._phase2_json_latch_enable:
            return
        with self._phase2_latch_lock:
            self._latched_phase2_bundle = dict(bundle)

    def _get_latched_phase2_bundle(self) -> Optional[Dict[str, Any]]:
        with self._phase2_latch_lock:
            if self._latched_phase2_bundle is None:
                return None
            return dict(self._latched_phase2_bundle)

    def _mask_top_y_cb(self, msg: Float64) -> None:
        y = float(msg.data)
        with self._mask_top_lock:
            if np.isfinite(y):
                self._last_mask_top_y = y
                self._last_mask_top_valid = True
            else:
                self._last_mask_top_valid = False

    def _set_height_stream_enable(self, on: bool) -> None:
        if self._height_stream_pub is None:
            return
        self._height_stream_pub.publish(Bool(data=bool(on)))

    def _srv_start_phase3(
        self, _req: Trigger.Request, resp: Trigger.Response
    ) -> Trigger.Response:
        bundle = self._get_latched_phase2_bundle()
        if bundle is None:
            resp.success = False
            resp.message = "无闩锁的阶段二 JSON；请先跑阶段二或重放 phase2_json"
            return resp
        threading.Thread(
            target=self._phase3_exec_worker,
            args=(bundle,),
            daemon=True,
            name="monitor_phase3_manual",
        ).start()
        resp.success = True
        resp.message = "phase3 thread started"
        return resp

    def _maybe_start_phase3_after_phase2(self, bundle: Dict[str, Any]) -> None:
        if not self._phase3_enable or not self._phase3_auto_after_phase2:
            return
        threading.Thread(
            target=self._phase3_exec_worker,
            args=(bundle,),
            daemon=True,
            name="monitor_phase3_auto",
        ).start()

    def _recognition_phase2_json_cb(self, msg: String) -> None:
        raw = (msg.data or "").strip()
        if not raw:
            return
        with self._seq_lock:
            if self._seq_running:
                self.get_logger().warn(
                    "刀把接近序列进行中，忽略识别节点阶段二 JSON；请先等序列结束"
                )
                return
        with self._phase2_exec_lock:
            if self._phase2_exec_running:
                self.get_logger().warn("阶段二转发已在执行，忽略新 JSON")
                return
        with self._phase3_exec_lock:
            if self._phase3_exec_running:
                self.get_logger().warn("阶段三切割进行中，忽略新阶段二 JSON")
                return
        try:
            bundle = json.loads(raw)
        except json.JSONDecodeError as e:
            self.get_logger().error(f"识别阶段二 JSON 解析失败: {e}")
            return
        if not isinstance(bundle, dict):
            self.get_logger().error("识别阶段二 JSON 根类型须为 object")
            return
        self._latch_phase2_bundle(bundle)
        if self._phase3_skip_phase2_motion:
            self.get_logger().info(
                "phase3_skip_phase2_motion=true：已闩锁阶段二 JSON，不执行阶段二运动"
            )
            self._maybe_start_phase3_after_phase2(bundle)
            return
        threading.Thread(
            target=self._phase2_exec_worker,
            args=(bundle,),
            daemon=True,
            name="monitor_phase2_from_recognition",
        ).start()

    def _dict_to_obstacle_box(self, d: Dict[str, Any]) -> ObstacleBox:
        obs = ObstacleBox()
        obs.header.stamp = self.get_clock().now().to_msg()
        obs.header.frame_id = "Body_Base_link"
        obs.valid = bool(d.get("valid", True))
        obs.min_x_m = float(d["min_x_m"])
        obs.max_x_m = float(d["max_x_m"])
        obs.min_y_m = float(d["min_y_m"])
        obs.max_y_m = float(d["max_y_m"])
        obs.min_z_m = float(d["min_z_m"])
        obs.max_z_m = float(d["max_z_m"])
        return obs

    def _phase2_exec_worker(self, bundle: Dict[str, Any]) -> None:
        with self._phase2_exec_lock:
            self._phase2_exec_running = True
        try:
            try:
                sch = str(bundle.get("schema", ""))
                if sch and sch != "cut_tofu_phase2_v1":
                    self.get_logger().warn(
                        f"识别阶段二 schema={sch!r} 非预期，仍尝试解析"
                    )
                esc = float(bundle["escape_joint5_rad"])
                od = bundle["obstacle"]
                td = bundle["tofu"]
                if not isinstance(od, dict) or not isinstance(td, dict):
                    self.get_logger().error("识别阶段二 JSON 缺少 obstacle 或 tofu 对象")
                    return
                obs = self._dict_to_obstacle_box(od)
                pos = td["position"]
                ori = td["orientation"]
                tx = float(pos["x"])
                ty = float(pos["y"])
                tz = float(pos["z"])
                qx = float(ori["x"])
                qy = float(ori["y"])
                qz = float(ori["z"])
                qw = float(ori["w"])
            except (KeyError, TypeError, ValueError) as e:
                self.get_logger().error(f"识别阶段二 JSON 字段不完整或类型错误: {e}")
                return

            if self._follow_escape_pub is None or self._follow_obstacle_pub is None:
                self.get_logger().error(
                    "follow_escape_joint5_topic / follow_obstacle_box_topic 未配置，无法转发阶段二"
                )
                return

            self.get_logger().info(
                f"监控：执行识别阶段二转发 escape={esc:.4f} rad, "
                f"obstacle_valid={obs.valid}, tofu=({tx:.4f},{ty:.4f},{tz:.4f})"
            )

            # 跟随节点 escape_joint5 / target_pose 在 safety!=OK 时会 SKIP_safety
            self._publish_safety("OK")
            time.sleep(self._pre_ok_sleep)

            if not self._publish_escape_joint5_wait_ok(esc):
                return
            # 与阶段一刀把航点：escape 更新 _last_move_t 后须间隔再发笛卡尔目标
            if self._sequential_target_gap > 0.0:
                time.sleep(self._sequential_target_gap)

            self._follow_obstacle_pub.publish(obs)
            time.sleep(0.05)

            tofu_p = np.array([tx, ty, tz], dtype=np.float64)
            tofu_q = (qx, qy, qz, qw)
            phase2_ok = self._publish_target_pose_wait_ok(
                tofu_p, tofu_q, label="阶段二豆腐"
            )
            if not phase2_ok:
                self.get_logger().error("阶段二：豆腐目标段未完成")
            else:
                self.get_logger().info("监控：识别阶段二转发完成（豆腐段 OK）")
                self._latch_phase2_bundle(bundle)
                self._maybe_start_phase3_after_phase2(bundle)
        finally:
            with self._phase2_exec_lock:
                self._phase2_exec_running = False

    def _phase3_get_tcp_pose(
        self,
    ) -> Tuple[Optional[np.ndarray], Optional[Tuple[float, float, float, float]]]:
        with self._seq_lock:
            p = None if self._tcp_pos is None else self._tcp_pos.copy()
            q = None if self._tcp_quat is None else (
                float(self._tcp_quat[0]),
                float(self._tcp_quat[1]),
                float(self._tcp_quat[2]),
                float(self._tcp_quat[3]),
            )
        return p, q

    def _phase3_get_mask_top_y_m(self) -> Optional[float]:
        with self._mask_top_lock:
            return self._last_mask_top_y

    def _phase3_mask_top_valid(self) -> bool:
        with self._mask_top_lock:
            return bool(self._last_mask_top_valid)

    def _phase3_exec_worker(self, bundle: Dict[str, Any]) -> None:
        with self._phase3_exec_lock:
            if self._phase3_exec_running:
                self.get_logger().warn("阶段三已在执行，忽略重复启动")
                return
            self._phase3_exec_running = True
        ok = False
        try:
            if not self._phase3_enable:
                self.get_logger().warn("phase3_enable=false，跳过阶段三")
                return
            if not os.path.isfile(self._phase3_sequence_path):
                self.get_logger().error(
                    f"阶段三刀序表不存在: {self._phase3_sequence_path}"
                )
                return
            self._publish_safety("OK")
            time.sleep(self._pre_ok_sleep)
            seq = load_phase3_sequence(self._phase3_sequence_path)
            host = self
            ok = bool(
                run_phase3_cutting(
                    host,
                    bundle,
                    seq,
                    mask_top_height_delta_stop_m=self._mask_top_height_delta_stop_m,
                    mask_top_fall_delta_stop_m=self._mask_top_fall_delta_stop_m,
                    log_info=self.get_logger().info,
                    log_warn=self.get_logger().warn,
                    log_error=self.get_logger().error,
                )
            )
        except Exception as e:
            self.get_logger().error(f"阶段三异常: {e}")
        finally:
            self._set_height_stream_enable(False)
            self._publish_safety("HOLD")
            with self._phase3_exec_lock:
                self._phase3_exec_running = False
            self.get_logger().info(f"阶段三结束 ok={ok}")

    # --- cut_tofu_phase3_lib.Phase3MotionHost ---
    def get_tcp_pose(
        self,
    ) -> Tuple[Optional[np.ndarray], Optional[Tuple[float, float, float, float]]]:
        return self._phase3_get_tcp_pose()

    def publish_target_wait(
        self,
        p: np.ndarray,
        q: Tuple[float, float, float, float],
        *,
        label: str,
    ) -> bool:
        return self._publish_target_pose_wait_ok(p, q, label=label)

    def set_height_stream(self, enabled: bool) -> None:
        self._set_height_stream_enable(enabled)

    def get_mask_top_y_m(self) -> Optional[float]:
        return self._phase3_get_mask_top_y_m()

    def mask_top_valid(self) -> bool:
        return self._phase3_mask_top_valid()

    def _external_handle_goal_cb(self, msg: PoseStamped) -> None:
        px = float(msg.pose.position.x)
        py = float(msg.pose.position.y)
        pz = float(msg.pose.position.z)
        if not (np.isfinite(px) and np.isfinite(py) and np.isfinite(pz)):
            self.get_logger().error("外部刀把目标 Body_Base_link 坐标非有限值，忽略")
            return
        self._start_handle_sequence_thread(px, py, pz, source="external")

    def _start_handle_sequence_thread(
        self, xh: float, yh: float, zh: float, *, source: str = "handle_lock"
    ) -> bool:
        """启动接近+（可选）O6+TCP+Y 线程。若已在跑或闩锁未清则返回 False。"""
        with self._seq_lock:
            if self._seq_running:
                self.get_logger().warn(f"接近序列已在运行，忽略重复启动（{source}）")
                return False
            if self._single_shot_enabled and self._mission_done:
                self.get_logger().warn(
                    f"mission 闩锁已置位，忽略（{source}）；"
                    f"先向 {self._mission_reset_topic!r} 发 Bool(data:=true) 清除"
                )
                return False
            self._seq_running = True

        self._publish_safety("OK")
        self.get_logger().info(
            f"启动接近序列（{source}）刀把中心 ({xh:.4f},{yh:.4f},{zh:.4f}) m"
        )

        def _job() -> None:
            ok_fin = False
            try:
                ok_fin = bool(self._run_sequence(xh, yh, zh))
            finally:
                with self._seq_lock:
                    self._seq_running = False
                    if self._single_shot_enabled:
                        self._mission_done = True
                if self._phase1_complete_pub is not None:
                    self._phase1_complete_pub.publish(Bool(data=bool(ok_fin)))
                if self._single_shot_enabled:
                    self.get_logger().info(
                        "单次任务已结束（闩锁）：不再响应刀把锁定；需再跑请 reset_mission_latch 或 "
                        "handle_sequence_single_shot_enable:=false"
                    )

        threading.Thread(target=_job, daemon=True).start()
        return True

    def _approach_y_line(self, yh: float) -> Tuple[float, float]:
        """刀把接近线 y：返回 (y_approach, y_after_z_step)。"""
        if self._arm_type == "right":
            y_ap = float(yh) + self._y_before
            y_step = y_ap - self._y_step
        else:
            y_ap = float(yh) - self._y_before
            y_step = y_ap + self._y_step
        return y_ap, y_step

    def _post_grasp_tcp_y_axis_label(self) -> str:
        """抓握后平移所用 TCP 轴：左臂 +Y，右臂 −Y。"""
        return "TCP−Y" if self._arm_type == "right" else "TCP+Y"

    def _post_grasp_tcp_y_signed_distance_m(self) -> float:
        """``post_grasp_tcp_plus_y_m`` 在 TCP Y 轴上的有符号距离（左 +，右 −）。"""
        sign = -1.0 if self._arm_type == "right" else 1.0
        return sign * self._post_grasp_tcp_plus_y_m

    def _sleep_after_follow_segment_ok(self, label: str) -> None:
        """``post_grasp`` 段用 ``post_grasp_follow_sleep_sec``（默认 0），其它用航点间间隔。"""
        gap = (
            self._post_grasp_follow_sleep
            if "post_grasp" in str(label).lower()
            else self._sequential_target_gap
        )
        if gap > 0.0:
            time.sleep(gap)

    @staticmethod
    def _tcp_y_delta_world(q_xyzw: np.ndarray, signed_y_distance_m: float) -> np.ndarray:
        """TCP 坐标系 Y 轴方向（含符号）在 ``Body_Base_link`` 中的位移（米）。"""
        v_tcp = np.array([0.0, float(signed_y_distance_m), 0.0], dtype=np.float64)
        rot = R.from_quat(
            [
                float(q_xyzw[0]),
                float(q_xyzw[1]),
                float(q_xyzw[2]),
                float(q_xyzw[3]),
            ]
        )
        return rot.apply(v_tcp).astype(np.float64)

    def _publish_degrees_and_wait_ok(self, csv: str, *, label: str) -> bool:
        attempts = 0
        while True:
            attempts += 1
            if attempts > self._wait_done_max_retries:
                self.get_logger().error(f"{label} 等待/重试次数超限")
                return False
            with self._follow_done_lock:
                prev_seq = self._last_done_seq
            m = String()
            m.data = csv
            self._hand_o6_pub.publish(m)
            ok, tag = self._wait_follow_segment_done(prev_seq)
            if ok:
                self._sleep_after_follow_segment_ok(label)
                return True
            if tag == "SKIP_interval":
                self.get_logger().warn(f"{label}: SKIP_interval，{self._follow_min_int:.2f}s 后重试")
                time.sleep(self._follow_min_int)
                continue
            if tag == "SKIP_busy":
                time.sleep(0.05)
                continue
            self.get_logger().error(f"{label} 跟随返回: {tag}")
            return False

    def _publish_escape_joint5_wait_ok(self, angle_rad: float, *, label: str = "阶段二 escape_joint5") -> bool:
        """发 escape_joint5 并等 segment_done；SKIP_interval/SKIP_busy 与阶段一航点相同重试。"""
        if self._follow_escape_pub is None:
            self.get_logger().error(f"{label}: follow_escape_joint5_topic 未配置")
            return False
        if not self._wait_segment_done_enable:
            self._follow_escape_pub.publish(Float64(data=float(angle_rad)))
            if self._sequential_target_gap > 0.0:
                time.sleep(self._sequential_target_gap)
            return True
        attempts = 0
        while True:
            attempts += 1
            if attempts > self._wait_done_max_retries:
                self.get_logger().error(f"{label} 等待/重试次数超限")
                return False
            with self._follow_done_lock:
                prev_seq = self._last_done_seq
            self._follow_escape_pub.publish(Float64(data=float(angle_rad)))
            ok, tag = self._wait_follow_segment_done(prev_seq)
            if ok:
                return True
            if tag == "SKIP_interval":
                self.get_logger().warn(
                    f"{label}: SKIP_interval，{self._follow_min_int:.2f}s 后重试"
                )
                time.sleep(self._follow_min_int)
                continue
            if tag == "SKIP_busy":
                time.sleep(0.05)
                continue
            self.get_logger().error(f"{label} 跟随返回: {tag}")
            return False

    def _publish_move_abs_joints_wait_ok(
        self, joints_rad_csv: str, *, label: str = "move_abs_joints"
    ) -> bool:
        """发 7 关节弧度（逗号分隔）并等 segment_done。"""
        csv = str(joints_rad_csv or "").strip()
        if not csv:
            self.get_logger().error(f"{label}: post_grasp_joint_home_rad_csv 为空")
            return False
        if self._follow_move_abs_joints_pub is None:
            self.get_logger().error(f"{label}: follow_move_abs_joints_topic 未配置")
            return False
        if not self._wait_segment_done_enable:
            m = String()
            m.data = csv
            self._follow_move_abs_joints_pub.publish(m)
            if self._sequential_target_gap > 0.0:
                time.sleep(self._sequential_target_gap)
            return True
        attempts = 0
        while True:
            attempts += 1
            if attempts > self._wait_done_max_retries:
                self.get_logger().error(f"{label} 等待/重试次数超限")
                return False
            with self._follow_done_lock:
                prev_seq = self._last_done_seq
            self._publish_safety("OK")
            time.sleep(self._pre_ok_sleep)
            m = String()
            m.data = csv
            self._follow_move_abs_joints_pub.publish(m)
            ok, tag = self._wait_follow_segment_done(prev_seq)
            if ok:
                self._sleep_after_follow_segment_ok(label)
                return True
            if tag == "SKIP_interval":
                self.get_logger().warn(
                    f"{label}: SKIP_interval，{self._follow_min_int:.2f}s 后重试"
                )
                time.sleep(self._follow_min_int)
                continue
            if tag == "SKIP_busy":
                time.sleep(0.05)
                continue
            self.get_logger().error(f"{label} 跟随返回: {tag}")
            return False

    def _publish_target_pose_wait_ok(
        self,
        p: np.ndarray,
        q_fix: Tuple[float, float, float, float],
        *,
        label: str,
    ) -> bool:
        attempts = 0
        while True:
            attempts += 1
            if attempts > self._wait_done_max_retries:
                self.get_logger().error(f"{label} 等待/重试次数超限")
                return False
            with self._follow_done_lock:
                prev_seq = self._last_done_seq
            self._publish_ok_then_target(
                float(p[0]),
                float(p[1]),
                float(p[2]),
                q_fix[0],
                q_fix[1],
                q_fix[2],
                q_fix[3],
            )
            ok, tag = self._wait_follow_segment_done(prev_seq)
            if ok:
                self._sleep_after_follow_segment_ok(label)
                return True
            if tag == "SKIP_interval":
                self.get_logger().warn(f"{label}: SKIP_interval，{self._follow_min_int:.2f}s 后重试")
                time.sleep(self._follow_min_int)
                continue
            if tag == "SKIP_busy":
                time.sleep(0.05)
                continue
            self.get_logger().error(f"{label} 跟随返回: {tag}")
            return False

    def _run_post_o6_grasp_and_tcp_shift(
        self, q_fix: Tuple[float, float, float, float]
    ) -> bool:
        if not self._post_sequence_o6_grasp_enable:
            return True
        if not self._wait_segment_done_enable:
            self.get_logger().warn(
                "post_sequence_o6_grasp_enable 需要 wait_follow_segment_done_enable:=true，已跳过抓握/回撤"
            )
            return True
        csv = self._hand_o6_close_csv.strip()
        if not csv:
            self.get_logger().warn("hand_o6_close_degrees_csv 为空，跳过抓握")
            return True
        if not self._publish_degrees_and_wait_ok(csv, label="O6 抓握"):
            return False
        with self._seq_lock:
            p = None if self._tcp_pos is None else self._tcp_pos.copy()
            q = None if self._tcp_quat is None else self._tcp_quat.copy()
        if p is None or q is None:
            self.get_logger().error(
                f"抓握后无 TCP 位姿，无法沿 {self._post_grasp_tcp_y_axis_label()} 平移"
            )
            return False
        if self._post_grasp_tcp_plus_y_m <= 0.0:
            self.get_logger().info("post_grasp_tcp_plus_y_m<=0，跳过回撤平移")
            return True
        dy = self._post_grasp_tcp_y_signed_distance_m()
        axis = self._post_grasp_tcp_y_axis_label()
        d_world = self._tcp_y_delta_world(q, dy)
        p2 = p + d_world
        self.get_logger().info(
            f"post_grasp 沿 {axis} 平移 {self._post_grasp_tcp_plus_y_m:.4f} m → "
            f"({float(p2[0]):.4f},{float(p2[1]):.4f},{float(p2[2]):.4f})"
        )
        if not self._publish_target_pose_wait_ok(
            p2, q_fix, label=f"post_grasp {axis}"
        ):
            return False
        return self._run_post_grasp_joint_home()

    def _run_post_grasp_joint_home(self) -> bool:
        """阶段一：沿 TCP 拔刀回撤到位后，七关节 MoveAbsJ 回位。"""
        if not self._post_grasp_joint_home_enable:
            return True
        return self._publish_move_abs_joints_wait_ok(
            self._post_grasp_joint_home_rad_csv,
            label="阶段一拔刀回撤后关节回位",
        )

    def _tcp_below_table_stop(self) -> bool:
        """桌面穿透急停（需已估出 table_z）。当前默认不估桌面高度，此路恒为 False。"""
        if self._tcp_pos is None or self._table_z is None:
            return False
        return float(self._tcp_pos[2]) < float(self._table_z) - float(self._tcp_stop_margin)

    def _safety_tick(self) -> None:
        if self._tcp_below_table_stop():
            self._abort_seq = True
            self._publish_safety("STOP")
            return
        if self._seq_running:
            self._publish_safety("OK")
            return
        # 阶段二在独立线程跑，_seq_running 仍为 false；若不把此处视为「忙」，
        # 定时器会在发 OK 与 escape_joint5 之间把 safety 打回 HOLD，跟随报 SKIP_safety。
        with self._phase2_exec_lock:
            phase2_busy = self._phase2_exec_running
        with self._phase3_exec_lock:
            phase3_busy = self._phase3_exec_running
        if phase2_busy or phase3_busy:
            self._publish_safety("OK")
            return
        self._publish_safety("HOLD")

    def _wait_initial_tcp_pose(
        self,
    ) -> Tuple[Optional[np.ndarray], Optional[np.ndarray]]:
        """序列线程启动时 ``/follow/current_tcp_pose`` 可能尚未到达，短等避免误报无 TCP。"""
        if self._sequence_start_tcp_wait_sec <= 0.0:
            with self._seq_lock:
                p0 = None if self._tcp_pos is None else self._tcp_pos.copy()
                q0 = None if self._tcp_quat is None else self._tcp_quat.copy()
            return p0, q0
        t0 = time.monotonic()
        while time.monotonic() - t0 < self._sequence_start_tcp_wait_sec:
            with self._seq_lock:
                p0 = None if self._tcp_pos is None else self._tcp_pos.copy()
                q0 = None if self._tcp_quat is None else self._tcp_quat.copy()
            if p0 is not None and q0 is not None:
                return p0, q0
            time.sleep(0.02)
        with self._seq_lock:
            p0 = None if self._tcp_pos is None else self._tcp_pos.copy()
            q0 = None if self._tcp_quat is None else self._tcp_quat.copy()
        return p0, q0

    def _run_sequence(self, xh: float, yh: float, zh: float) -> bool:
        p0, q0 = self._wait_initial_tcp_pose()
        if p0 is None or q0 is None:
            tcp_t = str(self.get_parameter("current_tcp_pose_topic").value)
            self.get_logger().error(
                "序列开始：无 TCP 位置或姿态。"
                f"已等待 {self._sequence_start_tcp_wait_sec:.1f}s。"
                "请确认 xcore_follow_tcp_chain_node_movej（或发布同一话题的跟随节点）"
                f"已在 {tcp_t!r} 上发布 PoseStamped；"
                "仅 `ros2 topic list` 出现该名不代表有发布者（本监控节点订阅也会注册该话题）。"
                f"用 `ros2 topic info -v {tcp_t}` 查看 Publisher count 是否 ≥1，"
                f"并用 `ros2 topic hz {tcp_t}` 确认有数据。"
            )
            self._publish_safety("HOLD")
            return False
        q_fix = (float(q0[0]), float(q0[1]), float(q0[2]), float(q0[3]))

        if self._table_z is None:
            z_floor = float("-inf")
        else:
            z_floor = float(self._table_z) + float(self._z_clear)
        x0, y0, z0 = float(p0[0]), float(p0[1]), float(p0[2])
        z0c = max(z0, z_floor)
        y_ap, y_step = self._approach_y_line(yh)
        p1 = np.array([x0, y_ap, z0c], dtype=np.float64)
        p2 = np.array([xh, y_ap, z0c], dtype=np.float64)
        z_mid = max(zh - self._z_before, z_floor)
        p4 = np.array([xh, y_ap, z_mid], dtype=np.float64)
        p5 = np.array([xh, y_step, z_mid], dtype=np.float64)
        p6 = np.array([xh, yh, max(zh, z_floor)], dtype=np.float64)

        if self._arm_type == "right":
            y_labels = (
                "1/5 Y→(x0,yh+y_before,z0)",
                "2/5 X→(xh,yh+y_before,z0)",
                "3/5 Z→(xh,yh+y_before,zh−z_before)",
                "4/5 −Y 平移",
                "5/5 刀把中心",
            )
        else:
            y_labels = (
                "1/5 Y→(x0,yh−y_before,z0)",
                "2/5 X→(xh,yh−y_before,z0)",
                "3/5 Z→(xh,yh−y_before,zh−z_before)",
                "4/5 +Y 平移",
                "5/5 刀把中心",
            )
        steps: List[Tuple[np.ndarray, str]] = [
            (p1, y_labels[0]),
            (p2, y_labels[1]),
            (p4, y_labels[2]),
            (p5, y_labels[3]),
            (p6, y_labels[4]),
        ]

        self._abort_seq = False

        if self._follow_batch_sequence_enable and self._sequence_pub is not None:
            payload = self._build_follow_sequence_payload(steps, q_fix)
            if self._abort_seq:
                self._publish_safety("HOLD")
                return False
            if not self._publish_follow_sequence_and_wait(payload):
                self._publish_safety("HOLD")
                return False
            self.get_logger().info(
                "刀把接近序列已由跟随批量执行完成（/follow/execute_sequence）。"
            )
            if not self._run_post_o6_grasp_and_tcp_shift(q_fix):
                self._publish_safety("HOLD")
                return False
            self._publish_safety("HOLD")
            return True

        n_steps = len(steps)
        for si, (p, label) in enumerate(steps):
            if self._abort_seq:
                self.get_logger().warn(f"序列中止于 {label}")
                self._publish_safety("HOLD")
                return False
            self.get_logger().info(
                f"发布 {label}: ({p[0]:.4f},{p[1]:.4f},{p[2]:.4f}), "
                f"quat 固定=({q_fix[0]:.4f},{q_fix[1]:.4f},{q_fix[2]:.4f},{q_fix[3]:.4f})"
            )
            attempts = 0
            while True:
                attempts += 1
                if attempts > self._wait_done_max_retries:
                    self.get_logger().error(f"{label} 等待/重试次数超限，中止")
                    self._publish_safety("HOLD")
                    return False
                with self._follow_done_lock:
                    prev_seq = self._last_done_seq
                self._publish_ok_then_target(
                    float(p[0]), float(p[1]), float(p[2]), q_fix[0], q_fix[1], q_fix[2], q_fix[3]
                )
                if not self._wait_segment_done_enable:
                    if si + 1 < n_steps and self._sequential_target_gap > 0.0:
                        time.sleep(self._sequential_target_gap)
                    break
                ok, tag = self._wait_follow_segment_done(prev_seq)
                if ok:
                    if si + 1 < n_steps and self._sequential_target_gap > 0.0:
                        time.sleep(self._sequential_target_gap)
                    break
                if tag == "SKIP_interval":
                    self.get_logger().warn(
                        f"{label}: 跟随 SKIP_interval，{self._follow_min_int:.2f}s 后重发本航点"
                    )
                    time.sleep(self._follow_min_int)
                    continue
                if tag == "SKIP_busy":
                    time.sleep(0.05)
                    continue
                if tag in ("SKIP_safety", "abort"):
                    self.get_logger().error(f"{label} 中止: {tag}")
                    self._publish_safety("HOLD")
                    return False
                self.get_logger().error(f"{label} 跟随失败: {tag}")
                self._publish_safety("HOLD")
                return False

        if self._wait_segment_done_enable:
            self.get_logger().info("刀把接近序列已全部执行（每步已等 segment_done OK）。")
        else:
            self.get_logger().info("刀把接近序列已全部发布（未等 segment_done）。")
        if not self._run_post_o6_grasp_and_tcp_shift(q_fix):
            self._publish_safety("HOLD")
            return False
        self._publish_safety("HOLD")
        return True

    def _table_masks_cb(self, msg: ObjectStateArray) -> None:
        """SAM / 带 mask 的检测：只更新桌面 z 与工作区。"""
        if not msg.objects:
            return
        table_obj = self._pick_object(msg.objects, self._table_keywords, self._table_min_conf)
        if table_obj is not None:
            self._estimate_table(table_obj)

    def _combined_objects_cb(self, msg: ObjectStateArray) -> None:
        """桌+刀把在同一条话题上时（例如均带 mask 的 ``/objects_with_pose``）。"""
        with self._seq_lock:
            if self._single_shot_enabled and self._mission_done:
                if not msg.objects:
                    return
                table_obj = self._pick_object(
                    msg.objects, self._table_keywords, self._table_min_conf
                )
                if table_obj is not None:
                    self._estimate_table(table_obj)
                return
        if self._seq_running:
            return
        if not msg.objects:
            return
        table_obj = self._pick_object(msg.objects, self._table_keywords, self._table_min_conf)
        handle_obj = self._pick_object(msg.objects, self._handle_keywords, self._handle_min_conf)
        if handle_obj is not None and (self._K is None or self._depth is None):
            if self._pose_position_base(handle_obj) is None:
                self._publish_safety("HOLD")
                self._log_perception_wait_throttled(
                    "已见刀把检测但无 depth/camera_info，且 pose.position 无效"
                )
                return
        if table_obj is not None:
            self._estimate_table(table_obj)
        self._process_handle_message(handle_obj)

    def _handle_objects_cb(self, msg: ObjectStateArray) -> None:
        """``pose_estimator_node`` 的 ``/objects_with_pose``：只处理刀把（桌由另一路提供）。"""
        with self._seq_lock:
            if self._single_shot_enabled and self._mission_done:
                return
        if self._seq_running:
            return
        if not msg.objects:
            return
        handle_obj = self._pick_object(msg.objects, self._handle_keywords, self._handle_min_conf)
        if handle_obj is None:
            return
        if self._K is None or self._depth is None:
            if self._pose_position_base(handle_obj) is None:
                self._publish_safety("HOLD")
                self._log_perception_wait_throttled(
                    "已见刀把检测但无 depth/camera_info，且 pose.position 无效"
                )
                return
        self._process_handle_message(handle_obj)

    def _process_handle_message(self, handle_obj: Optional[ObjectState]) -> None:
        if handle_obj is None:
            return
        with self._seq_lock:
            if self._single_shot_enabled and self._mission_done:
                return

        p_h = self._estimate_handle_center_base(handle_obj)
        if p_h is None:
            return

        self._handle_samples.append(p_h.copy())
        if len(self._handle_samples) > self._lock_min_n + 8:
            self._handle_samples = self._handle_samples[-(self._lock_min_n + 8) :]

        nowt = self.get_clock().now().nanoseconds / 1e9
        if nowt - self._last_capture_log_t >= self._capture_log_period:
            self._last_capture_log_t = nowt
            n = len(self._handle_samples)
            smax = -1.0
            if n >= self._lock_min_n:
                arr2 = np.stack(self._handle_samples[-self._lock_min_n :], axis=0)
                smax = float(np.std(arr2, axis=0).max())
            self.get_logger().info(
                "接近序列等待锁定："
                f"samples={n}/{self._lock_min_n}, "
                f"std_max={smax:.5f} m (阈{self._lock_max_std})；"
                "刀把来自 handle_objects；需深度与 TCP"
            )

        if len(self._handle_samples) < self._lock_min_n:
            return

        arr = np.stack(self._handle_samples[-self._lock_min_n :], axis=0)
        if float(np.std(arr, axis=0).max()) > self._lock_max_std:
            self.get_logger().warn(
                "刀把位置方差过大，清空样本重新累积 "
                f"(std_max={float(np.std(arr, axis=0).max()):.5f} m > {self._lock_max_std})"
            )
            self._handle_samples.clear()
            return

        xh, yh, zh = float(np.mean(arr[:, 0])), float(np.mean(arr[:, 1])), float(np.mean(arr[:, 2]))
        self._handle_samples.clear()

        self._start_handle_sequence_thread(xh, yh, zh, source="handle_lock")


def main(args: Optional[List[str]] = None) -> None:
    rclpy.init(args=args)
    node: Optional[XcoreMonitorHandleSequenceNode] = None
    try:
        node = XcoreMonitorHandleSequenceNode()
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        if node is not None:
            node.destroy_node()
        try:
            if rclpy.ok():
                rclpy.shutdown()
        except Exception:
            pass


if __name__ == "__main__":
    main()
