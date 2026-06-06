"""Launch raw vision + tofu perception skill.

Standalone skill test:
  ros2 launch cuttofo_skill_tofu_perception tofu_perception.launch.py

Vision already running:
  ros2 launch cuttofo_skill_tofu_perception tofu_perception.launch.py enable_vision:=false
"""

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    perception_share = get_package_share_directory("cuttofo_skill_tofu_perception")
    viz_share = get_package_share_directory("cuttofo_task_visualizer")
    vision_share = get_package_share_directory("cuttofu_vision")
    perception_params = os.path.join(perception_share, "config", "tofu_perception_params.yaml")
    tofu_vision_params = os.path.join(perception_share, "config", "tofu_vision_params.yaml")
    viz_params = os.path.join(viz_share, "config", "task_visualizer_params.yaml")

    enable_vision = LaunchConfiguration("enable_vision")
    enable_rviz = LaunchConfiguration("enable_rviz")
    enable_task_visualizer = LaunchConfiguration("enable_task_visualizer")

    return LaunchDescription(
        [
            DeclareLaunchArgument(
                "enable_vision",
                default_value="true",
                description="Launch cuttofu_vision raw stack (RealSense + SAM3 + pose_estimator).",
            ),
            DeclareLaunchArgument(
                "enable_rviz",
                default_value="true",
                description="Launch full RViz display (robot model + markers + hand-eye TF).",
            ),
            DeclareLaunchArgument(
                "enable_task_visualizer",
                default_value="false",
                description="Launch marker-only task_visualizer_node when enable_rviz:=false.",
            ),
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    os.path.join(vision_share, "launch", "vision_bringup.launch.py")
                ),
                launch_arguments={
                    "vision_param_file": tofu_vision_params,
                    "show_camera_display": "false",
                }.items(),
                condition=IfCondition(enable_vision),
            ),
            Node(
                package="cuttofo_skill_tofu_perception",
                executable="tofu_perception_node",
                name="tofu_perception_node",
                output="screen",
                parameters=[perception_params],
            ),
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    os.path.join(viz_share, "launch", "task_visualizer.launch.py")
                ),
                launch_arguments={
                    "state_topic": "/cuttofu/perception/tofu_state",
                    "marker_topic": "/cuttofu/perception/task_visualization",
                    "enable_realsense": "false",
                }.items(),
                condition=IfCondition(enable_rviz),
            ),
            Node(
                package="cuttofo_task_visualizer",
                executable="task_visualizer_node",
                name="task_visualizer_node",
                output="screen",
                parameters=[viz_params, {
                    "state_topic": "/cuttofu/perception/tofu_state",
                    "marker_topic": "/cuttofu/perception/task_visualization",
                }],
                condition=IfCondition(enable_task_visualizer),
            ),
        ]
    )
