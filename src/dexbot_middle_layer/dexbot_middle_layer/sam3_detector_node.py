#!/usr/bin/env python3
"""
SAM3 Detector Node - Image Segmentation Service
================================================

ROS2 node wrapping SAM3Detector for image segmentation.

Subscribes:
    /camera/color/image_raw (sensor_msgs/Image): Input RGB images

Services:
    /sam3/segment_text (std_srvs/Trigger): Segment with text prompt
    /sam3/segment_box (std_srvs/Trigger): Segment with bounding box

Publishes:
    /sam3/segmentation_result (sensor_msgs/Image): Segmentation mask visualization
    /detected_objects (dexbot_interfaces_mid/ObjectStateArray): Detected objects with masks

Parameters:
    model_path (str): Path to SAM3 model, default "/home/kim/models/sam3"
    detection_threshold (float): Detection confidence threshold, default 0.5
    text_prompt (str): Default text prompt for detection, default 'strawberry'
    publish_visualization (bool): Whether to publish visualization, default True

Author: Dexbot Team
Date: 2026-02
"""

import threading
import time
import numpy as np
import cv2
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from std_msgs.msg import String
from cv_bridge import CvBridge

# Import dexbot interfaces
from dexbot_interfaces_mid.msg import ObjectState, ObjectStateArray

# Import SAM3Detector from local utils
from .vision.pipeline.sam3_detector import SAM3Detector


class SAM3DetectorNode(Node):
    """
    ROS2 node for SAM3-based image segmentation.

    Wraps the existing SAM3Detector class and provides segmentation
    services for object detection in RGB images.
    """

    def __init__(self):
        super().__init__("sam3_detector_node")

        # Declare parameters
        self.declare_parameter("image_topic", "/camera/color/image_raw")
        self.declare_parameter("model_path", "/home/tbl/Project/models/sam3")
        self.declare_parameter("detection_threshold", 0.5)
        self.declare_parameter("text_prompt", "strawberry")
        self.declare_parameter("publish_visualization", True)
        self.declare_parameter("auto_detect", False)
        self.declare_parameter("detection_rate", 10.0)
        self.declare_parameter("only_max_mask", False)
        self.declare_parameter("warmup_on_start", True)
        self.declare_parameter("warmup_width", 640)
        self.declare_parameter("warmup_height", 360)

        # Get parameters
        model_path = self.get_parameter("model_path").value
        self.threshold = self.get_parameter("detection_threshold").value
        self.text_prompt = self.get_parameter("text_prompt").value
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

        # Create subscribers
        image_topic = str(self.get_parameter("image_topic").value)
        self.image_sub = self.create_subscription(
            Image, image_topic, self.image_callback, 10
        )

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
                self.text_prompt,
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
        """Update text prompt dynamically."""
        self.text_prompt = msg.data
        self.get_logger().info(f"Updated text prompt to: {self.text_prompt}")

    def auto_detect_callback(self):
        """Automatic detection timer callback."""
        with self._image_lock:
            if self.latest_image is None:
                return
            image = self.latest_image.copy()
            stamp = self.latest_image_stamp
            prompt = self.text_prompt
        self.perform_detection(image, stamp, prompt)

    def perform_detection(self, image, stamp, text_prompt):
        """
        Perform object detection and publish results.

        Args:
            image (np.ndarray): Input image in BGR format (already a copy, safe to use directly)
            stamp: ROS2 timestamp corresponding to the image
            text_prompt (str): Text prompt for detection
        """
        try:
            image_copy = image
            stamp_copy = stamp

            # 推理在锁外进行
            masks, labels, boxes, scores = self.detector.segment_with_text(
                image_copy, text_prompt, threshold=self.threshold,
                only_max_mask=self.only_max_mask,
            )

            if not masks:
                self.no_detection_count += 1
                if self.no_detection_count <= 3 or self.no_detection_count % 20 == 0:
                    self.get_logger().debug(
                        f'No objects detected (count={self.no_detection_count}, '
                        f'prompt="{text_prompt}", threshold={self.threshold:.2f})'
                    )
                return

            self.no_detection_count = 0

            # Create ObjectStateArray message
            objects_msg = ObjectStateArray()
            objects_msg.header.stamp = stamp_copy if stamp_copy else self.get_clock().now().to_msg()
            objects_msg.header.frame_id = "camera_color_optical_frame"

            # Create visualization image
            if self.publish_viz:
                viz_image = image_copy.copy()

            for i, (mask, label, box, score) in enumerate(
                zip(masks, labels, boxes, scores)
            ):
                # Create ObjectState message
                obj_state = ObjectState()
                obj_state.header = objects_msg.header
                obj_state.id = i
                obj_state.class_id = label
                obj_state.confidence = float(score)

                # Convert mask to binary and encode as image message
                mask_binary = (mask > 0.5).astype(np.uint8) * 255
                mask_msg = self.bridge.cv2_to_imgmsg(mask_binary, encoding="mono8")
                mask_msg.header = objects_msg.header
                obj_state.mask_image = mask_msg

                mask_area_px = float(np.count_nonzero(mask_binary))

                # 将 2D 几何信息存入 geometric_features
                # [x, y, width, height, mask_area_px]
                obj_state.geometric_features = [
                    float(box[0]), float(box[1]),
                    float(box[2] - box[0]), float(box[3] - box[1]),
                    mask_area_px,
                ]

                objects_msg.objects.append(obj_state)

                # Draw on visualization
                if self.publish_viz:
                    # Draw mask overlay
                    color_mask = np.zeros_like(viz_image)
                    color = (0, 255, 0)  # Green
                    color_mask[mask > 0.5] = color
                    viz_image = cv2.addWeighted(viz_image, 0.7, color_mask, 0.3, 0)

                    # Draw bounding box
                    x1, y1, x2, y2 = [int(v) for v in box]
                    cv2.rectangle(viz_image, (x1, y1), (x2, y2), color, 2)

                    # Draw label
                    label_text = f"{label}: {score:.2f}"
                    cv2.putText(
                        viz_image,
                        label_text,
                        (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.5,
                        color,
                        2,
                    )

            # Publish results
            self.objects_pub.publish(objects_msg)

            if self.publish_viz:
                viz_msg = self.bridge.cv2_to_imgmsg(viz_image, encoding="bgr8")
                viz_msg.header = objects_msg.header
                self.viz_pub.publish(viz_msg)

            self.detection_count += 1
            if self.detection_count <= 3 or self.detection_count % 20 == 0:
                self.get_logger().debug(
                    f"Detection #{self.detection_count}: Found {len(masks)} objects "
                    f'for prompt "{text_prompt}"'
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
