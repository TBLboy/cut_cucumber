"""
Launch sauce_pour Action Server node.
"""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription(
        [
            DeclareLaunchArgument(
                "robot_ip",
                default_value="192.168.2.160",
                description="Left arm IP address",
            ),
            DeclareLaunchArgument(
                "log_level",
                default_value="info",
                description="Log level (debug, info, warn, error)",
            ),
            Node(
                package="cuttofo_skill_sauce_pour",
                executable="sauce_pour_node",
                name="sauce_pour_node",
                output="screen",
                parameters=[
                    {"robot_ip": LaunchConfiguration("robot_ip")},
                ],
                arguments=["--ros-args", "--log-level", LaunchConfiguration("log_level")],
            ),
        ]
    )
