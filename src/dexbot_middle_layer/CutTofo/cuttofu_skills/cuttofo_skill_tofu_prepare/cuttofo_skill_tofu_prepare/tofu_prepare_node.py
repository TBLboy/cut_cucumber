from __future__ import annotations

import time
import traceback

import rclpy
from rclpy.action import ActionServer, CancelResponse, GoalResponse
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node

from cuttofo_skill_common.perception import VisionGeometryTracker, VisionPromptClient, schedule_startup_prompt
from cuttofo_skill_interfaces.action import ExecuteTofuPrepare
from cuttofo_skill_tofu_prepare.tofu_prepare_config import get_prepare_profile, workflow_defaults
from cuttofo_skill_tofu_prepare.tofu_prepare_workflow import execute_prepare


class TofuPrepareNode(Node):
    def __init__(self):
        super().__init__("tofu_prepare_node")
        self._action_cb_group = ReentrantCallbackGroup()
        defaults = workflow_defaults()
        vision_geom = dict(defaults.get("vision_geometry", {}))
        self.declare_parameter("perception_text_prompt", defaults["perception_text_prompt"])
        self.declare_parameter(
            "publish_text_prompt_on_start", defaults["publish_text_prompt_on_start"]
        )
        self.declare_parameter(
            "startup_prompt_delay_sec", defaults["startup_prompt_delay_sec"]
        )
        self.declare_parameter(
            "wait_for_sam_subscriber_sec", defaults["wait_for_sam_subscriber_sec"]
        )
        self.declare_parameter("prompt_settle_sec", defaults["prompt_settle_sec"])
        self.declare_parameter(
            "vision_class_filter", str(vision_geom.get("class_filter", "tofu"))
        )
        self.declare_parameter(
            "vision_offset_a", float(vision_geom.get("offset_a", 0.03))
        )
        self.declare_parameter(
            "vision_vertical_offset", float(vision_geom.get("vertical_offset", 0.03))
        )
        self.declare_parameter(
            "vision_buffer_size", int(vision_geom.get("buffer_size", 30))
        )
        self.declare_parameter(
            "vision_jump_threshold", float(vision_geom.get("jump_threshold", 0.05))
        )
        self.declare_parameter(
            "vision_min_buffer_frames", int(vision_geom.get("min_buffer_frames", 5))
        )

        perception_prompt = str(self.get_parameter("perception_text_prompt").value).strip()
        wait_sam = float(self.get_parameter("wait_for_sam_subscriber_sec").value)
        self._vision_prompt: VisionPromptClient | None = None
        if perception_prompt:
            if bool(self.get_parameter("publish_text_prompt_on_start").value):
                schedule_startup_prompt(
                    self,
                    perception_prompt,
                    source="tofu_prepare",
                    delay_sec=float(self.get_parameter("startup_prompt_delay_sec").value),
                    wait_for_subscriber_sec=wait_sam,
                )
            self._vision_prompt = VisionPromptClient(
                self, wait_for_subscriber_sec=wait_sam
            )

        self._vision_tracker = VisionGeometryTracker(
            self,
            class_filter=str(self.get_parameter("vision_class_filter").value),
            offset_a=float(self.get_parameter("vision_offset_a").value),
            vertical_offset=float(self.get_parameter("vision_vertical_offset").value),
            buffer_size=int(self.get_parameter("vision_buffer_size").value),
            jump_threshold=float(self.get_parameter("vision_jump_threshold").value),
            min_buffer_frames=int(self.get_parameter("vision_min_buffer_frames").value),
        )
        self._server = ActionServer(
            self,
            ExecuteTofuPrepare,
            "/tofu_prepare/execute",
            execute_callback=self._execute,
            goal_callback=lambda _: GoalResponse.ACCEPT,
            cancel_callback=lambda _: CancelResponse.ACCEPT,
            callback_group=self._action_cb_group,
        )
        self.get_logger().info(
            f"TofuPrepareNode ready (vision prompt={perception_prompt!r}, in-process geometry)"
        )

    def _execute(self, goal_handle):
        feedback = ExecuteTofuPrepare.Feedback()
        try:
            req = goal_handle.request
            use_vision = bool(req.use_vision)
            if use_vision and self._vision_prompt is not None:
                profile_name = (req.profile or "first_cut").strip() or "first_cut"
                try:
                    profile = get_prepare_profile(profile_name)
                except KeyError:
                    profile = {}
                prompt = str(profile.get("perception_text_prompt", "")).strip()
                if not prompt:
                    prompt = str(self.get_parameter("perception_text_prompt").value).strip()
                if prompt:
                    self._vision_prompt.publish_prompt(prompt, source="tofu_prepare")
                    settle = max(0.0, float(self.get_parameter("prompt_settle_sec").value))
                    if settle > 0.0:
                        time.sleep(settle)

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
    node = TofuPrepareNode()
    executor = MultiThreadedExecutor()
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


if __name__ == "__main__":
    main()
