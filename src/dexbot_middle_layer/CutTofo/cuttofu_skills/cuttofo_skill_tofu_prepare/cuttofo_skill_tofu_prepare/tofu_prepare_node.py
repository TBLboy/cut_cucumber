from __future__ import annotations

import os
import subprocess
import traceback

import rclpy
from rclpy.action import ActionServer, CancelResponse, GoalResponse
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node

from cuttofo_skill_common.perception import (
    OBJECTS_WITH_POSE_TOPIC,
    TOFU_OBJECTS_WITH_POSE_TOPIC,
    VisionGeometryTracker,
)
from cuttofo_skill_interfaces.action import ExecuteTofuPrepare
from cuttofo_skill_tofu_prepare.tofu_prepare_config import get_prepare_profile, workflow_defaults
from cuttofo_skill_tofu_prepare.tofu_prepare_workflow import execute_prepare


def _count_tofu_prepare_processes() -> int:
    """Count running tofu_prepare_node OS processes (exclude pgrep itself)."""
    try:
        out = subprocess.check_output(
            ["pgrep", "-fc", "tofu_prepare_node"],
            stderr=subprocess.DEVNULL,
            text=True,
        )
        return max(0, int(out.strip() or "0"))
    except (subprocess.CalledProcessError, ValueError):
        return 0


class TofuPrepareNode(Node):
    def __init__(self):
        super().__init__("tofu_prepare_node")
        self._action_cb_group = ReentrantCallbackGroup()
        defaults = workflow_defaults()
        vision_geom = dict(defaults.get("vision_geometry", {}))
        self.declare_parameter(
            "vision_objects_topic", str(vision_geom.get("objects_topic", TOFU_OBJECTS_WITH_POSE_TOPIC))
        )
        self.declare_parameter(
            "vision_fallback_objects_topic",
            str(vision_geom.get("fallback_objects_topic", OBJECTS_WITH_POSE_TOPIC)),
        )
        self.declare_parameter(
            "vision_class_filter", str(vision_geom.get("class_filter", "ridged_tofu"))
        )
        self.declare_parameter(
            "vision_offset_a", float(vision_geom.get("offset_a", 0.03))
        )
        self.declare_parameter(
            "vision_vertical_offset", float(vision_geom.get("vertical_offset", 0.03))
        )
        self.declare_parameter("vision_offset_x", float(vision_geom.get("offset_x", 0.0)))
        self.declare_parameter(
            "vision_buffer_size", int(vision_geom.get("buffer_size", 30))
        )
        self.declare_parameter(
            "vision_jump_threshold", float(vision_geom.get("jump_threshold", 0.05))
        )
        self.declare_parameter(
            "vision_min_buffer_frames", int(vision_geom.get("min_buffer_frames", 5))
        )

        self._server = ActionServer(
            self,
            ExecuteTofuPrepare,
            "/tofu_prepare/execute",
            execute_callback=self._execute,
            goal_callback=self._on_goal_request,
            cancel_callback=lambda _: CancelResponse.ACCEPT,
            callback_group=self._action_cb_group,
        )
        self._vision_tracker = VisionGeometryTracker(
            self,
            objects_topic=str(self.get_parameter("vision_objects_topic").value),
            fallback_objects_topic=str(
                self.get_parameter("vision_fallback_objects_topic").value
            ).strip()
            or None,
            class_filter=str(self.get_parameter("vision_class_filter").value),
            offset_a=float(self.get_parameter("vision_offset_a").value),
            vertical_offset=float(self.get_parameter("vision_vertical_offset").value),
            offset_x=float(self.get_parameter("vision_offset_x").value),
            buffer_size=int(self.get_parameter("vision_buffer_size").value),
            jump_threshold=float(self.get_parameter("vision_jump_threshold").value),
            min_buffer_frames=int(self.get_parameter("vision_min_buffer_frames").value),
        )
        self.get_logger().info(
            "TofuPrepareNode ready "
            f"pid={os.getpid()} objects_topic={self.get_parameter('vision_objects_topic').value!r}"
        )

    def _on_goal_request(self, goal) -> GoalResponse:
        profile = (goal.profile or "first_cut").strip() or "first_cut"
        self.get_logger().info(f"Prepare goal request received profile={profile}")
        return GoalResponse.ACCEPT

    def _execute(self, goal_handle):
        feedback = ExecuteTofuPrepare.Feedback()
        try:
            req = goal_handle.request
            profile_name = (req.profile or "first_cut").strip() or "first_cut"
            self.get_logger().info(
                f"Prepare goal accepted profile={profile_name} use_vision={bool(req.use_vision)} "
                f"timeout_s={float(req.timeout_s):.1f}"
            )
            use_vision = bool(req.use_vision)

            def feedback_cb(stage, progress, joints):
                feedback.current_stage = stage
                feedback.progress = float(progress)
                feedback.current_joints = list(joints)
                goal_handle.publish_feedback(feedback)

            result = execute_prepare(req, self, self._vision_tracker, feedback_cb)
        except Exception as exc:
            self.get_logger().error(f"Prepare internal error: {exc}\n{traceback.format_exc()}")
            result = ExecuteTofuPrepare.Result()
            result.success = False
            result.message = f"Internal error: {exc}"
            result.error_code = 3009
            goal_handle.abort()
            return result

        if result.success:
            goal_handle.succeed()
        else:
            goal_handle.abort()
        return result


def main(args=None):
    rclpy.init(args=args)
    peer_count = _count_tofu_prepare_processes()
    if peer_count > 1:
        rclpy.logging.get_logger("tofu_prepare_node").fatal(
            f"Refusing to start: {peer_count} tofu_prepare_node processes already running. "
            "Do NOT launch tofu_prepare_server.launch.py when using "
            "tofu_workflow_execute*.launch.py (workflow already starts prepare). "
            "Clean up: pkill -9 -f tofu_prepare_node; sleep 2; ros2 daemon stop"
        )
        rclpy.shutdown()
        return 1
    node = TofuPrepareNode()
    executor = MultiThreadedExecutor(num_threads=8)
    executor.add_node(node)
    try:
        executor.spin()
    except KeyboardInterrupt:
        pass
    finally:
        node._vision_tracker.shutdown()
        node.destroy_node()
        executor.shutdown()
        if rclpy.ok():
            rclpy.shutdown()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
