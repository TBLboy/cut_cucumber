"""Phase1 grab-knife lifecycle wrapper node.

Launches cuttofu_phase1_grab_internal.launch.py as a single subprocess containing
ALL grab resources (RealSense camera + SAM3 + pose_estimator + recognition +
monitor + follow). Waits for /task/phase1_complete, kills the subprocess
(all grab nodes die atomically), broadcasts /task/phase1_complete at 1Hz for
5 seconds, then self-exits.

This enables clean two-process isolation:
  Process A (grab): all nodes live and die together in one subprocess
  Process B (Phase2): fresh instances after grab is fully cleaned up
  Communication: ONLY /task/phase1_complete Bool topic
"""

from __future__ import annotations

import os
import signal
import subprocess
import sys
import time

import rclpy
from rclpy.node import Node
from std_msgs.msg import Bool


def _pkg_root() -> str:
    """Resolve workspace root relative to this file's installed or source location."""
    this_file = os.path.dirname(os.path.abspath(__file__))
    candidate = this_file
    for _ in range(10):
        parent = os.path.dirname(candidate)
        if os.path.basename(parent) == "cuttofo_xcore":
            grandparent = os.path.dirname(parent)
            if os.path.basename(grandparent) in ("src", "install"):
                return os.path.dirname(grandparent)
        candidate = parent
    return os.path.expanduser("~/Project/dexbot_ros2_ws")


