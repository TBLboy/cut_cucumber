from __future__ import annotations

import signal
import threading
import time
import traceback

import rclpy
from dexbot_interfaces_mid.msg import ObjectState, ObjectStateArray
from rclpy.action import ActionServer, CancelResponse, GoalResponse
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node

from cuttofo_skill_common.perception.prompt_client import VisionPromptClient
from cuttofo_skill_interfaces.action import ExecuteTofuCutRound
from cuttofo_skill_tofu_second_cross_cut.tofu_second_cross_cut_config import workflow_defaults
from cuttofo_skill_tofu_second_cross_cut.tofu_second_cross_cut_workflow import (
    execute_second_cross_cut,
    workflow_summary,
)

g_exit_requested = False
_DEBUG_LOG_CONTAINER_CENTER_EACH_FRAME = True


def _handle_signal(sig, frame):
    global g_exit_requested
    g_exit_requested = True
    raise KeyboardInterrupt


class TofuSecondCrossCutNode(Node):
    def __init__(self):
        super().__init__("tofu_second_cross_cut_node")
        self._action_cb_group = ReentrantCallbackGroup()
        defaults = workflow_defaults()
        self.declare_parameter("rt_settle_delay_s", defaults["rt_settle_delay_s"])
        self.declare_parameter("service_timeout_s", defaults["service_timeout_s"])
        vision_defaults = dict(defaults.get("vision", {}))
        self.declare_parameter(
            "enable_container_tracking",
            bool(vision_defaults.get("enable_container_tracking", True)),
        )
        self.declare_parameter(
            "container_detection_prompt",
            str(vision_defaults.get("container_detection_prompt", "non-plastic ceramic bowl")),
        )
        self.declare_parameter(
            "restore_prompt",
            str(vision_defaults.get("restore_prompt", "ridged_tofu_block")),
        )
        self.declare_parameter(
            "objects_with_pose_topic",
            str(vision_defaults.get("objects_with_pose_topic", "/cuttofu/perception/objects_with_pose")),
        )
        self.declare_parameter(
            "container_class_keywords",
            str(
                vision_defaults.get(
                    "container_class_keywords", "non-plastic ceramic bowl,ceramic bowl,bowl"
                )
            ),
        )
        self.declare_parameter(
            "container_min_confidence",
            float(vision_defaults.get("min_confidence", 0.20)),
        )
        self.declare_parameter(
            "prompt_settle_sec",
            float(vision_defaults.get("prompt_settle_sec", 0.35)),
        )

        self._vision_lock = threading.Lock()
        self._latest_container_pose = None
        self._cached_container_pose = None
        self._latest_container_stamp_ns = 0
        self._container_msg_count = 0
        self._container_match_count = 0
        self._last_container_class_id = ""
        self._container_keywords = self._split_keywords(
            self.get_parameter("container_class_keywords").value
        )
        self._container_min_confidence = float(
            self.get_parameter("container_min_confidence").value
        )
        self._log_container_center_each_frame = _DEBUG_LOG_CONTAINER_CENTER_EACH_FRAME
        self._prompt_client = VisionPromptClient(self)
        objects_topic = str(self.get_parameter("objects_with_pose_topic").value)
        self._objects_sub = self.create_subscription(
            ObjectStateArray,
            objects_topic,
            self._objects_cb,
            10,
            callback_group=self._action_cb_group,
        )

        self._server = ActionServer(
            self,
            ExecuteTofuCutRound,
            "/tofu_second_cross_cut/execute",
            execute_callback=self._execute,
            goal_callback=lambda _: GoalResponse.ACCEPT,
            cancel_callback=lambda _: CancelResponse.ACCEPT,
            callback_group=self._action_cb_group,
        )
        self.get_logger().info(f"TofuSecondCrossCutNode ready: {workflow_summary()}")

    @staticmethod
    def _split_keywords(raw: str) -> list[str]:
        return [s.strip().lower() for s in str(raw).split(",") if s.strip()]

    @staticmethod
    def _pose_tuple(obj: ObjectState):
        px = float(obj.pose.position.x)
        py = float(obj.pose.position.y)
        pz = float(obj.pose.position.z)
        if abs(px) + abs(py) + abs(pz) < 1e-5:
            return None
        return (px, py, pz)

    def _is_container_candidate(self, obj: ObjectState) -> bool:
        if float(obj.confidence) < self._container_min_confidence:
            return False
        label = str(obj.class_id or "").strip().lower()
        if not label:
            return False
        if not self._container_keywords:
            return True
        return any(keyword in label for keyword in self._container_keywords)

    def _select_container(self, objects: list[ObjectState]):
        best_obj = None
        best_score = -1.0
        for obj in objects:
            if not self._is_container_candidate(obj):
                continue
            pose = self._pose_tuple(obj)
            if pose is None:
                continue
            score = float(obj.confidence)
            if score > best_score:
                best_score = score
                best_obj = obj
        return best_obj

    def _objects_cb(self, msg: ObjectStateArray):
        best_obj = self._select_container(list(msg.objects))
        if best_obj is None:
            with self._vision_lock:
                self._container_msg_count += 1
            return

        pose = self._pose_tuple(best_obj)
        if pose is None:
            with self._vision_lock:
                self._container_msg_count += 1
            return

        stamp_ns = 0
        try:
            stamp = msg.header.stamp
            stamp_ns = int(stamp.sec) * 1_000_000_000 + int(stamp.nanosec)
        except Exception:
            stamp_ns = 0

        with self._vision_lock:
            self._container_msg_count += 1
            self._container_match_count += 1
            self._latest_container_pose = pose
            self._cached_container_pose = pose
            self._latest_container_stamp_ns = stamp_ns
            self._last_container_class_id = str(best_obj.class_id or "")
        if self._log_container_center_each_frame:
            self.get_logger().info(
                "container frame center class=%r confidence=%.3f pos=(%.4f, %.4f, %.4f) stamp_ns=%d"
                % (
                    str(best_obj.class_id or ""),
                    float(best_obj.confidence),
                    float(pose[0]),
                    float(pose[1]),
                    float(pose[2]),
                    int(stamp_ns),
                )
            )

    def begin_container_tracking(self, *, prompt: str, settle_sec: float) -> bool:
        if not bool(self.get_parameter("enable_container_tracking").value):
            self.get_logger().info("Container tracking disabled by parameter")
            return True
        self._container_keywords = self._split_keywords(
            self.get_parameter("container_class_keywords").value
        )
        self._container_min_confidence = float(
            self.get_parameter("container_min_confidence").value
        )
        with self._vision_lock:
            self._latest_container_pose = None
            self._latest_container_stamp_ns = 0
            self._container_msg_count = 0
            self._container_match_count = 0
            self._last_container_class_id = ""
        ok = self._prompt_client.publish_prompt(prompt, source="second_cross_cut:container")
        if ok and settle_sec > 0.0:
            time.sleep(float(settle_sec))
        return ok

    def restore_tracking_prompt(self, prompt: str) -> bool:
        if not bool(self.get_parameter("enable_container_tracking").value):
            return True
        return self._prompt_client.publish_prompt(prompt, source="second_cross_cut:restore")

    def get_container_pose_state(self) -> dict:
        with self._vision_lock:
            latest = self._latest_container_pose
            cached = self._cached_container_pose
            return {
                "latest_pose": None if latest is None else tuple(latest),
                "cached_pose": None if cached is None else tuple(cached),
                "latest_stamp_ns": int(self._latest_container_stamp_ns),
                "message_count": int(self._container_msg_count),
                "match_count": int(self._container_match_count),
                "last_class_id": self._last_container_class_id,
            }

    def get_container_target(self, offset_xyz) -> tuple[tuple[float, float, float] | None, str]:
        with self._vision_lock:
            latest = self._latest_container_pose
            cached = self._cached_container_pose
        source = ""
        base_pose = None
        if latest is not None:
            base_pose = latest
            source = "latest"
        elif cached is not None:
            base_pose = cached
            source = "cached"
        if base_pose is None:
            return None, "missing"
        ox, oy, oz = (float(v) for v in offset_xyz)
        target = (
            float(base_pose[0]) + ox,
            float(base_pose[1]) + oy,
            float(base_pose[2]) + oz,
        )
        return target, source

    def _execute(self, goal_handle):
        feedback = ExecuteTofuCutRound.Feedback()
        try:

            def feedback_cb(stage, progress, waypoint_index, waypoint_count, waiting_for_resume=False, round_index=2):
                feedback.current_stage = stage
                feedback.progress = float(progress)
                feedback.waypoint_index = int(waypoint_index)
                feedback.waypoint_count = int(waypoint_count)
                feedback.waiting_for_resume = bool(waiting_for_resume)
                feedback.round_index = int(round_index)
                goal_handle.publish_feedback(feedback)

            def _stop_event() -> bool:
                return g_exit_requested or not rclpy.ok() or bool(goal_handle.is_cancel_requested)

            result = execute_second_cross_cut(
                goal_handle.request,
                self,
                feedback_cb,
                stop_event=_stop_event,
            )
        except Exception as exc:
            self.get_logger().error(f"Second cross cut internal error: {exc}\n{traceback.format_exc()}")
            result = ExecuteTofuCutRound.Result()
            result.success = False
            result.message = f"Internal error: {exc}"
            result.error_code = 3352
            goal_handle.abort()
            return result

        if result.success:
            goal_handle.succeed()
        else:
            goal_handle.abort()
        return result


def main(args=None):
    signal.signal(signal.SIGINT, _handle_signal)
    signal.signal(signal.SIGTERM, _handle_signal)
    rclpy.init(args=args, signal_handler_options=rclpy.SignalHandlerOptions.NO)
    node = TofuSecondCrossCutNode()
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
