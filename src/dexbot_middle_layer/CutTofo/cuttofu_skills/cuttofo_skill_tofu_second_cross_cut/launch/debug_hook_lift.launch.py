from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription(
        [
            DeclareLaunchArgument("mode", default_value="translate_only"),
            DeclareLaunchArgument("log_level", default_value="info"),
            Node(
                package="cuttofo_skill_tofu_second_cross_cut",
                executable="debug_hook_lift",
                name="debug_hook_lift",
                output="screen",
                arguments=[
                    "--mode",
                    LaunchConfiguration("mode"),
                    "--ros-args",
                    "--log-level",
                    LaunchConfiguration("log_level"),
                ],
            ),
        ]
    )
