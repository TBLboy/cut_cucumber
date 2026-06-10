"""Start tofu skill action servers for workflow v2, including second_cross_cut."""

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource


def generate_launch_description():
    share = get_package_share_directory
    return LaunchDescription([
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                os.path.join(
                    share("cuttofo_skill_handle_approach"),
                    "launch",
                    "handle_approach_server.launch.py",
                )
            ),
            launch_arguments=[("perception_subscribe_enable", "true")],
        ),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                os.path.join(share("cuttofo_skill_tofu_prepare"), "launch", "tofu_prepare_server.launch.py")
            )
        ),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                os.path.join(
                    share("cuttofo_skill_tofu_cut_round"), "launch", "tofu_cut_round_server.launch.py"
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
    ])
