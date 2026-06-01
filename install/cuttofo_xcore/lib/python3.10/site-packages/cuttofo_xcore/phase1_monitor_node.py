"""Phase1 knife-grab monitor node.

Two-process conductor: subscribes to /task/phase1_complete. When the signal
arrives, starts dual_xcore_controllers (arm service layer), then spawns the
full Phase2+ launch. This ensures Phase2 has a fresh arm controller and
vision pipeline — fully isolated from the grab process that just died.

Architecture:
  Process A (grab): lifecycle wrapper → all nodes die → broadcast signal → exit
  Process B (Phase2): arm controller → vision → cut pipeline
  Communication: ONLY /task/phase1_complete (Bool)
"""

from __future__ import annotations

import subprocess
import sys
import time

import rclpy
from rclpy.node import Node
from std_msgs.msg import Bool


class Phase1MonitorNode(Node):
    def __init__(self):
        super().__init__("phase1_monitor_node")

        self.declare_parameter("wait_before_launch_s", 0.5)
        self.declare_parameter("phase2_start_phase", "PHASE_2_MOVE_TO_PREPARE")

        self.wait_s = float(self.get_parameter("wait_before_launch_s").value)
        self.start_phase = str(self.get_parameter("phase2_start_phase").value)

        self._complete_sub = self.create_subscription(
            Bool, "/task/phase1_complete", self._on_complete, 10
        )
        self.triggered = False

        self.get_logger().info(
            "Phase1 Monitor ready: waiting for /task/phase1_complete=true"
        )
        self.get_logger().info(
            f"Will launch arm controller + Phase2 after {self.wait_s:.1f}s delay"
        )

    def _on_complete(self, msg: Bool):
        if not msg.data or self.triggered:
            return
        self.triggered = True
        self.get_logger().info(
            f"Phase1 complete! Waiting {self.wait_s:.1f}s for resource release..."
        )


def main(args=None):
    rclpy.init(args=args)
    node = Phase1MonitorNode()
    try:
        while rclpy.ok() and not node.triggered:
            rclpy.spin_once(node, timeout_sec=0.2)
    except KeyboardInterrupt:
        pass
    finally:
        if rclpy.ok() and not node.triggered:
            node.destroy_node()
            rclpy.shutdown()

    if not node.triggered:
        return

    wait_s = node.wait_s
    start_phase = node.start_phase

    time.sleep(wait_s)

    node.get_logger().info("Phase2 starting: arm controller first...")
    node.destroy_node()
    rclpy.shutdown()

    arm_ctrl = subprocess.Popen([
        "ros2", "launch", "dexbot_bringup", "dual_xcore_controllers.launch.py",
        "arm_r_robot_ip:=192.168.2.161",
        "arm_l_robot_ip:=192.168.2.160",
        "enable_internal_hand:=false",
    ])
    print("[Monitor] Arm controller launched (pid={})".format(arm_ctrl.pid))
    print("[Monitor] Waiting 3s for SDK initialization...")
    time.sleep(3.0)

    print("[Monitor] Launching Phase2...")
    cmd = [
        "ros2", "launch", "cuttofo_xcore", "cuttofu_phase2.launch.py",
        f"start_phase:={start_phase}",
    ]
    try:
        subprocess.run(cmd)
    except KeyboardInterrupt:
        pass
    finally:
        if arm_ctrl.poll() is None:
            print("[Monitor] Stopping arm controller...")
            arm_ctrl.terminate()
            try:
                arm_ctrl.wait(timeout=10.0)
            except subprocess.TimeoutExpired:
                arm_ctrl.kill()
                arm_ctrl.wait()
            print("[Monitor] Arm controller stopped.")
        print("[Monitor] Done.")
