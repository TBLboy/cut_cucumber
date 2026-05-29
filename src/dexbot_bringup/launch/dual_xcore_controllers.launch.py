#!/usr/bin/env python3
"""双臂 xCore：同一 ROS 图内启动两个 ``xcore_controller_node``，命名空间 ``arm_l`` / ``arm_r``。

- 左臂话题/服务前缀：``/arm_l/``，例如 ``/arm_l/joint_states``、``/arm_l/robot/move_joints``
- 右臂：``/arm_r/...``

``xcore_controller_node`` 使用相对话题名，配合 ``PushRosNamespace`` 自动加前缀。

灵巧手：两臂若各接一套 CAN，请分别设置 ``arm_l_hand_can_interface`` / ``arm_r_hand_can_interface``；
若只有一条 CAN 总线，请将一侧 ``enable_internal_hand`` 设为 false 或改用 ``hand_bridge`` 方案。

Usage::

    # 用全局默认 IP（来自 config/robot_defaults.env 或 $DEXBOT_ROBOT_IP）
    ros2 launch dexbot_bringup dual_xcore_controllers.launch.py

    # 或者显式覆盖
    ros2 launch dexbot_bringup dual_xcore_controllers.launch.py \\
        arm_l_robot_ip:=192.168.2.84 arm_r_robot_ip:=192.168.2.84

与双臂 RViz 合并关节::

    ros2 launch ar5_dual_arm_bringup dual_display.launch.py joint_state_source:=robot \\
        left_joint_states_topic:=/arm_l/joint_states \\
        right_joint_states_topic:=/arm_r/joint_states
"""

import os

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, GroupAction, SetEnvironmentVariable
from launch.substitutions import EnvironmentVariable, LaunchConfiguration
# 注意：humble 的 PushRosNamespace 在 launch_ros.actions，而不是 launch.actions。
from launch_ros.actions import Node, PushRosNamespace

# 单一真相源：默认 IP 从环境变量 $DEXBOT_ROBOT_IP 读取（左右臂分别允许独立覆盖），
# fallback 192.168.2.161（右臂）。集中修改请见 config/robot_defaults.env。
_DEFAULT_ROBOT_IP_FALLBACK = '192.168.2.161'
# Empty = SDK auto-detect via `ip route get <robot_ip>` (see config/robot_defaults.env).
_DEFAULT_LOCAL_IP_FALLBACK = ''

def _find_ws_root() -> str:
    """Workspace with src/dexbot_bottom_layer (nested dexbot_ros2_ws/ supported)."""
    env_root = os.environ.get("DEXBOT_WS_ROOT", "").strip()
    if env_root and os.path.isdir(os.path.join(env_root, "src", "dexbot_bottom_layer")):
        return os.path.normpath(env_root)

    p = os.path.dirname(os.path.realpath(__file__))
    for _ in range(14):
        for root in (p, os.path.join(p, "dexbot_ros2_ws")):
            if os.path.isdir(os.path.join(root, "src", "dexbot_bottom_layer")):
                return os.path.normpath(root)
        p = os.path.dirname(p)
    return os.path.expanduser("~/projects/dexbot_ros2_ws_525/dexbot_ros2_ws")


_WS = _find_ws_root()
_DEFAULT_HAND = os.path.join(_WS, 'src', 'config', 'O6_positions.yaml')
_DEFAULT_SDK = os.path.join(
    _WS,
    'src',
    'dexbot_bottom_layer',
    'dexbot_bottom_layer',
    'xcoresdk_python-v0.5.1.ar_12',
)


def _xcore_params(robot_ip: LaunchConfiguration, arm_type: str, hand_can: LaunchConfiguration):
    """单臂节点参数列表（与 dexrob_full 中 xcore 对齐，便于复用 launch 传参）。"""
    return [
        {'robot_ip': robot_ip},
        {'arm_type': arm_type},
        {'auto_confirm': True},
        {'gripper_config': LaunchConfiguration('hand_config')},
        {'hand_can_interface': hand_can},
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
        {'xcore_calibrate_force_before_rt_path': LaunchConfiguration('xcore_calibrate_force_before_rt_path')},
    ]


