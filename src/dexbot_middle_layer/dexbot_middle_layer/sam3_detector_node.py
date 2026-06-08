#!/usr/bin/env python3
"""
SAM3 Detector Node - Image Segmentation Service
================================================

ROS2 node wrapping SAM3Detector for image segmentation.

Subscribes:
    Color image topic depends on camera_backend (Orbbec vs Intel RealSense), see Parameters.

Services:
    /sam3/segment_text (std_srvs/Trigger): Segment with text prompt
    /sam3/segment_box (std_srvs/Trigger): Segment with bounding box

Publishes:
    /sam3/segmentation_result (sensor_msgs/Image): Segmentation mask visualization
    /detected_objects (dexbot_interfaces_mid/ObjectStateArray): Detected objects with masks

Parameters:
    model_path (str): Path to SAM3 model, default "/home/tbl/Project/models/sam3"
    detection_threshold (float): Detection confidence threshold, default 0.5
    text_prompt (str): Default text prompt for detection, default 'strawberry'
    publish_visualization (bool): Whether to publish visualization, default True
    camera_backend (str): auto | orbbec | realsense — which color topic SAM3 subscribes to.
    color_image_topic (str): If non-empty, overrides camera_backend (full topic name).
    camera_detect_poll_sec (float): When camera_backend=auto, poll interval for publisher detection.
    camera_detect_timeout_sec (float): When camera_backend=auto, seconds before fallback.
    multi_segment_prompts (str): If non-empty, comma- or semicolon-separated English prompts;
        runs SAM3 once per prompt and merges into one /detected_objects (class_id = that prompt).
        If empty, uses text_prompt only (backward compatible).

Author: Dexbot Team
Date: 2026-02
"""

import os
import threading
import time
import numpy as np
import cv2
import rclpy
from rclpy.node import Node
from rclpy.qos import DurabilityPolicy, HistoryPolicy, QoSProfile, ReliabilityPolicy, qos_profile_sensor_data
from sensor_msgs.msg import Image
from std_msgs.msg import String
from cv_bridge import CvBridge

# Import dexbot interfaces
from dexbot_interfaces_mid.msg import ObjectState, ObjectStateArray

# Import SAM3Detector from local utils
from .vision.pipeline.sam3_detector import SAM3Detector

# Orbbec: dexbot_bottom_layer camera_node. RealSense: realsense2_camera default namespace.
ORBBEC_COLOR_IMAGE_TOPIC = "/camera/color/image_raw"
REALSENSE_COLOR_IMAGE_TOPIC = "/camera/camera/color/image_raw"


def _default_sam3_model_path() -> str:
    env_path = os.environ.get("DEXBOT_SAM3_MODEL_PATH", "").strip()
    if env_path:
        return env_path
    return os.path.expanduser("~/Project/models/sam3")