class Phase1GrabLifecycleNode(Node):
    def __init__(self):
        super().__init__("phase1_grab_lifecycle")

        self.declare_parameter("wait_before_broadcast_s", 0.5)
        self.declare_parameter("broadcast_duration_s", 5.0)
        self.declare_parameter("broadcast_rate_hz", 1.0)
        self.declare_parameter("arm_type", "right")
        self.declare_parameter("robot_ip", "192.168.2.161")
        self.declare_parameter("calibration_file", "")
        self.declare_parameter("xcore_sdk_root", "")
        self.declare_parameter("sam3_text_prompt", "wooden cleaver handle")
        self.declare_parameter("sam3_detection_rate", 5.0)
        self.declare_parameter("sam3_detection_threshold", 0.30)
        self.declare_parameter("pose_smoothing_alpha", 0.5)
        self.declare_parameter("recognition_auto_start_delay_sec", 1.0)
        self.declare_parameter("handle_keywords", "wooden cleaver handle,handle,cleaver handle")
        self.declare_parameter("lock_min_samples", 6)
        self.declare_parameter("hand_o6_close_degrees_csv", "0,0,80,0,0,0")
        self.declare_parameter("post_grasp_tcp_plus_y_m", 0.35)
        self.declare_parameter("post_grasp_follow_sleep_sec", 0.0)
        self.declare_parameter("post_grasp_joint_home_rad_csv",
            "0.6771874035628581,1.457569969100333,-1.8302559944183567,"
            "1.502017901325063,1.335380130230057,0.3556589584147424,0.7204762615021582"
        )
        self.declare_parameter("target_x_compensation_m", -0.03)
        self.declare_parameter("target_y_compensation_m", -0.02)
        self.declare_parameter("target_z_compensation_m", 0.01)
        self.declare_parameter("y_before_handle_m", 0.13)
        self.declare_parameter("z_before_handle_m", 0.05)
        self.declare_parameter("y_step_after_z_m", 0.11)
        self.declare_parameter("follow_min_interval_sec", 1.6)
        self.declare_parameter("post_reach_sleep_before_next_target_sec", 1.55)
        self.declare_parameter("follow_batch_inter_sleep_sec", 0.05)
        self.declare_parameter("sequence_start_tcp_wait_sec", 3.0)
        self.declare_parameter("wait_follow_segment_done_timeout_sec", 180.0)
        self.declare_parameter("wait_follow_segment_done_max_retries", 80)
        self.declare_parameter("post_sequence_o6_grasp_enable", True)
        self.declare_parameter("vel_scale", 0.10)
        self.declare_parameter("accel_scale", 0.10)
        self.declare_parameter("min_move_interval_sec", 1.5)
        self.declare_parameter("hand_o6_settle_sec", 0.45)
        self.declare_parameter("sequence_inter_waypoint_sleep_sec", 0.05)
        self.declare_parameter("cartesian_interp_steps", 12)
        self.declare_parameter("sdk_ik_pos_tol_m", 0.005)

        self._wait_s = float(self.get_parameter("wait_before_broadcast_s").value)
        self._broadcast_dur = float(self.get_parameter("broadcast_duration_s").value)
        self._broadcast_hz = float(self.get_parameter("broadcast_rate_hz").value)

        arm_type = str(self.get_parameter("arm_type").value).strip()
        robot_ip = str(self.get_parameter("robot_ip").value).strip()

        from cuttofo_xcore.ar5_toolbox_paths import default_hand_eye_calibration_file, find_ws_root

        calib_default = default_hand_eye_calibration_file(find_ws_root())
        calib = str(self.get_parameter("calibration_file").value).strip() or calib_default

        sdk_default = os.path.join(pkg, "src", "dexbot_bottom_layer", "dexbot_bottom_layer",
                                    "xcoresdk_python-v0.5.1.ar_12")
        sdk = str(self.get_parameter("xcore_sdk_root").value).strip() or sdk_default

        sam3_text_prompt = str(self.get_parameter("sam3_text_prompt").value).strip()
        sam3_detection_rate = float(self.get_parameter("sam3_detection_rate").value)
        sam3_detection_threshold = float(self.get_parameter("sam3_detection_threshold").value)
        pose_smoothing_alpha = float(self.get_parameter("pose_smoothing_alpha").value)
        recognition_auto_start_delay_sec = float(
            self.get_parameter("recognition_auto_start_delay_sec").value
        )
        handle_keywords = str(self.get_parameter("handle_keywords").value).strip()
        lock_min_samples = int(self.get_parameter("lock_min_samples").value)
        hand_o6 = str(self.get_parameter("hand_o6_close_degrees_csv").value).strip()
        post_y = float(self.get_parameter("post_grasp_tcp_plus_y_m").value)
        post_grasp_follow_sleep_sec = float(self.get_parameter("post_grasp_follow_sleep_sec").value)
        post_joints = str(self.get_parameter("post_grasp_joint_home_rad_csv").value).strip()
        comp_x = float(self.get_parameter("target_x_compensation_m").value)
        comp_y = float(self.get_parameter("target_y_compensation_m").value)
        comp_z = float(self.get_parameter("target_z_compensation_m").value)
        y_before = float(self.get_parameter("y_before_handle_m").value)
        z_before = float(self.get_parameter("z_before_handle_m").value)
        y_step = float(self.get_parameter("y_step_after_z_m").value)
        follow_min_interval = float(self.get_parameter("follow_min_interval_sec").value)
        post_reach_gap = float(self.get_parameter("post_reach_sleep_before_next_target_sec").value)
        follow_batch_inter_sleep = float(self.get_parameter("follow_batch_inter_sleep_sec").value)
        sequence_start_wait = float(self.get_parameter("sequence_start_tcp_wait_sec").value)
        wait_done_timeout = float(self.get_parameter("wait_follow_segment_done_timeout_sec").value)
        wait_done_retries = int(self.get_parameter("wait_follow_segment_done_max_retries").value)
        post_sequence_o6_grasp_enable = str(
            self.get_parameter("post_sequence_o6_grasp_enable").value
        ).strip()
        vel = float(self.get_parameter("vel_scale").value)
        accel = float(self.get_parameter("accel_scale").value)
        min_int = float(self.get_parameter("min_move_interval_sec").value)
        hand_o6_settle_sec = float(self.get_parameter("hand_o6_settle_sec").value)
        sequence_inter_waypoint_sleep_sec = float(
            self.get_parameter("sequence_inter_waypoint_sleep_sec").value
        )
        cartesian_interp_steps = int(self.get_parameter("cartesian_interp_steps").value)
        sdk_ik_pos_tol_m = float(self.get_parameter("sdk_ik_pos_tol_m").value)

        self._done = False
        self._subprocess: subprocess.Popen | None = None
        self._subprocess_pgid: int | None = None

        self._complete_sub = self.create_subscription(
            Bool, "/task/phase1_complete", self._on_complete, 10
        )
        self._broadcast_pub = self.create_publisher(
            Bool, "/task/phase1_complete", 10
        )

        cmd = [
            "ros2", "launch", "cuttofo_xcore", "cuttofu_phase1_grab_internal.launch.py",
            f"arm_type:={arm_type}",
            f"robot_ip:={robot_ip}",
            f"calibration_file:={calib}",
            f"xcore_sdk_root:={sdk}",
            f"sam3_text_prompt:={sam3_text_prompt}",
            f"sam3_detection_rate:={sam3_detection_rate}",
            f"sam3_detection_threshold:={sam3_detection_threshold}",
            f"pose_smoothing_alpha:={pose_smoothing_alpha}",
            f"recognition_auto_start_delay_sec:={recognition_auto_start_delay_sec}",
            f"handle_keywords:={handle_keywords}",
            f"lock_min_samples:={lock_min_samples}",
            f"hand_o6_close_degrees_csv:={hand_o6}",
            f"post_grasp_tcp_plus_y_m:={post_y}",
            f"post_grasp_follow_sleep_sec:={post_grasp_follow_sleep_sec}",
            f"post_grasp_joint_home_rad_csv:={post_joints}",
            f"target_x_compensation_m:={comp_x}",
            f"target_y_compensation_m:={comp_y}",
            f"target_z_compensation_m:={comp_z}",
            f"y_before_handle_m:={y_before}",
            f"z_before_handle_m:={z_before}",
            f"y_step_after_z_m:={y_step}",
            f"follow_min_interval_sec:={follow_min_interval}",
            f"post_reach_sleep_before_next_target_sec:={post_reach_gap}",
            f"follow_batch_inter_sleep_sec:={follow_batch_inter_sleep}",
            f"sequence_start_tcp_wait_sec:={sequence_start_wait}",
            f"wait_follow_segment_done_timeout_sec:={wait_done_timeout}",
            f"wait_follow_segment_done_max_retries:={wait_done_retries}",
            f"post_sequence_o6_grasp_enable:={post_sequence_o6_grasp_enable}",
            f"vel_scale:={vel}",
            f"accel_scale:={accel}",
            f"min_move_interval_sec:={min_int}",
            f"hand_o6_settle_sec:={hand_o6_settle_sec}",
            f"sequence_inter_waypoint_sleep_sec:={sequence_inter_waypoint_sleep_sec}",
            f"cartesian_interp_steps:={cartesian_interp_steps}",
            f"sdk_ik_pos_tol_m:={sdk_ik_pos_tol_m}",
        ]
        self.get_logger().info(f"Launching grab subprocess: {' '.join(cmd)}")
        env = os.environ.copy()
        env["DEXBOT_XCORE_SDK_ROOT"] = sdk
        self._subprocess = subprocess.Popen(cmd, env=env, start_new_session=True)
        self._subprocess_pgid = os.getpgid(self._subprocess.pid)
        self.get_logger().info("Grab subprocess started, waiting for /task/phase1_complete...")

    def _on_complete(self, msg: Bool):
        if msg.data and not self._done:
            self._done = True
            self.get_logger().info("Received /task/phase1_complete=true")

    def broadcast_completion(self):
        self.get_logger().info(
            f"Broadcasting /task/phase1_complete at {self._broadcast_hz:.1f}Hz "
            f"for {self._broadcast_dur:.1f}s..."
        )
        msg = Bool(data=True)
        interval = 1.0 / self._broadcast_hz
        deadline = time.monotonic() + self._broadcast_dur
        while time.monotonic() < deadline and rclpy.ok():
            self._broadcast_pub.publish(msg)
            time.sleep(interval)
        self.get_logger().info("Broadcast complete.")