def _controller_remappings():
    """将 xcore_controller_node 的绝对 /robot/* 接口重映射到命名空间内相对名。"""
    return [
        ('/joint_states', 'joint_states'),
        ('/robot/cartesian_pose', 'robot/cartesian_pose'),
        ('/robot/rt_cartesian_stream/status', 'robot/rt_cartesian_stream/status'),
        ('/robot/rt_cartesian_stream/target_pose', 'robot/rt_cartesian_stream/target_pose'),
        ('/robot/get_state', 'robot/get_state'),
        ('/robot/move_joints', 'robot/move_joints'),
        ('/robot/move_joint_sequence', 'robot/move_joint_sequence'),
        ('/robot/move_cartesian', 'robot/move_cartesian'),
        ('/robot/enable_arm', 'robot/enable_arm'),
        ('/robot/emergency_stop', 'robot/emergency_stop'),
        ('/robot/stop_motion', 'robot/stop_motion'),
        ('/robot/clear_errors', 'robot/clear_errors'),
        ('/robot/calibrate_force_sensor', 'robot/calibrate_force_sensor'),
        ('/robot/set_collision_detection', 'robot/set_collision_detection'),
        ('/robot/start_cartesian_jog', 'robot/start_cartesian_jog'),
        ('/robot/stop_cartesian_jog', 'robot/stop_cartesian_jog'),
        ('/robot/start_rt_follow', 'robot/start_rt_follow'),
        ('/robot/stop_rt_follow', 'robot/stop_rt_follow'),
        ('/robot/start_rt_cartesian_stream', 'robot/start_rt_cartesian_stream'),
        ('/robot/stop_rt_cartesian_stream', 'robot/stop_rt_cartesian_stream'),
        ('/robot/move_rt_cartesian_segment', 'robot/move_rt_cartesian_segment'),
        ('/robot/move_rt_cartesian_path', 'robot/move_rt_cartesian_path'),
        ('/robot/optimize_joint_comfort', 'robot/optimize_joint_comfort'),
        ('/robot/gripper_action', 'robot/gripper_action'),
    ]


