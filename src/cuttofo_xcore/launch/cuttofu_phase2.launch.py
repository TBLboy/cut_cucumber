import os
import xml.etree.ElementTree as ET

import numpy as np
import xacro
import yaml
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, OpaqueFunction, SetEnvironmentVariable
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


def _extract_T_base_cam(data):
    """Extract T_base_cam from supported calibration YAML formats."""
    if not isinstance(data, dict):
        return None

    tbc = data.get("T_base_cam")
    if isinstance(tbc, dict) and "matrix" in tbc:
        T = np.array(tbc["matrix"], dtype=float)
        return T if T.shape == (4, 4) else None
    if isinstance(tbc, list):
        T = np.array(tbc, dtype=float)
        return T if T.shape == (4, 4) else None

    cr = data.get("calibration_result")
    if isinstance(cr, dict):
        if isinstance(cr.get("T_base_cam"), list):
            T = np.array(cr["T_base_cam"], dtype=float)
            return T if T.shape == (4, 4) else None
        if "rotation_matrix" in cr and "translation_vector" in cr:
            R = np.array(cr["rotation_matrix"], dtype=float)
            t = np.array(cr["translation_vector"], dtype=float).reshape(3)
            if R.shape == (3, 3):
                T = np.eye(4, dtype=float)
                T[:3, :3] = R
                T[:3, 3] = t
                return T

    return None


def _set_fixed_joint_origin(root, joint_name, xyz, rpy):
    for joint in root.findall('joint'):
        if joint.get('name') != joint_name:
            continue
        origin = joint.find('origin')
        if origin is None:
            origin = ET.SubElement(joint, 'origin')
        if xyz:
            origin.set('xyz', xyz)
        if rpy:
            origin.set('rpy', rpy)
        return


def _compute_camera_link_tf(calib_file):
    """Load T_base_cam from calibration file, compute world→camera_link TF."""
    if not calib_file or not os.path.exists(calib_file):
        return None
    try:
        with open(calib_file, "r") as f:
            data = yaml.safe_load(f)
        T_base_cam = _extract_T_base_cam(data)
        if T_base_cam is None:
            return None
        T_optical_to_link = np.array([
            [0, -1, 0, 0],
            [0, 0, -1, 0],
            [1, 0, 0, 0],
            [0, 0, 0, 1],
        ], dtype=float)
        T_world_camlink = T_base_cam @ T_optical_to_link
        tx = float(T_world_camlink[0, 3])
        ty = float(T_world_camlink[1, 3])
        tz = float(T_world_camlink[2, 3])
        R = T_world_camlink[:3, :3]
        qw = float(np.sqrt(1.0 + R[0, 0] + R[1, 1] + R[2, 2]) / 2.0)
        qx = float((R[2, 1] - R[1, 2]) / (4.0 * qw))
        qy = float((R[0, 2] - R[2, 0]) / (4.0 * qw))
        qz = float((R[1, 0] - R[0, 1]) / (4.0 * qw))
        return tx, ty, tz, qx, qy, qz, qw
    except Exception as e:
        print(f"Warning: failed to compute camera TF from {calib_file}: {e}")
        return None


