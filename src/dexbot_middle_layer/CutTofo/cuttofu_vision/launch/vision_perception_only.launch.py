"""SAM3 + pose only; RealSense must already be running."""

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource


def generate_launch_description() -> LaunchDescription:
    share = get_package_share_directory("cuttofu_vision")
    return LaunchDescription(
        [
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    os.path.join(share, "launch", "vision_bringup.launch.py")
                ),
                launch_arguments={"enable_realsense": "false"}.items(),
            ),
        ]
    )
