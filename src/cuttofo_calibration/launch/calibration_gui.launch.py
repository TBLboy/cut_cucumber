import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import EnvironmentVariable, LaunchConfiguration, PythonExpression
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument("robot_ip", default_value=EnvironmentVariable(
            "DEXBOT_ROBOT_IP", default_value="192.168.2.161")),
        DeclareLaunchArgument("arm_side", default_value="right",
                              description="right or left"),
        DeclareLaunchArgument("arm_r_ip", default_value=EnvironmentVariable(
            "DEXBOT_ARM_R_ROBOT_IP", default_value="192.168.2.161")),
        DeclareLaunchArgument("arm_l_ip", default_value=EnvironmentVariable(
            "DEXBOT_ARM_L_ROBOT_IP", default_value="192.168.2.160")),
        DeclareLaunchArgument("marker_length", default_value="0.038"),
        DeclareLaunchArgument("enable_realsense", default_value="true"),
        DeclareLaunchArgument("camera_image_topic", default_value="/camera/camera/color/image_raw"),
        DeclareLaunchArgument("camera_info_topic", default_value="/camera/camera/color/camera_info"),

        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(os.path.join(
                get_package_share_directory("realsense2_camera"),
                "launch", "rs_launch.py",
            )),
            condition=IfCondition(LaunchConfiguration("enable_realsense")),
            launch_arguments=[
                ("enable_color", "true"),
                ("enable_depth", "true"),
                ("rgb_camera.color_profile", "640x480x30"),
                ("depth_module.depth_profile", "640x480x30"),
                ("pointcloud.enable", "true"),
                ("align_depth.enable", "true"),
            ],
        ),

        Node(
            package="dexbot_toolbox",
            executable="aruco_detector_node",
            name="aruco_detector",
            output="screen",
            parameters=[{
                "marker_length": LaunchConfiguration("marker_length"),
                "dictionary": 0,
                "camera_info_topic": LaunchConfiguration("camera_info_topic"),
                "image_topic": LaunchConfiguration("camera_image_topic"),
                "publish_debug_image": True,
                "publish_tf": False,
            }],
        ),

        Node(
            package="cuttofo_calibration",
            executable="calibration_gui",
            name="calibration_gui",
            output="screen",
            parameters=[{
                "arm_host": PythonExpression([
                    "'", LaunchConfiguration("arm_r_ip"), "' if '",
                    LaunchConfiguration("arm_side"), "' == 'right' else '",
                    LaunchConfiguration("arm_l_ip"), "'"]),
                "arm_side": LaunchConfiguration("arm_side"),
                "arm_r_ip": LaunchConfiguration("arm_r_ip"),
                "arm_l_ip": LaunchConfiguration("arm_l_ip"),
                "camera_image_topic": LaunchConfiguration("camera_image_topic"),
                "camera_info_topic": LaunchConfiguration("camera_info_topic"),
            }],
        ),
    ])