def _viz_setup(context, *args, **kwargs):
    """Build robot_description and add visualization infrastructure (robot state publisher,
    hand joint bridge, world_display TF). These are needed for RViz to show the robot model."""
    pkg = get_package_share_directory('ar5_dual_arm_bringup')
    xacro_path = os.path.join(pkg, 'urdf', 'AR5_dual_W4C1C1.urdf.xacro')

    right_hand_mount_xyz = LaunchConfiguration('right_hand_mount_xyz').perform(context).strip()
    right_hand_mount_roll = LaunchConfiguration('right_hand_mount_roll').perform(context).strip()
    right_hand_mount_pitch = LaunchConfiguration('right_hand_mount_pitch').perform(context).strip()
    right_hand_mount_yaw = LaunchConfiguration('right_hand_mount_yaw').perform(context).strip()

    doc = xacro.process_file(xacro_path)
    robot_xml = doc.toprettyxml(indent='  ')
    root = ET.fromstring(robot_xml)

    right_xyz = LaunchConfiguration('right_arm_xyz').perform(context).strip()
    right_rpy = LaunchConfiguration('right_arm_rpy').perform(context).strip()
    left_xyz = LaunchConfiguration('left_arm_xyz').perform(context).strip()
    left_rpy = LaunchConfiguration('left_arm_rpy').perform(context).strip()
    _set_fixed_joint_origin(root, 'fixed_right', right_xyz, right_rpy)
    _set_fixed_joint_origin(root, 'fixed_left', left_xyz, left_rpy)

    if right_hand_mount_xyz or right_hand_mount_roll or right_hand_mount_pitch or right_hand_mount_yaw:
        rpy_str = f'{right_hand_mount_roll or "0"} {right_hand_mount_pitch or "0"} {right_hand_mount_yaw or "0"}'
        _set_fixed_joint_origin(root, 'right_tcp_to_hand_mount', right_hand_mount_xyz, rpy_str)

    robot_xml = ET.tostring(root, encoding='unicode')
    rsp_params = {'robot_description': robot_xml}

    use_real_hand = LaunchConfiguration('use_real_hand').perform(context).lower() == 'true'
    r_topic = LaunchConfiguration('right_joint_states_topic').perform(context)
    l_topic = LaunchConfiguration('left_joint_states_topic').perform(context)

    actions = []

    actions.append(Node(
        package='tf2_ros',
        executable='static_transform_publisher',
        name='world_display_tf',
        output='log',
        arguments=[
            '--frame-id', 'world_display',
            '--child-frame-id', 'world',
            '--x', '0', '--y', '0', '--z', '0',
            '--roll', LaunchConfiguration('world_rot_roll').perform(context),
            '--pitch', LaunchConfiguration('world_rot_pitch').perform(context),
            '--yaw', LaunchConfiguration('world_rot_yaw').perform(context),
        ],
    ))

    actions.append(Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[rsp_params],
        remappings=[('joint_states', '/joint_states_full')],
    ))

    actions.append(Node(
        package='cuttofo_xcore',
        executable='viz_hand_joint_bridge',
        name='viz_hand_joint_bridge',
        output='screen',
        parameters=[{
            'use_real_hand': use_real_hand,
            'right_input_topic': r_topic,
            'left_input_topic': l_topic,
            'hand_input_topic': '/hand/joint_states',
            'output_topic': '/joint_states_full',
        }],
    ))

    # ── world → camera_link static TF（点云坐标系） ────────
    calib_file = LaunchConfiguration('calibration_file').perform(context).strip()
    cfg = _load_cuttofo_config()
    vision_cfg = cfg.get("vision", {})
    active_arm = os.environ.get("CUTTOFO_ACTIVE_ARM", "").strip()
    if not active_arm:
        active_arm = cfg.get("active_arm", "right")
    if not calib_file:
        if active_arm == "left":
            calib_file = vision_cfg.get(
                "calibration_file_left",
                "/home/tbl/Project/dexbot_ros2_ws/src/config/calib_left/calibration_result_left.yaml",
            )
        else:
            calib_file = vision_cfg.get(
                "calibration_file_right",
                "/home/tbl/Project/dexbot_ros2_ws/src/config/calib_right/calibration_result.yaml",
            )
    cam_tf = _compute_camera_link_tf(calib_file)
    if cam_tf is None:
        cam_tf = (0.246382, 0.184995, -0.173261,
                  -0.51890945, 0.47048780, -0.37032558, 0.61010915)
    tx, ty, tz, qx, qy, qz, qw = cam_tf
    actions.append(Node(
        package='tf2_ros',
        executable='static_transform_publisher',
        name='world_to_camera_link',
        output='log',
        arguments=[
            '--frame-id', 'world',
            '--child-frame-id', 'camera_link',
            '--x', f'{tx:.6f}',
            '--y', f'{ty:.6f}',
            '--z', f'{tz:.6f}',
            '--qx', f'{qx:.9f}',
            '--qy', f'{qy:.9f}',
            '--qz', f'{qz:.9f}',
            '--qw', f'{qw:.9f}',
        ],
    ))

    return actions


