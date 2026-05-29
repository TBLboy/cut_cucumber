"""可视化启动文件：双臂 + 虚拟灵巧手 + RealSense 点云 + 豆腐视觉管线。

继承 dexbot_middle_layer/CutTofo/toolbox/ar5_dual_arm_bringup 的双臂可视化资源，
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
import sys
import xml.etree.ElementTree as ET

_LAUNCH_DIR = os.path.dirname(os.path.realpath(__file__))
_PKG_SRC = os.path.normpath(os.path.join(_LAUNCH_DIR, ".."))
if _PKG_SRC not in sys.path:
    sys.path.insert(0, _PKG_SRC)

import numpy as np
import yaml
from ament_index_python.packages import get_package_share_directory
from cuttofo_xcore.ar5_toolbox_paths import (
    ar5_dual_arm_bringup_dir,
    default_hand_eye_calibration_file,
    expand_package_urls,
    find_ws_root,
    process_dual_arm_xacro,
)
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


def _compute_camera_link_tf(calib_file):
    """Load T_base_cam from calibration file, compute world→camera_link TF.

    Returns (x, y, z, qx, qy, qz, qw) or None.
    """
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
    pkg = ar5_dual_arm_bringup_dir()
    xacro_path = os.path.join(pkg, 'urdf', 'AR5_dual_W4C1C1.urdf.xacro')

    right_hand_mount_xyz = LaunchConfiguration('right_hand_mount_xyz').perform(context).strip()
    right_hand_mount_roll = LaunchConfiguration('right_hand_mount_roll').perform(context).strip()
    right_hand_mount_pitch = LaunchConfiguration('right_hand_mount_pitch').perform(context).strip()
    right_hand_mount_yaw = LaunchConfiguration('right_hand_mount_yaw').perform(context).strip()

    robot_xml = process_dual_arm_xacro(xacro_path)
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

    robot_xml = expand_package_urls(ET.tostring(root, encoding='unicode'))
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

    active_arm = os.environ.get("CUTTOFO_ACTIVE_ARM", "").strip()
    if not active_arm:
        active_arm = cfg.get("active_arm", "right")

    # Determine calibration file for camera TF (same logic as vision block)
    if active_arm == "left":
        calib_file = vision_cfg.get(
            "calibration_file_left",
            "/home/tbl/Project/dexbot_ros2_ws/src/config/calib_left/calibration_result_left.yaml",
        )
    else:
        calib_file = vision_cfg.get(
            "calibration_file_right",
            default_hand_eye_calibration_file(find_ws_root()),
        )

    # Compute world→camera_link TF from calibration T_base_cam
    cam_tf = _compute_camera_link_tf(calib_file)
    if cam_tf is None:
        cam_tf = (0.246382, 0.184995, -0.173261,
                  -0.51890945, 0.47048780, -0.37032558, 0.61010915)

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
        calibration_file = LaunchConfiguration('calibration_file').perform(context).strip()
        if not calibration_file:
            calibration_file = calib_file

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
                "depth_topic": "/camera/camera/aligned_depth_to_color/image_raw",
                "camera_info_topic": "/camera/camera/aligned_depth_to_color/camera_info",
                "pose_smoothing_alpha": 0.5,
                "corner_mode": vision_cfg.get("corner_mode", "aabb"),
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
    edge_align = LaunchConfiguration('edge_align').perform(context).lower() in ('1', 'true', 'yes', 'on')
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
                    'edge_align': edge_align,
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
                    'rgb_camera.color_profile': '1280x720x30',
                    'depth_module.depth_profile': '848x480x30',
                }.items(),
            )
        )

        # Static TF: world → camera_link (computed from T_base_cam)
        tx, ty, tz, qx, qy, qz, qw = cam_tf
        actions.append(
            Node(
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
        # Camera TF auto-computed from T_base_cam in calibration file (see _setup)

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
                             default_value=str(_load_cuttofo_config().get("cutting", {}).get("phase2_prepare", {}).get("plane_angle_deg", 40.0)),
                             description='Phase2 prepare knife plane angle (degrees)'),
        DeclareLaunchArgument('edge_align',
                             default_value=str(_load_cuttofo_config().get("cutting", {}).get("phase2_prepare", {}).get("edge_align", False)).lower(),
                             description='Align knife spine with tofu right-edge direction'),
        DeclareLaunchArgument('offset_a',
                             default_value=str(_load_cuttofo_config().get("cutting", {}).get("phase2_prepare", {}).get("offset_a", 0.03)),
                             description='Phase2 prepare horizontal offset from tofu reference corner (m)'),
        DeclareLaunchArgument('vertical_offset',
                              default_value=str(_load_cuttofo_config().get("cutting", {}).get("phase2_prepare", {}).get("vertical_offset", 0.03)),
                              description='Phase2 prepare vertical offset above tofu surface (m)'),
        OpaqueFunction(function=_setup),
    ])
