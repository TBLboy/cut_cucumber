import numpy as np
from cv_bridge import CvBridge
from geometry_msgs.msg import PoseStamped
from rclpy.node import Node
from sensor_msgs.msg import Image


class ArucoMonitor:
    def __init__(
        self,
        node: Node,
        pose_topic: str = "/aruco/pose",
        debug_topic: str = "/aruco/debug_image",
        stability_window: int = 10,
        stability_threshold: float = 0.005,
    ):
        self._bridge = CvBridge()
        self._latest_pose: PoseStamped | None = None
        self._latest_debug: np.ndarray | None = None
        self._pose_window: list[np.ndarray] = []
        self._stability_window = stability_window
        self._stability_threshold = stability_threshold

        self._sub_pose = node.create_subscription(
            PoseStamped, pose_topic, self._on_pose, 10
        )
        self._sub_debug = node.create_subscription(
            Image, debug_topic, self._on_debug, 10
        )

    def _on_pose(self, msg: PoseStamped):
        self._latest_pose = msg
        pos = np.array([
            msg.pose.position.x,
            msg.pose.position.y,
            msg.pose.position.z,
        ])
        self._pose_window.append(pos)
        if len(self._pose_window) > self._stability_window:
            self._pose_window.pop(0)

    def _on_debug(self, msg: Image):
        self._latest_debug = self._bridge.imgmsg_to_cv2(msg, "bgr8")

    def get_latest_pose(self) -> PoseStamped | None:
        return self._latest_pose

    def get_latest_debug_image(self) -> np.ndarray | None:
        return self._latest_debug

    @property
    def is_stable(self) -> bool:
        window = list(self._pose_window)
        if len(window) < self._stability_window:
            return False
        arr = np.array(window)
        std = float(np.mean(np.std(arr, axis=0)))
        return std < self._stability_threshold