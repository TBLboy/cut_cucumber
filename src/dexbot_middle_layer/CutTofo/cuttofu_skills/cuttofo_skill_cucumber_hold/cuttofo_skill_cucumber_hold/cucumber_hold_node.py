from __future__ import annotations

import os
import time
import traceback

import rclpy
from rclpy.action import ActionServer, CancelResponse, GoalResponse
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node

from cuttofo_skill_common.arm.xcore_direct_executor import XcoreDirectExecutor
from cuttofo_skill_common.arm.xcore_sdk_paths import default_xcore_sdk_root
from cuttofo_skill_common.perception import CucumberHoldLock, VisionPromptClient, schedule_startup_prompt
from cuttofo_skill_common.perception.shared_cucumber_geometry import (
    create_shared_cucumber_geometry_publisher,
)
from cuttofo_skill_interfaces.action import ExecuteCucumberHold
from cuttofo_skill_cucumber_hold.cucumber_hold_config import (
    config_file_path,
    get_hold_profile,
    workflow_defaults,
)
from cuttofo_skill_cucumber_hold.cucumber_hold_workflow import execute_cucumber_hold


class CucumberHoldNode(Node):
    def __init__(self):
        super().__init__("cucumber_hold_node")
        self._perception_cb_group = ReentrantCallbackGroup()
        self._action_cb_group = ReentrantCallbackGroup()
        defaults = workflow_defaults()
        perception = dict(defaults.get("perception", {}))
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
        self.declare_parameter("vision_timeout_s", defaults["vision_timeout_s"])
        self.declare_parameter("motion_timeout_s", defaults["motion_timeout_s"])
        self.declare_parameter("rt_settle_delay_s", defaults["rt_settle_delay_s"])
        self.declare_parameter("left_calibration_file", defaults["left_calibration_file"])
        self.declare_parameter("robot_ip", defaults["robot_ip"])
        self.declare_parameter("arm_type", defaults["arm_type"])
        self.declare_parameter(
            "xcore_sdk_root", defaults["xcore_sdk_root"] or default_xcore_sdk_root()
        )
        self.declare_parameter("xcore_local_ip", defaults["xcore_local_ip"])
        self.declare_parameter("xcore_robot_class", defaults["xcore_robot_class"])
        self.declare_parameter("linkerbot_sdk_src", defaults["linkerbot_sdk_src"])
        self.declare_parameter("vel_scale", defaults["vel_scale"])
        self.declare_parameter("accel_scale", defaults["accel_scale"])
        self.declare_parameter("ik_pos_tol_m", defaults["ik_pos_tol_m"])
        self.declare_parameter("tool_frame_name", defaults["tool_frame_name"])
        self.declare_parameter("tool_offset_x", defaults["tool_offset_x"])
        self.declare_parameter("tool_offset_y", defaults["tool_offset_y"])
        self.declare_parameter("tool_offset_z", defaults["tool_offset_z"])
        self.declare_parameter("tool_offset_roll", defaults["tool_offset_roll"])
        self.declare_parameter("tool_offset_pitch", defaults["tool_offset_pitch"])
        self.declare_parameter("tool_offset_yaw", defaults["tool_offset_yaw"])
        self.declare_parameter("use_tool0_only", defaults["use_tool0_only"])

        self._executor = XcoreDirectExecutor(
            robot_ip=str(self.get_parameter("robot_ip").value),
            arm_type=str(self.get_parameter("arm_type").value),
            xcore_sdk_root=str(self.get_parameter("xcore_sdk_root").value),
            xcore_local_ip=str(self.get_parameter("xcore_local_ip").value),
            xcore_robot_class=str(self.get_parameter("xcore_robot_class").value),
            linkerbot_sdk_src=str(self.get_parameter("linkerbot_sdk_src").value),
            tool_frame_name=str(self.get_parameter("tool_frame_name").value),
            tool_offset_x=float(self.get_parameter("tool_offset_x").value),
            tool_offset_y=float(self.get_parameter("tool_offset_y").value),
            tool_offset_z=float(self.get_parameter("tool_offset_z").value),
            tool_offset_roll=float(self.get_parameter("tool_offset_roll").value),
            tool_offset_pitch=float(self.get_parameter("tool_offset_pitch").value),
            tool_offset_yaw=float(self.get_parameter("tool_offset_yaw").value),
            use_tool0_only=bool(self.get_parameter("use_tool0_only").value),
            vel_scale=float(self.get_parameter("vel_scale").value),
            accel_scale=float(self.get_parameter("accel_scale").value),
            ik_pos_tol_m=float(self.get_parameter("ik_pos_tol_m").value),
            hand_o6_enable=False,
            logger=self.get_logger(),
        )

        perception_prompt = str(self.get_parameter("perception_text_prompt").value).strip()
        wait_sam = float(self.get_parameter("wait_for_sam_subscriber_sec").value)
        self._vision_prompt: VisionPromptClient | None = None
        if perception_prompt:
            if bool(self.get_parameter("publish_text_prompt_on_start").value):
                self._vision_prompt = schedule_startup_prompt(
                    self,
                    perception_prompt,
                    source="cucumber_hold",
                    delay_sec=float(self.get_parameter("startup_prompt_delay_sec").value),
                    wait_for_subscriber_sec=wait_sam,
                )
            else:
                self._vision_prompt = VisionPromptClient(
                    self, wait_for_subscriber_sec=wait_sam
                )

        self._hold_lock = CucumberHoldLock(
            self,
            class_keywords=str(perception.get("class_keywords", "cucumber")),
            min_confidence=float(perception.get("min_confidence", 0.25)),
            lock_min_samples=int(perception.get("lock_min_samples", 6)),
            lock_max_std_m=float(perception.get("lock_max_std_m", 0.01)),
            hold_along_axis_fraction=float(perception.get("hold_along_axis_fraction", 0.0)),
            press_down_m=float(perception.get("press_down_m", 0.0)),
            callback_group=self._perception_cb_group,
        )
        self._shared_geometry_pub = create_shared_cucumber_geometry_publisher(self)
        self._server = ActionServer(
            self,
            ExecuteCucumberHold,
            "/cucumber_hold/execute",
            execute_callback=self._execute,
            goal_callback=lambda _: GoalResponse.ACCEPT,
            cancel_callback=lambda _: CancelResponse.ACCEPT,
            callback_group=self._action_cb_group,
        )
        domain = os.environ.get("ROS_DOMAIN_ID", "0")
        profile = get_hold_profile(str(defaults.get("default_profile", "default")))
        self.get_logger().info(
            f"CucumberHoldNode ready (ROS_DOMAIN_ID={domain}, config={config_file_path()}, "
            f"vision prompt={perception_prompt!r}, "
            f"manual_offset_m={profile.get('manual_offset_m')}, "
            f"approach_offset_m={profile.get('approach_offset_m')})"
        )

    def _execute(self, goal_handle):
        feedback = ExecuteCucumberHold.Feedback()
        req = goal_handle.request
        profile = (req.profile or "default").strip() or "default"
        self.get_logger().info(
            f"Execute goal received profile={profile!r} use_vision={bool(req.use_vision)}"
        )

        def feedback_cb(stage: str, progress: float):
            feedback.current_stage = stage
            feedback.progress = float(progress)
            goal_handle.publish_feedback(feedback)

        try:
            feedback_cb("accepted", 0.05)
            if profile != "release" and bool(req.use_vision) and self._vision_prompt is not None:
                prompt = str(self.get_parameter("perception_text_prompt").value).strip()
                if prompt:
                    self._vision_prompt.publish_prompt(prompt, source="cucumber_hold")
                    settle = max(0.0, float(self.get_parameter("prompt_settle_sec").value))
                    if settle > 0.0:
                        time.sleep(settle)

            result = execute_cucumber_hold(
                req,
                self,
                self._hold_lock,
                executor=self._executor,
                vision_prompt=str(self.get_parameter("perception_text_prompt").value).strip(),
                vision_timeout_s=float(self.get_parameter("vision_timeout_s").value),
                motion_timeout_s=float(self.get_parameter("motion_timeout_s").value),
                rt_settle_delay_s=float(self.get_parameter("rt_settle_delay_s").value),
                left_calib_file=str(self.get_parameter("left_calibration_file").value),
                feedback_cb=feedback_cb,
                shared_geometry_pub=self._shared_geometry_pub,
            )
        except Exception as exc:
            self.get_logger().error(
                f"Cucumber hold internal error: {exc}\n{traceback.format_exc()}"
            )
            result = ExecuteCucumberHold.Result()
            result.success = False
            result.message = f"Internal error: {exc}"
            result.error_code = 3410
            goal_handle.abort()
            return result

        if result.success:
            goal_handle.succeed()
        else:
            goal_handle.abort()
        return result


def main(args=None):
    rclpy.init(args=args)
    node = CucumberHoldNode()
    executor = MultiThreadedExecutor()
    executor.add_node(node)
    try:
        executor.spin()
    except KeyboardInterrupt:
        pass
    finally:
        node._hold_lock.shutdown()
        node.destroy_node()
        executor.shutdown()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
