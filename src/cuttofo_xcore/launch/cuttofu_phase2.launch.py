import os

import yaml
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


def _load_cuttofo_config():
    """Load cuttofo_config.yaml as the single source of truth for parameters."""
    ws_root = os.environ.get(
        "DEXBOT_WS_ROOT",
        os.path.expanduser("~/Project/dexbot_ros2_ws"),
    )
    config_path = os.path.join(ws_root, "src", "cuttofo_xcore", "config", "cuttofo_config.yaml")
    if os.path.exists(config_path):
        with open(config_path, "r") as f:
            return yaml.safe_load(f)
    return {}


def generate_launch_description():
    # ── 加载项目配置文件（唯一真实来源） ─────────────────
    cfg = _load_cuttofo_config()
    vision_cfg = cfg.get("vision", {})
    cutting_cfg = cfg.get("cutting", {})

    # 确定当前活跃臂（环境变量 > config 文件，默认 right）
    active_arm = os.environ.get("CUTTOFO_ACTIVE_ARM", "").strip()
    if not active_arm:
        active_arm = cfg.get("active_arm", "right")

    # 根据活跃臂选择标定文件
    if active_arm == "left":
        default_calib = vision_cfg.get(
            "calibration_file_left",
            "/home/tbl/Project/dexbot_ros2_ws/src/config/calib_left/calibration_result_left.yaml",
        )
    else:
        default_calib = vision_cfg.get(
            "calibration_file_right",
            "/home/tbl/Project/dexbot_ros2_ws/src/config/calib_right/calibration_result_right.yaml",
        )

    perception_config = _find_perception_config()
    sam3_params = [
        {
            "image_topic": "/camera/camera/color/image_raw",
            "text_prompt": LaunchConfiguration("text_prompt"),
            "auto_detect": True,
            "detection_rate": 5.0,
            "detection_threshold": ParameterValue(0.30, value_type=float),
            "only_max_mask": ParameterValue(True, value_type=bool),
        },
    ]
    pose_params = [
        {
            "calibration_file": LaunchConfiguration("calibration_file"),
            "depth_topic": "/camera/camera/aligned_depth_to_color/image_raw",
            "camera_info_topic": "/camera/camera/aligned_depth_to_color/camera_info",
            "pose_smoothing_alpha": 0.5,
        },
    ]
    if perception_config:
        sam3_params.insert(0, perception_config)
        pose_params.insert(0, perception_config)

    return LaunchDescription([
        # ── Launch Arguments（默认值从 config 读取，命令行可覆盖） ──
        DeclareLaunchArgument("log_dir", default_value="/tmp/ros/log",
                              description="ROS log dir"),
        DeclareLaunchArgument("arm", default_value="", choices=["", "right", "left"],
                              description="Override active arm (empty=use config)"),
        DeclareLaunchArgument("cuttofo_config", default_value="",
                              description="Override config file path (empty=use default)"),
        DeclareLaunchArgument("text_prompt",
                              default_value=vision_cfg.get("class_filter", "豆腐")),
        DeclareLaunchArgument("calibration_file",
                              default_value=default_calib),
        DeclareLaunchArgument("plane_angle_deg",
                              default_value=str(cutting_cfg.get("plane_angle_deg", 40.0))),
        DeclareLaunchArgument("edge_align",
                              default_value=str(cutting_cfg.get("edge_align", False)).lower()),
        DeclareLaunchArgument("offset_a",
                              default_value=str(cutting_cfg.get("offset_a", 0.03))),
        DeclareLaunchArgument("vertical_offset",
                              default_value=str(cutting_cfg.get("vertical_offset", 0.03))),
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
                ("rgb_camera.color_profile", "1280x720x30"),
                ("depth_module.depth_profile", "848x480x30"),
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
                "class_filter": vision_cfg.get("class_filter", "tofu"),
                "offset_a": ParameterValue(LaunchConfiguration("offset_a"), value_type=float),
                "vertical_offset": ParameterValue(LaunchConfiguration("vertical_offset"), value_type=float),
                "publish_rate": 10.0,
                "buffer_size": int(vision_cfg.get("buffer_size", 15)),
                "jump_threshold": float(vision_cfg.get("jump_threshold", 0.05)),
                "min_buffer_frames": int(vision_cfg.get("min_buffer_frames", 3)),
                "valid_timeout": float(vision_cfg.get("valid_timeout", 2.0)),
            }],
        ),

        # ── 5. 刀预备位 Action Server ──────────────────────────
        Node(
            package="cuttofo_xcore",
            executable="knife_prepare_action_server",
            name="knife_prepare_action_server",
            output="screen",
            parameters=[{
                "ik_retry_count": cutting_cfg.get("ik_retry_count", 20),
                "arrival_tolerance_deg": cutting_cfg.get("arrival_tolerance_deg", 2.0),
                "arrival_timeout_s": cutting_cfg.get("arrival_timeout_s", 10.0),
                "joint_speed": cutting_cfg.get("joint_speed", 0.3),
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
