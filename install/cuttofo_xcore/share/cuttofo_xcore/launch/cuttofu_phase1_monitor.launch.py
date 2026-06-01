"""Launch Phase1 knife-grab monitor (orchestrator / two-process conductor).

Only the lightweight monitor node is started — no camera, SAM3, or
robot control resources are consumed.

When /task/phase1_complete=true is received, the monitor:
  1. Waits 0.5s for grab subprocess cleanup
  2. Starts dual_xcore_controllers (arm service layer)
  3. Spawns cuttofu_phase2.launch.py (fresh vision pipeline + cut pipeline)

Two processes are fully isolated — zero shared nodes, single-topic communication.
"""

from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package="cuttofo_xcore",
            executable="phase1_monitor_node",
            name="phase1_monitor_node",
            output="screen",
            parameters=[{
                "wait_before_launch_s": 0.5,
                "phase2_start_phase": "PHASE_2_MOVE_TO_PREPARE",
            }],
        ),
    ])
