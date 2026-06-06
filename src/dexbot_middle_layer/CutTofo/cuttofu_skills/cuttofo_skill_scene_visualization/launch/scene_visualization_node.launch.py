from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription(
        [
            Node(
                package="cuttofo_skill_scene_visualization",
                executable="scene_visualization_node",
                name="scene_visualization_node",
                output="screen",
            ),
        ]
    )
