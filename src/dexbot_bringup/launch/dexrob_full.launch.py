#!/usr/bin/env python3
"""
Dexbot Full System Launch File — 一键启动所有下层服务节点
==========================================================

启动节点：
- xcore_controller_node (dexbot_bottom_layer)
- pick_place_action_server (dexbot_middle_layer)
- camera_node (dexbot_bottom_layer)
- sam3_detector_node (dexbot_middle_layer)
- pose_estimator_node (dexbot_middle_layer)
- motion_planner_node (dexbot_bottom_layer)

不包含 action client，由用户手动启动：
    ros2 run dexbot_high_layer pick_place_action_client \
        --ros-args -p heart_scale:=0.18 -p num_fruits:=12

Usage:
    ros2 launch dexbot_bringup dexbot_full.launch.py
    ros2 launch dexbot_bringup dexbot_full.launch.py robot_ip:=192.168.2.84 arm_type:=right text_prompt:=strawberry
    # 或者先 source config/robot_defaults.env，然后无需显式 robot_ip:= 参数

Author: Dexbot Team
Date: 2026-04
"""

import os

from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import DeclareLaunchArgument, SetEnvironmentVariable
from launch.conditions import IfCondition
from launch.substitutions import EnvironmentVariable, LaunchConfiguration, PathJoinSubstitution
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare

# 单一真相源：默认 IP 从 $DEXBOT_ROBOT_IP 读取，fallback 192.168.2.84。
# 集中修改请见 config/robot_defaults.env。
_DEFAULT_ROBOT_IP_FALLBACK = '192.168.2.84'


