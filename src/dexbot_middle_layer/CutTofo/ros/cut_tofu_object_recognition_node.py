#!/usr/bin/env python3
"""
豆腐任务 **识别节点**（原编排职责收敛为：从感知取物体信息 → 交给监控执行）

- **阶段一**：从 ``objects_topic`` 累积刀把中心，向监控 ``external_handle_goal_topic``（默认
  ``/task/handle_goal_body``）发布 ``PoseStamped``；监控跑接近 + O6 + TCP+Y；监控在
  ``phase1_complete_topic`` 发 Bool。
- **阶段二**：从 ``objects_topic`` 识别刀盒与豆腐，组装 **一条** ``std_msgs/String`` JSON
  发到 ``phase2_to_monitor_topic``（默认 ``/task/recognition/phase2_json``），由
  ``xcore_monitor_handle_sequence_node`` 解析后依次向跟随发 escape / ObstacleBox /
  safety+target。**本节点不再直连** ``/follow/*``（除阶段一仍发刀把 Pose 给监控约定话题外）。
- **阶段三（感知侧）**：监控在切割/推刀时发布 ``/task/cutting/height_stream_enable``；
  本节点用 mask+深度估计豆腐 **顶面 Y**（``Body_Base_link``），发布到
  ``/task/cutting/tofu_mask_top_y``。

**与感知链的关系**：``pose_estimator`` 只把 ``/detected_objects`` 转成带位姿的 ``/objects_with_pose``；
若 SAM 仅配置单类提示词，``/objects_with_pose`` 里不会有刀盒/豆腐。可选两种方式：
（1）在 ``perception_params.yaml`` 里设 ``multi_segment_prompts``，一帧多类同时进 ``/detected_objects``；
（2）阶段二前向 ``sam3_text_prompt_topic`` 发布提示词：优先 ``phase2_sam_prompt_before_detect``（默认
``knife box; tofu``）；若显式设为空字符串则用 ``knife_box_keywords`` / ``tofu_keywords`` 各自逗号后第一段拼成
``a; b``。多类语法与 ``sam3_detector_node`` 一致。

执行模式由参数 ``task_run_scope`` 唯一决定：``phase1`` | ``phase2`` | ``both``。

- **推荐**：``ros2 service call /task/start std_srvs/srv/Trigger {}``，节点按当前 ``task_run_scope`` 执行（无需再区分
  ``start_phase1`` / ``start_phase2`` 与参数是否一致）。
- **可选**：``auto_start:=true`` 时节点就绪后延迟 ``auto_start_delay_sec`` 自动跑一次，等价于自动调用 ``/task/start``，
  适合一条 launch 里写完 ``task_run_scope`` 不再手敲 service。
- 仍保留 ``/task/start_phase1``、``/task/start_phase2`` 作快捷入口（忽略 ``task_run_scope``，固定跑单阶段）。

阶段一 SAM：若 ``phase1_sam_prompt_before_lock`` 为空，则用 ``handle_keywords`` 逗号分隔后的**第一段**作为
``/sam3/text_prompt``（与刀把关键词同源）。阶段二同理：若 ``phase2_sam_prompt_before_detect`` 为空，则用
``knife_box_keywords`` 与 ``tofu_keywords`` 各自第一段拼成 ``a; b``。
"""

from __future__ import annotations

import json
import math
import os
import queue
import threading
import time
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
import rclpy
import yaml
from cv_bridge import CvBridge
from dexbot_interfaces_mid.msg import ObjectState, ObjectStateArray, ObstacleBox
from geometry_msgs.msg import PoseStamped
from rcl_interfaces.msg import ParameterDescriptor, SetParametersResult
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.node import Node
from rclpy.parameter import Parameter, ParameterType
from scipy.spatial.transform import Rotation as R
from sensor_msgs.msg import CameraInfo, Image
from std_msgs.msg import Bool, Float64, String
from std_srvs.srv import Trigger

from CutTofo.ros.cut_tofu_phase3_lib import compute_mask_top_y_base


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


def _pick_object(
    objects: List[ObjectState], keywords: List[str], min_conf: float
) -> Optional[ObjectState]:
    best: Optional[ObjectState] = None
    best_c = -1.0
    for o in objects:
        cid = (o.class_id or "").strip().lower()
        if float(o.confidence) < min_conf:
            continue
        if not any(k in cid for k in keywords):
            continue
        if float(o.confidence) > best_c:
            best_c = float(o.confidence)
            best = o
    return best


def _pose_xyz(obj: ObjectState) -> Optional[np.ndarray]:
    try:
        p = obj.pose.position
        return np.array([float(p.x), float(p.y), float(p.z)], dtype=np.float64)
    except Exception:
        return None


