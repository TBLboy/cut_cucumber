"""
标定系统启动文件
================

启动手眼标定所需节点；可选包含 Intel RealSense（与 ArUco 默认话题一致）。

RealSense + 自动标定（不示教）示例见包内说明或下方参数：
  launch_realsense:=true enable_camera:=false auto_start:=true
  manual_enable_drag:=false manual_enter_to_sample:=false
  # RealSense（rs_launch 默认）彩色图多为 /camera/camera/color/image_raw，勿误用 /camera/color/...
  camera_image_topic:=/camera/camera/color/image_raw

---------------------------------------------------------------------------
与「精简旧版 launch」（例如仅 Orbbec + 硬编码 /camera/color/...）的主要差异
---------------------------------------------------------------------------

**不要**用旧版整文件替换本文件，否则至少会丢失：

- **launch_realsense** + **realsense2_camera** 的 IncludeLaunchDescription；
- **camera_image_topic** / **camera_info_topic** 传入 ArUco 与 hand_eye（旧版里 ArUco 写死
  ``/camera/color/camera_info``，与 RealSense 默认 ``/camera/camera/color/...`` 不一致，易无图）；
- **camera_viewer_node** 的 ``image_topic`` 参数（需与 RealSense 一致）；
- hand_eye 的 **replay_poses_file / replay_strict / save_manual_replay_poses /
  replay_poses_output_file**（与 ``hand_eye_replay_gui``、自动标定关节回放 JSON 配套）；
- **auto_workspace_***、**state_sync_wait_sec**、**auto_post_move_settle_sec** 等自动标定与采样质量参数。

**dexbot_toolbox.gui.hand_eye_replay_gui** 默认在子进程里执行的本 launch，依赖上述参数名与
``launch_realsense`` / ``camera_*_topic`` 组合；整段替换旧版会破坏该一键启动。

旧版里合理的「说明性」注释（各 DeclareLaunchArgument 的含义）已吸收进本文件各参数的
``description``；若需改默认 IP、输出路径、左右臂，请在命令行覆盖 ``robot_ip``、
``output_file``、``arm_type`` 等，而不要回退到硬编码路径的旧 launch。
"""

import os

from ament_index_python.packages import PackageNotFoundError, get_package_share_directory
from launch import LaunchDescription
from launch.actions import (
    DeclareLaunchArgument,
    IncludeLaunchDescription,
    LogInfo,
    RegisterEventHandler,
    SetEnvironmentVariable,
    Shutdown,
)
from launch.conditions import IfCondition
from launch.event_handlers import OnProcessExit
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import EnvironmentVariable, LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare

# 单一真相源：默认 IP 从 $DEXBOT_ROBOT_IP 读取，fallback 192.168.2.84。
# 集中修改请见 config/robot_defaults.env。
_DEFAULT_ROBOT_IP_FALLBACK = '192.168.2.84'


