import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, SetEnvironmentVariable
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def _find_perception_config():
    candidates = [
        os.path.join(
            get_package_share_directory("dexbot_bottom_layer"),
            "config", "perception_params.yaml",
        ),
    ]
    for p in candidates:
        if os.path.exists(p):
            return p
    return ""


def generate_launch_description():
    perception_config = _find_perception_config()
    sam3_params = [
        {
            "text_prompt": LaunchConfiguration("text_prompt"),
            "auto_detect": True,
            "detection_rate": 10.0,
            "detection_threshold": ParameterValue(0.30, value_type=float),
            "only_max_mask": ParameterValue(True, value_type=bool),
        },
    ]
    pose_params = [
        {
            "calibration_file": LaunchConfiguration("calibration_file"),
        },
    ]
    if perception_config:
        sam3_params.insert(0, perception_config)
        pose_params.insert(0, perception_config)

    return LaunchDescription([
        DeclareLaunchArgument("log_dir", default_value="/tmp/ros/log",
                              description="ROS log dir"),
        DeclareLaunchArgument("arm", default_value="", choices=["", "right", "left"],
                              description="Override active arm (empty=use config)"),
        DeclareLaunchArgument("cuttofo_config", default_value="",
                              description="Override config file path (empty=use default)"),
        DeclareLaunchArgument("text_prompt", default_value="豆腐"),
        DeclareLaunchArgument("calibration_file", default_value=""),
        DeclareLaunchArgument("plane_angle_deg", default_value="40.0"),
        DeclareLaunchArgument("edge_align", default_value="false"),
        DeclareLaunchArgument("offset_a", default_value="0.03"),
        DeclareLaunchArgument("vertical_offset", default_value="0.03"),
        DeclareLaunchArgument("enable_rviz", default_value="false"),

        SetEnvironmentVariable("ROS_LOG_DIR", LaunchConfiguration("log_dir")),
        SetEnvironmentVariable(
            "CUTTOFO_ACTIVE_ARM", LaunchConfiguration("arm"),
        ),
        SetEnvironmentVariable(
            "CUTTOFO_CONFIG", LaunchConfiguration("cuttofo_config"),
        ),

        # ── 1. RealSense ────────────────────────────────────────
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(os.path.join(
                get_package_share_directory("realsense2_camera"),
                "launch", "rs_launch.py",
            )),
            launch_arguments=[
                ("enable_color", "true"),
                ("enable_depth", "true"),
                ("rgb_camera.color_profile", "640x480x30"),
                ("depth_module.depth_profile", "640x480x30"),
                ("pointcloud.enable", "true"),
                ("align_depth.enable", "true"),
            ],
        ),

        # ── 2. SAM3 检测 ───────────────────────────────────────
        Node(
            package="dexbot_middle_layer",
            executable="sam3_detector_node",
            name="sam3_detector_node",
            output="screen",
            parameters=sam3_params,
        ),

        # ── 3. 姿态估计 ─────────────────────────────────────────
        Node(
            package="dexbot_middle_layer",
            executable="pose_estimator_node",
            name="pose_estimator_node",
            output="screen",
            parameters=pose_params,
        ),

        # ── 4. 豆腐状态节点 ─────────────────────────────────────
        Node(
            package="cuttofo_xcore",
            executable="tofu_state_node",
            name="tofu_state_node",
            output="screen",
            parameters=[{
                "class_filter": "tofu",
                "offset_a": LaunchConfiguration("offset_a"),
                "vertical_offset": LaunchConfiguration("vertical_offset"),
                "publish_rate": 10.0,
                "smoothing_alpha": 0.4,
                "valid_timeout": 2.0,
            }],
        ),

        # ── 5. 刀预备位 Action Server ──────────────────────────
        Node(
            package="cuttofo_xcore",
            executable="knife_prepare_action_server",
            name="knife_prepare_action_server",
            output="screen",
            parameters=[{
                "ik_retry_count": 20,
                "arrival_tolerance_deg": 2.0,
                "arrival_timeout_s": 10.0,
                "joint_speed": 0.3,
                "fk_verify": False,
            }],
        ),

        # ── 6. 协调节点 ─────────────────────────────────────────
        Node(
            package="cuttofo_xcore",
            executable="tofu_cut_coordinator_node",
            name="tofu_cut_coordinator_node",
            output="screen",
            parameters=[{
                "plane_angle_deg": LaunchConfiguration("plane_angle_deg"),
                "edge_align": LaunchConfiguration("edge_align"),
                "offset_a": LaunchConfiguration("offset_a"),
                "vertical_offset": LaunchConfiguration("vertical_offset"),
                "knife_grabbed_timeout": 300.0,
            }],
        ),

        # ── 7. 豆腐可视化节点 ─────────────────────────────────────
        Node(
            package="cuttofo_xcore",
            executable="tofu_visualizer_node",
            name="tofu_visualizer_node",
            output="screen",
        ),

        # ── 8. (可选) RViz2 ─────────────────────────────────────
        Node(
            package="rviz2",
            executable="rviz2",
            name="rviz2",
            output="log",
            condition=IfCondition(LaunchConfiguration("enable_rviz")),
        ),
    ])