def _tcp_orientation_quat_y_parallel_z() -> Tuple[float, float, float, float]:
    rm = np.array(
        [
            [-1.0, 0.0, 0.0],
            [0.0, 0.0, 1.0],
            [0.0, 1.0, 0.0],
        ],
        dtype=float,
    )
    q = R.from_matrix(rm).as_quat()
    return float(q[0]), float(q[1]), float(q[2]), float(q[3])


def _obstacle_to_dict(obs: ObstacleBox) -> Dict[str, Any]:
    return {
        "valid": bool(obs.valid),
        "min_x_m": float(obs.min_x_m),
        "max_x_m": float(obs.max_x_m),
        "min_y_m": float(obs.min_y_m),
        "max_y_m": float(obs.max_y_m),
        "min_z_m": float(obs.min_z_m),
        "max_z_m": float(obs.max_z_m),
    }


def _first_csv_field(s: str) -> str:
    for part in str(s).split(","):
        t = part.strip()
        if t:
            return t
    return ""


def _as_bool(v: Any) -> bool:
    if isinstance(v, bool):
        return v
    return str(v).strip().lower() in ("1", "true", "yes", "on")


def _pose_to_dict(goal: PoseStamped) -> Dict[str, Any]:
    p = goal.pose.position
    o = goal.pose.orientation
    return {
        "frame_id": str(goal.header.frame_id or "Body_Base_link"),
        "position": {"x": float(p.x), "y": float(p.y), "z": float(p.z)},
        "orientation": {
            "x": float(o.x),
            "y": float(o.y),
            "z": float(o.z),
            "w": float(o.w),
        },
    }


