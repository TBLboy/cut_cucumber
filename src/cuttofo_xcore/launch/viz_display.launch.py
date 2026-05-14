"""可视化启动文件：双臂 + 虚拟灵巧手 + RealSense 点云 + 豆腐视觉管线。

继承 ar5_dual_arm_bringup/dual_display.launch.py 的全部功能，
额外添加 viz_hand_joint_bridge 节点，并将 robot_state_publisher
重定向到 /joint_states_full（包含臂+手关节数据）。

当 enable_vision:=true 时，启动完整视觉管线：
  SAM3 检测 → 6D 姿态估计 → tofu_state_node → tofu_visualizer_node

Usage:
    # 完整可视化（臂 + 点云 + 豆腐视觉）
    ros2 launch cuttofo_xcore viz_display.launch.py

    # 只看点云，不开视觉管线
    ros2 launch cuttofo_xcore viz_display.launch.py enable_vision:=false

    # 切换到真实灵巧手
    ros2 launch cuttofo_xcore viz_display.launch.py use_real_hand:=true
"""

from __future__ import annotations

import os
import xml.etree.ElementTree as ET

import xacro
import yaml
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def _load_cuttofo_config():
    ws_root = os.environ.get(
        "DEXBOT_WS_ROOT",
        os.path.expanduser("~/Project/dexbot_ros2_ws"),
    )
    config_path = os.path.join(ws_root, "src", "cuttofo_xcore", "config", "cuttofo_config.yaml")
    if os.path.exists(config_path):
        with open(config_path, "r") as f:
            return yaml.safe_load(f)
    return {}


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


def _set_fixed_joint_origin(root: ET.Element, joint_name: str, xyz: str, rpy: str) -> None:
    """运行时修改 URDF 里固定 joint 的 origin。"""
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


