"""Launch only tofu_perception_node for CutTofo."""

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    perception_share = get_package_share_directory("cuttofo_skill_tofu_perception")
    perception_params = os.path.join(perception_share, "config", "tofu_perception_params.yaml")

    return LaunchDescription(
        [
            Node(
                package="cuttofo_skill_tofu_perception",
                executable="tofu_perception_node",
                name="tofu_perception_node",
                output="screen",
                parameters=[perception_params],
            ),
        ]
    )
