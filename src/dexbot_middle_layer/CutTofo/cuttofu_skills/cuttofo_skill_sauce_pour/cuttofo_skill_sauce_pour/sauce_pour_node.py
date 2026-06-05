"""
Sauce pour skill Action Server node.
"""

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
from cuttofo_skill_common.perception import VisionPromptClient, schedule_startup_prompt
from cuttofo_skill_interfaces.action import ExecuteSaucePour
from cuttofo_skill_pick_place.pick_place_perception import PlatePerceptionLock
from cuttofo_skill_sauce_pour.sauce_pour_config import load_sauce_pour_params
from cuttofo_skill_sauce_pour.sauce_pour_workflow import SaucePourWorkflow


class SaucePourNode(Node):
    def __init__(self):
        super().__init__("sauce_pour_node")
        self._action_cb_group = ReentrantCallbackGroup()

        config = load_sauce_pour_params()
        robot_cfg = config.get("robot", {})

        self.declare_parameter("robot_ip", robot_cfg.get("ip", "192.168.2.160"))
        self.declare_parameter("arm_type", robot_cfg.get("arm_type", "left"))
        self.declare_parameter("xcore_sdk_root", robot_cfg.get("xcore_sdk_root", "") or default_xcore_sdk_root())
        self.declare_parameter("xcore_local_ip", robot_cfg.get("xcore_local_ip", ""))
        self.declare_parameter("xcore_robot_class", robot_cfg.get("xcore_robot_class", ""))
        self.declare_parameter("linkerbot_sdk_src", robot_cfg.get("linkerbot_sdk_src", ""))
        self.declare_parameter("vel_scale", robot_cfg.get("vel_scale", 0.15))
        self.declare_parameter("accel_scale", robot_cfg.get("accel_scale", 0.15))
        self.declare_parameter("ik_pos_tol_m", robot_cfg.get("ik_pos_tol_m", 0.012))

        tool_offset = robot_cfg.get("tool_offset", {})
        self.declare_parameter("tool_offset_x", tool_offset.get("x", 0.0))
        self.declare_parameter("tool_offset_y", tool_offset.get("y", 0.0))
        self.declare_parameter("tool_offset_z", tool_offset.get("z", 0.15))
        self.declare_parameter("tool_offset_roll", tool_offset.get("roll", 0.0))
        self.declare_parameter("tool_offset_pitch", tool_offset.get("pitch", 0.0))
        self.declare_parameter("tool_offset_yaw", tool_offset.get("yaw", 0.0))

        hand_cfg = config.get("hand", {})
        self.declare_parameter("hand_enable", hand_cfg.get("enable", True))
        self.declare_parameter("hand_can_interface", hand_cfg.get("can_interface", "can1"))
        self.declare_parameter("hand_side", hand_cfg.get("side", "left"))
        self.declare_parameter("hand_settle_sec", hand_cfg.get("settle_sec", 0.3))

        # Create XcoreDirectExecutor
        self._executor = XcoreDirectExecutor(
            robot_ip=str(self.get_parameter("robot_ip").value),
            arm_type=str(self.get_parameter("arm_type").value),
            xcore_sdk_root=str(self.get_parameter("xcore_sdk_root").value),
            xcore_local_ip=str(self.get_parameter("xcore_local_ip").value),
            xcore_robot_class=str(self.get_parameter("xcore_robot_class").value),
            linkerbot_sdk_src=str(self.get_parameter("linkerbot_sdk_src").value),
            tool_frame_name="sauce_pour_tcp",
            tool_offset_x=float(self.get_parameter("tool_offset_x").value),
            tool_offset_y=float(self.get_parameter("tool_offset_y").value),
            tool_offset_z=float(self.get_parameter("tool_offset_z").value),
            tool_offset_roll=float(self.get_parameter("tool_offset_roll").value),
            tool_offset_pitch=float(self.get_parameter("tool_offset_pitch").value),
            tool_offset_yaw=float(self.get_parameter("tool_offset_yaw").value),
            use_tool0_only=False,
            vel_scale=float(self.get_parameter("vel_scale").value),
            accel_scale=float(self.get_parameter("accel_scale").value),
            ik_pos_tol_m=float(self.get_parameter("ik_pos_tol_m").value),
            hand_o6_enable=bool(self.get_parameter("hand_enable").value),
            hand_can_interface=str(self.get_parameter("hand_can_interface").value),
            hand_can_interface_type="socketcan",
            hand_o6_side=str(self.get_parameter("hand_side").value),
            hand_o6_settle_sec=float(self.get_parameter("hand_settle_sec").value),
            logger=self.get_logger(),
        )

        perception_cfg = config.get("perception", {})
        wait_sam = float(perception_cfg.get("wait_for_sam_subscriber_sec", 3.0))
        perception_prompt = str(perception_cfg.get("text_prompt", "white dinner plate")).strip()
        self._vision_prompt: VisionPromptClient | None = None
        if perception_prompt:
            if bool(perception_cfg.get("publish_text_prompt_on_start", False)):
                schedule_startup_prompt(
                    self,
                    perception_prompt,
                    source="sauce_pour",
                    delay_sec=float(perception_cfg.get("startup_prompt_delay_sec", 0.0)),
                    wait_for_subscriber_sec=wait_sam,
                )
            self._vision_prompt = VisionPromptClient(
                self, wait_for_subscriber_sec=wait_sam
            )

        self._plate_perception = PlatePerceptionLock(
            self,
            objects_topic=str(
                perception_cfg.get(
                    "objects_with_pose_topic",
                    "/cuttofu/perception/objects_with_pose",
                )
            ),
            class_keywords=str(
                perception_cfg.get(
                    "plate_class_keywords",
                    "white dinner plate,plate,dinner plate",
                )
            ),
            min_confidence=float(perception_cfg.get("plate_min_confidence", 0.20)),
        )

        # Create workflow
        self._workflow = SaucePourWorkflow(
            executor=self._executor,
            plate_perception=self._plate_perception,
            config=config,
            arm_side=str(self.get_parameter("arm_type").value),
        )

        # Connect to xCore robot and O6 hand
        if not self._executor.connect():
            self.get_logger().fatal(
                f"Failed to connect to xCore robot at {self.get_parameter('robot_ip').value}"
            )
            raise RuntimeError("XcoreDirectExecutor.connect() failed")

        # Create Action Server
        self._server = ActionServer(
            self,
            ExecuteSaucePour,
            "/sauce_pour/execute",
            execute_callback=self._execute,
            goal_callback=lambda _: GoalResponse.ACCEPT,
            cancel_callback=lambda _: CancelResponse.ACCEPT,
            callback_group=self._action_cb_group,
        )

        domain = os.environ.get("ROS_DOMAIN_ID", "0")
        self.get_logger().info(
            f"SaucePourNode ready (ROS_DOMAIN_ID={domain}, "
            f"robot_ip={self.get_parameter('robot_ip').value}, "
            f"hand_enable={self.get_parameter('hand_enable').value})"
        )

    def _execute(self, goal_handle):
        feedback = ExecuteSaucePour.Feedback()
        req = goal_handle.request
        profile = (req.profile or "default").strip() or "default"
        # ROS2 action bool fields default to false; full pour flow needs vision unless replay_only.
        use_vision = bool(req.use_vision) or not bool(req.replay_only)
        self.get_logger().info(
            f"Execute goal received profile={profile!r} "
            f"use_vision={use_vision} (goal={bool(req.use_vision)}) "
            f"replay_only={bool(req.replay_only)}"
        )

        if use_vision and self._vision_prompt is not None:
            perception_cfg = self._workflow.config.get("perception", {})
            text_prompt = str(perception_cfg.get("text_prompt", "white dinner plate")).strip()
            if text_prompt:
                self._vision_prompt.publish_prompt(text_prompt, source="sauce_pour")
            settle = max(
                0.0,
                float(
                    perception_cfg.get(
                        "prompt_settle_sec",
                        perception_cfg.get("settle_sec", 0.35),
                    )
                ),
            )
            if settle > 0.0:
                self.get_logger().info(f"sauce_pour vision settle {settle:.1f}s after prompt …")
                time.sleep(settle)
        elif not use_vision:
            self.get_logger().warn(
                "use_vision=false and replay_only=true: B-b/C pour stages will be skipped"
            )

        def feedback_cb(stage: str, progress: float):
            feedback.current_stage = stage
            feedback.progress = float(progress)
            goal_handle.publish_feedback(feedback)

        def run_stage(stage_name: str, progress: float, fn):
            """Run a workflow stage with logging and feedback."""
            t0 = time.monotonic()
            self.get_logger().info(f"=== STAGE {stage_name} START ===")
            feedback_cb(stage_name, progress)
            ok, msg = fn()
            elapsed = time.monotonic() - t0
            if ok:
                self.get_logger().info(f"=== STAGE {stage_name} OK ({elapsed:.1f}s): {msg} ===")
            else:
                self.get_logger().error(
                    f"=== STAGE {stage_name} FAILED ({elapsed:.1f}s): {msg} ==="
                )
            return ok, msg

        try:
            result = ExecuteSaucePour.Result()

            # Stage ready: Move to ready pose
            cfg_ready = self._workflow.config.get("phase_ready", {})
            ready_joints_deg = cfg_ready.get("joint_positions_deg", [])
            if ready_joints_deg and len(ready_joints_deg) == 7:
                import numpy as np

                self.get_logger().info("=== STAGE ready START ===")
                feedback_cb("ready", 0.05)
                ready_joints = np.deg2rad(np.array(ready_joints_deg, dtype=float))
                if not self._executor.move_to_joints(
                    ready_joints, speed=float(cfg_ready.get("joint_speed", 0.3))
                ):
                    result.success = False
                    result.message = "Failed to move to ready pose"
                    result.error_code = 1
                    result.error_tag = "ready_failed"
                    result.stage_path = "sauce_pour:ready"
                    goal_handle.succeed()
                    return result
                self.get_logger().info("=== STAGE ready OK ===")

            # Stage A: Grasp bottle
            success_a, msg_a = run_stage(
                "grasping", 0.15, self._workflow.stage_a_grasp_bottle
            )
            if not success_a:
                result.success = False
                result.message = f"Stage A failed: {msg_a}"
                result.error_code = 2
                result.error_tag = "stage_a_failed"
                result.stage_path = "sauce_pour:grasping"
                goal_handle.succeed()
                return result

            # Stage B-a: Lift
            success_ba, msg_ba = run_stage("lifting", 0.30, self._workflow.stage_b_a_lift)
            if not success_ba:
                result.success = False
                result.message = f"Stage B-a failed: {msg_ba}"
                result.error_code = 3
                result.error_tag = "stage_b_a_failed"
                result.stage_path = "sauce_pour:lifting"
                goal_handle.succeed()
                return result

            if not req.replay_only:
                # Stage B-b: Pour pose
                success_bb, msg_bb = run_stage(
                    "pouring",
                    0.50,
                    lambda: self._workflow.stage_b_b_pour_pose(use_vision=use_vision),
                )
                if not success_bb:
                    result.success = False
                    result.message = f"Stage B-b failed: {msg_bb}"
                    result.error_code = 4
                    result.error_tag = "stage_b_b_failed"
                    result.stage_path = "sauce_pour:pouring"
                    goal_handle.succeed()
                    return result

                # Stage C: Squeeze
                success_c, msg_c = run_stage("squeezing", 0.65, self._workflow.stage_c_squeeze)
                if not success_c:
                    result.success = False
                    result.message = f"Stage C failed: {msg_c}"
                    result.error_code = 5
                    result.error_tag = "stage_c_failed"
                    result.stage_path = "sauce_pour:squeezing"
                    goal_handle.succeed()
                    return result

            # Stage D: Return
            success_d, msg_d = run_stage("returning", 0.80, self._workflow.stage_d_return)
            if not success_d:
                result.success = False
                result.message = f"Stage D failed: {msg_d}"
                result.error_code = 6
                result.error_tag = "stage_d_failed"
                result.stage_path = "sauce_pour:returning"
                goal_handle.succeed()
                return result

            # Stage E: Home
            success_e, msg_e = run_stage("home", 0.95, self._workflow.stage_e_home)
            if not success_e:
                result.success = False
                result.message = f"Stage E failed: {msg_e}"
                result.error_code = 7
                result.error_tag = "stage_e_failed"
                result.stage_path = "sauce_pour:home"
                goal_handle.succeed()
                return result

            # Success
            result.success = True
            result.message = "Sauce pouring completed successfully"
            result.error_code = 0
            result.error_tag = ""
            result.stage_path = "sauce_pour:done"
            feedback_cb("done", 1.0)
            goal_handle.succeed()
            return result

        except Exception as e:
            self.get_logger().error(f"Execute exception: {e}\n{traceback.format_exc()}")
            result = ExecuteSaucePour.Result()
            result.success = False
            result.message = f"Exception: {str(e)}"
            result.error_code = 99
            result.error_tag = "exception"
            result.stage_path = "sauce_pour:error"
            goal_handle.succeed()
            return result


def main(args=None):
    rclpy.init(args=args)
    node = SaucePourNode()
    executor = MultiThreadedExecutor()
    try:
        rclpy.spin(node, executor=executor)
    except KeyboardInterrupt:
        pass
    finally:
        if hasattr(node, "_plate_perception") and node._plate_perception is not None:
            node._plate_perception.shutdown()
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
