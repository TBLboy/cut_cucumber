from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription(
        [
            Node(
                package="cuttofo_skill_cucumber_hold",
                executable="cucumber_hold_node",
                name="cucumber_hold_node",
                output="screen",
            ),
        ]
    )
