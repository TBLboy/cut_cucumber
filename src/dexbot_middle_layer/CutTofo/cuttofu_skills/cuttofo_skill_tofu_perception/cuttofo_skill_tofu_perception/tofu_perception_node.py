#!/usr/bin/env python3
"""tofu_perception_node — tofu task perception with in-node vision (AABB / constrained_obb).

Subscribes to SAM3 detected_objects + depth + camera_info, runs verified constrained_obb
logic locally, then multi-frame averaging, jump detection, and tofu_geometry for control.

Publishes:
  /cuttofu/perception/objects_with_pose  — for arm control
  /cuttofu/perception/tofu_state         — for visualization

geometric_features layout (32 elements):
  [0:3]   OBB pos
  [3:7]   OBB quat xyzw
  [7:10]  OBB extents
  [10:22] top_corners A/B/C/D (multi-frame averaged)
  [22:25] tcp_target
  [25:28] edge_dir
  [28]    top_y
  [29]    health_state  0 TRACKING, 1 STALE, 2 LOST
  [30]    stable_frames
  [31]    last_update_age
"""

from __future__ import annotations

import os
from collections import deque
import time

import numpy as np
import rclpy
import yaml
from cv_bridge import CvBridge
from geometry_msgs.msg import Pose, Quaternion
from rcl_interfaces.msg import SetParametersResult
from rclpy.callback_groups import MutuallyExclusiveCallbackGroup
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node
from rclpy.qos import (
    DurabilityPolicy,
    HistoryPolicy,
    QoSProfile,
    ReliabilityPolicy,
    qos_profile_sensor_data,
)
from scipy.spatial.transform import Rotation
from sensor_msgs.msg import CameraInfo, Image
from std_msgs.msg import String
from std_srvs.srv import Trigger
import message_filters

from dexbot_interfaces_mid.msg import ObjectState, ObjectStateArray

from cuttofo_skill_common.geometry.tofu_geometry import (
    compute_edge_dir,
    compute_tcp_target_from_corners,
    extract_top_corners,
)
from cuttofo_skill_tofu_perception.constrained_obb import get_pose_from_mask
from cuttofo_skill_tofu_perception.topics import (
    DETECTED_OBJECTS_TOPIC,
    OBJECTS_WITH_POSE_TOPIC,
    TEXT_PROMPT_TOPIC,
    TOFU_STATE_TOPIC,
)

HEALTH_TRACKING = 0
HEALTH_STALE = 1
HEALTH_LOST = 2

_LEFT_MIRROR = np.diag([1.0, -1.0, -1.0])


def _mirror_pos(pos: np.ndarray) -> np.ndarray:
    return _LEFT_MIRROR @ np.asarray(pos, dtype=float)


def _mirror_quat(quat: np.ndarray) -> np.ndarray:
    r_left = Rotation.from_quat(np.asarray(quat, dtype=float)).as_matrix()
    r_right = _LEFT_MIRROR @ r_left
    return Rotation.from_matrix(r_right).as_quat()


def _mirror_corners(corners: np.ndarray) -> np.ndarray:
    return np.asarray(corners, dtype=float) @ _LEFT_MIRROR


def _median_depth_frames(frames: deque) -> np.ndarray:
    """Per-pixel median depth, ignoring invalid zeros (RealSense holes)."""
    stacked = np.stack(list(frames), axis=0).astype(np.float32)
    if stacked.shape[0] == 1:
        return stacked[0]
    positive = np.where(stacked > 0, stacked, np.nan)
    with np.errstate(all="ignore"):
        med = np.nanmedian(positive, axis=0)
    return np.nan_to_num(med, nan=0.0).astype(np.float32)


def _default_calibration_file() -> str:
    """Resolve hand-eye YAML from workspace (works from src, build, and install)."""
    rel = os.path.join(
        "src", "dexbot_middle_layer", "CutTofo", "config", "calibration_result_right.yaml"
    )
    candidates: list[str] = []
    env_root = os.environ.get("DEXBOT_WS_ROOT", "").strip()
    if env_root:
        candidates.append(os.path.join(env_root, rel))

    here = os.path.dirname(os.path.abspath(__file__))
    candidate = here
    for _ in range(18):
        candidates.append(os.path.join(candidate, rel))
        if os.path.basename(candidate) == "CutTofo":
            candidates.append(
                os.path.join(candidate, "config", "calibration_result_right.yaml")
            )
        parent = os.path.dirname(candidate)
        if parent == candidate:
            break
        candidate = parent

    seen: set[str] = set()
    for path in candidates:
        path = os.path.normpath(path)
        if path in seen:
            continue
        seen.add(path)
        if os.path.isfile(path):
            return path
    return ""