def _setup(context, *args, **kwargs):
    # ---------------------------------------------------------------
    # 1. Build robot_description (same logic as dual_display.launch.py)
    # ---------------------------------------------------------------
    pkg = get_package_share_directory('ar5_dual_arm_bringup')
    xacro_path = os.path.join(pkg, 'urdf', 'AR5_dual_W4C1C1.urdf.xacro')

    right_hand_mount_xyz = LaunchConfiguration('right_hand_mount_xyz').perform(context).strip()
    right_hand_mount_roll = LaunchConfiguration('right_hand_mount_roll').perform(context).strip()
    right_hand_mount_pitch = LaunchConfiguration('right_hand_mount_pitch').perform(context).strip()
    right_hand_mount_yaw = LaunchConfiguration('right_hand_mount_yaw').perform(context).strip()

    doc = xacro.process_file(xacro_path)
    robot_xml = doc.toprettyxml(indent='  ')
    root = ET.fromstring(robot_xml)

    # Patch arm base origins (same as dual_display.launch.py)
    right_xyz = LaunchConfiguration('right_arm_xyz').perform(context).strip()
    right_rpy = LaunchConfiguration('right_arm_rpy').perform(context).strip()
    left_xyz = LaunchConfiguration('left_arm_xyz').perform(context).strip()
    left_rpy = LaunchConfiguration('left_arm_rpy').perform(context).strip()
    _set_fixed_joint_origin(root, 'fixed_right', right_xyz, right_rpy)
    _set_fixed_joint_origin(root, 'fixed_left', left_xyz, left_rpy)

    # Patch hand mount origin if specified
    if right_hand_mount_xyz or right_hand_mount_roll or right_hand_mount_pitch or right_hand_mount_yaw:
        rpy_str = f'{right_hand_mount_roll or "0"} {right_hand_mount_pitch or "0"} {right_hand_mount_yaw or "0"}'
        _set_fixed_joint_origin(root, 'right_tcp_to_hand_mount', right_hand_mount_xyz, rpy_str)

    robot_xml = ET.tostring(root, encoding='unicode')
    rsp_params = {'robot_description': robot_xml}

    # ---------------------------------------------------------------
    # 2. Read launch arguments & config
    # ---------------------------------------------------------------
    enable_rs = LaunchConfiguration('enable_realsense').perform(context).lower() == 'true'
    use_real_hand = LaunchConfiguration('use_real_hand').perform(context).lower() == 'true'
    enable_vision = LaunchConfiguration('enable_vision').perform(context).lower() == 'true'
    r_topic = LaunchConfiguration('right_joint_states_topic').perform(context)
    l_topic = LaunchConfiguration('left_joint_states_topic').perform(context)

    cfg = _load_cuttofo_config()
    vision_cfg = cfg.get("vision", {})
    cutting_cfg = cfg.get("cutting", {})

    active_arm = os.environ.get("CUTTOFO_ACTIVE_ARM", "").strip()
    if not active_arm:
        active_arm = cfg.get("active_arm", "right")

    actions = []

    # ---------------------------------------------------------------
    # 3. Static TF: world_display → world (with rotation, same as dual_display)
    #    默认 roll=-π/2, pitch=π: 把 world.Z 转到视图水平方向
    # ---------------------------------------------------------------
    actions.append(
        Node(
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
        )
    )

    # ---------------------------------------------------------------
    # 4. robot_state_publisher → reads /joint_states_full
    # ---------------------------------------------------------------
    actions.append(
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            output='screen',
            parameters=[rsp_params],
            remappings=[('joint_states', '/joint_states_full')],
        )
    )

    # ---------------------------------------------------------------
    # 5. viz_hand_joint_bridge — merges arm + hand joints
    # ---------------------------------------------------------------
    actions.append(
        Node(
            package='cuttofo_xcore',
            executable='viz_hand_joint_bridge',
            name='viz_hand_joint_bridge',
            output='screen',
            parameters=[
                {
                    'use_real_hand': use_real_hand,
                    'right_input_topic': r_topic,
                    'left_input_topic': l_topic,
                    'hand_input_topic': '/hand/joint_states',
                    'output_topic': '/joint_states_full',
                }
            ],
        )
    )

    # ---------------------------------------------------------------
    # 6. Vision pipeline (SAM3 → pose_estimator → tofu_state)
    # ---------------------------------------------------------------
    if enable_vision:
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

        calibration_file = LaunchConfiguration('calibration_file').perform(context).strip()
        if not calibration_file:
            calibration_file = default_calib

        perception_config = _find_perception_config()
        sam3_params = [
            {
                "image_topic": "/camera/camera/color/image_raw",
                "text_prompt": LaunchConfiguration('text_prompt').perform(context),
                "auto_detect": True,
                "detection_rate": 5.0,
                "detection_threshold": ParameterValue(0.30, value_type=float),
                "only_max_mask": ParameterValue(True, value_type=bool),
            },
        ]
        pose_params = [
            {
                "calibration_file": calibration_file,
                "depth_topic": "/camera/camera/depth/image_rect_raw",
                "camera_info_topic": "/camera/camera/color/camera_info",
                "pose_smoothing_alpha": 0.5,
            },
        ]
        if perception_config:
            sam3_params.insert(0, perception_config)
            pose_params.insert(0, perception_config)

        # SAM3 detector
        actions.append(
            Node(
                package="dexbot_middle_layer",
                executable="sam3_detector_node",
                name="sam3_detector_node",
                output="screen",
                parameters=sam3_params,
            )
        )

        # 6D pose estimator
        actions.append(
            Node(
                package="dexbot_middle_layer",
                executable="pose_estimator_node",
                name="pose_estimator_node",
                output="screen",
                parameters=pose_params,
            )
        )

        # Tofu state node (sliding-window smoother → /tofu_state)
        actions.append(
            Node(
                package="cuttofo_xcore",
                executable="tofu_state_node",
                name="tofu_state_node",
                output="screen",
                parameters=[{
                    "class_filter": vision_cfg.get("class_filter", "tofu"),
                    "offset_a": float(LaunchConfiguration('offset_a').perform(context)),
                    "vertical_offset": float(LaunchConfiguration('vertical_offset').perform(context)),
                    "publish_rate": 10.0,
                    "buffer_size": int(vision_cfg.get("buffer_size", 15)),
                    "jump_threshold": float(vision_cfg.get("jump_threshold", 0.05)),
                    "min_buffer_frames": int(vision_cfg.get("min_buffer_frames", 3)),
                    "valid_timeout": float(vision_cfg.get("valid_timeout", 2.0)),
                }],
            )
        )

    # ---------------------------------------------------------------
    # 7. Tofu visualizer (MarkerArray for RViz)
    #     Always started — subscribes to /tofu_state; shows nothing
    #     until the vision pipeline publishes valid data.
    # ---------------------------------------------------------------
    plane_angle = float(LaunchConfiguration('plane_angle_deg').perform(context))
    actions.append(
        Node(
            package='cuttofo_xcore',
            executable='tofu_visualizer_node',
            name='tofu_visualizer_node',
            output='screen',
            parameters=[
                {
                    'tofu_state_topic': '/tofu_state',
                    'marker_topic': '/tofu_visualization',
                    'frame_id': 'world',
                    'plane_angle_deg': plane_angle,
                    'knife_length': 0.12,
                }
            ],
        )
    )

    # ---------------------------------------------------------------
    # 8. RealSense camera (optional)
    # ---------------------------------------------------------------
    if enable_rs:
        rs_pkg = get_package_share_directory('realsense2_camera')
        rs_launch = os.path.join(rs_pkg, 'launch', 'rs_launch.py')

        from launch.actions import IncludeLaunchDescription
        from launch.launch_description_sources import PythonLaunchDescriptionSource

        actions.append(
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(rs_launch),
                launch_arguments={
                    'enable_color': 'true',
                    'enable_depth': 'true',
                    'enable_gyro': 'false',
                    'enable_accel': 'false',
                    'pointcloud.enable': 'true',
                    'align_depth.enable': 'true',
                    'color_module.profile': '640x480x30',
                    'depth_module.profile': '640x480x30',
                }.items(),
            )
        )

        # Static TF: world → camera_link (from hand-eye calibration T_base_cam)
        actions.append(
            Node(
                package='tf2_ros',
                executable='static_transform_publisher',
                name='world_to_camera_link_approx',
                output='log',
                arguments=[
                    '--frame-id', 'world',
                    '--child-frame-id', 'camera_link',
                    '--x', LaunchConfiguration('cam_x').perform(context),
                    '--y', LaunchConfiguration('cam_y').perform(context),
                    '--z', LaunchConfiguration('cam_z').perform(context),
                    '--qx', LaunchConfiguration('cam_qx').perform(context),
                    '--qy', LaunchConfiguration('cam_qy').perform(context),
                    '--qz', LaunchConfiguration('cam_qz').perform(context),
                    '--qw', LaunchConfiguration('cam_qw').perform(context),
                ],
            )
        )

    # ---------------------------------------------------------------
    # 9. RViz2
    # ---------------------------------------------------------------
    rviz_config = os.path.join(pkg, 'rviz', 'dual_display.rviz')
    actions.append(
        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            output='screen',
            arguments=['-d', rviz_config, '-f', 'world_display'],
        )
    )

    return actions


