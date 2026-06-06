"""Tofu workflow skill servers without handle_approach (prepare / cut_round / vertical_cut)."""

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource


def generate_launch_description():
    share = get_package_share_directory
    return LaunchDescription(
        [
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    os.path.join(
                        share("cuttofo_skill_tofu_perception"),
                        "launch",
                        "tofu_perception.launch.py",
                    )
                ),
                launch_arguments=[
                    ("enable_vision", "false"),
                    ("enable_rviz", "false"),
                    ("enable_task_visualizer", "false"),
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
                        share("cuttofo_skill_tofu_vertical_cut"),
                        "launch",
                        "tofu_vertical_cut_server.launch.py",
                    )
                )
            ),
        ]
    )