class TofuPerceptionNode(Node):
    def __init__(self):
        super().__init__("tofu_perception_node")

        self.declare_parameter("prompt", "ridged_tofu_block")
        self.declare_parameter("burst_duration_sec", 5.0)
        self.declare_parameter("burst_interval_sec", 0.1)
        self.declare_parameter("heartbeat_interval_sec", 5.0)
        self.declare_parameter("class_filter", "ridged_tofu_block")
        self.declare_parameter("arm_side", "right")
        self.declare_parameter("offset_a", -0.02)
        self.declare_parameter("vertical_offset", 0.023)
        self.declare_parameter("output_frame_id", "world")
        self.declare_parameter("buffer_size", 15)
        self.declare_parameter("min_buffer_frames", 3)
        self.declare_parameter("jump_threshold", 0.05)
        self.declare_parameter("valid_timeout", 2.0)
        self.declare_parameter("publish_rate", 10.0)

        self.declare_parameter("corner_mode", "constrained_obb")
        self.declare_parameter("calibration_file", _default_calibration_file())
        self.declare_parameter("depth_scale", 1.0)
        self.declare_parameter("depth_topic", "/camera/camera/aligned_depth_to_color/image_raw")
        self.declare_parameter(
            "camera_info_topic",
            "/camera/camera/aligned_depth_to_color/camera_info",
        )
        self.declare_parameter("detected_objects_topic", DETECTED_OBJECTS_TOPIC)
        self.declare_parameter("depth_sync_mode", "latest")
        self.declare_parameter("sync_queue_size", 60)
        self.declare_parameter("sync_slop_sec", 1.5)
        self.declare_parameter("depth_qos_reliable", False)

        self.declare_parameter("y_filter_percentile", 80.0)
        self.declare_parameter("x_percentile_low", 0.01)
        self.declare_parameter("x_percentile_high", 99.9)
        self.declare_parameter("z_percentile_low", 0.01)
        self.declare_parameter("z_percentile_high", 99.9)
        self.declare_parameter("top_y_percentile", 99.9)

        self.declare_parameter("mask_erode_px", 5)
        self.declare_parameter("obb_margin", 0.005)
        self.declare_parameter("obb_angle_step_deg", 0.5)
        self.declare_parameter("obb_voxel_size", 0.002)
        self.declare_parameter("obb_sor_nb_neighbors", 20)
        self.declare_parameter("obb_sor_std_ratio", 1.0)
        self.declare_parameter("obb_ror_radius", 0.01)
        self.declare_parameter("obb_ror_nb_points", 8)
        self.declare_parameter("obb_dbscan_eps", 0.01)
        self.declare_parameter("obb_dbscan_min_points", 10)
        self.declare_parameter("obb_depth_decimate_factor", 1)
        self.declare_parameter("obb_depth_spatial_filter_d", 5)
        self.declare_parameter("obb_depth_spatial_sigma_color", 20.0)
        self.declare_parameter("obb_depth_spatial_sigma_space", 20.0)
        self.declare_parameter("obb_depth_hole_fill_kernel", 3)
        self.declare_parameter("obb_depth_median_frames", 5)
        self.declare_parameter("obb_bounds_top_keep_ratio", 0.9)
        self.declare_parameter("obb_top_y_percentile", 99.0)
        self.declare_parameter("obb_bounds_u_percentile_low", 0.0)
        self.declare_parameter("obb_bounds_u_percentile_high", 90.0)
        self.declare_parameter("obb_bounds_v_percentile_low", 25.0)
        self.declare_parameter("obb_bounds_v_percentile_high", 100.0)
        self.declare_parameter("enable_fixed_tofu_dims", False)
        self.declare_parameter("fixed_tofu_long_side", 0.0)
        self.declare_parameter("fixed_tofu_short_side", 0.0)

        self._prompt_val = self.get_parameter("prompt").value
        self._class_filter = self.get_parameter("class_filter").value
        self._arm_side = self.get_parameter("arm_side").value
        self._offset_a = float(self.get_parameter("offset_a").value)
        self._vertical_offset = float(self.get_parameter("vertical_offset").value)
        self._output_frame = str(self.get_parameter("output_frame_id").value).strip() or "world"
        self._buffer_size = max(1, int(self.get_parameter("buffer_size").value))
        self._min_buffer_frames = max(1, int(self.get_parameter("min_buffer_frames").value))
        self._jump_threshold = max(0.001, float(self.get_parameter("jump_threshold").value))
        self._valid_timeout = float(self.get_parameter("valid_timeout").value)
        self._publish_rate = float(self.get_parameter("publish_rate").value)
        self._burst_duration = float(self.get_parameter("burst_duration_sec").value)
        self._burst_interval = float(self.get_parameter("burst_interval_sec").value)
        self._heartbeat_interval = float(self.get_parameter("heartbeat_interval_sec").value)

        self._corner_mode = str(self.get_parameter("corner_mode").value)
        self._depth_scale = float(self.get_parameter("depth_scale").value)
        self._depth_topic = str(self.get_parameter("depth_topic").value)
        self._camera_info_topic = str(self.get_parameter("camera_info_topic").value)
        self._detected_topic = str(self.get_parameter("detected_objects_topic").value)
        self._depth_sync_mode = str(self.get_parameter("depth_sync_mode").value).strip().lower()
        self._sync_queue_size = max(1, int(self.get_parameter("sync_queue_size").value))
        self._sync_slop_sec = max(0.01, float(self.get_parameter("sync_slop_sec").value))
        self._depth_qos_reliable = bool(self.get_parameter("depth_qos_reliable").value)

        self._y_filter_percentile = float(self.get_parameter("y_filter_percentile").value)
        self._x_percentile_low = float(self.get_parameter("x_percentile_low").value)
        self._x_percentile_high = float(self.get_parameter("x_percentile_high").value)
        self._z_percentile_low = float(self.get_parameter("z_percentile_low").value)
        self._z_percentile_high = float(self.get_parameter("z_percentile_high").value)
        self._top_y_percentile = float(self.get_parameter("top_y_percentile").value)

        self._mask_erode_px = int(self.get_parameter("mask_erode_px").value)
        self._obb_margin = float(self.get_parameter("obb_margin").value)
        self._obb_angle_step_deg = float(self.get_parameter("obb_angle_step_deg").value)
        self._obb_voxel_size = float(self.get_parameter("obb_voxel_size").value)
        self._obb_sor_nb_neighbors = int(self.get_parameter("obb_sor_nb_neighbors").value)
        self._obb_sor_std_ratio = float(self.get_parameter("obb_sor_std_ratio").value)
        self._obb_ror_radius = float(self.get_parameter("obb_ror_radius").value)
        self._obb_ror_nb_points = int(self.get_parameter("obb_ror_nb_points").value)
        self._obb_dbscan_eps = float(self.get_parameter("obb_dbscan_eps").value)
        self._obb_dbscan_min_points = int(self.get_parameter("obb_dbscan_min_points").value)
        self._obb_depth_decimate_factor = int(self.get_parameter("obb_depth_decimate_factor").value)
        self._obb_depth_spatial_filter_d = int(self.get_parameter("obb_depth_spatial_filter_d").value)
        self._obb_depth_spatial_sigma_color = float(
            self.get_parameter("obb_depth_spatial_sigma_color").value
        )
        self._obb_depth_spatial_sigma_space = float(
            self.get_parameter("obb_depth_spatial_sigma_space").value
        )
        self._obb_depth_hole_fill_kernel = int(
            self.get_parameter("obb_depth_hole_fill_kernel").value
        )
        self._obb_depth_median_frames = max(
            1, int(self.get_parameter("obb_depth_median_frames").value)
        )
        self._obb_bounds_top_keep_ratio = float(
            self.get_parameter("obb_bounds_top_keep_ratio").value
        )
        self._obb_top_y_percentile = float(self.get_parameter("obb_top_y_percentile").value)
        self._obb_bounds_u_percentile_low = float(
            self.get_parameter("obb_bounds_u_percentile_low").value
        )
        self._obb_bounds_u_percentile_high = float(
            self.get_parameter("obb_bounds_u_percentile_high").value
        )
        self._obb_bounds_v_percentile_low = float(
            self.get_parameter("obb_bounds_v_percentile_low").value
        )
        self._obb_bounds_v_percentile_high = float(
            self.get_parameter("obb_bounds_v_percentile_high").value
        )
        self._enable_fixed_tofu_dims = bool(
            self.get_parameter("enable_fixed_tofu_dims").value
        )
        self._fixed_tofu_long_side = float(
            self.get_parameter("fixed_tofu_long_side").value
        )
        self._fixed_tofu_short_side = float(
            self.get_parameter("fixed_tofu_short_side").value
        )

        calib_path = str(self.get_parameter("calibration_file").value).strip()
        if not calib_path:
            calib_path = _default_calibration_file()
        self.T_base_cam = self._load_calibration(calib_path)
        if self.T_base_cam is None:
            raise RuntimeError(f"Failed to load calibration from {calib_path!r}")

        self._bridge = CvBridge()
        self.K: np.ndarray | None = None
        self._latest_depth_msg: Image | None = None
        self._depth_frame_buffer: deque = deque(maxlen=self._obb_depth_median_frames)
        self._use_depth_median = self._corner_mode.strip().lower() in (
            "constrained_obb",
            "obb",
            "yaw_obb",
        ) and self._obb_depth_median_frames > 1

        self._corner_buffer: deque = deque(maxlen=self._buffer_size)
        self._consecutive_discards = 0
        self._process_fail_count = 0
        self._latest_state: ObjectStateArray | None = None
        self._last_update_time = 0.0
        self._last_frame_id = "world"
        self._stable_frames = 0
        self._last_health = HEALTH_LOST

        self.add_on_set_parameters_callback(self._on_set_parameters)
        self.create_service(Trigger, "~/reset_state", self._handle_reset_state)

        cbg = MutuallyExclusiveCallbackGroup()
        self.prompt_pub = self.create_publisher(String, TEXT_PROMPT_TOPIC, 10, callback_group=cbg)
        self.timer = self.create_timer(
            1.0 / self._publish_rate, self._publish_timer, callback_group=cbg
        )
        self.state_pub = self.create_publisher(
            ObjectStateArray, TOFU_STATE_TOPIC, 10, callback_group=cbg
        )
        self.control_pub = self.create_publisher(
            ObjectStateArray, OBJECTS_WITH_POSE_TOPIC, 10, callback_group=cbg
        )

        depth_qos, depth_qos_label = self._make_depth_qos()
        if self._depth_sync_mode == "latest":
            self.create_subscription(
                ObjectStateArray,
                self._detected_topic,
                self._on_detected_with_latest_depth,
                10,
                callback_group=cbg,
            )
            self.create_subscription(
                Image, self._depth_topic, self._depth_cache_callback, depth_qos, callback_group=cbg
            )
            sync_label = "latest_depth"
        else:
            objects_sub = message_filters.Subscriber(
                self, ObjectStateArray, self._detected_topic
            )
            depth_sub = message_filters.Subscriber(
                self, Image, self._depth_topic, depth_qos
            )
            sync = message_filters.ApproximateTimeSynchronizer(
                [objects_sub, depth_sub],
                queue_size=self._sync_queue_size,
                slop=self._sync_slop_sec,
            )
            sync.registerCallback(self._on_synced_objects_depth)
            sync_label = f"approximate(slop={self._sync_slop_sec:.3f}s)"

        self.create_subscription(
            CameraInfo, self._camera_info_topic, self._camera_info_callback, 10, callback_group=cbg
        )

        self.get_logger().info(
            f"tofu_perception ready: corner_mode={self._corner_mode} "
            f"class_filter={self._class_filter} sync={sync_label} depth_qos={depth_qos_label} "
            f"median_frames={self._obb_depth_median_frames if self._use_depth_median else 1}"
        )

        self._burst_start = time.monotonic()
        self._prompt_burst_timer = self.create_timer(
            self._burst_interval, self._prompt_burst_cb, callback_group=cbg
        )
        self._prompt_heartbeat_timer = None

    def _handle_reset_state(self, _request, response):
        self._reset_runtime_state()
        response.success = True
        response.message = "tofu perception runtime buffers reset"
        return response

    def _reset_runtime_state(self) -> None:
        self._corner_buffer = deque(maxlen=self._buffer_size)
        self._depth_frame_buffer = deque(maxlen=self._obb_depth_median_frames)
        self._consecutive_discards = 0
        self._process_fail_count = 0
        self._latest_state = None
        self._last_update_time = 0.0
        self._stable_frames = 0
        self._last_health = HEALTH_LOST
        self.get_logger().info(
            "tofu_perception runtime reset: "
            f"corner_mode={self._corner_mode} buffer={self._buffer_size} "
            f"min_frames={self._min_buffer_frames} median_frames={self._obb_depth_median_frames}"
        )

    def _on_set_parameters(self, params):
        updates = {}
        rebuild_corner_buffer = False
        rebuild_depth_buffer = False
        try:
            for param in params:
                name = param.name
                value = param.value
                if name == "prompt":
                    prompt = str(value)
                    updates["_prompt_val"] = prompt
                    updates["_class_filter"] = prompt
                elif name == "class_filter":
                    updates["_class_filter"] = str(value)
                    updates["_arm_side"] = str(value)
                elif name == "offset_a":
                    updates["_offset_a"] = float(value)
                elif name == "vertical_offset":
                    updates["_vertical_offset"] = float(value)
                elif name == "valid_timeout":
                    updates["_valid_timeout"] = float(value)
                elif name == "buffer_size":
                    updates["_buffer_size"] = max(1, int(value))
                    rebuild_corner_buffer = True
                elif name == "min_buffer_frames":
                    updates["_min_buffer_frames"] = max(1, int(value))
                    rebuild_corner_buffer = True
                elif name == "jump_threshold":
                    updates["_jump_threshold"] = max(0.001, float(value))
                elif name == "corner_mode":
                    updates["_corner_mode"] = str(value)
                elif name == "y_filter_percentile":
                    updates["_y_filter_percentile"] = float(value)
                elif name == "x_percentile_low":
                    updates["_x_percentile_low"] = float(value)
                elif name == "x_percentile_high":
                    updates["_x_percentile_high"] = float(value)
                elif name == "z_percentile_low":
                    updates["_z_percentile_low"] = float(value)
                elif name == "z_percentile_high":
                    updates["_z_percentile_high"] = float(value)
                elif name == "top_y_percentile":
                    updates["_top_y_percentile"] = float(value)
                elif name == "mask_erode_px":
                    updates["_mask_erode_px"] = int(value)
                elif name == "obb_margin":
                    updates["_obb_margin"] = float(value)
                elif name == "obb_angle_step_deg":
                    updates["_obb_angle_step_deg"] = float(value)
                elif name == "obb_voxel_size":
                    updates["_obb_voxel_size"] = float(value)
                elif name == "obb_sor_nb_neighbors":
                    updates["_obb_sor_nb_neighbors"] = int(value)
                elif name == "obb_sor_std_ratio":
                    updates["_obb_sor_std_ratio"] = float(value)
                elif name == "obb_ror_radius":
                    updates["_obb_ror_radius"] = float(value)
                elif name == "obb_ror_nb_points":
                    updates["_obb_ror_nb_points"] = int(value)
                elif name == "obb_dbscan_eps":
                    updates["_obb_dbscan_eps"] = float(value)
                elif name == "obb_dbscan_min_points":
                    updates["_obb_dbscan_min_points"] = int(value)
                elif name == "obb_depth_decimate_factor":
                    updates["_obb_depth_decimate_factor"] = int(value)
                elif name == "obb_depth_spatial_filter_d":
                    updates["_obb_depth_spatial_filter_d"] = int(value)
                elif name == "obb_depth_spatial_sigma_color":
                    updates["_obb_depth_spatial_sigma_color"] = float(value)
                elif name == "obb_depth_spatial_sigma_space":
                    updates["_obb_depth_spatial_sigma_space"] = float(value)
                elif name == "obb_depth_hole_fill_kernel":
                    updates["_obb_depth_hole_fill_kernel"] = int(value)
                elif name == "obb_depth_median_frames":
                    updates["_obb_depth_median_frames"] = max(1, int(value))
                    rebuild_depth_buffer = True
                elif name == "obb_bounds_top_keep_ratio":
                    updates["_obb_bounds_top_keep_ratio"] = float(value)
                elif name == "obb_top_y_percentile":
                    updates["_obb_top_y_percentile"] = float(value)
                elif name == "obb_bounds_u_percentile_low":
                    updates["_obb_bounds_u_percentile_low"] = float(value)
                elif name == "obb_bounds_u_percentile_high":
                    updates["_obb_bounds_u_percentile_high"] = float(value)
                elif name == "obb_bounds_v_percentile_low":
                    updates["_obb_bounds_v_percentile_low"] = float(value)
                elif name == "obb_bounds_v_percentile_high":
                    updates["_obb_bounds_v_percentile_high"] = float(value)
                elif name == "enable_fixed_tofu_dims":
                    updates["_enable_fixed_tofu_dims"] = bool(value)
                elif name == "fixed_tofu_long_side":
                    updates["_fixed_tofu_long_side"] = float(value)
                elif name == "fixed_tofu_short_side":
                    updates["_fixed_tofu_short_side"] = float(value)
                else:
                    return SetParametersResult(
                        successful=False,
                        reason=f"unsupported runtime parameter: {name}",
                    )
        except Exception as exc:
            return SetParametersResult(successful=False, reason=str(exc))

        for attr, value in updates.items():
            setattr(self, attr, value)
        self._use_depth_median = self._corner_mode.strip().lower() in (
            "constrained_obb",
            "obb",
            "yaw_obb",
        ) and self._obb_depth_median_frames > 1
        if rebuild_corner_buffer or rebuild_depth_buffer:
            self._reset_runtime_state()
        self.get_logger().info(
            "tofu_perception runtime params updated: "
            + ", ".join(sorted(param.name for param in params))
        )
        return SetParametersResult(successful=True)

    def _make_depth_qos(self):
        if self._depth_qos_reliable:
            qos = QoSProfile(
                history=HistoryPolicy.KEEP_LAST,
                depth=10,
                reliability=ReliabilityPolicy.RELIABLE,
                durability=DurabilityPolicy.TRANSIENT_LOCAL,
            )
            return qos, "RELIABLE+TRANSIENT_LOCAL"
        return qos_profile_sensor_data, "BEST_EFFORT"

    def _load_calibration(self, filepath: str) -> np.ndarray | None:
        try:
            with open(filepath, "r", encoding="utf-8") as handle:
                calib_data = yaml.safe_load(handle)
            t_base_cam = None
            if "T_base_cam" in calib_data:
                tbc = calib_data["T_base_cam"]
                if isinstance(tbc, dict) and "matrix" in tbc:
                    mat = np.array(tbc["matrix"])
                    if mat.shape == (4, 4):
                        t_base_cam = mat
                elif isinstance(tbc, list):
                    mat = np.array(tbc)
                    if mat.shape == (4, 4):
                        t_base_cam = mat
            if t_base_cam is None and "calibration_result" in calib_data:
                cr = calib_data["calibration_result"]
                if "rotation_matrix" in cr and "translation_vector" in cr:
                    rot_matrix = np.array(cr["rotation_matrix"])
                    trans_vector = np.array(cr["translation_vector"])
                    t_base_cam = np.eye(4)
                    t_base_cam[:3, :3] = rot_matrix
                    t_base_cam[:3, 3] = trans_vector
            if t_base_cam is not None:
                self.get_logger().info(f"Loaded calibration from {filepath}")
                return t_base_cam
            self.get_logger().error(f"Unrecognized calibration format: {filepath}")
        except Exception as exc:
            self.get_logger().error(f"Failed to load calibration {filepath}: {exc}")
        return None

    def _camera_info_callback(self, msg: CameraInfo) -> None:
        self.K = np.array(
            [
                [msg.k[0], msg.k[1], msg.k[2]],
                [msg.k[3], msg.k[4], msg.k[5]],
                [msg.k[6], msg.k[7], msg.k[8]],
            ],
            dtype=float,
        )

    def _depth_cache_callback(self, msg: Image) -> None:
        self._latest_depth_msg = msg

    def _on_detected_with_latest_depth(self, objects_msg: ObjectStateArray) -> None:
        if self._latest_depth_msg is None:
            self.get_logger().warning(
                "detected_objects received but no depth yet",
                throttle_duration_sec=5.0,
            )
            return
        self._process_frame(objects_msg, self._latest_depth_msg)

    def _on_synced_objects_depth(
        self, objects_msg: ObjectStateArray, depth_msg: Image
    ) -> None:
        self._process_frame(objects_msg, depth_msg)

    def _publish_prompt_once(self) -> None:
        self.prompt_pub.publish(String(data=self._prompt_val))

    def _prompt_burst_cb(self) -> None:
        elapsed = time.monotonic() - self._burst_start
        if elapsed < self._burst_duration:
            self._publish_prompt_once()
            return
        self._prompt_burst_timer.cancel()
        self._prompt_burst_timer = None
        if self._heartbeat_interval > 0.0:
            self._prompt_heartbeat_timer = self.create_timer(
                self._heartbeat_interval, self._publish_prompt_once
            )

    def _process_frame(self, objects_msg: ObjectStateArray, depth_msg: Image) -> None:
        if self.K is None:
            self.get_logger().warning("No camera intrinsics yet", throttle_duration_sec=5.0)
            return

        target = None
        for obj in objects_msg.objects:
            if obj.class_id == self._class_filter:
                target = obj
                break
        if target is None:
            return

        try:
            mask = self._bridge.imgmsg_to_cv2(target.mask_image, desired_encoding="mono8")
            mask_binary = ((mask > 127).astype(np.uint8)) * 255
        except Exception as exc:
            self._process_fail_count += 1
            self.get_logger().error(f"Mask conversion failed: {exc}")
            return

        try:
            depth_image = self._bridge.imgmsg_to_cv2(depth_msg, desired_encoding="16UC1")
        except Exception as exc:
            self.get_logger().error(f"Depth conversion failed: {exc}")
            return

        depth_for_pose = depth_image.astype(np.float32)
        if self._use_depth_median:
            self._depth_frame_buffer.append(depth_for_pose.copy())
            if len(self._depth_frame_buffer) >= self._obb_depth_median_frames:
                depth_for_pose = _median_depth_frames(self._depth_frame_buffer)

        try:
            pose_base, top_corners_base, extents_3d, _angle_rad = get_pose_from_mask(
                mask_binary,
                depth_for_pose,
                self.K,
                self.T_base_cam,
                depth_scale=self._depth_scale,
                corner_mode=self._corner_mode,
                y_filter_percentile=self._y_filter_percentile,
                x_percentile_low=self._x_percentile_low,
                x_percentile_high=self._x_percentile_high,
                z_percentile_low=self._z_percentile_low,
                z_percentile_high=self._z_percentile_high,
                top_y_percentile=self._top_y_percentile,
                mask_erode_px=self._mask_erode_px,
                obb_margin=self._obb_margin,
                obb_angle_step_deg=self._obb_angle_step_deg,
                obb_voxel_size=self._obb_voxel_size,
                obb_sor_nb_neighbors=self._obb_sor_nb_neighbors,
                obb_sor_std_ratio=self._obb_sor_std_ratio,
                obb_ror_radius=self._obb_ror_radius,
                obb_ror_nb_points=self._obb_ror_nb_points,
                obb_dbscan_eps=self._obb_dbscan_eps,
                obb_dbscan_min_points=self._obb_dbscan_min_points,
                obb_depth_decimate_factor=self._obb_depth_decimate_factor,
                obb_depth_spatial_filter_d=self._obb_depth_spatial_filter_d,
                obb_depth_spatial_sigma_color=self._obb_depth_spatial_sigma_color,
                obb_depth_spatial_sigma_space=self._obb_depth_spatial_sigma_space,
                obb_depth_hole_fill_kernel=self._obb_depth_hole_fill_kernel,
                obb_bounds_top_keep_ratio=self._obb_bounds_top_keep_ratio,
                obb_top_y_percentile=self._obb_top_y_percentile,
                obb_bounds_u_percentile_low=self._obb_bounds_u_percentile_low,
                obb_bounds_u_percentile_high=self._obb_bounds_u_percentile_high,
                obb_bounds_v_percentile_low=self._obb_bounds_v_percentile_low,
                obb_bounds_v_percentile_high=self._obb_bounds_v_percentile_high,
                enable_fixed_dims=self._enable_fixed_tofu_dims,
                fixed_long_side=self._fixed_tofu_long_side,
                fixed_short_side=self._fixed_tofu_short_side,
            )
        except Exception as exc:
            self._process_fail_count += 1
            self.get_logger().error(f"get_pose_from_mask failed: {exc}")
            return

        if pose_base is None or top_corners_base is None:
            self._process_fail_count += 1
            if self._process_fail_count == 1 or self._process_fail_count % 50 == 0:
                self.get_logger().warn(
                    f"Pose estimation failed (count={self._process_fail_count})"
                )
            return

        pos = np.array(
            [pose_base[0, 3], pose_base[1, 3], pose_base[2, 3]], dtype=float
        )
        quat = Rotation.from_matrix(pose_base[:3, :3]).as_quat()
        extents = np.asarray(extents_3d, dtype=float)

        is_left = self._arm_side == "left"
        if is_left:
            pos_geom = _mirror_pos(pos)
            quat_geom = _mirror_quat(quat)
            top_corners = _mirror_corners(np.asarray(top_corners_base, dtype=float))
        else:
            pos_geom = pos
            quat_geom = quat
            top_corners = np.asarray(top_corners_base, dtype=float)

        top_corners = extract_top_corners(top_corners)

        if len(self._corner_buffer) > 0:
            avg_center = np.mean(np.mean(self._corner_buffer, axis=0), axis=0)
            new_center = np.mean(top_corners, axis=0)
            jump_dist = float(np.linalg.norm(new_center - avg_center))
            if jump_dist > self._jump_threshold:
                self._consecutive_discards += 1
                if self._consecutive_discards >= self._buffer_size:
                    self.get_logger().info(
                        f"Sustained jump ({self._consecutive_discards} discards), reset buffer"
                    )
                    self._corner_buffer.clear()
                    self._consecutive_discards = 0
                else:
                    return
            else:
                self._consecutive_discards = 0

        self._corner_buffer.append(top_corners.copy())
        if len(self._corner_buffer) < self._min_buffer_frames:
            return

        avg_corners = np.mean(self._corner_buffer, axis=0)
        edge_dir = compute_edge_dir(avg_corners)
        tcp_target = compute_tcp_target_from_corners(
            avg_corners, self._offset_a, self._vertical_offset
        )

        if is_left:
            tcp_target_out = _mirror_pos(tcp_target)
            edge_dir_out = _mirror_pos(edge_dir)
            avg_corners_out = _mirror_corners(avg_corners)
        else:
            tcp_target_out = tcp_target
            edge_dir_out = edge_dir
            avg_corners_out = avg_corners

        top_y = float(np.mean(avg_corners_out[:, 1]))
        self._last_update_time = time.time()
        self._last_frame_id = self._output_frame
        self._stable_frames = min(self._stable_frames + 1, self._buffer_size)
        self._process_fail_count = 0

        header = objects_msg.header
        header.frame_id = self._output_frame

        state_arr = ObjectStateArray()
        state_arr.header = header
        s_obj = ObjectState()
        s_obj.id = int(target.id)
        s_obj.class_id = self._class_filter
        s_obj.confidence = float(target.confidence)
        s_obj.pose = Pose()
        s_obj.pose.position.x = float(pos[0])
        s_obj.pose.position.y = float(pos[1])
        s_obj.pose.position.z = float(pos[2])
        s_obj.pose.orientation = Quaternion(
            x=float(quat[0]),
            y=float(quat[1]),
            z=float(quat[2]),
            w=float(quat[3]),
        )
        s_obj.principal_axis.x = float(edge_dir_out[0])
        s_obj.principal_axis.y = float(edge_dir_out[1])
        s_obj.principal_axis.z = float(edge_dir_out[2])
        s_obj.algorithm_version = f"tofu_perception_{self._corner_mode}"

        corners_flat = [float(v) for c in avg_corners_out for v in c]
        s_obj.geometric_features = [
            float(pos[0]), float(pos[1]), float(pos[2]),
            float(quat[0]), float(quat[1]), float(quat[2]), float(quat[3]),
            float(extents[0]), float(extents[1]), float(extents[2]),
        ] + corners_flat + [
            float(tcp_target_out[0]), float(tcp_target_out[1]), float(tcp_target_out[2]),
            float(edge_dir_out[0]), float(edge_dir_out[1]), float(edge_dir_out[2]),
            float(top_y), float(HEALTH_TRACKING), float(self._stable_frames), 0.0,
        ]
        state_arr.objects = [s_obj]
        self._latest_state = state_arr

    def _publish_timer(self) -> None:
        now = time.time()
        if self._latest_state is None:
            self._publish_lost("waiting_for_first_detection")
            return

        elapsed = now - self._last_update_time
        if elapsed < self._valid_timeout:
            out = _copy_obj_array(self._latest_state)
            _stamp_and_set_health(out, HEALTH_TRACKING, elapsed, self._stable_frames)
            self._pub_dual(out)
            self._last_health = HEALTH_TRACKING
        elif elapsed < self._valid_timeout * 2.0:
            out = _copy_obj_array(self._latest_state)
            _stamp_and_set_health(out, HEALTH_STALE, elapsed, self._stable_frames)
            self._pub_dual(out)
            self._last_health = HEALTH_STALE
        else:
            self._stable_frames = 0
            self._publish_lost("timeout")
            if self._last_health != HEALTH_LOST:
                self.get_logger().warn(f"tofu perception lost ({elapsed:.1f}s)")
            self._last_health = HEALTH_LOST

    def _publish_lost(self, reason: str) -> None:
        empty = ObjectStateArray()
        empty.header.frame_id = self._last_frame_id
        empty.header.stamp = self.get_clock().now().to_msg()
        obj = ObjectState()
        obj.class_id = self._class_filter
        empty.objects = [obj]
        self.state_pub.publish(empty)
        self._last_health = HEALTH_LOST

    def _pub_dual(self, state_arr: ObjectStateArray) -> None:
        self.control_pub.publish(state_arr)
        self.state_pub.publish(state_arr)


def _stamp_and_set_health(
    state_arr: ObjectStateArray, health: int, age: float, stable_frames: int
) -> None:
    state_arr.header.stamp = rclpy.clock.Clock().now().to_msg()
    if not state_arr.objects:
        return
    obj = state_arr.objects[0]
    if len(obj.geometric_features) >= 32:
        obj.geometric_features[29] = float(health)
        obj.geometric_features[30] = float(stable_frames if health != HEALTH_LOST else 0)
        obj.geometric_features[31] = float(age)


def _copy_obj_array(src: ObjectStateArray) -> ObjectStateArray:
    dst = ObjectStateArray()
    dst.header = src.header
    dst.objects = src.objects
    return dst


def main(args=None):
    rclpy.init(args=args, signal_handler_options=rclpy.SignalHandlerOptions.NO)
    node = None
    executor = None
    try:
        node = TofuPerceptionNode()
        executor = MultiThreadedExecutor()
        executor.add_node(node)
        executor.spin()
    except KeyboardInterrupt:
        pass
    finally:
        if rclpy.ok():
            rclpy.shutdown()
        if executor is not None:
            executor.shutdown()
        if node is not None:
            node.destroy_node()


if __name__ == "__main__":
    main()
