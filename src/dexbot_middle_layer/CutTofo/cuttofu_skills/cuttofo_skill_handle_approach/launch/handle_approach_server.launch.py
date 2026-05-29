from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    # Config: share/cuttofo_skill_handle_approach/config/handle_approach_params.yaml
    # Override: CUTTOFO_HANDLE_APPROACH_CONFIG
    return LaunchDescription([
        DeclareLaunchArgument(
            "perception_subscribe_enable",
            default_value="false",
            description="Subscribe /objects_with_pose + depth to lock handle (orchestrator workflow: true)",
        ),
        Node(
            package="cuttofo_skill_handle_approach",
            executable="handle_approach_node",
            name="handle_approach_node",
            output="screen",
            parameters=[
                {
                    "perception_subscribe_enable": LaunchConfiguration(
                        "perception_subscribe_enable"
                    ),
                }
            ],
        ),
    ])
