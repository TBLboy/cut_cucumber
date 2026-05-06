#!/usr/bin/env python3
"""
Dexbot Hand-Only Launch File
============================

仅启动独立灵巧手 CAN bridge 节点。
"""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    arm_type_arg = DeclareLaunchArgument(
        "arm_type",
        default_value="right",
        description="Hand side (left or right)",
    )

    hand_can_interface_arg = DeclareLaunchArgument(
        "hand_can_interface",
        default_value="can0",
        description="Dexterous hand CAN interface name",
    )

    hand_can_interface_type_arg = DeclareLaunchArgument(
        "hand_can_interface_type",
        default_value="socketcan",
        description="Dexterous hand CAN interface type",
    )

    hand_config_arg = DeclareLaunchArgument(
        "hand_config",
        default_value="L10_positions.yaml",
        description="Dexterous hand action config file",
    )

    hand_model_arg = DeclareLaunchArgument(
        "hand_model",
        default_value="l20lite",
        description="Dexterous hand model (l20lite or o6)",
    )

    hand_bridge_node = Node(
        package="dexbot_bottom_layer",
        executable="hand_bridge_node",
        name="hand_bridge_node",
        output="screen",
        parameters=[
            {"hand_type": LaunchConfiguration("arm_type")},
            {"hand_config": LaunchConfiguration("hand_config")},
            {"hand_can_interface": LaunchConfiguration("hand_can_interface")},
            {"hand_can_interface_type": LaunchConfiguration("hand_can_interface_type")},
            {"hand_model": LaunchConfiguration("hand_model")},
        ],
    )

    return LaunchDescription(
        [
            arm_type_arg,
            hand_can_interface_arg,
            hand_can_interface_type_arg,
            hand_config_arg,
            hand_model_arg,
            hand_bridge_node,
        ]
    )
