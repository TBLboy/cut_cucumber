from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package="cuttofo_skill_tofu_second_cross_cut",
            executable="tofu_second_cross_cut_node",
            name="tofu_second_cross_cut_node",
            output="screen",
        ),
    ])