def generate_launch_description():
    # ── 加载项目配置文件（唯一真实来源） ─────────────────
    cfg = _load_cuttofo_config()
    vision_cfg = cfg.get("vision", {})
    cutting_cfg = cfg.get("cutting", {})
    phase2_cfg = cutting_cfg.get("phase2_prepare", {})
    phases_cfg = cfg.get("phases", {})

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
            "/home/tbl/Project/dexbot_ros2_ws/src/config/calib_right/calibration_result.yaml",
        )

    perception_config = _find_perception_config()
    sam3_params = [
        {
            "image_topic": "/camera/camera/color/image_raw",
            "text_prompt": LaunchConfiguration("text_prompt"),
            "auto_detect": True,
            "detection_rate": 5.0,
            "detection_threshold": ParameterValue(vision_cfg.get("detection_threshold", 0.30), value_type=float),
            "only_max_mask": ParameterValue(True, value_type=bool),
        },
    ]
    pose_params = [
        {
            "calibration_file": LaunchConfiguration("calibration_file"),
            "depth_topic": "/camera/camera/aligned_depth_to_color/image_raw",
            "camera_info_topic": "/camera/camera/aligned_depth_to_color/camera_info",
            "pose_smoothing_alpha": 0.5,
            "corner_mode": vision_cfg.get("corner_mode", "aabb"),
            "y_filter_percentile": vision_cfg.get("y_filter_percentile", 80.0),
            "x_percentile_low": vision_cfg.get("x_percentile_low", 1.0),
            "x_percentile_high": vision_cfg.get("x_percentile_high", 99.0),
            "z_percentile_low": vision_cfg.get("z_percentile_low", 1.0),
            "z_percentile_high": vision_cfg.get("z_percentile_high", 99.0),
            "top_y_percentile": vision_cfg.get("top_y_percentile", 90.0),
        },
    ]
    if perception_config:
        sam3_params.insert(0, perception_config)
        pose_params.insert(0, perception_config)

    rviz_config = os.path.join(
        get_package_share_directory("ar5_dual_arm_bringup"),
        "rviz", "dual_display.rviz",
    )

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
                              default_value=str(phase2_cfg.get("plane_angle_deg", 40.0))),
        DeclareLaunchArgument("edge_align",
                              default_value=str(phase2_cfg.get("edge_align", False)).lower()),
        DeclareLaunchArgument("offset_a",
                              default_value=str(phase2_cfg.get("offset_a", 0.03))),
        DeclareLaunchArgument("vertical_offset",
                              default_value=str(phase2_cfg.get("vertical_offset", 0.03))),
        DeclareLaunchArgument("candidate_count",
                              default_value=str(phase2_cfg.get("candidate_count", 240))),
        DeclareLaunchArgument("preview_steps",
                              default_value=str(phase2_cfg.get("preview_steps", 15))),
        DeclareLaunchArgument("cut_depth",
                              default_value=str(phase2_cfg.get("cut_depth", 0.017))),
        DeclareLaunchArgument("safety_margin_deg",
                              default_value=str(phase2_cfg.get("safety_margin_deg", 15.0))),
        DeclareLaunchArgument("start_phase",
                              default_value=str(phases_cfg.get("start_phase", "PHASE_1_GRAB_KNIFE"))),
        DeclareLaunchArgument("manual_phase_override",
                              default_value=str(phases_cfg.get("manual_phase_override", False)).lower()),
        DeclareLaunchArgument("manual_jump_phase",
                              default_value=str(phases_cfg.get("manual_jump_phase", "IDLE"))),
        DeclareLaunchArgument("auto_advance",
                              default_value=str(phases_cfg.get("auto_advance", True)).lower()),
        DeclareLaunchArgument("enable_legacy_coordinator", default_value="false"),
        DeclareLaunchArgument("phase2_timeout_s", default_value="5.0"),
        DeclareLaunchArgument("enable_rviz", default_value="false"),

        # ── 可视化基础设施参数 ────────────────────────────────
        DeclareLaunchArgument("right_arm_xyz", default_value="0 0 0",
                             description="右臂 base 相对 world 的平移 (m, xyz)"),
        DeclareLaunchArgument("right_arm_rpy", default_value="0 0 0",
                             description="右臂 base 相对 world 的旋转 (rad, rpy)"),
        DeclareLaunchArgument("left_arm_xyz", default_value="0 0 -0.158",
                             description="左臂 base 相对 world 的平移 (m, xyz)"),
        DeclareLaunchArgument("left_arm_rpy", default_value="3.14159265 0 0",
                             description="左臂 base 相对 world 的旋转 (rad, rpy)"),
        DeclareLaunchArgument("world_rot_roll", default_value="-1.5707963267948966",
                             description="world_display->world roll (rad)"),
        DeclareLaunchArgument("world_rot_pitch", default_value="3.14159265",
                             description="world_display->world pitch (rad)"),
        DeclareLaunchArgument("world_rot_yaw", default_value="0.0",
                             description="world_display->world yaw (rad)"),
        DeclareLaunchArgument("right_joint_states_topic", default_value="/arm_r/joint_states"),
        DeclareLaunchArgument("left_joint_states_topic", default_value="/arm_l/joint_states"),
        DeclareLaunchArgument("use_real_hand", default_value="false",
                             description="false=虚拟手 (open), true=订阅 /hand/joint_states"),
        DeclareLaunchArgument("right_hand_mount_xyz", default_value="0 0 0"),
        DeclareLaunchArgument("right_hand_mount_roll", default_value="0"),
        DeclareLaunchArgument("right_hand_mount_pitch", default_value="0"),
        DeclareLaunchArgument("right_hand_mount_yaw", default_value="0"),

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
                ("rgb_camera.color_profile", "1920x1080x30"),
                ("depth_module.depth_profile", "1280x720x30"),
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
                "ik_retry_count": phase2_cfg.get("ik_retry_count", 20),
                "candidate_count": ParameterValue(LaunchConfiguration("candidate_count"), value_type=int),
                "preview_steps": ParameterValue(LaunchConfiguration("preview_steps"), value_type=int),
                "cut_depth": ParameterValue(LaunchConfiguration("cut_depth"), value_type=float),
                "safety_margin_deg": ParameterValue(LaunchConfiguration("safety_margin_deg"), value_type=float),
                "arrival_tolerance_deg": phase2_cfg.get("arrival_tolerance_deg", 2.0),
                "arrival_timeout_s": phase2_cfg.get("arrival_timeout_s", 10.0),
                "joint_speed": phase2_cfg.get("joint_speed", 0.3),
                "fk_verify": False,
            }],
        ),

        # ── 5.5 Phase3/5 切割 Action Server ─────────────────────
        Node(
            package="cuttofo_xcore",
            executable="knife_cut_action_server",
            name="knife_cut_action_server",
            output="screen",
            parameters=[{
                "phase3_name": "phase3_first_cut",
                "phase4_name": "phase4_return_to_prepare",
                "phase5_name": "phase5_second_cut",
                "phase6_name": "phase6_return_to_prepare",
                "phase7_name": "phase7_third_cut",
                "service_timeout_s": 120.0,
            }],
        ),

        # ── 6. 协调节点 ─────────────────────────────────────────
        Node(
            package="cuttofo_xcore",
            executable="tofu_cut_coordinator_node",
            name="tofu_cut_coordinator_node",
            output="screen",
            condition=IfCondition(LaunchConfiguration("enable_legacy_coordinator")),
            parameters=[{
                "plane_angle_deg": LaunchConfiguration("plane_angle_deg"),
                "edge_align": LaunchConfiguration("edge_align"),
                "offset_a": LaunchConfiguration("offset_a"),
                "vertical_offset": LaunchConfiguration("vertical_offset"),
                "knife_grabbed_timeout": 300.0,
            }],
        ),

        # ── 6.5 全局 Phase 管理器 ──────────────────────────────
        Node(
            package="cuttofo_xcore",
            executable="phase_manager_node",
            name="phase_manager_node",
            output="screen",
            parameters=[{
                "start_phase": LaunchConfiguration("start_phase"),
                "manual_phase_override": ParameterValue(LaunchConfiguration("manual_phase_override"), value_type=bool),
                "manual_jump_phase": LaunchConfiguration("manual_jump_phase"),
                "auto_advance": ParameterValue(LaunchConfiguration("auto_advance"), value_type=bool),
                "plane_angle_deg": ParameterValue(LaunchConfiguration("plane_angle_deg"), value_type=float),
                "edge_align": ParameterValue(LaunchConfiguration("edge_align"), value_type=bool),
                "offset_a": ParameterValue(LaunchConfiguration("offset_a"), value_type=float),
                "vertical_offset": ParameterValue(LaunchConfiguration("vertical_offset"), value_type=float),
                "phase2_timeout_s": ParameterValue(LaunchConfiguration("phase2_timeout_s"), value_type=float),
            }],
        ),

        # ── 7. 豆腐可视化节点 ─────────────────────────────────────
        Node(
            package="cuttofo_xcore",
            executable="tofu_visualizer_node",
            name="tofu_visualizer_node",
            output="screen",
            parameters=[{
                "plane_angle_deg": ParameterValue(LaunchConfiguration("plane_angle_deg"), value_type=float),
                "edge_align": ParameterValue(LaunchConfiguration("edge_align"), value_type=bool),
            }],
        ),

        # ── 8. (可选) RViz2 ─────────────────────────────────────
        Node(
            package="rviz2",
            executable="rviz2",
            name="rviz2",
            output="screen",
            arguments=["-d", rviz_config, "-f", "world_display"],
            condition=IfCondition(LaunchConfiguration("enable_rviz")),
        ),

        # ── 可视化基础设施 (robot_description + joint bridge + TF) ──
        OpaqueFunction(function=_viz_setup),
    ])
