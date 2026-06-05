"""Pick-place action server node — left arm picks small ingredients, places on plate."""

from __future__ import annotations

import os
import traceback

import rclpy
from rclpy.action import ActionServer, CancelResponse, GoalResponse
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node

from cuttofo_skill_common.arm.xcore_direct_executor import XcoreDirectExecutor
from cuttofo_skill_common.perception import VisionPromptClient, schedule_startup_prompt
from cuttofo_skill_interfaces.action import ExecutePickPlace
from cuttofo_skill_pick_place.pick_place_config import workflow_defaults
from cuttofo_skill_pick_place.pick_place_perception import PlatePerceptionLock
from cuttofo_skill_pick_place.pick_place_workflow import execute_pick_place

_DEFAULT_ROS_DOMAIN_ID = "42"


class PickPlaceNode(Node):
    def __init__(self) -> None:
        super().__init__("pick_place_node")
        self._action_cb_group = ReentrantCallbackGroup()
        defaults = workflow_defaults()

        # Robot (direct xCore SDK)
        self.declare_parameter("robot_ip", defaults["robot_ip"])
        self.declare_parameter("arm_type", defaults["arm_type"])
        self.declare_parameter("xcore_sdk_root", defaults["xcore_sdk_root"])
        self.declare_parameter("xcore_local_ip", defaults["xcore_local_ip"])
        self.declare_parameter("xcore_robot_class", defaults["xcore_robot_class"])
        self.declare_parameter("linkerbot_sdk_src", defaults["linkerbot_sdk_src"])
        self.declare_parameter("vel_scale", defaults["vel_scale"])
        self.declare_parameter("accel_scale", defaults["accel_scale"])
        self.declare_parameter("ik_pos_tol_m", defaults["ik_pos_tol_m"])

        # Vision
        self.declare_parameter("vision_timeout_s", defaults["vision_timeout_s"])
        self.declare_parameter("perception_text_prompt", defaults["perception_text_prompt"])
        self.declare_parameter("plate_class_keywords", defaults["plate_class_keywords"])
        self.declare_parameter("plate_min_confidence", defaults["plate_min_confidence"])
        self.declare_parameter("lock_min_samples", defaults["lock_min_samples"])
        self.declare_parameter("lock_max_std_m", defaults["lock_max_std_m"])
        self.declare_parameter("prompt_settle_sec", defaults["prompt_settle_sec"])
        self.declare_parameter("wait_for_sam_subscriber_sec", defaults["wait_for_sam_subscriber_sec"])
        self.declare_parameter("publish_text_prompt_on_start", defaults["publish_text_prompt_on_start"])
        self.declare_parameter("startup_prompt_delay_sec", defaults["startup_prompt_delay_sec"])
        self.declare_parameter("objects_with_pose_topic", defaults["objects_with_pose_topic"])
        self.declare_parameter("left_calibration_file", defaults["left_calibration_file"])

        # O6 hand
        self.declare_parameter("hand_o6_enable", defaults["hand_o6_enable"])
        self.declare_parameter("o6_side", defaults["o6_side"])
        self.declare_parameter("o6_can_interface", defaults["o6_can_interface"])
        self.declare_parameter("o6_can_interface_type", defaults["o6_can_interface_type"])
        self.declare_parameter("o6_settle_sec", defaults["o6_settle_sec"])

        # Pick / place
        self.declare_parameter("plate_y_offset_m", defaults["plate_y_offset_m"])
        self.declare_parameter("plate_x_offset_m", defaults["plate_x_offset_m"])
        self.declare_parameter("plate_z_offset_m", defaults["plate_z_offset_m"])
        self.declare_parameter("retract_y_offset_m", defaults["retract_y_offset_m"])
        self.declare_parameter("nrt_max_step_m", defaults["nrt_max_step_m"])
        self.declare_parameter("nrt_speed", defaults["nrt_speed"])
        self.declare_parameter("plate_z_stage_m", defaults["plate_z_stage_m"])
        self.declare_parameter("sequence_inter_sleep_sec", defaults["sequence_inter_sleep_sec"])
        self.declare_parameter("joint_speed", defaults["joint_speed"])
        self.declare_parameter("arrival_tolerance_deg", defaults["arrival_tolerance_deg"])
        self.declare_parameter("arrival_timeout_s", defaults["arrival_timeout_s"])

        # Vision prompt client
        wait_sam = float(self.get_parameter("wait_for_sam_subscriber_sec").value)
        perception_prompt = str(self.get_parameter("perception_text_prompt").value).strip()
        self._vision_prompt: VisionPromptClient | None = None
        if perception_prompt:
            if bool(self.get_parameter("publish_text_prompt_on_start").value):
                schedule_startup_prompt(
                    self,
                    perception_prompt,
                    source="pick_place",
                    delay_sec=float(self.get_parameter("startup_prompt_delay_sec").value),
                    wait_for_subscriber_sec=wait_sam,
                )
            self._vision_prompt = VisionPromptClient(
                self, wait_for_subscriber_sec=wait_sam
            )

        # Plate perception lock
        self._plate_perception = PlatePerceptionLock(
            self,
            objects_topic=str(self.get_parameter("objects_with_pose_topic").value),
            class_keywords=str(self.get_parameter("plate_class_keywords").value),
            min_confidence=float(self.get_parameter("plate_min_confidence").value),
            lock_min_samples=int(self.get_parameter("lock_min_samples").value),
            lock_max_std_m=float(self.get_parameter("lock_max_std_m").value),
        )

        # xCore direct executor (arm + O6 hand)
        self._executor = XcoreDirectExecutor(
            robot_ip=str(self.get_parameter("robot_ip").value),
            arm_type=str(self.get_parameter("arm_type").value),
            xcore_sdk_root=str(self.get_parameter("xcore_sdk_root").value),
            xcore_local_ip=str(self.get_parameter("xcore_local_ip").value),
            xcore_robot_class=str(self.get_parameter("xcore_robot_class").value),
            linkerbot_sdk_src=str(self.get_parameter("linkerbot_sdk_src").value),
            vel_scale=float(self.get_parameter("vel_scale").value),
            accel_scale=float(self.get_parameter("accel_scale").value),
            ik_pos_tol_m=float(self.get_parameter("ik_pos_tol_m").value),
            hand_o6_enable=bool(self.get_parameter("hand_o6_enable").value),
            hand_can_interface=str(self.get_parameter("o6_can_interface").value),
            hand_can_interface_type=str(self.get_parameter("o6_can_interface_type").value),
            hand_o6_side=str(self.get_parameter("o6_side").value),
            hand_o6_settle_sec=float(self.get_parameter("o6_settle_sec").value),
            logger=self.get_logger(),
        )

        self._server = ActionServer(
            self,
            ExecutePickPlace,
            "/pick_place/execute",
            execute_callback=self._execute,
            goal_callback=lambda _: GoalResponse.ACCEPT,
            cancel_callback=lambda _: CancelResponse.ACCEPT,
            callback_group=self._action_cb_group,
        )
        self.get_logger().info("PickPlaceNode ready: action=/pick_place/execute (xCore direct)")

    def _execute(self, goal_handle):
        feedback = ExecutePickPlace.Feedback()

        def feedback_cb(stage: str, progress: float) -> None:
            feedback.current_stage = stage
            feedback.progress = float(progress)
            goal_handle.publish_feedback(feedback)

        def cancel_check() -> bool:
            return bool(goal_handle.is_cancel_requested)

        try:
            result = execute_pick_place(
                goal_handle.request,
                self,
                feedback_cb=feedback_cb,
                cancel_check=cancel_check,
                executor=self._executor,
                vision_prompt=self._vision_prompt,
                plate_perception=self._plate_perception,
            )
        except Exception as exc:
            self.get_logger().error(f"PickPlace internal error: {exc}\n{traceback.format_exc()}")
            result = ExecutePickPlace.Result()
            result.success = False
            result.message = f"Internal error: {exc}"
            result.error_code = 3599
            goal_handle.abort()
            return result

        if result.success:
            goal_handle.succeed()
        else:
            goal_handle.abort()
        return result

    def destroy_node(self) -> None:
        if self._plate_perception is not None:
            self._plate_perception.shutdown()
        super().destroy_node()


def main(args=None) -> None:
    os.environ.setdefault("ROS_DOMAIN_ID", _DEFAULT_ROS_DOMAIN_ID)
    rclpy.init(args=args)
    node = PickPlaceNode()
    executor = MultiThreadedExecutor()
    executor.add_node(node)
    try:
        executor.spin()
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        executor.shutdown()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
