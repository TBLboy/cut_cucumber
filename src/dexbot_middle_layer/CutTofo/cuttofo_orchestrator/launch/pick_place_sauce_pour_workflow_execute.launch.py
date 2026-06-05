"""抓小料 → 浇汁 串联流程：技能节点 + 编排后退出。

两终端示例:
  T1: ros2 launch cuttofu_vision vision_bringup.launch.py
  T2: ros2 launch cuttofo_orchestrator pick_place_sauce_pour_workflow_execute.launch.py

仅起技能、不跑编排:
  ros2 launch cuttofo_orchestrator pick_place_sauce_pour_workflow_execute.launch.py run_orchestrator:=false
"""

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, EmitEvent, IncludeLaunchDescription, RegisterEventHandler, SetEnvironmentVariable
from launch.conditions import IfCondition
from launch.event_handlers import OnProcessExit
from launch.events import Shutdown
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    pkg_share = get_package_share_directory("cuttofo_orchestrator")
    skills_bringup_launch = os.path.join(
        pkg_share, "launch", "pick_place_sauce_pour_skills_bringup.launch.py"
    )
    workflow_yaml = os.path.join(
        pkg_share, "config", "pick_place_sauce_pour_workflow_params.yaml"
    )

    run_orchestrator = LaunchConfiguration("run_orchestrator")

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
            on_exit=[
                EmitEvent(
                    event=Shutdown(
                        reason="pick_place + sauce_pour workflow orchestration finished"
                    )
                )
            ],
        ),
        condition=IfCondition(run_orchestrator),
    )

    return LaunchDescription(
        [
            DeclareLaunchArgument(
                "run_orchestrator",
                default_value="true",
                description="false = only skill servers (no workflow run).",
            ),
            SetEnvironmentVariable(
                name="CUTTOFO_WORKFLOW_CONFIG",
                value=workflow_yaml,
            ),
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(skills_bringup_launch),
            ),
            orchestrator,
            shutdown_on_orchestrator_exit,
        ]
    )
