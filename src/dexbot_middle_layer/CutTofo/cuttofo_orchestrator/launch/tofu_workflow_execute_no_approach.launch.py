"""豆腐切割：跳过拔刀(handle_approach)，从 prepare first_cut 开始。

适用刀已抓稳、只需走预备→横切→竖切全流程。

两终端示例:
  T1: ros2 launch cuttofu_vision vision_bringup.launch.py ...
  T2: ros2 launch cuttofo_orchestrator tofu_workflow_execute_no_approach.launch.py

仅起技能、不跑编排:
  ros2 launch cuttofo_orchestrator tofu_workflow_execute_no_approach.launch.py run_orchestrator:=false
"""

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import (
    DeclareLaunchArgument,
    EmitEvent,
    IncludeLaunchDescription,
    RegisterEventHandler,
    SetEnvironmentVariable,
    TimerAction,
)
from launch.conditions import IfCondition
from launch.event_handlers import OnProcessExit
from launch.events import Shutdown
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    pkg_share = get_package_share_directory("cuttofo_orchestrator")
    skills_bringup_launch = os.path.join(
        pkg_share, "launch", "tofu_skills_bringup_no_approach.launch.py"
    )
    workflow_yaml = os.path.join(pkg_share, "config", "tofu_workflow_no_approach_params.yaml")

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
            on_exit=[
                EmitEvent(event=Shutdown(reason="tofu workflow (no approach) orchestration finished"))
            ],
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
                description="false = only skill servers (no workflow run).",
            ),
            DeclareLaunchArgument(
                "include_tofu_state",
                default_value="false",
                description="Optional legacy tofu_state_node; dedicated tofu_perception_node is started in skills bringup.",
            ),
            DeclareLaunchArgument(
                "orchestrator_startup_delay_sec",
                default_value="2.0",
                description="Wait before starting workflow (skill nodes + xCore should be up).",
            ),
            SetEnvironmentVariable(
                name="CUTTOFO_WORKFLOW_CONFIG",
                value=workflow_yaml,
            ),
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(skills_bringup_launch),
            ),
            tofu_state_node,
            TimerAction(
                period=LaunchConfiguration("orchestrator_startup_delay_sec"),
                actions=[orchestrator, shutdown_on_orchestrator_exit],
            ),
        ]
    )