def generate_launch_description():
    """生成启动描述"""

    log_dir = os.path.join(os.path.expanduser('~'), 'Yiping', 'dexbot_ros2_ws', 'logs')
    os.makedirs(log_dir, exist_ok=True)
    set_log_dir = SetEnvironmentVariable('ROS_LOG_DIR', log_dir)

    robot_ip_arg = DeclareLaunchArgument(
        'robot_ip',
        default_value=EnvironmentVariable(
            'DEXBOT_ROBOT_IP', default_value=_DEFAULT_ROBOT_IP_FALLBACK
        ),
        description='机器人 IP 地址（默认读 $DEXBOT_ROBOT_IP，fallback 192.168.2.84）',
    )

    marker_length_arg = DeclareLaunchArgument(
        'marker_length', default_value='0.038', description='ArUco 标记边长（米）'
    )

    max_samples_arg = DeclareLaunchArgument(
        'max_samples', default_value='30', description='手眼标定最大采样数'
    )

    output_file_arg = DeclareLaunchArgument(
        'output_file',
        default_value=os.path.expanduser(
            '~/Yiping/dexbot_ros2_ws/src/config1/calibration_result.yaml'
        ),
        description='标定结果输出文件',
    )

    save_sample_data_arg = DeclareLaunchArgument(
        'save_sample_data',
        default_value='true',
        description='是否保存采样原始数据（CSV+JSON）',
    )

    sample_log_file_arg = DeclareLaunchArgument(
        'sample_log_file',
        default_value='',
        description='采样原始数据CSV路径（空=自动命名）',
    )

    arm_type_arg = DeclareLaunchArgument(
        'arm_type', default_value='right', description='臂类型: right 或 left'
    )

    enable_viewer_arg = DeclareLaunchArgument(
        'enable_viewer', default_value='true', description='是否启动相机可视化窗口'
    )

    enable_camera_arg = DeclareLaunchArgument(
        'enable_camera',
        default_value='true',
        description='是否启动 Orbbec camera_node；RealSense 时请设为 false 并设 launch_realsense:=true',
    )

    launch_realsense_arg = DeclareLaunchArgument(
        'launch_realsense',
        default_value='false',
        description='是否 include realsense2_camera/rs_launch.py（需 apt 安装驱动）',
    )

    camera_image_topic_arg = DeclareLaunchArgument(
        'camera_image_topic',
        default_value='/camera/camera/color/image_raw',
        description=(
            '彩色图话题（ArUco 与 hand_eye 等待第一帧共用）。'
            'RealSense rs_launch 默认多为 /camera/camera/...；若手眼卡在「等待相机出图」请 ros2 topic list 核对。'
        ),
    )

    camera_info_topic_arg = DeclareLaunchArgument(
        'camera_info_topic',
        default_value='/camera/camera/color/camera_info',
        description='CameraInfo 话题（须与 camera_image_topic 同一相机前缀）',
    )

    auto_start_arg = DeclareLaunchArgument(
        'auto_start',
        default_value='false',
        description='true：出图后自动跑关节空间自动标定（不示教拖动）',
    )

    auto_vel_scale_arg = DeclareLaunchArgument(
        'auto_vel_scale', default_value='0.4', description='自动标定速度缩放'
    )

    max_joint_step_deg_arg = DeclareLaunchArgument(
        'max_joint_step_deg', default_value='20.0', description='相邻标定点最大关节步长(度)'
    )

    state_sync_tol_deg_arg = DeclareLaunchArgument(
        'state_sync_tol_deg', default_value='2.0', description='采样前状态同步误差(度)'
    )

    state_sync_wait_sec_arg = DeclareLaunchArgument(
        'state_sync_wait_sec',
        default_value='3.0',
        description='采样前等待关节反馈与目标一致的最长时间(秒)，UDP 慢时可加大',
    )

    auto_post_move_settle_sec_arg = DeclareLaunchArgument(
        'auto_post_move_settle_sec',
        default_value='3.0',
        description='自动标定每点 move 完成后、采图前的静置时间(秒)，越长越稳但越慢',
    )

    x_min_arg = DeclareLaunchArgument(
        'x_min',
        default_value='0.15',
        description='hand_eye 全局 TCP x 下限(米)；手动+auto_workspace_relative 时在 start 后以当前位为心',
    )
    x_max_arg = DeclareLaunchArgument(
        'x_max',
        default_value='0.60',
        description='hand_eye 全局 TCP x 上限(米)；同上',
    )
    y_min_arg = DeclareLaunchArgument(
        'y_min', default_value='-1.0', description='工作空间 y 最小值（米）'
    )

    y_max_arg = DeclareLaunchArgument(
        'y_max', default_value='1.0', description='工作空间 y 最大值（米）'
    )
    z_min_arg = DeclareLaunchArgument(
        'z_min',
        default_value='-0.50',
        description='hand_eye 全局 TCP z 下限(米)，相对框内仍生效',
    )

    auto_workspace_relative_arg = DeclareLaunchArgument(
        'auto_workspace_relative',
        default_value='true',
        description='自动标定：以起始 TCP 为中心的立方体工作空间（避免固定正 x 框筛掉负 x 区域）',
    )

    auto_workspace_half_extent_m_arg = DeclareLaunchArgument(
        'auto_workspace_half_extent_m',
        default_value='0.45',
        description='相对工作空间半边长（米，xyz 相同）',
    )

    auto_joint_perturb_scale_arg = DeclareLaunchArgument(
        'auto_joint_perturb_scale',
        default_value='0.5',
        description='自动标定关节扰动缩放：1.0 最大约±20°/关节；调小则末端位移更小',
    )

    replay_poses_file_arg = DeclareLaunchArgument(
        'replay_poses_file',
        default_value='',
        description='自动标定：若为非空且文件存在，则按该 JSON 关节轨迹复现（手动标定保存的 *_replay_poses.json）',
    )

    replay_strict_arg = DeclareLaunchArgument(
        'replay_strict',
        default_value='true',
        description='严格回放：按 JSON 原顺序逐点执行，不做工作空间/步长/状态同步跳过',
    )

    save_manual_replay_poses_arg = DeclareLaunchArgument(
        'save_manual_replay_poses',
        default_value='true',
        description='手动标定 q 计算成功后，是否写入关节复现 JSON',
    )

    replay_poses_output_file_arg = DeclareLaunchArgument(
        'replay_poses_output_file',
        default_value='',
        description='关节复现 JSON 路径；空则与 output_file 同目录 calibration_result_replay_poses.json',
    )

    xcore_sdk_root_arg = DeclareLaunchArgument(
        'xcore_sdk_root',
        default_value=os.path.join(
            os.path.expanduser('~/Yiping/dexbot_ros2_ws/src'),
            'dexbot_bottom_layer',
            'dexbot_bottom_layer',
            'xcoresdk_python-v0.5.1.ar_12',
        ),
        description='xCore SDK 根目录',
    )

    tcp_pose_coord_mode_arg = DeclareLaunchArgument(
        'tcp_pose_coord_mode',
        default_value='base',
        description='TCP 采样坐标系: base 或 arm_local',
    )

    manual_enter_to_sample_arg = DeclareLaunchArgument(
        'manual_enter_to_sample',
        default_value='true',
        description='手动模式：终端 Enter 采样（自动标定时建议 false）',
    )

    manual_enable_drag_arg = DeclareLaunchArgument(
        'manual_enable_drag',
        default_value='true',
        description='手动模式：是否自动 enableDrag（自动标定请 false）',
    )

    manual_drag_space_arg = DeclareLaunchArgument(
        'manual_drag_space', default_value='cartesian', description='拖动空间'
    )

    manual_drag_type_arg = DeclareLaunchArgument(
        'manual_drag_type', default_value='freely', description='拖动类型'
    )

    manual_drag_enable_button_arg = DeclareLaunchArgument(
        'manual_drag_enable_button', default_value='true', description='拖动是否需按键'
    )

    realsense_serial_arg = DeclareLaunchArgument(
        'realsense_serial',
        default_value='',
        description='RealSense 序列号过滤，空为任意',
    )

    realsense_launch_actions = []
    try:
        rs_share = get_package_share_directory('realsense2_camera')
        realsense_launch_actions.append(
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    os.path.join(rs_share, 'launch', 'rs_launch.py')
                ),
                condition=IfCondition(LaunchConfiguration('launch_realsense')),
                launch_arguments=[
                    ('serial_no', LaunchConfiguration('realsense_serial')),
                    ('enable_color', 'true'),
                    ('enable_depth', 'true'),
                    ('rgb_camera.color_profile', '640x480x30'),
                    ('depth_module.depth_profile', '640x480x30'),
                ],
            )
        )
    except PackageNotFoundError:
        realsense_launch_actions.append(
            LogInfo(
                condition=IfCondition(LaunchConfiguration('launch_realsense')),
                msg=(
                    '未找到 realsense2_camera 包：请安装 ros-$ROS_DISTRO-realsense2-camera，'
                    '或先手动 ros2 launch realsense2_camera rs_launch.py，并设 launch_realsense:=false。'
                ),
            )
        )

    camera_node = Node(
        package='dexbot_bottom_layer',
        executable='camera_node',
        name='camera_node',
        output='screen',
        parameters=[
            PathJoinSubstitution(
                [FindPackageShare('dexbot_bottom_layer'), 'config', 'perception_params.yaml']
            )
        ],
        condition=IfCondition(LaunchConfiguration('enable_camera')),
    )

    aruco_detector_node = Node(
        package='dexbot_toolbox',
        executable='aruco_detector_node',
        name='aruco_detector',
        output='screen',
        parameters=[
            {
                'marker_length': LaunchConfiguration('marker_length'),
                'dictionary': 0,
                'camera_info_topic': LaunchConfiguration('camera_info_topic'),
                'image_topic': LaunchConfiguration('camera_image_topic'),
                'publish_debug_image': True,
                'publish_tf': False,
            }
        ],
    )

    hand_eye_calibration_node = Node(
        package='dexbot_toolbox',
        executable='hand_eye_calibration_node',
        name='hand_eye_calibration',
        output='screen',
        parameters=[
            {
                'robot_ip': LaunchConfiguration('robot_ip'),
                'max_samples': LaunchConfiguration('max_samples'),
                'min_samples': 10,
                'output_file': LaunchConfiguration('output_file'),
                'save_sample_data': LaunchConfiguration('save_sample_data'),
                'sample_log_file': LaunchConfiguration('sample_log_file'),
                'arm_type': LaunchConfiguration('arm_type'),
                'auto_start': LaunchConfiguration('auto_start'),
                'auto_vel_scale': LaunchConfiguration('auto_vel_scale'),
                'max_joint_step_deg': LaunchConfiguration('max_joint_step_deg'),
                'state_sync_tol_deg': LaunchConfiguration('state_sync_tol_deg'),
                'state_sync_wait_sec': LaunchConfiguration('state_sync_wait_sec'),
                'auto_post_move_settle_sec': LaunchConfiguration(
                    'auto_post_move_settle_sec'
                ),
                'x_min': LaunchConfiguration('x_min'),
                'x_max': LaunchConfiguration('x_max'),
                'y_min': LaunchConfiguration('y_min'),
                'y_max': LaunchConfiguration('y_max'),
                'z_min': LaunchConfiguration('z_min'),
                'auto_workspace_relative': LaunchConfiguration('auto_workspace_relative'),
                'auto_workspace_half_extent_m': LaunchConfiguration(
                    'auto_workspace_half_extent_m'
                ),
                'auto_joint_perturb_scale': LaunchConfiguration(
                    'auto_joint_perturb_scale'
                ),
                'replay_poses_file': LaunchConfiguration('replay_poses_file'),
                'replay_strict': LaunchConfiguration('replay_strict'),
                'save_manual_replay_poses': LaunchConfiguration('save_manual_replay_poses'),
                'replay_poses_output_file': LaunchConfiguration('replay_poses_output_file'),
                'xcore_sdk_root': LaunchConfiguration('xcore_sdk_root'),
                'tcp_pose_coord_mode': LaunchConfiguration('tcp_pose_coord_mode'),
                'manual_enter_to_sample': LaunchConfiguration('manual_enter_to_sample'),
                'manual_enable_drag': LaunchConfiguration('manual_enable_drag'),
                'manual_drag_space': LaunchConfiguration('manual_drag_space'),
                'manual_drag_type': LaunchConfiguration('manual_drag_type'),
                'manual_drag_enable_button': LaunchConfiguration(
                    'manual_drag_enable_button'
                ),
                'camera_image_topic': LaunchConfiguration('camera_image_topic'),
            }
        ],
    )

    camera_viewer_node = Node(
        package='dexbot_toolbox',
        executable='camera_viewer_node',
        name='camera_viewer_node',
        output='screen',
        parameters=[
            {
                'image_topic': LaunchConfiguration('camera_image_topic'),
            }
        ],
        condition=IfCondition(LaunchConfiguration('enable_viewer')),
    )

    shutdown_on_calibration_exit = RegisterEventHandler(
        OnProcessExit(
            target_action=hand_eye_calibration_node,
            on_exit=[Shutdown(reason='标定完成，自动关闭所有节点')],
        )
    )

    return LaunchDescription(
        [
            set_log_dir,
            robot_ip_arg,
            marker_length_arg,
            max_samples_arg,
            output_file_arg,
            save_sample_data_arg,
            sample_log_file_arg,
            arm_type_arg,
            enable_viewer_arg,
            enable_camera_arg,
            launch_realsense_arg,
            realsense_serial_arg,
            camera_image_topic_arg,
            camera_info_topic_arg,
            auto_start_arg,
            auto_vel_scale_arg,
            max_joint_step_deg_arg,
            state_sync_tol_deg_arg,
            state_sync_wait_sec_arg,
            auto_post_move_settle_sec_arg,
            x_min_arg,
            x_max_arg,
            y_min_arg,
            y_max_arg,
            z_min_arg,
            auto_workspace_relative_arg,
            auto_workspace_half_extent_m_arg,
            auto_joint_perturb_scale_arg,
            replay_poses_file_arg,
            replay_strict_arg,
            save_manual_replay_poses_arg,
            replay_poses_output_file_arg,
            xcore_sdk_root_arg,
            tcp_pose_coord_mode_arg,
            manual_enter_to_sample_arg,
            manual_enable_drag_arg,
            manual_drag_space_arg,
            manual_drag_type_arg,
            manual_drag_enable_button_arg,
            *realsense_launch_actions,
            camera_node,
            aruco_detector_node,
            hand_eye_calibration_node,
            camera_viewer_node,
            shutdown_on_calibration_exit,
        ]
    )
