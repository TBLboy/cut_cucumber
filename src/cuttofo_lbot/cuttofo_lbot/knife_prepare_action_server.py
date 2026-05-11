from __future__ import annotations

import logging
import threading

import numpy as np
from rclpy.node import Node
from rclpy.action import ActionServer, GoalResponse, CancelResponse

from cuttofo_lbot_interfaces.action import MoveToPreparePose
from cuttofo_lbot_interfaces.msg import TofuState
from geometry_msgs.msg import Pose

from cuttofo_lbot.lbot_arm_adapter import LbotArmAdapter
from cuttofo_lbot.tofu_geometry import (
    build_target_rotation_from_constraints,
    build_rotation_with_edge_dir,
    rotation_to_euler,
)

logger = logging.getLogger(__name__)


class KnifePrepareActionServer(Node):
    def __init__(self):
        super().__init__("knife_prepare_action_server")

        self.declare_parameter("arm_host", "192.168.10.21")
        self.declare_parameter("arm_type", "right")
        self.declare_parameter("ik_retry_count", 20)
        self.declare_parameter("arrival_tolerance_deg", 2.0)
        self.declare_parameter("arrival_timeout_s", 10.0)
        self.declare_parameter("joint_speed", 0.3)
        self.declare_parameter("joint_accel", 0.5)
        self.declare_parameter("fk_verify", False)

        self._tofu_state: TofuState | None = None
        self._tofu_lock = threading.Lock()
        self._tofu_event = threading.Event()

        self._action_server = ActionServer(
            self,
            MoveToPreparePose,
            "/move_to_prepare_pose",
            execute_callback=self._execute_callback,
            goal_callback=self._goal_callback,
            cancel_callback=self._cancel_callback,
        )

        self._sub = self.create_subscription(
            TofuState, "/tofu_state", self._on_tofu_state, 10
        )

    def _goal_callback(self, goal_request):
        return GoalResponse.ACCEPT

    def _cancel_callback(self, goal_handle):
        return CancelResponse.ACCEPT

    def _on_tofu_state(self, msg: TofuState):
        with self._tofu_lock:
            self._tofu_state = msg
        self._tofu_event.set()

    def _wait_for_tofu_state(self, timeout_s: float) -> TofuState | None:
        deadline = self.get_clock().now().nanoseconds / 1e9 + timeout_s
        while True:
            remaining = deadline - self.get_clock().now().nanoseconds / 1e9
            if remaining <= 0:
                return None
            with self._tofu_lock:
                state = self._tofu_state
            if state is not None and state.is_valid:
                return state
            self._tofu_event.clear()
            self._tofu_event.wait(timeout=min(remaining, 0.5))

    def _execute_callback(self, goal_handle):
        goal = goal_handle.request
        feedback = MoveToPreparePose.Feedback()
        result = MoveToPreparePose.Result()

        arm_host = self.get_parameter("arm_host").value
        arm_type = self.get_parameter("arm_type").value
        ik_retry_count = self.get_parameter("ik_retry_count").value
        arrival_tol = self.get_parameter("arrival_tolerance_deg").value
        arrival_timeout = self.get_parameter("arrival_timeout_s").value
        joint_speed = self.get_parameter("joint_speed").value
        joint_accel = self.get_parameter("joint_accel").value
        fk_verify = self.get_parameter("fk_verify").value

        arm = LbotArmAdapter(host=arm_host, arm=arm_type)

        # Step 1: Connect
        feedback.current_phase = "connecting"
        feedback.progress = 0.0
        goal_handle.publish_feedback(feedback)

        if not arm.connect():
            result.success = False
            result.message = "Failed to connect to Lbot"
            goal_handle.abort()
            return MoveToPreparePose.Result()

        try:
            # Step 2: Wait for valid tofu state
            feedback.current_phase = "waiting_tofu"
            feedback.progress = 0.1
            goal_handle.publish_feedback(feedback)

            target_pos = None
            target_eul = None

            if goal.use_vision:
                tofu = self._wait_for_tofu_state(goal.timeout_s)
                if tofu is None:
                    result.success = False
                    result.message = "No valid tofu state received within timeout"
                    goal_handle.abort()
                    return MoveToPreparePose.Result()
                target_pos = np.array([
                    tofu.tcp_target.x,
                    tofu.tcp_target.y,
                    tofu.tcp_target.z,
                ])
                if goal.edge_align:
                    edge_dir = np.array([
                        tofu.edge_dir.x,
                        tofu.edge_dir.y,
                        tofu.edge_dir.z,
                    ])
                    target_R = build_rotation_with_edge_dir(
                        goal.plane_angle_deg, edge_dir
                    )
                else:
                    target_R = build_target_rotation_from_constraints(
                        goal.plane_angle_deg
                    )
            else:
                p = goal.manual_target_pose.position
                target_pos = np.array([p.x, p.y, p.z])
                target_R = build_target_rotation_from_constraints(
                    goal.plane_angle_deg
                )

            target_eul = rotation_to_euler(target_R)

            # Step 4: IK
            feedback.current_phase = "computing_ik"
            feedback.progress = 0.3
            goal_handle.publish_feedback(feedback)

            joints = arm.solve_ik(target_pos, target_eul, num_retries=ik_retry_count)
            if joints is None:
                result.success = False
                result.message = "IK failed: no solution found"
                goal_handle.abort()
                return MoveToPreparePose.Result()

            # Step 5: FK verify (optional)
            if fk_verify:
                feedback.progress = 0.5
                goal_handle.publish_feedback(feedback)
                fk_result = arm.compute_fk(joints)
                if fk_result is not None:
                    fk_pos, fk_eul = fk_result
                    pos_err = np.linalg.norm(np.array(fk_pos) - target_pos) * 1000.0
                    logger.info(
                        "FK verify: pos_err=%.2fmm, target_eul=%s, fk_eul=%s",
                        pos_err,
                        target_eul,
                        fk_eul,
                    )

            # Step 6: Move
            feedback.current_phase = "moving"
            feedback.progress = 0.6
            feedback.current_joints = joints.tolist()
            goal_handle.publish_feedback(feedback)

            success = arm.move_to_joints(
                joints, speed=joint_speed, accel=joint_accel, block=True
            )
            if not success:
                result.success = False
                result.message = "Move command failed"
                goal_handle.abort()
                return MoveToPreparePose.Result()

            # Step 7: Verify arrival
            feedback.current_phase = "verifying"
            feedback.progress = 0.9
            goal_handle.publish_feedback(feedback)

            arrived, error_deg = arm.verify_arrival(
                joints,
                tolerance_deg=arrival_tol,
                timeout_s=arrival_timeout,
            )
            if not arrived:
                result.success = False
                result.message = f"Arrival verification failed: error={error_deg:.2f}deg"
                goal_handle.abort()
                return MoveToPreparePose.Result()

            # Step 8: Return success
            result.success = True
            result.reached_joints = joints.tolist()
            result.position_error_mm = 0.0
            reached_pose = Pose()
            reached_pose.position.x = float(target_pos[0])
            reached_pose.position.y = float(target_pos[1])
            reached_pose.position.z = float(target_pos[2])
            result.reached_tcp_pose = reached_pose
            result.message = "Success"
            goal_handle.succeed()
            return result

        finally:
            arm.disconnect()


def main(args=None):
    import rclpy
    rclpy.init(args=args)
    node = KnifePrepareActionServer()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()