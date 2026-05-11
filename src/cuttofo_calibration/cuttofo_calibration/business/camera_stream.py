import time

import numpy as np
from cv_bridge import CvBridge
from rclpy.node import Node
from sensor_msgs.msg import Image


class CameraStream:
    def __init__(self, node: Node, topic: str = "/camera/color/image_raw"):
        self._bridge = CvBridge()
        self._latest_frame: np.ndarray | None = None
        self._frame_count = 0
        self._last_fps_time = time.time()
        self._fps = 0.0
        self._sub = node.create_subscription(Image, topic, self._on_image, 10)

    def _on_image(self, msg: Image):
        self._latest_frame = self._bridge.imgmsg_to_cv2(msg, "bgr8")
        self._frame_count += 1
        now = time.time()
        elapsed = now - self._last_fps_time
        if elapsed >= 1.0:
            self._fps = self._frame_count / elapsed
            self._frame_count = 0
            self._last_fps_time = now

    def get_latest_frame(self) -> np.ndarray | None:
        return self._latest_frame

    @property
    def fps(self) -> float:
        return self._fps

    @property
    def resolution(self) -> tuple[int, int] | None:
        if self._latest_frame is not None:
            h, w = self._latest_frame.shape[:2]
            return (w, h)
        return None