def generate_launch_description():
    # ── 统一日志目录 ─────────────────────────────────────────────────
    log_dir = os.path.join(os.path.expanduser('~'), 'dexbot', 'logs')
    os.makedirs(log_dir, exist_ok=True)
    set_log_dir = SetEnvironmentVariable('ROS_LOG_DIR', log_dir)

    # ── Launch Arguments ──────────────────────────────────────────────
    robot_ip_arg = DeclareLaunchArgument(
        'robot_ip',
        default_value=EnvironmentVariable(
            'DEXBOT_ROBOT_IP', default_value=_DEFAULT_ROBOT_IP_FALLBACK
        ),
        description='Robot IP address (默认读 $DEXBOT_ROBOT_IP，fallback 192.168.2.84)',
    )

    arm_type_arg = DeclareLaunchArgument(
        'arm_type',
        default_value='left',
        description='Arm type (left or right)',
    )

    hand_can_interface_arg = DeclareLaunchArgument(
        'hand_can_interface',
        default_value='can0',
        description='Dexterous hand CAN interface name',
    )

    hand_can_interface_type_arg = DeclareLaunchArgument(
        'hand_can_interface_type',
        default_value='socketcan',
        description='Dexterous hand CAN interface type',
    )

    hand_config_arg = DeclareLaunchArgument(
        'hand_config',
        default_value=os.path.expanduser('~/Project/cucumber/dexbot_ros2_ws/src/config/O6_positions.yaml'),
        description='Dexterous hand action config file',
    )

    hand_model_arg = DeclareLaunchArgument(
        'hand_model',
        default_value='o6',
        description='Dexterous hand model (l20lite or o6)',
    )

    text_prompt_arg = DeclareLaunchArgument(
        'text_prompt',
        default_value='orange',
        description='Text prompt for SAM3 detection',
    )

    detection_rate_arg = DeclareLaunchArgument(
        'detection_rate',
        default_value='10.0',
        description='检测频率 Hz',
    )

    detection_threshold_arg = DeclareLaunchArgument(
        'detection_threshold',
        default_value='0.30',
        description='SAM3 检测置信度阈值（越低越敏感）',
    )

    sam3_only_max_mask_arg = DeclareLaunchArgument(
        'sam3_only_max_mask',
        default_value='false',
        description='SAM3 是否仅发布最高置信度目标（多橘子抓取应设为 false）',
    )

    enable_viewer_arg = DeclareLaunchArgument(
        'enable_viewer',
        default_value='true',
        description='是否启动相机可视化窗口',
    )

    viewer_display_rate_arg = DeclareLaunchArgument(
        'viewer_display_rate',
        default_value='12.0',
        description='相机可视化窗口刷新率 Hz',
    )

    viewer_stale_threshold_arg = DeclareLaunchArgument(
        'viewer_stale_threshold',
        default_value='3.0',
        description='检测/标定图像保留时长（秒）',
    )

    enable_hand_bridge_arg = DeclareLaunchArgument(
        'enable_hand_bridge',
        default_value='true',
        description='是否启动独立灵巧手 CAN bridge 节点',
    )

    enable_internal_hand_arg = DeclareLaunchArgument(
        'enable_internal_hand',
        default_value='true',
        description='robot_controller_node 内部手控开关（true 时提供 /robot/gripper_action）',
    )

    enable_tool_offset_arg = DeclareLaunchArgument(
        'enable_tool_offset',
        default_value='true',
        description='是否启用工具偏移（true=返回抓取工作点，false=返回机械臂末端）',
    )

    arm_backend_arg = DeclareLaunchArgument(
        'arm_backend',
        default_value='xcore',
        description='机械臂后端: xcore / lbot / auto',
    )

    xcore_sdk_root_arg = DeclareLaunchArgument(
        'xcore_sdk_root',
        default_value=os.path.expanduser('~/Project/cucumber/dexbot_ros2_ws/src/dexbot_bottom_layer/dexbot_bottom_layer/xcoresdk_python-v0.5.1.ar_12'),
        description='xCore SDK 根目录',
    )

    xcore_robot_class_arg = DeclareLaunchArgument(
        'xcore_robot_class',
        default_value='auto',
        description='xCore 机器人类名(auto/xMateErProRobot/xMateRobot/xMateCr5Robot)',
    )

    xcore_local_ip_arg = DeclareLaunchArgument(
        'xcore_local_ip',
        default_value='192.168.2.6',
        description='xCore 本机网卡 IP（留空自动路由检测）',
    )

    xcore_use_stream_arg = DeclareLaunchArgument(
        'xcore_use_stream',
        default_value='false',
        description='xCore 是否启用 StreamExecutor（默认 false，稳定模式）',
    )

    xcore_rt_follow_arg = DeclareLaunchArgument(
        'xcore_rt_follow',
        default_value='false',
        description='xCore 是否启用实时 FollowPosition（默认 false）',
    )

    # ── 感知层配置文件 ────────────────────────────────────────────────
    perception_config = PathJoinSubstitution(
        [FindPackageShare('dexbot_bottom_layer'), 'config', 'perception_params.yaml']
    )

    # ── 编排层配置文件 ────────────────────────────────────────────────
    orchestration_config = PathJoinSubstitution(
        [FindPackageShare('dexbot_middle_layer'), 'config', 'orchestration_params.yaml']
    )

    # ── Nodes ─────────────────────────────────────────────────────────

    # Robot controller node (wraps lbot_planner RobotController)
    robot_controller = Node(
        package='dexbot_bottom_layer',
        executable='xcore_controller_node',
        name='xcore_controller_node',
        output='screen',
        parameters=[
            {'robot_ip': LaunchConfiguration('robot_ip')},
            {'arm_type': LaunchConfiguration('arm_type')},
            {'auto_confirm': True},
            {'gripper_config': LaunchConfiguration('hand_config')},
            {'hand_can_interface': LaunchConfiguration('hand_can_interface')},
            {'hand_can_interface_type': LaunchConfiguration('hand_can_interface_type')},
            {'hand_model': LaunchConfiguration('hand_model')},
            {'enable_internal_hand': LaunchConfiguration('enable_internal_hand')},
            {'enable_tool_offset': LaunchConfiguration('enable_tool_offset')},
            {'arm_backend': LaunchConfiguration('arm_backend')},
            {'xcore_sdk_root': LaunchConfiguration('xcore_sdk_root')},
            {'xcore_robot_class': LaunchConfiguration('xcore_robot_class')},
            {'xcore_local_ip': LaunchConfiguration('xcore_local_ip')},
            {'xcore_use_stream': LaunchConfiguration('xcore_use_stream')},
            {'xcore_rt_follow': LaunchConfiguration('xcore_rt_follow')},
        ],
    )

    # Pick-place action server (orchestration，状态机编排)
    pick_place_server = Node(
        package='dexbot_middle_layer',
        executable='pick_place_action_server',
        name='pick_place_action_server',
        output='screen',
        parameters=[
            orchestration_config,
            {'arm_type': LaunchConfiguration('arm_type')},
            {'default_fruit_type': LaunchConfiguration('text_prompt')},
        ],
    )

    # Camera node
    camera_node = Node(
        package='dexbot_bottom_layer',
        executable='camera_node',
        name='camera_node',
        output='screen',
        parameters=[perception_config],
    )

    # SAM3 detector node（节点名必须与 YAML 中的 key 一致）
    sam3_detector = Node(
        package='dexbot_middle_layer',
        executable='sam3_detector_node',
        name='sam3_detector_node',
        output='screen',
        parameters=[
            perception_config,
            {
                'auto_detect': True,
                'detection_rate': ParameterValue(
                    LaunchConfiguration('detection_rate'), value_type=float
                ),
                'detection_threshold': ParameterValue(
                    LaunchConfiguration('detection_threshold'), value_type=float
                ),
                'only_max_mask': ParameterValue(
                    LaunchConfiguration('sam3_only_max_mask'), value_type=bool
                ),
                'text_prompt': LaunchConfiguration('text_prompt'),
            },
        ],
    )

    # Pose estimator node
    pose_estimator = Node(
        package='dexbot_middle_layer',
        executable='pose_estimator_node',
        name='pose_estimator_node',
        output='screen',
        parameters=[perception_config],
    )

    # Motion planner node
    motion_planner = Node(
        package='dexbot_bottom_layer',
        executable='motion_planner_node',
        name='motion_planner_node',
        output='screen',
        parameters=[
            {'robot_ip': LaunchConfiguration('robot_ip')},
            {'arm_type': LaunchConfiguration('arm_type')},
        ],
    )

    # Dedicated hand bridge node (typed /hand/* services over CAN)
    hand_bridge_node = Node(
        package='dexbot_bottom_layer',
        executable='hand_bridge_node',
        name='hand_bridge_node',
        output='screen',
        condition=IfCondition(LaunchConfiguration('enable_hand_bridge')),
        parameters=[
            {'hand_type': LaunchConfiguration('arm_type')},
            {'hand_config': LaunchConfiguration('hand_config')},
            {'hand_can_interface': LaunchConfiguration('hand_can_interface')},
            {'hand_can_interface_type': LaunchConfiguration('hand_can_interface_type')},
            {'hand_model': LaunchConfiguration('hand_model')},
        ],
    )

    # Camera viewer node (optional)
    camera_viewer = Node(
        package='dexbot_toolbox',
        executable='camera_viewer_node',
        name='camera_viewer_node',
        output='screen',
        condition=IfCondition(LaunchConfiguration('enable_viewer')),
        parameters=[
            {'display_rate': LaunchConfiguration('viewer_display_rate')},
            {'stale_threshold': LaunchConfiguration('viewer_stale_threshold')},
        ],
    )

    return LaunchDescription(
        [
            # Log directory
            set_log_dir,
            # Arguments
            robot_ip_arg,
            arm_type_arg,
            hand_can_interface_arg,
            hand_can_interface_type_arg,
            hand_config_arg,
            hand_model_arg,
            text_prompt_arg,
            detection_rate_arg,
            detection_threshold_arg,
            sam3_only_max_mask_arg,
            enable_viewer_arg,
            viewer_display_rate_arg,
            viewer_stale_threshold_arg,
            enable_hand_bridge_arg,
            enable_internal_hand_arg,
            enable_tool_offset_arg,
            arm_backend_arg,
            xcore_sdk_root_arg,
            xcore_robot_class_arg,
            xcore_local_ip_arg,
            xcore_use_stream_arg,
            xcore_rt_follow_arg,
            # Nodes
            robot_controller,
            hand_bridge_node,
            pick_place_server,
            camera_node,
            sam3_detector,
            pose_estimator,
            motion_planner,
            camera_viewer,
        ]
    )