def _signal_process_group(pgid: int | None, sig: signal.Signals) -> bool:
    if pgid is None:
        return False
    try:
        os.killpg(pgid, sig)
        return True
    except ProcessLookupError:
        return False


def _wait_process_group_exit(proc: subprocess.Popen | None, pgid: int | None, timeout_s: float) -> bool:
    deadline = time.monotonic() + timeout_s
    while time.monotonic() < deadline:
        if proc is not None and proc.poll() is None:
            time.sleep(0.1)
            continue
        if pgid is None:
            return True
        try:
            os.killpg(pgid, 0)
        except ProcessLookupError:
            return True
        time.sleep(0.1)
    return False


def _force_kill_process_group(proc: subprocess.Popen | None, pgid: int | None):
    if _signal_process_group(pgid, signal.SIGKILL):
        _wait_process_group_exit(proc, pgid, timeout_s=3.0)
        return

    if proc is not None and proc.poll() is None:
        proc.kill()
        try:
            proc.wait(timeout=3.0)
        except subprocess.TimeoutExpired:
            pass


def _kill_subprocess_tree(proc: subprocess.Popen | None, pgid: int | None):
    if proc is None and pgid is None:
        return

    # ros2 launch exits before all child nodes in some shutdown paths. Signal the
    # whole process group so camera/SAM/GPU/CAN resources are released together.
    try:
        if _signal_process_group(pgid, signal.SIGINT):
            if _wait_process_group_exit(proc, pgid, timeout_s=8.0):
                return

        if _signal_process_group(pgid, signal.SIGTERM):
            if _wait_process_group_exit(proc, pgid, timeout_s=5.0):
                return

        _force_kill_process_group(proc, pgid)
    except KeyboardInterrupt:
        # A second Ctrl+C during cleanup must not leave child nodes alive.
        _force_kill_process_group(proc, pgid)


def main(args=None):
    rclpy.init(args=args)
    node = None
    try:
        node = Phase1GrabLifecycleNode()
        while rclpy.ok() and not node._done:
            rclpy.spin_once(node, timeout_sec=0.5)
    except KeyboardInterrupt:
        pass

    if node is None:
        if rclpy.ok():
            rclpy.shutdown()
        return

    # Always kill the subprocess tree, whether normal completion or Ctrl+C
    proc = node._subprocess
    pgid = node._subprocess_pgid
    node.get_logger().info(
        f"Killing grab subprocess tree "
        f"(pid={proc.pid if proc else 'N/A'}, pgid={pgid if pgid else 'N/A'})..."
    )
    _kill_subprocess_tree(proc, pgid)
    node.get_logger().info("Grab subprocess tree killed. All camera/SAM3/pose_est/nodes released.")

    if node._done:
        # Normal completion: broadcast /task/phase1_complete before exiting
        time.sleep(node._wait_s)
        node.broadcast_completion()
        node.get_logger().info("Phase1 Grab Lifecycle: exiting.")
    else:
        # Ctrl+C or other interrupt: skip broadcast, just clean up
        node.get_logger().info("Phase1 Grab Lifecycle: interrupted, exiting without broadcast.")

    node.destroy_node()
    rclpy.shutdown()
    sys.exit(0)


if __name__ == "__main__":
    main()
