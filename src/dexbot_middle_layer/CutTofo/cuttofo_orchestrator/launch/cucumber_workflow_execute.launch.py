"""仅黄瓜切割：技能节点 + 编排后退出（视觉在 skill 内订阅，无需 tofu_state_node）。

与豆腐全流程分开，避免误跑豆腐阶段。

两终端示例:
  T1: ros2 launch cuttofu_vision vision_bringup.launch.py
  T2: ros2 launch cuttofo_orchestrator cucumber_workflow_execute.launch.py

仅起技能、不跑编排:
  ros2 launch cuttofo_orchestrator cucumber_workflow_execute.launch.py run_orchestrator:=false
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
    skills_bringup_launch = os.path.join(pkg_share, "launch", "cucumber_skills_bringup.launch.py")
    cucumber_workflow_yaml = os.path.join(pkg_share, "config", "cucumber_workflow_params.yaml")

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
            on_exit=[EmitEvent(event=Shutdown(reason="cucumber workflow orchestration finished"))],
        ),
        condition=IfCondition(run_orchestrator),
    )

    tofu_state_node = Node(
        package="cuttofo_xcore",
        executable="tofu_state_node",
        name="tofu_state_node",
        output="screen",
        parameters=[{"class_filter": "cucumber"}],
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
                description="Optional legacy tofu_state_node (cucumber flow does not require tofu_perception).",
            ),
            SetEnvironmentVariable(
                name="CUTTOFO_WORKFLOW_CONFIG",
                value=cucumber_workflow_yaml,
            ),
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(skills_bringup_launch),
            ),
            tofu_state_node,
            orchestrator,
            shutdown_on_orchestrator_exit,
        ]
    )
