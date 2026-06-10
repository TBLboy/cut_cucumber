"""Tofu workflow v2 skill servers without handle_approach, plus explicit vision/perception/visualizer bringup."""

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration


def generate_launch_description():
    share = get_package_share_directory
    return LaunchDescription(
        [
            DeclareLaunchArgument(
                "show_camera_display",
                default_value="true",
                description="Launch camera_viewer_node OpenCV camera window from vision_bringup.",
            ),
            DeclareLaunchArgument(
                "rs_color_profile",
                default_value="424x240x15",
                description="RealSense color stream profile passed to vision_bringup.",
            ),
            DeclareLaunchArgument(
                "rs_depth_profile",
                default_value="640x480x15",
                description="RealSense depth stream profile passed to vision_bringup.",
            ),
            DeclareLaunchArgument(
                "depth_qos_reliable",
                default_value="false",
                description="pose_estimator depth subscription QoS passed to vision_bringup.",
            ),
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    os.path.join(
                        share("cuttofu_vision"),
                        "launch",
                        "vision_bringup.launch.py",
                    )
                ),
                launch_arguments=[
                    ("vision_param_file", os.path.join(
                        share("cuttofo_skill_tofu_perception"),
                        "config",
                        "tofu_vision_params.yaml",
                    )),
                    ("show_camera_display", LaunchConfiguration("show_camera_display")),
                    ("rs_color_profile", LaunchConfiguration("rs_color_profile")),
                    ("rs_depth_profile", LaunchConfiguration("rs_depth_profile")),
                    ("depth_qos_reliable", LaunchConfiguration("depth_qos_reliable")),
                ],
            ),
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    os.path.join(
                        share("cuttofo_skill_tofu_perception"),
                        "launch",
                        "tofu_perception.launch.py",
                    )
                )
            ),
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    os.path.join(
                        share("cuttofo_task_visualizer"),
                        "launch",
                        "task_visualizer.launch.py",
                    )
                ),
                launch_arguments=[
                    ("state_topic", "/cuttofu/perception/tofu_state"),
                    ("marker_topic", "/cuttofu/perception/task_visualization"),
                    ("enable_realsense", "false"),
                    ("enable_joint_gui", "false"),
                ],
            ),
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    os.path.join(
                        share("cuttofo_skill_tofu_prepare"),
                        "launch",
                        "tofu_prepare_server.launch.py",
                    )
                )
            ),
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    os.path.join(
                        share("cuttofo_skill_tofu_cut_round"),
                        "launch",
                        "tofu_cut_round_server.launch.py",
                    )
                )
            ),
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    os.path.join(
                        share("cuttofo_skill_tofu_second_cross_cut"),
                        "launch",
                        "tofu_second_cross_cut_server.launch.py",
                    )
                )
            ),
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    os.path.join(
                        share("cuttofo_skill_tofu_vertical_cut"),
                        "launch",
                        "tofu_vertical_cut_server.launch.py",
                    )
                )
            ),
        ]
    )