class SAM3DetectorNode(Node):
    """
    ROS2 node for SAM3-based image segmentation.

    Wraps the existing SAM3Detector class and provides segmentation
    services for object detection in RGB images.
    """

    def __init__(self):
        super().__init__("sam3_detector_node")

        # Declare parameters
        self.declare_parameter("model_path", _default_sam3_model_path())
        # 与旧版 launch（image_topic）兼容；非空时等同 color_image_topic
        self.declare_parameter("image_topic", "")
        self.declare_parameter("detection_threshold", 0.5)
        self.declare_parameter("text_prompt", "strawberry")
        self.declare_parameter("publish_visualization", True)
        self.declare_parameter("auto_detect", False)
        self.declare_parameter("detection_rate", 10.0)
        self.declare_parameter("only_max_mask", False)
        self.declare_parameter("warmup_on_start", True)
        self.declare_parameter("warmup_width", 640)
        self.declare_parameter("warmup_height", 360)
        self.declare_parameter("camera_backend", "auto")
        self.declare_parameter("color_image_topic", "")
        self.declare_parameter("camera_detect_poll_sec", 0.3)
        self.declare_parameter("camera_detect_timeout_sec", 15.0)
        self.declare_parameter("multi_segment_prompts", "")

        # Get parameters
        model_path = self.get_parameter("model_path").value
        self.threshold = self.get_parameter("detection_threshold").value
        self.text_prompt = self.get_parameter("text_prompt").value
        self.multi_segment_prompts_raw = str(
            self.get_parameter("multi_segment_prompts").value or ""
        ).strip()
        self._detection_prompts = self._parse_prompt_list(
            self.multi_segment_prompts_raw, str(self.text_prompt).strip()
        )
        self.get_logger().info(
            f'SAM3 检测提示词序列 ({len(self._detection_prompts)} 条): {self._detection_prompts}'
        )
        self.publish_viz = self.get_parameter("publish_visualization").value
        auto_detect = self.get_parameter("auto_detect").value
        detection_rate = self.get_parameter("detection_rate").value
        self.only_max_mask = self.get_parameter("only_max_mask").value
        self.warmup_on_start = bool(self.get_parameter("warmup_on_start").value)
        self.warmup_width = int(self.get_parameter("warmup_width").value)
        self.warmup_height = int(self.get_parameter("warmup_height").value)

        self.get_logger().info(f"Initializing SAM3 detector with model: {model_path}")

        # Initialize SAM3 detector
        try:
            self.detector = SAM3Detector(model_path=model_path)
            if not getattr(self.detector, "is_initialized", False):
                raise RuntimeError(
                    getattr(
                        self.detector,
                        "init_error",
                        None,
                    ) or "SAM3 模型未成功加载，请检查 model_path 与模型格式。"
                )
            self.get_logger().info("SAM3 detector initialized successfully")
        except Exception as e:
            self.get_logger().error(f"Failed to initialize SAM3 detector: {e}")
            raise

        # Initialize CV bridge
        self.bridge = CvBridge()

        # Warm-up once to reduce first online detection latency.
        self._run_startup_warmup()

        # Store latest image
        self.latest_image = None
        self.latest_image_stamp = None
        self._image_lock = threading.Lock()

        self._image_sub = None
        self._color_image_topic = ""
        self._camera_resolve_timer = None
        self._camera_resolve_deadline = None

        self._setup_color_image_subscription()

        self.prompt_sub = self.create_subscription(
            String, "/sam3/text_prompt", self.prompt_callback, 10
        )

        # Create publishers
        self.objects_pub = self.create_publisher(
            ObjectStateArray, "/detected_objects", 10
        )

        if self.publish_viz:
            self.viz_pub = self.create_publisher(Image, "/sam3/segmentation_result", 10)

        # Auto detection timer
        if auto_detect:
            timer_period = 1.0 / detection_rate
            self.detection_timer = self.create_timer(
                timer_period, self.auto_detect_callback
            )
            self.get_logger().info(f"Auto detection enabled at {detection_rate} Hz")

        self.detection_count = 0
        self.no_detection_count = 0
        self.get_logger().info("SAM3 detector node initialized successfully")

    @staticmethod
    def _parse_prompt_list(multi_raw: str, fallback_single: str) -> list:
        """Split multi_segment_prompts; if empty use one-element list from text_prompt."""
        s = (multi_raw or "").strip()
        if s:
            if ";" in s or "|" in s:
                parts = s.replace("|", ";").split(";")
                out = [p.strip() for p in parts if p.strip()]
            else:
                out = [p.strip() for p in s.split(",") if p.strip()]
            if out:
                return out
        one = (fallback_single or "").strip() or "object"
        return [one]

    def _topic_num_publishers(self, topic: str) -> int:
        if not topic.startswith("/"):
            topic = "/" + topic
        try:
            return int(self.count_publishers(topic))
        except AttributeError:
            try:
                infos = self.get_publishers_info_by_topic(topic)
                return len(infos) if infos is not None else 0
            except AttributeError:
                self.get_logger().warn(
                    "无法查询话题发布者数量，请在参数中显式设置 camera_backend 或 color_image_topic。"
                )
                return 0

    def _pick_color_topic_auto(self):
        n_orbbec = self._topic_num_publishers(ORBBEC_COLOR_IMAGE_TOPIC)
        n_realsense = self._topic_num_publishers(REALSENSE_COLOR_IMAGE_TOPIC)
        if n_orbbec > 0 and n_realsense > 0:
            self.get_logger().warn(
                "检测到 Orbbec 与 RealSense 彩色话题同时有发布者；默认使用 Orbbec "
                f"({ORBBEC_COLOR_IMAGE_TOPIC})。若需 RealSense，请设置 camera_backend:=realsense。"
            )
            return ORBBEC_COLOR_IMAGE_TOPIC
        if n_orbbec > 0:
            self.get_logger().info(
                f"自动选择 Orbbec 彩色话题: {ORBBEC_COLOR_IMAGE_TOPIC}（发布者 {n_orbbec}）"
            )
            return ORBBEC_COLOR_IMAGE_TOPIC
        if n_realsense > 0:
            self.get_logger().info(
                f"自动选择 RealSense 彩色话题: {REALSENSE_COLOR_IMAGE_TOPIC}（发布者 {n_realsense}）"
            )
            return REALSENSE_COLOR_IMAGE_TOPIC
        return None

    def _setup_color_subscription(self, topic: str, *, source: str):
        if self._image_sub is not None:
            return
        self._color_image_topic = topic
        self.get_logger().info(f"SAM3 订阅彩色图像: {topic}（{source}）")
        print(f"[SAM3] Subscribed to {topic} ({source})", flush=True)
        # RealSense RGB 流使用 RELIABLE QoS，必须匹配
        _image_qos = QoSProfile(
            reliability=ReliabilityPolicy.RELIABLE,
            durability=DurabilityPolicy.VOLATILE,
            history=HistoryPolicy.KEEP_LAST,
            depth=5,
        )
        self._image_sub = self.create_subscription(
            Image,
            topic,
            self.image_callback,
            _image_qos,
        )

    def _on_resolve_camera_color_topic(self):
        if self._image_sub is not None:
            if self._camera_resolve_timer is not None:
                self._camera_resolve_timer.cancel()
                self._camera_resolve_timer = None
            return
        topic = self._pick_color_topic_auto()
        if topic is not None:
            self._setup_color_subscription(topic, source="camera_backend=auto")
            if self._camera_resolve_timer is not None:
                self._camera_resolve_timer.cancel()
                self._camera_resolve_timer = None
            return
        if time.monotonic() >= self._camera_resolve_deadline:
            self.get_logger().error(
                "camera_backend=auto：在超时时间内未检测到 Orbbec 或 RealSense 彩色话题发布者；"
                f"回退订阅 Orbbec 默认 {ORBBEC_COLOR_IMAGE_TOPIC}（可能无图像）。"
                "请确认相机节点已启动，或设置 camera_backend / color_image_topic。"
            )
            self._setup_color_subscription(
                ORBBEC_COLOR_IMAGE_TOPIC, source="auto-timeout-fallback-orbbec"
            )
            if self._camera_resolve_timer is not None:
                self._camera_resolve_timer.cancel()
                self._camera_resolve_timer = None

    def _setup_color_image_subscription(self):
        legacy = str(self.get_parameter("image_topic").value or "").strip()
        override = (self.get_parameter("color_image_topic").value or "").strip()
        if not override and legacy:
            override = legacy
        if override:
            self._setup_color_subscription(override, source="参数 color_image_topic")
            return

        backend = (self.get_parameter("camera_backend").value or "auto").strip().lower()
        if backend not in ("auto", "orbbec", "realsense"):
            self.get_logger().warn(
                f"未知 camera_backend={backend!r}，按 auto 处理。"
            )
            backend = "auto"

        if backend == "orbbec":
            self._setup_color_subscription(
                ORBBEC_COLOR_IMAGE_TOPIC, source="camera_backend=orbbec"
            )
            return
        if backend == "realsense":
            self._setup_color_subscription(
                REALSENSE_COLOR_IMAGE_TOPIC, source="camera_backend=realsense"
            )
            return

        poll = max(0.05, float(self.get_parameter("camera_detect_poll_sec").value))
        timeout = max(poll, float(self.get_parameter("camera_detect_timeout_sec").value))
        self._camera_resolve_deadline = time.monotonic() + timeout
        self._camera_resolve_timer = self.create_timer(poll, self._on_resolve_camera_color_topic)
        self.get_logger().info(
            f"camera_backend=auto：每 {poll:.2f}s 检测发布者，最长 {timeout:.1f}s "
            f"（Orbbec: {ORBBEC_COLOR_IMAGE_TOPIC}，RealSense: {REALSENSE_COLOR_IMAGE_TOPIC}）"
        )

    def _run_startup_warmup(self):
        if not self.warmup_on_start:
            return
        w = max(64, self.warmup_width)
        h = max(64, self.warmup_height)
        warmup_img = np.zeros((h, w, 3), dtype=np.uint8)
        t0 = time.time()
        try:
            self.detector.segment_with_text(
                warmup_img,
                self._detection_prompts[0],
                threshold=self.threshold,
                only_max_mask=True,
            )
            elapsed_ms = (time.time() - t0) * 1000.0
            self.get_logger().info(
                f"SAM3 warm-up done: {w}x{h}, {elapsed_ms:.1f} ms"
            )
        except Exception as exc:
            self.get_logger().warn(f"SAM3 warm-up skipped due to error: {exc}")

    def image_callback(self, msg):
        """Store latest image for processing."""
        self._img_cb_count = getattr(self, '_img_cb_count', 0) + 1
        if self._img_cb_count <= 3 or self._img_cb_count % 100 == 0:
            self.get_logger().info(
                f"image_callback fired (#{self._img_cb_count}), "
                f"encoding={msg.encoding}, size={msg.width}x{msg.height}"
            )
        if self._image_lock.acquire(blocking=False):
            try:
                self.latest_image = self.bridge.imgmsg_to_cv2(
                    msg, desired_encoding="bgr8"
                )
                self.latest_image_stamp = msg.header.stamp
            except Exception as e:
                self.get_logger().error(f"Failed to convert image: {e}")
            finally:
                self._image_lock.release()

    def prompt_callback(self, msg):
        """Update detection prompts dynamically (one string or comma/semicolon-separated list)."""
        raw = (msg.data or "").strip()
        if not raw:
            return
        self.text_prompt = raw
        self._detection_prompts = self._parse_prompt_list(raw, raw)
        self.get_logger().info(f"Updated detection prompts to: {self._detection_prompts}")
        with self._image_lock:
            if self.latest_image is None:
                self.get_logger().warn(
                    "text_prompt 已更新，尚无彩色图；等待 auto_detect 下一帧"
                )
                return
            image = self.latest_image.copy()
            stamp = self.latest_image_stamp
        self.perform_detection(image, stamp)

    def auto_detect_callback(self):
        """Automatic detection timer callback."""
        self._timer_count = getattr(self, '_timer_count', 0) + 1
        if self._timer_count <= 3 or self._timer_count % 50 == 0:
            has_img = self.latest_image is not None
            size = f"{self.latest_image.shape}" if has_img else "None"
            self.get_logger().info(
                f"auto_detect tick #{self._timer_count}, latest_image={size}"
            )
        with self._image_lock:
            if self.latest_image is None:
                return
            image = self.latest_image.copy()
            stamp = self.latest_image_stamp
        self.perform_detection(image, stamp)

    def perform_detection(self, image, stamp, prompts=None):
        """
        Perform object detection and publish results.

        Args:
            image (np.ndarray): Input image in BGR format (already a copy, safe to use directly)
            stamp: ROS2 timestamp corresponding to the image
            prompts (list[str] | None): If None, uses self._detection_prompts (each prompt = one SAM3 pass).
        """
        try:
            image_copy = image
            stamp_copy = stamp
            use_prompts = prompts if prompts is not None else self._detection_prompts
            if not use_prompts:
                use_prompts = ["object"]

            viz_colors = (
                (0, 255, 0),
                (0, 165, 255),
                (255, 0, 255),
                (255, 255, 0),
                (0, 255, 255),
            )

            objects_msg = ObjectStateArray()
            objects_msg.header.stamp = stamp_copy if stamp_copy else self.get_clock().now().to_msg()
            objects_msg.header.frame_id = "camera_color_optical_frame"

            viz_image = image_copy.copy() if self.publish_viz else None

            oid = 0
            total_masks = 0

            for pi, text_prompt in enumerate(use_prompts):
                masks, labels, boxes, scores = self.detector.segment_with_text(
                    image_copy,
                    text_prompt,
                    threshold=self.threshold,
                    only_max_mask=self.only_max_mask,
                )
                if not masks:
                    continue

                color = viz_colors[pi % len(viz_colors)]

                for mask, _lbl, box, score in zip(masks, labels, boxes, scores):
                    obj_state = ObjectState()
                    obj_state.header = objects_msg.header
                    obj_state.id = oid
                    oid += 1
                    total_masks += 1
                    # 与下游关键词匹配：用英文提示词作 class_id（如 wooden table → table）
                    obj_state.class_id = text_prompt
                    obj_state.confidence = float(score)

                    mask_binary = (mask > 0.5).astype(np.uint8) * 255
                    mask_msg = self.bridge.cv2_to_imgmsg(mask_binary, encoding="mono8")
                    mask_msg.header = objects_msg.header
                    obj_state.mask_image = mask_msg

                    mask_area_px = float(np.count_nonzero(mask_binary))
                    obj_state.geometric_features = [
                        float(box[0]),
                        float(box[1]),
                        float(box[2] - box[0]),
                        float(box[3] - box[1]),
                        mask_area_px,
                    ]
                    objects_msg.objects.append(obj_state)

                    if self.publish_viz and viz_image is not None:
                        color_mask = np.zeros_like(viz_image)
                        color_mask[mask > 0.5] = color
                        viz_image = cv2.addWeighted(viz_image, 0.7, color_mask, 0.3, 0)
                        x1, y1, x2, y2 = [int(v) for v in box]
                        cv2.rectangle(viz_image, (x1, y1), (x2, y2), color, 2)
                        label_text = f"{text_prompt[:32]}: {score:.2f}"
                        cv2.putText(
                            viz_image,
                            label_text,
                            (x1, max(y1 - 10, 0)),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.5,
                            color,
                            2,
                        )

            if total_masks == 0:
                self.no_detection_count += 1
                if self.no_detection_count <= 3 or self.no_detection_count % 20 == 0:
                    self.get_logger().info(
                        f"No objects detected (count={self.no_detection_count}, "
                        f"prompts={use_prompts}, threshold={self.threshold:.2f})"
                    )
                return

            self.no_detection_count = 0
            self.objects_pub.publish(objects_msg)

            if self.publish_viz and viz_image is not None:
                viz_msg = self.bridge.cv2_to_imgmsg(viz_image, encoding="bgr8")
                viz_msg.header = objects_msg.header
                self.viz_pub.publish(viz_msg)

            self.detection_count += 1
            if self.detection_count <= 3 or self.detection_count % 20 == 0:
                self.get_logger().info(
                    f"Detection #{self.detection_count}: {total_masks} object(s) "
                    f"across {len(use_prompts)} prompt(s)"
                )

        except Exception as e:
            self.get_logger().error(f"Error during detection: {e}")


def main(args=None):
    rclpy.init(args=args)
    node = None
    try:
        node = SAM3DetectorNode()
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
