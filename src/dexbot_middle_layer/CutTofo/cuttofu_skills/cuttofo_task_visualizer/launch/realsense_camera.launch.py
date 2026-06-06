"""RealSense D435 camera launch for CutTofo visualization.

默认开启彩色、深度、对齐深度、点云；关闭 IMU 以节省 USB 带宽。

用法:
  ros2 launch cuttofo_task_visualizer realsense_camera.launch.py

USB 2.1 口请保持默认分辨率；USB 3.0 可提高:
  rgb_camera.color_profile:=1280x720x15 depth_module.depth_profile:=848x480x15
"""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from ament_index_python.packages import get_package_share_directory
import os


def generate_launch_description():
    rs_pkg = get_package_share_directory("realsense2_camera")
    rs_launch = os.path.join(rs_pkg, "launch", "rs_launch.py")

    return LaunchDescription([
        DeclareLaunchArgument(
            "rgb_camera.color_profile",
            default_value="424x240x15",
            description="Color stream (USB2.1 safe default)",
        ),
        DeclareLaunchArgument(
            "depth_module.depth_profile",
            default_value="640x480x15",
            description="Depth stream (424x240 NOT valid for depth module)",
        ),
        DeclareLaunchArgument("pointcloud.enable", default_value="true"),
        DeclareLaunchArgument("align_depth.enable", default_value="true"),
        DeclareLaunchArgument("enable_gyro", default_value="false"),
        DeclareLaunchArgument("enable_accel", default_value="false"),
        DeclareLaunchArgument("enable_color", default_value="true"),
        DeclareLaunchArgument("enable_depth", default_value="true"),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(rs_launch),
            launch_arguments={
                "enable_color": LaunchConfiguration("enable_color"),
                "enable_depth": LaunchConfiguration("enable_depth"),
                "pointcloud.enable": LaunchConfiguration("pointcloud.enable"),
                "align_depth.enable": LaunchConfiguration("align_depth.enable"),
                "enable_gyro": LaunchConfiguration("enable_gyro"),
                "enable_accel": LaunchConfiguration("enable_accel"),
                "rgb_camera.color_profile": LaunchConfiguration("rgb_camera.color_profile"),
                "depth_module.depth_profile": LaunchConfiguration("depth_module.depth_profile"),
            }.items(),
        ),
    ])
