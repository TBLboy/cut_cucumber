"""Cucumber workflow skill servers only (no handle_approach / vertical_cut)."""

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
                        share("cuttofo_skill_cucumber_hold"),
                        "launch",
                        "cucumber_hold_server.launch.py",
                    )
                )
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
        ]
    )
