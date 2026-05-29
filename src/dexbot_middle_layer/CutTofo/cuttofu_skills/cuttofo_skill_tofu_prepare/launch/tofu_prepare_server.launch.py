from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    # Config: share/cuttofo_skill_tofu_prepare/config/tofu_prepare_params.yaml
    # Override: CUTTOFO_PREPARE_CONFIG
    return LaunchDescription([
        Node(
            package="cuttofo_skill_tofu_prepare",
            executable="tofu_prepare_node",
            name="tofu_prepare_node",
            output="screen",
        ),
    ])
