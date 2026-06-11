"""Full CutTofo workflow v2: standard tofu workflow with second_cross_cut replacing round_2."""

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
    share = get_package_share_directory
    pkg_share = share("cuttofo_orchestrator")
    skills_bringup_launch = os.path.join(pkg_share, "launch", "skills_bringup_v2.launch.py")
    vision_bringup_launch = os.path.join(
        share("cuttofu_vision"), "launch", "vision_bringup.launch.py"
    )
    task_visualizer_launch = os.path.join(
        share("cuttofo_task_visualizer"), "launch", "task_visualizer.launch.py"
    )
    perception_launch = os.path.join(
        share("cuttofo_skill_tofu_perception"), "launch", "tofu_perception.launch.py"
    )
    workflow_yaml = os.path.join(pkg_share, "config", "tofu_workflow_v2_params.yaml")

    run_orchestrator = LaunchConfiguration("run_orchestrator")
    include_tofu_state = LaunchConfiguration("include_tofu_state")
    include_tofu_perception = LaunchConfiguration("include_tofu_perception")
    orchestrator_startup_delay_sec = LaunchConfiguration("orchestrator_startup_delay_sec")
    workflow_entry = LaunchConfiguration("workflow_entry")

    orchestrator_node = Node(
        package="cuttofo_orchestrator",
        executable="tofu_task_orchestrator",
        name="tofu_task_orchestrator",
        output="screen",
        parameters=[{"mode": "tofu_workflow", "workflow_entry": workflow_entry}],
        condition=IfCondition(run_orchestrator),
    )

    orchestrator = TimerAction(
        period=orchestrator_startup_delay_sec,
        actions=[orchestrator_node],
        condition=IfCondition(run_orchestrator),
    )

    shutdown_on_orchestrator_exit = RegisterEventHandler(
        OnProcessExit(
            target_action=orchestrator_node,
            on_exit=[EmitEvent(event=Shutdown(reason="tofu workflow v2 orchestration finished"))],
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

    tofu_perception = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(perception_launch),
        launch_arguments={
            "enable_vision": "false",
            "enable_rviz": "false",
            "enable_task_visualizer": "false",
        }.items(),
        condition=IfCondition(include_tofu_perception),
    )

    vision_bringup = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(vision_bringup_launch),
        launch_arguments={
            "tofu_config_name": "tofu_vision_params.yaml",
            "show_camera_display": LaunchConfiguration("show_camera_display"),
            "rs_color_profile": LaunchConfiguration("rs_color_profile"),
            "rs_depth_profile": LaunchConfiguration("rs_depth_profile"),
            "depth_qos_reliable": LaunchConfiguration("depth_qos_reliable"),
            "enable_tofu_state": "false",
        }.items(),
    )

    task_visualizer = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(task_visualizer_launch),
        launch_arguments={
            "state_topic": "/cuttofu/perception/tofu_state",
            "marker_topic": "/cuttofu/perception/task_visualization",
            "enable_realsense": "false",
            "enable_joint_gui": "false",
        }.items(),
    )

    return LaunchDescription(
        [
            DeclareLaunchArgument(
                "run_orchestrator",
                default_value="true",
                description="false = only skill servers + vision for workflow v2.",
            ),
            DeclareLaunchArgument(
                "include_tofu_state",
                default_value="false",
                description="Optional legacy tofu_state_node; dedicated tofu_perception_node stays off until handle_approach finishes.",
            ),
            DeclareLaunchArgument(
                "include_tofu_perception",
                default_value="false",
                description="Start dedicated tofu_perception_node immediately; keep false for the normal one-click tofu flow.",
            ),
            DeclareLaunchArgument(
                "show_camera_display",
                default_value="true",
                description="Show RealSense camera display windows.",
            ),
            DeclareLaunchArgument(
                "rs_color_profile",
                default_value="424x240x15",
                description="RealSense color stream profile: W,H,FPS.",
            ),
            DeclareLaunchArgument(
                "rs_depth_profile",
                default_value="640x480x15",
                description="RealSense depth stream profile: W,H,FPS.",
            ),
            DeclareLaunchArgument(
                "depth_qos_reliable",
                default_value="false",
                description="Use RELIABLE QoS for depth subscriber (default BEST_EFFORT).",
            ),
            DeclareLaunchArgument(
                "orchestrator_startup_delay_sec",
                default_value="2.0",
                description="Delay before starting the v2 orchestrator.",
            ),
            DeclareLaunchArgument(
                "workflow_entry",
                default_value="full",
                description="Named workflow entry: full | no_approach | second_cut_prepare | second_cross_cut | vertical_cut_prepare.",
            ),
            SetEnvironmentVariable(
                name="CUTTOFO_WORKFLOW_CONFIG",
                value=workflow_yaml,
            ),
            vision_bringup,
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(skills_bringup_launch),
            ),
            tofu_state_node,
            tofu_perception,
            task_visualizer,
            orchestrator,
            shutdown_on_orchestrator_exit,
        ]
    )
