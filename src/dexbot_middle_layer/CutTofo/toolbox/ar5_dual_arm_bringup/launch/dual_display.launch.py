"""双臂合并 URDF（07R+07L）在 RViz2 中可视化，可选 RealSense + ArUco。

关节：默认订阅 dexbot_bringup dual_xcore_controllers 下的 /arm_r/joint_states 与 /arm_l/joint_states，
合并为 /joint_states_remapped 供 robot_state_publisher 使用。
若未用该 launch，可改 right_joint_states_topic / left_joint_states_topic。

RealSense / 手眼 / ArUco 行为与单臂 display.launch 相同（手眼默认仍以右臂基座为参考）。

Requires: ros-humble-realsense2_camera; dexbot_toolbox for ArUco + hand-eye TF.
"""

import os
import xml.etree.ElementTree as ET

import xacro

_DEFAULT_HAND_EYE_YAML = os.path.join(
    os.path.expanduser('~'),
    'Yiping',
    'dexbot_ros2_ws',
    'src',
    'config1',
    'calibration_result.yaml',
)

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, OpaqueFunction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def _set_fixed_joint_origin(root: ET.Element, joint_name: str, xyz: str, rpy: str) -> None:
    """运行时修改 URDF 里固定 joint 的 origin（xyz / rpy）。

    没有 origin 节点会自动新建。空字符串表示保留原值（不修改对应字段）。
    """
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
    pkg = get_package_share_directory('ar5_dual_arm_bringup')
    xacro_path = os.path.join(pkg, 'urdf', 'AR5_dual_W4C1C1.urdf.xacro')

    right_hand_mount_xyz = LaunchConfiguration('right_hand_mount_xyz').perform(context).strip()
    right_hand_mount_roll = LaunchConfiguration('right_hand_mount_roll').perform(context).strip()
    right_hand_mount_pitch = LaunchConfiguration('right_hand_mount_pitch').perform(context).strip()
    right_hand_mount_yaw = LaunchConfiguration('right_hand_mount_yaw').perform(context).strip()

    xacro_mappings = {
        'right_hand_mount_xyz': right_hand_mount_xyz,
        'right_hand_mount_roll': right_hand_mount_roll,
        'right_hand_mount_pitch': right_hand_mount_pitch,
        'right_hand_mount_yaw': right_hand_mount_yaw,
    }

    robot_description_xml = xacro.process_file(
        xacro_path, mappings=xacro_mappings
    ).toxml()

    ET.register_namespace('xacro', 'http://www.ros.org/wiki/xacro')
    root = ET.fromstring(robot_description_xml)

    left_xyz = LaunchConfiguration('left_arm_xyz').perform(context).strip()
    left_rpy = LaunchConfiguration('left_arm_rpy').perform(context).strip()
    right_xyz = LaunchConfiguration('right_arm_xyz').perform(context).strip()
    right_rpy = LaunchConfiguration('right_arm_rpy').perform(context).strip()
    _set_fixed_joint_origin(root, 'fixed_left', left_xyz, left_rpy)
    _set_fixed_joint_origin(root, 'fixed_right', right_xyz, right_rpy)
    robot_description = ET.tostring(root, encoding='unicode')
    rsp_params = {'robot_description': robot_description}

    rviz_cfg = os.path.join(pkg, 'rviz', 'dual_display.rviz')

    use_gui = LaunchConfiguration('use_joint_gui').perform(context).lower() == 'true'
    use_rot = LaunchConfiguration('use_world_display_rotation').perform(context).lower() == 'true'
    fixed_frame = LaunchConfiguration('fixed_frame').perform(context)
    if not use_rot and fixed_frame == 'world_display':
        fixed_frame = 'world'

    joint_src = LaunchConfiguration('joint_state_source').perform(context).lower()

    if not use_gui:
        rsp_follows = 'robot'
    elif joint_src == 'robot':
        rsp_follows = 'robot'
    else:
        rsp_follows = 'gui'

    enable_rs = LaunchConfiguration('enable_realsense').perform(context).lower() == 'true'
    enable_aruco = LaunchConfiguration('enable_aruco').perform(context).lower() == 'true'
    pub_hand_eye_tf = (
        LaunchConfiguration('publish_hand_eye_tf').perform(context).lower() == 'true'
    )

    actions = []

    if enable_rs:
        rs_share = get_package_share_directory('realsense2_camera')
        # Intel defaults: camera_namespace=camera, camera_name=camera → topics like
        # /camera/camera/color/image_raw, /camera/camera/depth/color/points (if pointcloud on)
        actions.append(
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    os.path.join(rs_share, 'launch', 'rs_launch.py')
                ),
                launch_arguments=[
                    ('serial_no', LaunchConfiguration('realsense_serial')),
                    ('enable_color', 'true'),
                    ('enable_depth', 'true'),
                    ('enable_gyro', 'true'),
                    ('enable_accel', 'true'),
                    ('rgb_camera.color_profile', LaunchConfiguration('realsense_color_profile')),
                    ('depth_module.depth_profile', LaunchConfiguration('realsense_depth_profile')),
                    ('pointcloud.enable', LaunchConfiguration('realsense_pointcloud')),
                    ('align_depth.enable', LaunchConfiguration('realsense_align_depth')),
                ],
            )
        )
        # 与手眼 base->camera_link 二选一：同时开会冲突
        approx = LaunchConfiguration('approximate_world_to_camera_tf').perform(context).lower()
        if approx == 'true' and not pub_hand_eye_tf:
            actions.append(
                Node(
                    package='tf2_ros',
                    executable='static_transform_publisher',
                    name='world_to_camera_link_approx',
                    output='log',
                    arguments=[
                        '--frame-id',
                        'world',
                        '--child-frame-id',
                        LaunchConfiguration('realsense_camera_base_frame'),
                        '--x',
                        LaunchConfiguration('approx_cam_x'),
                        '--y',
                        LaunchConfiguration('approx_cam_y'),
                        '--z',
                        LaunchConfiguration('approx_cam_z'),
                        '--roll',
                        LaunchConfiguration('approx_cam_roll'),
                        '--pitch',
                        LaunchConfiguration('approx_cam_pitch'),
                        '--yaw',
                        LaunchConfiguration('approx_cam_yaw'),
                    ],
                )
            )

    if use_rot:
        actions.append(
            Node(
                package='tf2_ros',
                executable='static_transform_publisher',
                name='world_display_tf',
                output='log',
                arguments=[
                    '--frame-id',
                    'world_display',
                    '--child-frame-id',
                    'world',
                    '--roll',
                    LaunchConfiguration('world_rot_roll'),
                    '--pitch',
                    LaunchConfiguration('world_rot_pitch'),
                    '--yaw',
                    LaunchConfiguration('world_rot_yaw'),
                ],
            )
        )

    rsp_remappings = []
    if rsp_follows == 'robot':
        rsp_remappings = [('joint_states', '/joint_states_remapped')]

    actions.append(
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            output='screen',
            parameters=[rsp_params],
            remappings=rsp_remappings,
        )
    )

    if pub_hand_eye_tf and enable_rs:
        actions.append(
            Node(
                package='dexbot_toolbox',
                executable='hand_eye_static_tf_publisher',
                name='hand_eye_static_tf_publisher',
                output='screen',
                parameters=[
                    {
                        'calibration_yaml': LaunchConfiguration(
                            'hand_eye_calibration_yaml'
                        ).perform(context),
                        'robot_base_frame': LaunchConfiguration(
                            'hand_eye_robot_base_frame'
                        ).perform(context),
                        'camera_link_frame': LaunchConfiguration(
                            'hand_eye_camera_link_frame'
                        ).perform(context),
                        'camera_optical_frame': LaunchConfiguration(
                            'hand_eye_camera_optical_frame'
                        ).perform(context),
                        'use_tf_composition': LaunchConfiguration(
                            'hand_eye_use_tf_composition'
                        ).perform(context).lower()
                        == 'true',
                    }
                ],
            )
        )

    if rsp_follows == 'robot':
        actions.append(
            Node(
                package='ar5_dual_arm_bringup',
                executable='dual_joint_state_merge.py',
                name='dual_joint_state_merge',
                output='screen',
                parameters=[
                    {
                        'right_input_topic': LaunchConfiguration(
                            'right_joint_states_topic'
                        ).perform(context),
                        'left_input_topic': LaunchConfiguration(
                            'left_joint_states_topic'
                        ).perform(context),
                        'output_topic': '/joint_states_remapped',
                    }
                ],
            )
        )

    if use_gui:
        gui_remappings = []
        if joint_src == 'robot':
            gui_remappings = [('joint_states', '/joint_states_gui')]
        actions.append(
            Node(
                package='joint_state_publisher_gui',
                executable='joint_state_publisher_gui',
                output='screen',
                parameters=[rsp_params],
                remappings=gui_remappings,
            )
        )

    if enable_aruco:
        actions.append(
            Node(
                package='dexbot_toolbox',
                executable='aruco_detector_node',
                name='aruco_detector',
                output='screen',
                parameters=[
                    {
                        'marker_length': float(
                            LaunchConfiguration('aruco_marker_length').perform(context)
                        ),
                        'dictionary': int(
                            LaunchConfiguration('aruco_dictionary').perform(context)
                        ),
                        'camera_info_topic': LaunchConfiguration(
                            'aruco_camera_info_topic'
                        ).perform(context),
                        'image_topic': LaunchConfiguration('aruco_image_topic').perform(
                            context
                        ),
                        'pose_frame_id': LaunchConfiguration('aruco_pose_frame_id').perform(
                            context
                        ),
                        'publish_debug_image': LaunchConfiguration(
                            'aruco_publish_debug'
                        ).perform(context).lower()
                        == 'true',
                        'publish_tf': LaunchConfiguration('aruco_publish_tf').perform(
                            context
                        ).lower()
                        == 'true',
                        'aruco_frame_id': LaunchConfiguration('aruco_frame_id').perform(
                            context
                        ),
                    }
                ],
            )
        )

    actions.append(
        Node(
            package='rviz2',
            executable='rviz2',
            output='screen',
            arguments=['-d', rviz_cfg, '-f', fixed_frame],
        )
    )
    return actions


