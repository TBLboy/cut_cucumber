from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    # Config: share/cuttofo_skill_tofu_prepare/config/tofu_prepare_params.yaml
    # Override: CUTTOFO_PREPARE_CONFIG
    #
    # Do NOT run this if you already use cuttofo_orchestrator tofu_workflow_execute*.launch.py
    # (those launches include this file once). Duplicate prepare -> 3x /tofu_prepare_node, servers: 0.
    return LaunchDescription([
        Node(
            package="cuttofo_skill_tofu_prepare",
            executable="tofu_prepare_node",
            name="tofu_prepare_node",
            output="screen",
        ),
    ])
