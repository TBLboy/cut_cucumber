from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package="cuttofo_skill_tofu_cut_round",
            executable="tofu_cut_round_node",
            name="tofu_cut_round_node",
            output="screen",
        ),
    ])