def generate_launch_description():
    return LaunchDescription(
        [
            DeclareLaunchArgument(
                'use_joint_gui',
                default_value='false',
                description='Launch joint_state_publisher_gui (sliders).',
            ),
            DeclareLaunchArgument(
                'joint_state_source',
                default_value='gui',
                description="RViz model joint source: 'gui' or 'robot'.",
            ),
            DeclareLaunchArgument(
                'right_joint_states_topic',
                default_value='/arm_r/joint_states',
                description='右臂 JointState（默认对应 dual_xcore_controllers 的 arm_r 命名空间）。',
            ),
            DeclareLaunchArgument(
                'left_joint_states_topic',
                default_value='/arm_l/joint_states',
                description='左臂 JointState（默认对应 dual_xcore_controllers 的 arm_l 命名空间）。',
            ),
            DeclareLaunchArgument(
                'use_world_display_rotation',
                default_value='true',
                description='Publish world_display->world static TF.',
            ),
            DeclareLaunchArgument(
                'fixed_frame',
                default_value='world_display',
                description='RViz fixed frame.',
            ),
            DeclareLaunchArgument(
                'world_rot_roll',
                default_value='-1.5707963267948966',
                description='world_display->world roll (rad).',
            ),
            DeclareLaunchArgument(
                'world_rot_pitch',
                default_value='3.14159265',
                description=(
                    "world_display->world pitch (rad)。默认 π = 让 world_display 绕 Y 翻转 180°，"
                    "把 world.Z 转到视图里的水平方向，便于俯视/侧视双臂布局。需要恢复原视角设 0.0。"
                ),
            ),
            DeclareLaunchArgument(
                'world_rot_yaw',
                default_value='0.0',
                description='world_display->world yaw (rad).',
            ),
            DeclareLaunchArgument(
                'right_arm_xyz',
                default_value='0 0 0',
                description=(
                    "右臂 base 相对 world 的平移 (m, xyz)。默认 (0,0,0) 把右臂 base 锚在 "
                    "world 原点；调这条会同时让 hand-eye 标定 / cartesian_pose 等坐标基准漂移，"
                    "通常保持默认。"
                ),
            ),
            DeclareLaunchArgument(
                'right_arm_rpy',
                default_value='0 0 0',
                description='右臂 base 相对 world 的旋转 (rad, rpy)，默认与 world 同朝向。',
            ),
            DeclareLaunchArgument(
                'left_arm_xyz',
                default_value='0 0 -0.158',
                description=(
                    "左臂 base 相对 world 的平移 (m, xyz)。默认 (0, 0, -0.158) 让左臂 base 与右臂"
                    " base 共用同一条 world.Z 轴（在 world_rot_pitch=π 下视图里就是水平方向）"
                    "并相距 15.8 cm。注意：这是 RViz 可视化对齐用的近似值，不代表真实机械标定。"
                ),
            ),
            DeclareLaunchArgument(
                'left_arm_rpy',
                default_value='3.14159265 0 0',
                description=(
                    "左臂 base 相对 world 的旋转 (rad, rpy)。默认 (π, 0, 0) = 绕 world.X 翻转 180°，"
                    "让左臂 base.Z 与右臂 base.Z 反向（同轴反向），同时 X 轴方向保持一致。"
                ),
            ),
            DeclareLaunchArgument(
                'enable_realsense',
                default_value='true',
                description='Launch Intel RealSense node (realsense2_camera).',
            ),
            DeclareLaunchArgument(
                'realsense_serial',
                default_value='',
                description='Device serial number filter; empty = any.',
            ),
            DeclareLaunchArgument(
                'realsense_color_profile',
                default_value='640x480x30',
                description='RGB profile for rs_launch.',
            ),
            DeclareLaunchArgument(
                'realsense_depth_profile',
                default_value='640x480x30',
                description='Depth profile for rs_launch.',
            ),
            DeclareLaunchArgument(
                'realsense_pointcloud',
                default_value='true',
                description='Enable pointcloud topic /camera/camera/depth/color/points (PointCloud2).',
            ),
            DeclareLaunchArgument(
                'realsense_align_depth',
                default_value='true',
                description='Align depth to color (recommended for textured point cloud).',
            ),
            DeclareLaunchArgument(
                'approximate_world_to_camera_tf',
                default_value='true',
                description='Publish rough static TF world -> realsense_camera_base_frame. '
                'Ignored when publish_hand_eye_tf:=true (use calibrated base->camera_link).',
            ),
            DeclareLaunchArgument(
                'realsense_camera_base_frame',
                default_value='camera_link',
                description='RealSense root frame name (must match driver TF tree).',
            ),
            DeclareLaunchArgument('approx_cam_x', default_value='0.5'),
            DeclareLaunchArgument('approx_cam_y', default_value='0.0'),
            DeclareLaunchArgument('approx_cam_z', default_value='0.4'),
            DeclareLaunchArgument('approx_cam_roll', default_value='0.0'),
            DeclareLaunchArgument('approx_cam_pitch', default_value='0.0'),
            DeclareLaunchArgument('approx_cam_yaw', default_value='0.0'),
            DeclareLaunchArgument(
                'enable_aruco',
                default_value='true',
                description='Launch ArUco detector (needs color + camera_info; enable RealSense or '
                'remap topics).',
            ),
            DeclareLaunchArgument(
                'aruco_marker_length',
                default_value='0.038',
                description='Printed marker edge length (meters).',
            ),
            DeclareLaunchArgument(
                'aruco_dictionary',
                default_value='0',
                description='OpenCV ArUco predefined dictionary id (e.g. 0 = DICT_4X4_50).',
            ),
            DeclareLaunchArgument(
                'aruco_camera_info_topic',
                default_value='/camera/camera/color/camera_info',
                description='CameraInfo topic (matches realsense2_camera default ns/name).',
            ),
            DeclareLaunchArgument(
                'aruco_image_topic',
                default_value='/camera/camera/color/image_raw',
                description='Color image topic for ArUco.',
            ),
            DeclareLaunchArgument(
                'aruco_pose_frame_id',
                default_value='',
                description='Override pose frame_id; empty = use image header (RealSense frame).',
            ),
            DeclareLaunchArgument(
                'aruco_publish_debug',
                default_value='true',
                description='Publish /aruco/debug_image.',
            ),
            DeclareLaunchArgument(
                'aruco_publish_tf',
                default_value='true',
                description='Publish TF: parent=camera frame, child=aruco_frame_id.',
            ),
            DeclareLaunchArgument(
                'aruco_frame_id',
                default_value='aruco_board',
                description='TF child frame name for detected board.',
            ),
            DeclareLaunchArgument(
                'publish_hand_eye_tf',
                default_value='true',
                description='Publish AR5 base -> camera_link from calibration_result.yaml '
                '(dexbot_toolbox hand_eye_static_tf_publisher).',
            ),
            DeclareLaunchArgument(
                'hand_eye_calibration_yaml',
                default_value=_DEFAULT_HAND_EYE_YAML,
                description='Path to calibration_result.yaml (T_base_cam).',
            ),
            DeclareLaunchArgument(
                'hand_eye_robot_base_frame',
                default_value='AR5-5_07R-W4C1C1_base',
                description='URDF robot base link (must match xCore base used in calibration).',
            ),
            DeclareLaunchArgument(
                'hand_eye_camera_link_frame',
                default_value='camera_link',
                description='RealSense root TF frame.',
            ),
            DeclareLaunchArgument(
                'hand_eye_camera_optical_frame',
                default_value='camera_color_optical_frame',
                description='Color optical frame; must match RealSense TF and ArUco image frame_id.',
            ),
            DeclareLaunchArgument(
                'hand_eye_use_tf_composition',
                default_value='true',
                description='true: base->camera_link = T_yaml @ inv(TF link<-opt). '
                'false: publish base->optical only (risky if driver also publishes link->optical).',
            ),
            DeclareLaunchArgument(
                'right_hand_mount_xyz',
                default_value='0 0 0',
                description='Right LinkerHand O6 mount position relative to TCP (m, xyz).',
            ),
            DeclareLaunchArgument(
                'right_hand_mount_roll',
                default_value='0',
                description='Right LinkerHand O6 mount roll (rad). Default 0 = identity.',
            ),
            DeclareLaunchArgument(
                'right_hand_mount_pitch',
                default_value='0',
                description='Right LinkerHand O6 mount pitch (rad). Default 0 = identity.',
            ),
            DeclareLaunchArgument(
                'right_hand_mount_yaw',
                default_value='0',
                description='Right LinkerHand O6 mount yaw (rad). Default 0 = identity.',
            ),
            OpaqueFunction(function=_setup),
        ]
    )
