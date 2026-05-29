"""Full CutTofo workflow: all skill servers + optional tofu_state + orchestrator.

Normal use (two terminals):
  T1: ros2 launch cuttofu_vision vision_bringup.launch.py ...
  T2: ros2 launch cuttofo_orchestrator tofu_workflow_execute.launch.py

Segment debug (same T1 vision, T2 without orchestrator):
  ros2 launch cuttofo_orchestrator tofu_workflow_execute.launch.py run_orchestrator:=false
  # equivalent to skills_bringup.launch.py
"""

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, EmitEvent, IncludeLaunchDescription, RegisterEventHandler
from launch.conditions import IfCondition
from launch.event_handlers import OnProcessExit
from launch.events import Shutdown
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    share = get_package_share_directory
    skills_bringup_launch = os.path.join(
        share("cuttofo_orchestrator"), "launch", "skills_bringup.launch.py"
    )

    run_orchestrator = LaunchConfiguration("run_orchestrator")
    include_tofu_state = LaunchConfiguration("include_tofu_state")

    orchestrator = Node(
        package="cuttofo_orchestrator",
        executable="tofu_task_orchestrator",
        name="tofu_task_orchestrator",
        output="screen",
        parameters=[{"mode": "tofu_workflow"}],
        condition=IfCondition(run_orchestrator),
    )

    shutdown_on_orchestrator_exit = RegisterEventHandler(
        OnProcessExit(
            target_action=orchestrator,
            on_exit=[EmitEvent(event=Shutdown(reason="tofu workflow orchestration finished"))],
        ),
        condition=IfCondition(run_orchestrator),
    )

    tofu_state_node = Node(
        package="cuttofo_xcore",
        executable="tofu_state_node",
        name="tofu_state_node",
        output="screen",
        parameters=[{"class_filter": "tofu"}],
        condition=IfCondition(include_tofu_state),
    )

    return LaunchDescription(
        [
            DeclareLaunchArgument(
                "run_orchestrator",
                default_value="true",
                description="false = only skill servers (same as skills_bringup.launch.py).",
            ),
            DeclareLaunchArgument(
                "include_tofu_state",
                default_value="false",
                description="Optional legacy tofu_state_node (prepare uses in-process VisionGeometryTracker).",
            ),
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(skills_bringup_launch),
            ),
            tofu_state_node,
            orchestrator,
            shutdown_on_orchestrator_exit,
        ]
    )
