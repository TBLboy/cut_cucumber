from __future__ import annotations

import traceback

import rclpy
from rclpy.action import ActionServer, CancelResponse, GoalResponse
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node
from std_msgs.msg import Bool

from cuttofo_skill_interfaces.action import ExecuteHandleApproach
from cuttofo_skill_common.perception import VisionPromptClient, schedule_startup_prompt
from cuttofo_skill_handle_approach.handle_approach_config import workflow_defaults
from cuttofo_skill_handle_approach.handle_approach_executor import Phase1RobotExecutor
from cuttofo_skill_handle_approach.handle_approach_perception import (
    HandlePerceptionLock,
    default_calibration_path,
)
from cuttofo_skill_handle_approach.handle_approach_workflow import execute_handle_approach
from cuttofo_skill_handle_approach.phase1_paths import default_xcore_sdk_root


class HandleApproachNode(Node):
    def __init__(self) -> None:
        super().__init__("handle_approach_node")
        self._action_cb_group = ReentrantCallbackGroup()
        defaults = workflow_defaults()
        self.declare_parameter("robot_ip", defaults["robot_ip"])
        self.declare_parameter("arm_type", defaults["arm_type"])
        self.declare_parameter("xcore_sdk_root", defaults["xcore_sdk_root"] or default_xcore_sdk_root())
        self.declare_parameter("xcore_local_ip", defaults["xcore_local_ip"])
        self.declare_parameter("xcore_robot_class", defaults["xcore_robot_class"])
        self.declare_parameter("linkerbot_sdk_src", defaults["linkerbot_sdk_src"])
        self.declare_parameter("vel_scale", defaults["vel_scale"])
        self.declare_parameter("accel_scale", defaults["accel_scale"])
        self.declare_parameter("ik_pos_tol_m", defaults["ik_pos_tol_m"])
        self.declare_parameter("hand_o6_enable", defaults["hand_o6_enable"])
        self.declare_parameter("hand_can_interface", defaults["hand_can_interface"])
        self.declare_parameter("hand_can_interface_type", defaults["hand_can_interface_type"])
        self.declare_parameter("hand_o6_side", defaults["hand_o6_side"])
        self.declare_parameter("hand_o6_settle_sec", defaults["hand_o6_settle_sec"])
        self.declare_parameter("hand_o6_torque", defaults["hand_o6_torque"])
        self.declare_parameter(
            "hand_o6_preshape_torque", defaults["hand_o6_preshape_torque"]
        )
        self.declare_parameter(
            "perception_subscribe_enable", defaults["perception_subscribe_enable"]
        )
        self.declare_parameter("handle_objects_topic", defaults["handle_objects_topic"])
        self.declare_parameter("depth_topic", defaults["depth_topic"])
        self.declare_parameter("camera_info_topic", defaults["camera_info_topic"])
        self.declare_parameter("handle_class_keywords", defaults["handle_class_keywords"])
        self.declare_parameter("handle_min_confidence", defaults["handle_min_confidence"])
        self.declare_parameter("depth_scale", defaults["depth_scale"])
        calib_default = defaults["calibration_file"] or default_calibration_path()
        self.declare_parameter("calibration_file", calib_default)
        self.declare_parameter("lock_min_samples", defaults["lock_min_samples"])
        self.declare_parameter("lock_max_std_m", defaults["lock_max_std_m"])
        self.declare_parameter(
            "multi_frame_lock_enabled", defaults["multi_frame_lock_enabled"]
        )
        self.declare_parameter("perception_text_prompt", defaults["perception_text_prompt"])
        self.declare_parameter("prompt_settle_sec", defaults["prompt_settle_sec"])
        self.declare_parameter(
            "wait_for_sam_subscriber_sec", defaults["wait_for_sam_subscriber_sec"]
        )
        self.declare_parameter(
            "publish_text_prompt_on_start", defaults["publish_text_prompt_on_start"]
        )
        self.declare_parameter(
            "startup_prompt_delay_sec", defaults["startup_prompt_delay_sec"]
        )
        self.declare_parameter(
            "publish_phase1_complete", defaults["publish_phase1_complete"]
        )
        self.declare_parameter("phase1_complete_topic", defaults["phase1_complete_topic"])

        self._executor = Phase1RobotExecutor(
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
            hand_can_interface=str(self.get_parameter("hand_can_interface").value),
            hand_can_interface_type=str(self.get_parameter("hand_can_interface_type").value),
            hand_o6_side=str(self.get_parameter("hand_o6_side").value),
            hand_o6_settle_sec=float(self.get_parameter("hand_o6_settle_sec").value),
            hand_o6_torque=float(self.get_parameter("hand_o6_torque").value),
            logger=self.get_logger(),
        )

        wait_sam = float(self.get_parameter("wait_for_sam_subscriber_sec").value)
        perception_prompt = str(self.get_parameter("perception_text_prompt").value).strip()
        self._perception_lock: HandlePerceptionLock | None = None
        self._vision_prompt: VisionPromptClient | None = None
        if bool(self.get_parameter("publish_text_prompt_on_start").value) and perception_prompt:
            schedule_startup_prompt(
                self,
                perception_prompt,
                source="handle_approach",
                delay_sec=float(self.get_parameter("startup_prompt_delay_sec").value),
                wait_for_subscriber_sec=wait_sam,
            )
        if bool(self.get_parameter("perception_subscribe_enable").value):
            self._vision_prompt = VisionPromptClient(
                self,
                wait_for_subscriber_sec=wait_sam,
            )
            self._perception_lock = HandlePerceptionLock(
                self,
                handle_objects_topic=str(self.get_parameter("handle_objects_topic").value),
                depth_topic=str(self.get_parameter("depth_topic").value),
                camera_info_topic=str(self.get_parameter("camera_info_topic").value),
                handle_class_keywords=str(self.get_parameter("handle_class_keywords").value),
                handle_min_confidence=float(self.get_parameter("handle_min_confidence").value),
                depth_scale=float(self.get_parameter("depth_scale").value),
                calibration_file=str(self.get_parameter("calibration_file").value),
                lock_min_samples=int(self.get_parameter("lock_min_samples").value),
                lock_max_std_m=float(self.get_parameter("lock_max_std_m").value),
                multi_frame_lock=bool(self.get_parameter("multi_frame_lock_enabled").value),
            )
        elif perception_prompt:
            self._vision_prompt = VisionPromptClient(
                self,
                wait_for_subscriber_sec=wait_sam,
            )

        self._phase1_complete_pub = None
        if bool(self.get_parameter("publish_phase1_complete").value):
            topic = str(self.get_parameter("phase1_complete_topic").value).strip()
            if topic:
                self._phase1_complete_pub = self.create_publisher(Bool, topic, 10)

        self._server = ActionServer(
            self,
            ExecuteHandleApproach,
            "/handle_approach/execute",
            execute_callback=self._execute,
            goal_callback=lambda _: GoalResponse.ACCEPT,
            cancel_callback=lambda _: CancelResponse.ACCEPT,
            callback_group=self._action_cb_group,
        )
        self.get_logger().info(
            "HandleApproachNode ready: action=/handle_approach/execute, "
            f"perception={'on' if self._perception_lock else 'off'}"
        )

    def _publish_phase1_complete(self, ok: bool) -> None:
        if self._phase1_complete_pub is not None:
            self._phase1_complete_pub.publish(Bool(data=bool(ok)))

    def _execute(self, goal_handle):
        feedback = ExecuteHandleApproach.Feedback()

        def feedback_cb(stage: str, progress: float) -> None:
            feedback.current_stage = stage
            feedback.progress = float(progress)
            goal_handle.publish_feedback(feedback)

        def cancel_check() -> bool:
            return bool(goal_handle.is_cancel_requested)

        try:
            result = execute_handle_approach(
                goal_handle.request,
                self,
                feedback_cb=feedback_cb,
                cancel_check=cancel_check,
                perception_lock=self._perception_lock,
                vision_prompt=self._vision_prompt,
                perception_text_prompt=str(self.get_parameter("perception_text_prompt").value),
                prompt_settle_sec=float(self.get_parameter("prompt_settle_sec").value),
                executor=self._executor,
                hand_o6_preshape_torque=float(
                    self.get_parameter("hand_o6_preshape_torque").value
                ),
                publish_phase1_complete=self._publish_phase1_complete,
            )
        except Exception as exc:
            self.get_logger().error(
                f"HandleApproach internal error: {exc}\n{traceback.format_exc()}"
            )
            result = ExecuteHandleApproach.Result()
            result.success = False
            result.message = f"Internal error: {exc}"
            result.error_code = 3409
            goal_handle.abort()
            return result

        if result.success:
            goal_handle.succeed()
        else:
            goal_handle.abort()
        return result


def main(args=None) -> None:
    rclpy.init(args=args)
    node = HandleApproachNode()
    executor = MultiThreadedExecutor()
    executor.add_node(node)
    try:
        executor.spin()
    except KeyboardInterrupt:
        pass
    finally:
        if node._perception_lock is not None:
            node._perception_lock.shutdown()
        node.destroy_node()
        executor.shutdown()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