def generate_launch_description():
    log_dir = os.path.join(os.path.expanduser('~'), 'dexbot', 'logs')
    os.makedirs(log_dir, exist_ok=True)
    set_log_dir = SetEnvironmentVariable('ROS_LOG_DIR', log_dir)
    set_log_level = SetEnvironmentVariable('RCUTILS_LOG_LEVEL', 'FATAL')

    arm_l_ip = DeclareLaunchArgument(
        'arm_l_robot_ip',
        default_value=EnvironmentVariable(
            'DEXBOT_ARM_L_ROBOT_IP',
            default_value=EnvironmentVariable(
                'DEXBOT_ROBOT_IP',
                default_value=_DEFAULT_ROBOT_IP_FALLBACK,
            ),
        ),
        description='左臂（arm_l 命名空间）控制器 IP（默认读 $DEXBOT_ARM_L_ROBOT_IP / $DEXBOT_ROBOT_IP）',
    )
    arm_r_ip = DeclareLaunchArgument(
        'arm_r_robot_ip',
        default_value=EnvironmentVariable(
            'DEXBOT_ARM_R_ROBOT_IP',
            default_value=EnvironmentVariable(
                'DEXBOT_ROBOT_IP',
                default_value=_DEFAULT_ROBOT_IP_FALLBACK,
            ),
        ),
        description='右臂（arm_r 命名空间）控制器 IP（默认读 $DEXBOT_ARM_R_ROBOT_IP / $DEXBOT_ROBOT_IP）',
    )
    hand_config = DeclareLaunchArgument(
        'hand_config',
        default_value=_DEFAULT_HAND,
        description='灵巧手动作 YAML（两臂默认共用同一份配置时可相同路径）',
    )
    arm_l_hand_can = DeclareLaunchArgument(
        'arm_l_hand_can_interface',
        default_value='can0',
        description='左臂灵巧手 CAN 接口名',
    )
    arm_r_hand_can = DeclareLaunchArgument(
        'arm_r_hand_can_interface',
        default_value='can1',
        description='右臂灵巧手 CAN 接口名（单 CAN 时请改参数或关 enable_internal_hand）',
    )
    hand_can_interface_type = DeclareLaunchArgument(
        'hand_can_interface_type',
        default_value='socketcan',
        description='CAN 接口类型',
    )
    hand_model = DeclareLaunchArgument(
        'hand_model',
        default_value='o6',
        description='灵巧手型号',
    )
    enable_internal_hand = DeclareLaunchArgument(
        'enable_internal_hand',
        default_value='true',
        description='xcore 内部手控（robot/gripper_action）；双 CAN 冲突时请关一侧或改接口',
    )
    enable_tool_offset = DeclareLaunchArgument(
        'enable_tool_offset',
        default_value='true',
        description='是否启用工具偏移',
    )
    arm_backend = DeclareLaunchArgument(
        'arm_backend',
        default_value='xcore',
        description='机械臂后端: xcore / lbot / auto',
    )
    xcore_sdk_root = DeclareLaunchArgument(
        'xcore_sdk_root',
        default_value=_DEFAULT_SDK,
        description='xCore SDK 根目录',
    )
    xcore_robot_class = DeclareLaunchArgument(
        'xcore_robot_class',
        default_value='auto',
        description='xCore 机器人类名',
    )
    xcore_local_ip = DeclareLaunchArgument(
        'xcore_local_ip',
        default_value=EnvironmentVariable(
            'DEXBOT_LOCAL_IP', default_value=_DEFAULT_LOCAL_IP_FALLBACK
        ),
        description='本机与机械臂通信网卡 IP（空则 SDK 自动；默认读 $DEXBOT_LOCAL_IP）',
    )
    xcore_use_stream = DeclareLaunchArgument(
        'xcore_use_stream',
        default_value='false',
        description='xCore StreamExecutor',
    )
    xcore_rt_follow = DeclareLaunchArgument(
        'xcore_rt_follow',
        default_value='false',
        description='xCore 实时 FollowPosition',
    )
    xcore_calibrate_force_before_rt_path = DeclareLaunchArgument(
        'xcore_calibrate_force_before_rt_path',
        default_value='true',
        description='进入 xCore RT 笛卡尔路径前是否执行力矩传感器动态标定',
    )

    node_l = Node(
        package='dexbot_bottom_layer',
        executable='xcore_controller_node',
        name='xcore_controller_node',
        output='screen',
        remappings=_controller_remappings(),
        parameters=_xcore_params(
            LaunchConfiguration('arm_l_robot_ip'),
            'left',
            LaunchConfiguration('arm_l_hand_can_interface'),
        ),
    )

    node_r = Node(
        package='dexbot_bottom_layer',
        executable='xcore_controller_node',
        name='xcore_controller_node',
        output='screen',
        remappings=_controller_remappings(),
        parameters=_xcore_params(
            LaunchConfiguration('arm_r_robot_ip'),
            'right',
            LaunchConfiguration('arm_r_hand_can_interface'),
        ),
    )

    group_l = GroupAction(actions=[PushRosNamespace('arm_l'), node_l])
    group_r = GroupAction(actions=[PushRosNamespace('arm_r'), node_r])

    return LaunchDescription(
        [
            set_log_dir,
            set_log_level,
            arm_l_ip,
            arm_r_ip,
            hand_config,
            arm_l_hand_can,
            arm_r_hand_can,
            hand_can_interface_type,
            hand_model,
            enable_internal_hand,
            enable_tool_offset,
            arm_backend,
            xcore_sdk_root,
            xcore_robot_class,
            xcore_local_ip,
            xcore_use_stream,
            xcore_rt_follow,
            xcore_calibrate_force_before_rt_path,
            group_l,
            group_r,
        ]
    )
