"""Pick-place + sauce-pour skill servers only (no orchestrator)."""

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
                        share("cuttofo_skill_pick_place"),
                        "launch",
                        "pick_place_server.launch.py",
                    )
                )
            ),
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    os.path.join(
                        share("cuttofo_skill_sauce_pour"),
                        "launch",
                        "sauce_pour_server.launch.py",
                    )
                )
            ),
        ]
    )