def generate_launch_description() -> LaunchDescription:
    return LaunchDescription([
        # Hand mount parameters
        DeclareLaunchArgument('right_hand_mount_xyz', default_value='0 0 0'),
        DeclareLaunchArgument('right_hand_mount_roll', default_value='0'),
        DeclareLaunchArgument('right_hand_mount_pitch', default_value='0'),
        DeclareLaunchArgument('right_hand_mount_yaw', default_value='0'),

        # Arm base positions (same defaults as dual_display.launch.py)
        DeclareLaunchArgument('right_arm_xyz', default_value='0 0 0',
                             description='右臂 base 相对 world 的平移 (m, xyz)'),
        DeclareLaunchArgument('right_arm_rpy', default_value='0 0 0',
                             description='右臂 base 相对 world 的旋转 (rad, rpy)'),
        DeclareLaunchArgument('left_arm_xyz', default_value='0 0 -0.158',
                             description='左臂 base 相对 world 的平移 (m, xyz)'),
        DeclareLaunchArgument('left_arm_rpy', default_value='3.14159265 0 0',
                             description='左臂 base 相对 world 的旋转 (rad, rpy)，默认绕X翻转180°'),

        # world_display → world rotation (same defaults as dual_display.launch.py)
        DeclareLaunchArgument('world_rot_roll', default_value='-1.5707963267948966',
                             description='world_display->world roll (rad)'),
        DeclareLaunchArgument('world_rot_pitch', default_value='3.14159265',
                             description='world_display->world pitch (rad)'),
        DeclareLaunchArgument('world_rot_yaw', default_value='0.0',
                             description='world_display->world yaw (rad)'),

        # Joint state source topics
        DeclareLaunchArgument('right_joint_states_topic', default_value='/arm_r/joint_states'),
        DeclareLaunchArgument('left_joint_states_topic', default_value='/arm_l/joint_states'),

        # RealSense
        DeclareLaunchArgument('enable_realsense', default_value='true'),

        # Camera position (world → camera_link, derived from hand-eye calibration T_base_cam)
        # T_base_cam is base→optical_frame; corrected by removing optical→link rotation
        # RealSense camera_link: X forward, Y left, Z up (standard ROS body frame)
        # RealSense optical: X right, Y down, Z forward
        DeclareLaunchArgument('cam_x', default_value='0.246382'),
        DeclareLaunchArgument('cam_y', default_value='0.184995'),
        DeclareLaunchArgument('cam_z', default_value='-0.173261'),
        DeclareLaunchArgument('cam_qx', default_value='-0.51890945'),
        DeclareLaunchArgument('cam_qy', default_value='0.47048780'),
        DeclareLaunchArgument('cam_qz', default_value='-0.37032558'),
        DeclareLaunchArgument('cam_qw', default_value='0.61010915'),

        # Hand mode
        DeclareLaunchArgument('use_real_hand', default_value='false',
                             description='false=virtual hand (open), true=subscribe to /hand/joint_states'),

        # Vision pipeline
        DeclareLaunchArgument('enable_vision', default_value='true',
                             description='Enable SAM3 + pose_estimator + tofu_state pipeline'),
        DeclareLaunchArgument('text_prompt',
                             default_value=_load_cuttofo_config().get("vision", {}).get("class_filter", "豆腐"),
                             description='SAM3 text prompt for object detection'),
        DeclareLaunchArgument('calibration_file', default_value='',
                             description='Hand-eye calibration file (empty=auto-select by active_arm)'),
        DeclareLaunchArgument('plane_angle_deg',
                             default_value=str(_load_cuttofo_config().get("cutting", {}).get("plane_angle_deg", 40.0)),
                             description='Knife plane angle (degrees)'),
        DeclareLaunchArgument('offset_a',
                             default_value=str(_load_cuttofo_config().get("cutting", {}).get("offset_a", 0.03)),
                             description='Horizontal offset from tofu center (m)'),
        DeclareLaunchArgument('vertical_offset',
                             default_value=str(_load_cuttofo_config().get("cutting", {}).get("vertical_offset", 0.03)),
                             description='Vertical offset above tofu surface (m)'),

        OpaqueFunction(function=_setup),
    ])