class CutTofuObjectRecognitionNode(Node):
    def __init__(self) -> None:
        super().__init__("cut_tofu_object_recognition")
        self.declare_parameter("objects_topic", "/objects_with_pose")
        self.declare_parameter("handle_keywords", "wooden cleaver handle,handle,cleaver handle")
        self.declare_parameter("knife_box_keywords", "wooden knife box,knife box,刀盒")
        self.declare_parameter("tofu_keywords", "ridged tofu,豆腐")
        self.declare_parameter("handle_min_confidence", 0.2)
        self.declare_parameter("knife_box_min_confidence", 0.2)
        self.declare_parameter("tofu_min_confidence", 0.2)
        self.declare_parameter("lock_min_samples", 6)
        self.declare_parameter("lock_max_std_m", 0.004)
        self.declare_parameter("external_handle_goal_topic", "/task/handle_goal_body")
        self.declare_parameter("phase1_complete_topic", "/task/phase1_complete")
        self.declare_parameter("mission_reset_topic", "/task/reset_mission_latch")
        self.declare_parameter(
            "phase2_to_monitor_topic",
            "/task/recognition/phase2_json",
            ParameterDescriptor(
                description="阶段二：整包 JSON 发给监控（监控再转发跟随），见监控节点说明"
            ),
        )
        self.declare_parameter("escape_joint5_rad", 1.55)
        self.declare_parameter("phase1_wait_complete_timeout_sec", 300.0)
        self.declare_parameter("phase2_wait_objects_timeout_sec", 180.0)
        # Body_Base_link：+X 前，+Y 下，+Z 左；长边沿 Z，刀在豆腐上方为 −Y
        # z_min = pz - 0.5 × tofu_z_edge_span_m
        # tz = z_min - tofu_z_margin_m
        # tx = px + tofu_high_x_offset_m
        # ty = py + tofu_hover_y_m
        self.declare_parameter("tofu_hover_y_m", -0.12)
        self.declare_parameter("tofu_z_edge_span_m", 0.12)
        self.declare_parameter(
            "tofu_z_margin_m",
            -0.16,
            ParameterDescriptor(
                description="tz=z_min-margin_m：正数沿−Z再下切，负数沿+Z抬高（向左）"
            ),
        )
        self.declare_parameter("tofu_high_x_offset_m", 0.02)
        self.declare_parameter("long_edge_max_angle_deg", 10.0)
        self.declare_parameter(
            "task_run_scope",
            "both",
            ParameterDescriptor(
                description="与 /task/start 配合：phase1 | phase2 | both"
            ),
        )
        self.declare_parameter(
            "both_phases_inter_gap_sec",
            0.0,
            ParameterDescriptor(
                description="task_run_scope=both 时，阶段一结束与阶段二之间的额外等待（秒）"
            ),
        )
        self.declare_parameter(
            "sam3_text_prompt_topic",
            "/sam3/text_prompt",
            ParameterDescriptor(
                description="发给 sam3_detector_node 的 String 话题；留空则不在识别节点内切换 SAM 提示词"
            ),
        )
        self.declare_parameter(
            "phase1_sam_prompt_before_lock",
            "",
            ParameterDescriptor(
                description="非空：阶段一开始锁刀把前发布到 sam3_text_prompt_topic（如仍只认刀把可写 wooden cleaver handle）"
            ),
        )
        self.declare_parameter(
            "phase2_sam_prompt_before_detect",
            "wooden knife box; ridged tofu",
            ParameterDescriptor(
                description="阶段二开始前发到 /sam3/text_prompt；多类用逗号或分号。设为空字符串则不改 SAM（仍用 yaml 单类）"
            ),
        )
        self.declare_parameter(
            "sam_prompt_settle_sec",
            1.0,
            ParameterDescriptor(description="切换 SAM 提示词后等待秒数，便于下一帧 detected_objects 更新"),
        )
        self.declare_parameter(
            "sam_prompt_wait_subscriber_sec",
            5.0,
            ParameterDescriptor(
                description="发布 SAM 提示词前最多等待 sam3 订阅者出现的秒数（避免 VOLATILE 单发丢失）"
            ),
        )
        self.declare_parameter(
            "sam_prompt_publish_repeat",
            3,
            ParameterDescriptor(
                description="每次切换提示词连续 publish 次数（间隔约 80ms）"
            ),
        )
        self.declare_parameter(
            "auto_start",
            False,
            ParameterDescriptor(
                description="true：节点启动后按 task_run_scope 自动执行一次（等价于 /task/start），无需再 service call"
            ),
        )
        self.declare_parameter(
            "auto_start_delay_sec",
            0.5,
            ParameterDescriptor(
                description="auto_start 为 true 时，就绪后等待该秒数再开始，便于 DDS/发布器 discovery"
            ),
        )
        self.declare_parameter(
            "phase2_json_save_path",
            "",
            ParameterDescriptor(
                description="非空：阶段二 JSON 额外写入该文件（便于单独调试阶段三）"
            ),
        )
        self.declare_parameter(
            "height_stream_enable_topic",
            "/task/cutting/height_stream_enable",
        )
        self.declare_parameter(
            "tofu_mask_top_y_topic",
            "/task/cutting/tofu_mask_top_y",
        )
        self.declare_parameter(
            "mask_top_publish_hz",
            10.0,
            ParameterDescriptor(description="height_stream 开启时的顶面 Y 发布频率"),
        )
        self.declare_parameter(
            "calibration_file",
            _default_calibration_file(),
        )
        self.declare_parameter("depth_topic", "/camera/camera/aligned_depth_to_color/image_raw")
        self.declare_parameter("camera_info_topic", "/camera/camera/color/camera_info")
        self.declare_parameter("depth_scale", 1.0)

        self._objects_topic = str(self.get_parameter("objects_topic").value).strip()
        self._handle_kw = _split_keywords(str(self.get_parameter("handle_keywords").value))
        self._box_kw = _split_keywords(str(self.get_parameter("knife_box_keywords").value))
        self._tofu_kw = _split_keywords(str(self.get_parameter("tofu_keywords").value))
        self._hmin = float(self.get_parameter("handle_min_confidence").value)
        self._bmin = float(self.get_parameter("knife_box_min_confidence").value)
        self._tmin = float(self.get_parameter("tofu_min_confidence").value)
        self._lock_n = max(1, int(self.get_parameter("lock_min_samples").value))
        self._lock_std = max(1e-4, float(self.get_parameter("lock_max_std_m").value))
        self._ext_goal_topic = str(
            self.get_parameter("external_handle_goal_topic").value
        ).strip()
        self._p1_done_topic = str(
            self.get_parameter("phase1_complete_topic").value
        ).strip()
        self._reset_topic = str(self.get_parameter("mission_reset_topic").value).strip()
        self._p2_json_topic = str(
            self.get_parameter("phase2_to_monitor_topic").value
        ).strip()
        self._esc5_rad = float(self.get_parameter("escape_joint5_rad").value)
        self._p1_tmo = max(10.0, float(self.get_parameter("phase1_wait_complete_timeout_sec").value))
        self._p2_obj_tmo = max(
            10.0, float(self.get_parameter("phase2_wait_objects_timeout_sec").value)
        )
        self._hover_y = float(self.get_parameter("tofu_hover_y_m").value)
        self._z_span = max(1e-3, float(self.get_parameter("tofu_z_edge_span_m").value))
        self._z_margin = float(self.get_parameter("tofu_z_margin_m").value)
        self._x_off = float(self.get_parameter("tofu_high_x_offset_m").value)
        self._ang_tol = math.radians(
            float(self.get_parameter("long_edge_max_angle_deg").value)
        )
        self._sam3_prompt_topic = str(
            self.get_parameter("sam3_text_prompt_topic").value
        ).strip()
        self._phase1_sam_prompt = str(
            self.get_parameter("phase1_sam_prompt_before_lock").value
        ).strip()
        self._phase2_sam_prompt = str(
            self.get_parameter("phase2_sam_prompt_before_detect").value
        ).strip()
        self._sam_settle_sec = max(0.0, float(self.get_parameter("sam_prompt_settle_sec").value))
        self._sam_wait_sub_sec = max(
            0.0, float(self.get_parameter("sam_prompt_wait_subscriber_sec").value)
        )
        self._sam_publish_repeat = max(
            1, int(self.get_parameter("sam_prompt_publish_repeat").value)
        )
        self._auto_start = _as_bool(self.get_parameter("auto_start").value)
        self._auto_start_delay_sec = max(0.0, float(self.get_parameter("auto_start_delay_sec").value))
        self._phase2_json_save_path = str(
            self.get_parameter("phase2_json_save_path").value
        ).strip()
        self._height_stream_enable_topic = str(
            self.get_parameter("height_stream_enable_topic").value
        ).strip()
        self._mask_top_y_topic = str(
            self.get_parameter("tofu_mask_top_y_topic").value
        ).strip()
        self._mask_top_hz = max(1.0, float(self.get_parameter("mask_top_publish_hz").value))
        self._depth_scale = float(self.get_parameter("depth_scale").value)
        calib_path = str(self.get_parameter("calibration_file").value)
        self._T_base_cam = self._load_calibration(calib_path)
        self._depth_topic = str(self.get_parameter("depth_topic").value)
        self._camera_info_topic = str(self.get_parameter("camera_info_topic").value)
        self._handle_keywords_raw = str(self.get_parameter("handle_keywords").value).strip()
        self._knife_box_keywords_raw = str(
            self.get_parameter("knife_box_keywords").value
        ).strip()
        self._tofu_keywords_raw = str(self.get_parameter("tofu_keywords").value).strip()

        self.add_on_set_parameters_callback(self._on_set_parameters)

        self._cb_grp = ReentrantCallbackGroup()
        self._handle_buf: List[np.ndarray] = []
        self._buf_lock = threading.Lock()
        self._last_objects: Optional[ObjectStateArray] = None
        self._objects_lock = threading.Lock()
        self._phase1_result_q: "queue.Queue[bool]" = queue.Queue(maxsize=4)
        self._bridge = CvBridge()
        self._K: Optional[np.ndarray] = None
        self._depth: Optional[np.ndarray] = None
        self._height_stream_on = False
        self._mask_top_lock = threading.Lock()
        self._last_mask_top_y: Optional[float] = None
        self._last_mask_top_valid = False

        self._handle_goal_pub = self.create_publisher(
            PoseStamped, self._ext_goal_topic, 10
        )
        self._reset_pub = self.create_publisher(Bool, self._reset_topic, 10)
        self._phase2_json_pub = (
            self.create_publisher(String, self._p2_json_topic, 10)
            if self._p2_json_topic
            else None
        )
        self._sam_prompt_pub = (
            self.create_publisher(String, self._sam3_prompt_topic, 10)
            if self._sam3_prompt_topic
            else None
        )

        self._mask_top_pub = (
            self.create_publisher(Float64, self._mask_top_y_topic, 10)
            if self._mask_top_y_topic
            else None
        )
        self.create_subscription(
            ObjectStateArray,
            self._objects_topic,
            self._objects_cb,
            10,
            callback_group=self._cb_grp,
        )
        self.create_subscription(
            Image, self._depth_topic, self._depth_cb, 10, callback_group=self._cb_grp
        )
        self.create_subscription(
            CameraInfo,
            self._camera_info_topic,
            self._camera_info_cb,
            10,
            callback_group=self._cb_grp,
        )
        if self._height_stream_enable_topic:
            self.create_subscription(
                Bool,
                self._height_stream_enable_topic,
                self._height_stream_enable_cb,
                10,
                callback_group=self._cb_grp,
            )
        period = 1.0 / self._mask_top_hz
        self._mask_top_timer = self.create_timer(
            period, self._mask_top_timer_cb, callback_group=self._cb_grp
        )
        if self._p1_done_topic:
            self.create_subscription(
                Bool,
                self._p1_done_topic,
                self._phase1_complete_cb,
                10,
                callback_group=self._cb_grp,
            )

        self.create_service(Trigger, "/task/start_phase1", self._srv_phase1, callback_group=self._cb_grp)
        self.create_service(Trigger, "/task/start_phase2", self._srv_phase2, callback_group=self._cb_grp)
        self.create_service(Trigger, "/task/start", self._srv_start, callback_group=self._cb_grp)

        self._auto_start_timer = None
        if self._auto_start:
            period = max(1e-3, float(self._auto_start_delay_sec))
            self._auto_start_timer = self.create_timer(
                period, self._auto_start_once_cb, callback_group=self._cb_grp
            )
            self.get_logger().info(
                f"auto_start=true：将在 {period:.3f}s 后按 task_run_scope="
                f"{self.get_parameter('task_run_scope').value!r} 自动执行（等价 /task/start）"
            )

        self.get_logger().info(
            f"cut_tofu_object_recognition: objects={self._objects_topic}, "
            f"handle_goal={self._ext_goal_topic}, phase1_done={self._p1_done_topic}, "
            f"phase2_json={self._p2_json_topic!r}, reset={self._reset_topic}, "
            f"task_run_scope={self.get_parameter('task_run_scope').value!r}, "
            f"auto_start={self._auto_start}, "
            f"sam3_prompt_topic={self._sam3_prompt_topic!r}, "
            f"phase1_sam_effective={self._effective_phase1_sam_prompt()!r}, "
            f"phase2_sam_effective={self._effective_phase2_sam_prompt()!r}"
        )
        self._log_tofu_tcp_goal_params(label="节点就绪")

    def _load_calibration(self, filepath: str) -> np.ndarray:
        if not filepath or not os.path.exists(filepath):
            self.get_logger().warn(f"标定未加载（{filepath!r}），mask 顶面将无法换算到基座")
            return np.eye(4, dtype=np.float64)
        with open(filepath, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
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
            self.get_logger().warn(f"标定 YAML 缺少可识别的 T_base_cam（{filepath!r}），mask 顶面将无法换算到基座")
            return np.eye(4, dtype=np.float64)
        if t.shape != (4, 4):
            raise RuntimeError(f"T_base_cam 维度错误: {t.shape}")
        self.get_logger().info(f"mask 顶面：已加载标定 {filepath}")
        return t

    def _camera_info_cb(self, msg: CameraInfo) -> None:
        self._K = np.array(msg.k, dtype=float).reshape(3, 3)

    def _depth_cb(self, msg: Image) -> None:
        try:
            self._depth = self._bridge.imgmsg_to_cv2(msg)
        except Exception as e:
            self.get_logger().warn(f"深度图解析失败: {e}", throttle_duration_sec=5.0)

    def _height_stream_enable_cb(self, msg: Bool) -> None:
        on = bool(msg.data)
        with self._mask_top_lock:
            self._height_stream_on = on
        self.get_logger().info(f"mask 顶面推流: {'ON' if on else 'OFF'}")

    def _decode_tofu_mask(self) -> Optional[np.ndarray]:
        with self._objects_lock:
            msg = self._last_objects
        if msg is None:
            return None
        tofu = _pick_object(msg.objects, self._tofu_kw, self._tmin)
        if tofu is None:
            return None
        try:
            if int(tofu.mask_image.width) < 8:
                return None
            mask = self._bridge.imgmsg_to_cv2(
                tofu.mask_image, desired_encoding="mono8"
            )
            return mask
        except Exception:
            return None

    def _mask_top_timer_cb(self) -> None:
        with self._mask_top_lock:
            if not self._height_stream_on:
                return
        if self._K is None or self._depth is None:
            return
        mask = self._decode_tofu_mask()
        if mask is None:
            with self._mask_top_lock:
                self._last_mask_top_valid = False
            return
        y_top = compute_mask_top_y_base(
            mask, self._depth, self._K, self._T_base_cam, self._depth_scale
        )
        with self._mask_top_lock:
            if y_top is not None and np.isfinite(y_top):
                self._last_mask_top_y = float(y_top)
                self._last_mask_top_valid = True
            else:
                self._last_mask_top_valid = False
        if self._mask_top_pub is not None and y_top is not None and np.isfinite(y_top):
            self._mask_top_pub.publish(Float64(data=float(y_top)))

    def _maybe_save_phase2_json(self, payload: str) -> None:
        if not self._phase2_json_save_path:
            return
        try:
            d = os.path.dirname(self._phase2_json_save_path)
            if d:
                os.makedirs(d, exist_ok=True)
            with open(self._phase2_json_save_path, "w", encoding="utf-8") as f:
                f.write(payload)
            self.get_logger().info(
                f"阶段二 JSON 已写入 {self._phase2_json_save_path!r}"
            )
        except OSError as e:
            self.get_logger().error(f"阶段二 JSON 写盘失败: {e}")

    def _sync_tofu_goal_params(self) -> None:
        """从参数服务器刷新豆腐目标几何（支持运行时 ros2 param set）。"""
        self._hover_y = float(self.get_parameter("tofu_hover_y_m").value)
        self._z_span = max(1e-3, float(self.get_parameter("tofu_z_edge_span_m").value))
        self._z_margin = float(self.get_parameter("tofu_z_margin_m").value)
        self._x_off = float(self.get_parameter("tofu_high_x_offset_m").value)
        self._ang_tol = math.radians(
            float(self.get_parameter("long_edge_max_angle_deg").value)
        )

    def _log_tofu_tcp_goal_params(self, *, label: str = "豆腐 TCP 几何参数") -> None:
        self._sync_tofu_goal_params()
        self.get_logger().info(
            f"{label}（Body_Base_link：+X 前，+Y 下，+Z 左；长边沿 Z，刀在豆腐上方为 −Y）："
            f" tofu_hover_y_m={self._hover_y:.4f},"
            f" tofu_z_edge_span_m={self._z_span:.4f},"
            f" tofu_z_margin_m={self._z_margin:.4f},"
            f" tofu_high_x_offset_m={self._x_off:.4f},"
            f" long_edge_max_angle_deg={math.degrees(self._ang_tol):.2f}"
        )

    def _log_tofu_tcp_goal_computed(
        self,
        px: float,
        py: float,
        pz: float,
        tx: float,
        ty: float,
        tz: float,
    ) -> None:
        z_min = pz - 0.5 * self._z_span
        self.get_logger().info(
            "阶段二豆腐目标："
            f"感知中心=({px:.4f},{py:.4f},{pz:.4f}) → "
            f"TCP=({tx:.4f},{ty:.4f},{tz:.4f})；"
            f"（z_min={z_min:.4f}, ty=py+hover_y, tx=px+x_off, tz=z_min-z_margin）"
        )

    def _sam_prompt_subscription_count(self) -> int:
        if self._sam_prompt_pub is None:
            return 0
        try:
            return int(self._sam_prompt_pub.get_subscription_count())
        except Exception:
            return 0

    def _wait_sam_prompt_subscriber(self, *, label: str) -> int:
        """等待 sam3_detector_node 等订阅者匹配，避免单次 VOLATILE publish 无人接收。"""
        if self._sam_wait_sub_sec <= 0.0:
            return self._sam_prompt_subscription_count()
        wait_fn = getattr(self._sam_prompt_pub, "wait_for_subscribers", None)
        if callable(wait_fn):
            try:
                ok = bool(wait_fn(timeout_sec=float(self._sam_wait_sub_sec)))
                n = self._sam_prompt_subscription_count()
                if ok and n > 0:
                    return n
            except Exception as exc:
                self.get_logger().debug(f"{label}: wait_for_subscribers: {exc}")
        t0 = time.monotonic()
        warned = False
        while time.monotonic() - t0 < self._sam_wait_sub_sec:
            n = self._sam_prompt_subscription_count()
            if n > 0:
                return n
            if not warned:
                self.get_logger().warn(
                    f"{label}: 等待 SAM 订阅 {self._sam3_prompt_topic!r} "
                    f"(subscription_count=0，最多 {self._sam_wait_sub_sec:.1f}s)…"
                )
                warned = True
            time.sleep(0.05)
        return self._sam_prompt_subscription_count()

    def _maybe_publish_sam_prompt(self, prompt: str, *, label: str) -> None:
        text = (prompt or "").strip()
        if not text:
            return
        if self._sam_prompt_pub is None:
            self.get_logger().warn(
                f"{label}: 已配置 SAM 提示词但未设置 sam3_text_prompt_topic，跳过"
            )
            return
        n_sub = self._wait_sam_prompt_subscriber(label=label)
        if n_sub <= 0:
            self.get_logger().error(
                f"{label}: {self._sam_wait_sub_sec:.1f}s 内仍无 SAM 订阅者；"
                f"请确认 vision_stack 中 sam3_detector_node 已启动。"
                f"仍将尝试 publish ×{self._sam_publish_repeat}"
            )
        m = String()
        m.data = text
        for i in range(self._sam_publish_repeat):
            self._sam_prompt_pub.publish(m)
            if i + 1 < self._sam_publish_repeat:
                time.sleep(0.08)
        n_after = self._sam_prompt_subscription_count()
        self.get_logger().info(
            f"{label}: 已发布 SAM 提示词 ×{self._sam_publish_repeat} → "
            f"{self._sam3_prompt_topic!r} : {text!r} "
            f"(subscription_count={n_after})，等待 {self._sam_settle_sec:.2f}s"
        )
        time.sleep(self._sam_settle_sec)

    def _effective_phase1_sam_prompt(self) -> str:
        if self._phase1_sam_prompt.strip():
            return self._phase1_sam_prompt.strip()
        return _first_csv_field(self._handle_keywords_raw)

    def _effective_phase2_sam_prompt(self) -> str:
        if self._phase2_sam_prompt.strip():
            return self._phase2_sam_prompt.strip()
        a = _first_csv_field(self._knife_box_keywords_raw)
        b = _first_csv_field(self._tofu_keywords_raw)
        if a and b:
            return f"{a}; {b}"
        if a:
            return a
        if b:
            return b
        return ""

    def _auto_start_once_cb(self) -> None:
        if self._auto_start_timer is not None:
            self.destroy_timer(self._auto_start_timer)
            self._auto_start_timer = None
        ok, msg = self._spawn_mission_from_scope()
        self.get_logger().info(f"auto_start 触发: ok={ok} {msg}")

    def _spawn_mission_from_scope(self) -> Tuple[bool, str]:
        raw = self.get_parameter("task_run_scope").value
        scope = str(raw).strip().lower()
        if scope not in ("phase1", "phase2", "both"):
            return (
                False,
                f"invalid task_run_scope={raw!r}; set param to phase1, phase2, or both",
            )

        def _worker() -> None:
            if scope == "phase1":
                self._run_phase1()
            elif scope == "phase2":
                self._run_phase2()
            else:
                self._run_phase1()
                gap = max(0.0, float(self.get_parameter("both_phases_inter_gap_sec").value))
                if gap > 0.0:
                    self.get_logger().info(
                        f"两阶段间隔 both_phases_inter_gap_sec={gap:.2f}s"
                    )
                    time.sleep(gap)
                self._run_phase2()

        threading.Thread(target=_worker, daemon=True).start()
        return True, f"started task_run_scope={scope}"

    def _on_set_parameters(self, params: List[Parameter]) -> SetParametersResult:
        for p in params:
            if p.name != "task_run_scope":
                continue
            if p.type_ != ParameterType.PARAMETER_STRING:
                return SetParametersResult(
                    successful=False, reason="task_run_scope must be a string"
                )
            v = str(p.value).strip().lower()
            if v not in ("phase1", "phase2", "both"):
                return SetParametersResult(
                    successful=False,
                    reason="task_run_scope must be one of: phase1, phase2, both",
                )
        return SetParametersResult(successful=True)

    def _objects_cb(self, msg: ObjectStateArray) -> None:
        with self._objects_lock:
            self._last_objects = msg
        h = _pick_object(msg.objects, self._handle_kw, self._hmin)
        if h is None:
            return
        p = _pose_xyz(h)
        if p is None:
            return
        with self._buf_lock:
            self._handle_buf.append(p.copy())
            if len(self._handle_buf) > self._lock_n + 8:
                self._handle_buf = self._handle_buf[-(self._lock_n + 8) :]

    def _phase1_complete_cb(self, msg: Bool) -> None:
        try:
            self._phase1_result_q.put_nowait(bool(msg.data))
        except queue.Full:
            try:
                _ = self._phase1_result_q.get_nowait()
            except queue.Empty:
                pass
            try:
                self._phase1_result_q.put_nowait(bool(msg.data))
            except queue.Full:
                pass

    def _wait_phase1_result(self, timeout: float) -> bool:
        t0 = time.monotonic()
        while time.monotonic() - t0 < timeout:
            try:
                return bool(self._phase1_result_q.get(timeout=0.5))
            except queue.Empty:
                continue
        return False

    def _srv_phase1(self, _req: Trigger.Request, resp: Trigger.Response) -> Trigger.Response:
        threading.Thread(target=self._run_phase1, daemon=True).start()
        resp.success = True
        resp.message = "phase1 thread started"
        return resp

    def _srv_phase2(self, _req: Trigger.Request, resp: Trigger.Response) -> Trigger.Response:
        threading.Thread(target=self._run_phase2, daemon=True).start()
        resp.success = True
        resp.message = "phase2 thread started"
        return resp

    def _srv_start(self, _req: Trigger.Request, resp: Trigger.Response) -> Trigger.Response:
        ok, msg = self._spawn_mission_from_scope()
        resp.success = ok
        resp.message = msg
        return resp

    def _run_phase1(self) -> None:
        self.get_logger().info("阶段一：累积刀把中心…")
        self._maybe_publish_sam_prompt(
            self._effective_phase1_sam_prompt(), label="阶段一"
        )
        while True:
            with self._buf_lock:
                n = len(self._handle_buf)
                buf = list(self._handle_buf)
            if n < self._lock_n:
                time.sleep(0.05)
                continue
            arr = np.stack(buf[-self._lock_n :], axis=0)
            if float(np.std(arr, axis=0).max()) > self._lock_std:
                with self._buf_lock:
                    self._handle_buf.clear()
                time.sleep(0.05)
                continue
            xh, yh, zh = float(np.mean(arr[:, 0])), float(np.mean(arr[:, 1])), float(np.mean(arr[:, 2]))
            break

        while not self._phase1_result_q.empty():
            try:
                self._phase1_result_q.get_nowait()
            except queue.Empty:
                break

        if self._reset_topic:
            self._reset_pub.publish(Bool(data=True))
            time.sleep(0.15)

        msg = PoseStamped()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = "Body_Base_link"
        msg.pose.position.x = xh
        msg.pose.position.y = yh
        msg.pose.position.z = zh
        msg.pose.orientation.w = 1.0
        self._handle_goal_pub.publish(msg)
        self.get_logger().info(
            f"阶段一：已发布刀把目标给监控 {self._ext_goal_topic} ({xh:.4f},{yh:.4f},{zh:.4f})"
        )
        ok = self._wait_phase1_result(self._p1_tmo)
        self.get_logger().info(f"阶段一：监控回报完成={ok}")

    def _long_edge_angle_ok(self, obj: ObjectState) -> bool:
        v = obj.principal_axis
        vx, vy, vz = float(v.x), float(v.y), float(v.z)
        n = math.sqrt(vx * vx + vy * vy + vz * vz)
        if n < 1e-6:
            return True
        vx, vy, vz = vx / n, vy / n, vz / n
        cz = abs(vz)
        ang = math.acos(max(-1.0, min(1.0, cz)))
        return ang <= self._ang_tol or (math.pi - ang) <= self._ang_tol

    def _run_phase2(self) -> None:
        self.get_logger().info("阶段二：识别刀盒/豆腐，打包发给监控…")
        self._log_tofu_tcp_goal_params(label="阶段二开始前")
        p2_sam = self._effective_phase2_sam_prompt()
        if not p2_sam:
            self.get_logger().warn(
                "阶段二 SAM 提示词为空（phase2_sam_prompt_before_detect 与 knife_box/tofu 关键词均无法推导）："
                "不会切换 SAM，/objects_with_pose 可能仍只有刀把"
            )
        self._maybe_publish_sam_prompt(p2_sam, label="阶段二")
        if self._phase2_json_pub is None:
            self.get_logger().error("phase2_to_monitor_topic 为空，无法发布阶段二 JSON")
            return

        t_deadline = time.monotonic() + self._p2_obj_tmo
        box_obj: Optional[ObjectState] = None
        while time.monotonic() < t_deadline:
            with self._objects_lock:
                msg = self._last_objects
            if msg is None:
                time.sleep(0.05)
                continue
            box_obj = _pick_object(msg.objects, self._box_kw, self._bmin)
            if box_obj is not None:
                break
            time.sleep(0.05)
        if box_obj is None:
            self.get_logger().error("阶段二：超时未识别刀盒")
            return
        pc = _pose_xyz(box_obj)
        if pc is None:
            self.get_logger().error("阶段二：刀盒无位置")
            return
        cx, cy, cz = float(pc[0]), float(pc[1]), float(pc[2])
        hx, hy, hz = 0.09, 0.10, 0.045
        obs = ObstacleBox()
        obs.header.stamp = self.get_clock().now().to_msg()
        obs.header.frame_id = "Body_Base_link"
        obs.valid = True
        obs.min_x_m = cx - hx
        obs.max_x_m = cx + hx
        obs.min_y_m = cy - hy
        obs.max_y_m = cy + hy
        obs.min_z_m = cz - hz
        obs.max_z_m = cz + hz

        tofu_obj: Optional[ObjectState] = None
        t_deadline = time.monotonic() + self._p2_obj_tmo
        while time.monotonic() < t_deadline:
            with self._objects_lock:
                msg = self._last_objects
            if msg is None:
                time.sleep(0.05)
                continue
            tofu_obj = _pick_object(msg.objects, self._tofu_kw, self._tmin)
            if tofu_obj is not None:
                break
            time.sleep(0.05)
        if tofu_obj is None:
            self.get_logger().error("阶段二：超时未识别豆腐")
            return
        if not self._long_edge_angle_ok(tofu_obj):
            self.get_logger().warn("阶段二：豆腐主轴与基座 Z 夹角超出容差，仍继续")
        pt = _pose_xyz(tofu_obj)
        if pt is None:
            self.get_logger().error("阶段二：豆腐无位置")
            return
        self._sync_tofu_goal_params()
        px, py, pz = float(pt[0]), float(pt[1]), float(pt[2])
        z_min = pz - 0.5 * self._z_span
        tz = z_min - self._z_margin
        ty = py + self._hover_y
        tx = px + self._x_off
        self._log_tofu_tcp_goal_computed(px, py, pz, tx, ty, tz)
        qx, qy, qz, qw = _tcp_orientation_quat_y_parallel_z()

        goal = PoseStamped()
        goal.header.stamp = self.get_clock().now().to_msg()
        goal.header.frame_id = "Body_Base_link"
        goal.pose.position.x = tx
        goal.pose.position.y = ty
        goal.pose.position.z = tz
        goal.pose.orientation.x = qx
        goal.pose.orientation.y = qy
        goal.pose.orientation.z = qz
        goal.pose.orientation.w = qw

        bundle: Dict[str, Any] = {
            "schema": "cut_tofu_phase2_v1",
            "escape_joint5_rad": float(self._esc5_rad),
            "obstacle": _obstacle_to_dict(obs),
            "tofu": _pose_to_dict(goal),
            "tofu_perception": {"x": px, "y": py, "z": pz},
            "tofu_center_y_m": float(py),
        }
        out = String()
        out.data = json.dumps(bundle, separators=(",", ":"))
        self._maybe_save_phase2_json(out.data)
        self._phase2_json_pub.publish(out)
        self.get_logger().info(
            f"阶段二：已发 JSON 给监控 {self._p2_json_topic}（escape={self._esc5_rad:.3f} rad）"
        )


def main(args: Optional[List[str]] = None) -> None:
    rclpy.init(args=args)
    node: Optional[CutTofuObjectRecognitionNode] = None
    try:
        node = CutTofuObjectRecognitionNode()
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        if node is not None:
            node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
