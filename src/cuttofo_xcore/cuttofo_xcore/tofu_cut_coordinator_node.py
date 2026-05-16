from __future__ import annotations

import logging

import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from std_msgs.msg import Bool

from cuttofo_lbot_interfaces.action import MoveToPreparePose

logger = logging.getLogger(__name__)

IDLE = "IDLE"
WAITING_KNIFE = "WAITING_KNIFE"
MOVING_TO_PREPARE = "MOVING_TO_PREPARE"
PREPARE_DONE = "PREPARE_DONE"
CUTTING = "CUTTING"
ERROR = "ERROR"


class TofuCutCoordinatorNode(Node):
    def __init__(self):
        super().__init__("tofu_cut_coordinator_node")

        self.declare_parameter("plane_angle_deg", 40.0)
        self.declare_parameter("edge_align", False)
        self.declare_parameter("offset_a", 0.03)
        self.declare_parameter("vertical_offset", 0.03)
        self.declare_parameter("knife_grabbed_timeout", 300.0)

        self._state = IDLE
        self._knife_grabbed = False
        self._tofu_rotated = False

        self._action_client = ActionClient(
            self, MoveToPreparePose, "/move_to_prepare_pose"
        )

        self._sub_knife = self.create_subscription(
            Bool, "/knife_grabbed", self._on_knife_grabbed, 10
        )
        self._sub_rotated = self.create_subscription(
            Bool, "/tofu_rotated", self._on_tofu_rotated, 10
        )
        self._pub_cutting_start = self.create_publisher(
            Bool, "/cutting_start", 10
        )

    def _on_knife_grabbed(self, msg: Bool):
        if msg.data and not self._knife_grabbed:
            self._knife_grabbed = True
            self.get_logger().info("Knife grabbed signal received")
            if self._state == WAITING_KNIFE:
                self._send_prepare_goal()

    def _on_tofu_rotated(self, msg: Bool):
        if msg.data:
            self._tofu_rotated = True
            self.get_logger().info("Tofu rotated signal received")

    def _send_prepare_goal(self):
        if not self._action_client.wait_for_server(timeout_sec=5.0):
            self.get_logger().error("Action server not available")
            self._state = ERROR
            return

        goal_msg = MoveToPreparePose.Goal()
        goal_msg.use_vision = True
        goal_msg.plane_angle_deg = self.get_parameter("plane_angle_deg").value
        goal_msg.edge_align = self.get_parameter("edge_align").value
        goal_msg.offset_a = self.get_parameter("offset_a").value
        goal_msg.vertical_offset = self.get_parameter("vertical_offset").value
        goal_msg.timeout_s = 5.0
        goal_msg.candidate_count = 0
        goal_msg.preview_steps = 0
        goal_msg.cut_depth = 0.0
        goal_msg.safety_margin_deg = 0.0
        goal_msg.joint_speed = 0.0
        goal_msg.arrival_tolerance_deg = 0.0
        goal_msg.arrival_timeout_s = 0.0

        self._state = MOVING_TO_PREPARE
        self.get_logger().info("Sending move_to_prepare_pose goal")

        future = self._action_client.send_goal_async(
            goal_msg, feedback_callback=self._feedback_callback
        )
        future.add_done_callback(self._goal_response_callback)

    def _goal_response_callback(self, future):
        try:
            goal_handle = future.result()
        except Exception as e:
            self.get_logger().error("Goal send failed: %s", e)
            self._state = ERROR
            return
        if goal_handle is None or not goal_handle.accepted:
            self.get_logger().error("Goal rejected by action server")
            self._state = ERROR
            return
        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self._result_callback)

    def _feedback_callback(self, feedback_msg):
        fb = feedback_msg.feedback
        self.get_logger().debug(
            "Phase: %s, progress: %.0f%%",
            fb.current_phase,
            fb.progress * 100,
        )

    def _result_callback(self, future):
        try:
            result = future.result().result
        except Exception as e:
            self.get_logger().error("Action result failed: %s", e)
            self._state = ERROR
            return
        if result.success:
            self._state = PREPARE_DONE
            self.get_logger().info(
                "Prepare pose reached (error=%.2fmm)", result.position_error_mm
            )
            self._pub_cutting_start.publish(Bool(data=True))
            self._state = CUTTING
        else:
            self.get_logger().error("Prepare failed: %s", result.message)
            self._state = ERROR

    def run_phase2(self):
        self._state = WAITING_KNIFE
        self.get_logger().info("Waiting for knife_grabbed signal...")
        timeout = self.get_parameter("knife_grabbed_timeout").value
        deadline = self.get_clock().now().nanoseconds / 1e9 + timeout
        while self._state == WAITING_KNIFE:
            remaining = deadline - self.get_clock().now().nanoseconds / 1e9
            if remaining <= 0:
                self.get_logger().error("Timeout waiting for knife_grabbed")
                self._state = ERROR
                return
            rclpy.spin_once(self, timeout_sec=0.1)


def main(args=None):
    rclpy.init(args=args)
    node = TofuCutCoordinatorNode()
    try:
        node.run_phase2()
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
