"""Complete task visualization display — RViz + robot model + hands + point cloud + task markers.

Usage:
  # Tofu
  ros2 launch cuttofo_task_visualizer task_visualizer.launch.py state_topic:=/cuttofu/perception/tofu_state

  # Cucumber
  ros2 launch cuttofo_task_visualizer task_visualizer.launch.py state_topic:=/cuttofu/perception/objects_with_pose
"""

import os
import xml.etree.ElementTree as ET

import xacro
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, OpaqueFunction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def _candidate_ws_roots():
    roots = []
    env_root = os.environ.get("DEXBOT_WS_ROOT", "").strip()
    if env_root:
        roots.append(os.path.expanduser(env_root))
    for marker in ("/install/", "/src/"):
        if marker in __file__:
            roots.append(__file__.split(marker, 1)[0])
    seen = set()
    for root in roots:
        root = os.path.abspath(root)
        if root not in seen:
            seen.add(root)
            yield root


def _default_calibration_yaml():
    candidates = []
    for ws_root in _candidate_ws_roots():
        candidates.extend([
            os.path.join(ws_root, "src", "dexbot_middle_layer", "CutTofo", "config", "calibration_result_right.yaml"),
            os.path.join(ws_root, "src", "config", "calib_right", "calibration_result.yaml"),
            os.path.join(ws_root, "src", "dexbot_bottom_layer", "config", "calibration_result.yaml"),
        ])
    for candidate in candidates:
        if os.path.exists(candidate):
            return candidate
    return ""


def _set_fixed_joint_origin(root: ET.Element, joint_name: str, xyz: str, rpy: str) -> None:
    for joint in root.findall("joint"):
        if joint.get("name") != joint_name:
            continue
        origin = joint.find("origin")
        if origin is None:
            origin = ET.SubElement(joint, "origin")
        if xyz:
            origin.set("xyz", xyz)
        if rpy:
            origin.set("rpy", rpy)
        return


def _setup(context):
    share = get_package_share_directory("cuttofo_task_visualizer")
    xacro_path = os.path.join(share, "urdf", "AR5_dual_W4C1C1.urdf.xacro")
    rviz_cfg = LaunchConfiguration("rviz_config_file").perform(context)
    viz_param_file = LaunchConfiguration("visualization_param_file").perform(context)

    doc = xacro.process_file(xacro_path)
    root = ET.fromstring(doc.toxml())

    _set_fixed_joint_origin(root, "fixed_right",
        LaunchConfiguration("right_arm_xyz").perform(context).strip(),
        LaunchConfiguration("right_arm_rpy").perform(context).strip())
    _set_fixed_joint_origin(root, "fixed_left",
        LaunchConfiguration("left_arm_xyz").perform(context).strip(),
        LaunchConfiguration("left_arm_rpy").perform(context).strip())
    _set_fixed_joint_origin(root, "right_tcp_to_hand_mount",
        LaunchConfiguration("right_hand_mount_xyz").perform(context).strip(),
        "{} {} {}".format(
            LaunchConfiguration("right_hand_mount_roll").perform(context).strip(),
            LaunchConfiguration("right_hand_mount_pitch").perform(context).strip(),
            LaunchConfiguration("right_hand_mount_yaw").perform(context).strip()))
    _set_fixed_joint_origin(root, "left_tcp_to_hand_mount",
        LaunchConfiguration("left_hand_mount_xyz").perform(context).strip(),
        "{} {} {}".format(
            LaunchConfiguration("left_hand_mount_roll").perform(context).strip(),
            LaunchConfiguration("left_hand_mount_pitch").perform(context).strip(),
            LaunchConfiguration("left_hand_mount_yaw").perform(context).strip()))

    robot_description = ET.tostring(root, encoding="unicode")
    actions = []

    use_world_display_rotation = LaunchConfiguration("use_world_display_rotation").perform(context).lower() == "true"
    fixed_frame = LaunchConfiguration("fixed_frame").perform(context)
    if use_world_display_rotation:
        actions.append(Node(
            package="tf2_ros", executable="static_transform_publisher",
            name="world_display_tf", output="log",
            arguments=["--frame-id", "world_display", "--child-frame-id", "world",
                       "--x", "0", "--y", "0", "--z", "0",
                       "--roll", LaunchConfiguration("world_rot_roll").perform(context),
                       "--pitch", LaunchConfiguration("world_rot_pitch").perform(context),
                       "--yaw", LaunchConfiguration("world_rot_yaw").perform(context)]))
    elif fixed_frame == "world_display":
        fixed_frame = "world"

    actions.append(Node(
        package="robot_state_publisher", executable="robot_state_publisher",
        output="screen",
        parameters=[{"robot_description": robot_description}],
        remappings=[("joint_states", LaunchConfiguration("joint_state_output_topic").perform(context))]))

    actions.append(Node(
        package="cuttofo_task_visualizer", executable="viz_hand_joint_bridge",
        name="viz_hand_joint_bridge", output="screen",
        parameters=[{
            "use_real_hand": LaunchConfiguration("use_real_hand").perform(context).lower() == "true",
            "right_input_topic": LaunchConfiguration("right_joint_states_topic").perform(context),
            "left_input_topic": LaunchConfiguration("left_joint_states_topic").perform(context),
            "hand_input_topic": LaunchConfiguration("hand_joint_states_topic").perform(context),
            "right_hand_input_topic": LaunchConfiguration("right_real_hand_joint_states_topic").perform(context),
            "left_hand_input_topic": LaunchConfiguration("left_real_hand_joint_states_topic").perform(context),
            "output_topic": LaunchConfiguration("joint_state_output_topic").perform(context),
        }]))

    publish_hand_eye_tf = LaunchConfiguration("publish_hand_eye_tf").perform(context).lower() == "true"
    hand_eye_yaml = LaunchConfiguration("hand_eye_calibration_yaml").perform(context).strip()
    if not hand_eye_yaml:
        hand_eye_yaml = _default_calibration_yaml()
    if publish_hand_eye_tf and hand_eye_yaml:
        actions.append(Node(
            package="dexbot_toolbox", executable="hand_eye_static_tf_publisher",
            name="hand_eye_static_tf_publisher", output="screen",
            parameters=[{
                "calibration_yaml": hand_eye_yaml,
                "robot_base_frame": LaunchConfiguration("hand_eye_robot_base_frame").perform(context),
                "camera_link_frame": LaunchConfiguration("hand_eye_camera_link_frame").perform(context),
                "camera_optical_frame": LaunchConfiguration("hand_eye_camera_optical_frame").perform(context),
                "use_tf_composition": LaunchConfiguration("hand_eye_use_tf_composition").perform(context).lower() == "true",
            }]))

    if LaunchConfiguration("enable_realsense").perform(context).lower() == "true":
        rs_launch = os.path.join(share, "launch", "realsense_camera.launch.py")
        actions.append(IncludeLaunchDescription(
            PythonLaunchDescriptionSource(rs_launch),
            launch_arguments={
                "rgb_camera.color_profile": LaunchConfiguration("rgb_camera.color_profile").perform(context),
                "depth_module.depth_profile": LaunchConfiguration("depth_module.depth_profile").perform(context),
                "pointcloud.enable": "true",
                "align_depth.enable": "true",
            }.items()))

    # ── task visualizer (marker publisher) ──
    actions.append(Node(
        package="cuttofo_task_visualizer", executable="task_visualizer_node",
        name="task_visualizer_node", output="screen",
        parameters=[viz_param_file, {
            "state_topic": LaunchConfiguration("state_topic").perform(context),
            "marker_topic": LaunchConfiguration("marker_topic").perform(context),
        }]))

    if LaunchConfiguration("enable_joint_gui").perform(context).lower() == "true":
        actions.append(Node(
            package="cuttofo_task_visualizer", executable="joint_state_gui",
            name="joint_state_gui", output="screen",
            parameters=[{
                "publish_rate": 30.0,
                "arm_r_topic": LaunchConfiguration("right_joint_states_topic").perform(context),
                "arm_l_topic": LaunchConfiguration("left_joint_states_topic").perform(context),
                "hand_topic": LaunchConfiguration("hand_joint_states_topic").perform(context),
            }]))

    actions.append(Node(
        package="rviz2", executable="rviz2",
        name="rviz2", output="screen",
        arguments=["-d", rviz_cfg, "-f", fixed_frame]))

    return actions


def generate_launch_description():
    share = get_package_share_directory("cuttofo_task_visualizer")
    default_viz_params = os.path.join(share, "config", "task_visualizer_params.yaml")
    default_rviz = os.path.join(share, "rviz", "task_display.rviz")

    return LaunchDescription([
        DeclareLaunchArgument("visualization_param_file", default_value=default_viz_params),
        DeclareLaunchArgument("rviz_config_file", default_value=default_rviz),
        DeclareLaunchArgument("state_topic", default_value="/cuttofu/perception/tofu_state"),
        DeclareLaunchArgument("marker_topic", default_value="/cuttofu/perception/task_visualization"),
        DeclareLaunchArgument("enable_realsense", default_value="false"),
        DeclareLaunchArgument("enable_joint_gui", default_value="false"),
        DeclareLaunchArgument("use_real_hand", default_value="false"),
        DeclareLaunchArgument("use_world_display_rotation", default_value="true"),
        DeclareLaunchArgument("fixed_frame", default_value="world_display"),
        DeclareLaunchArgument("world_rot_roll", default_value="-1.5707963267948966"),
        DeclareLaunchArgument("world_rot_pitch", default_value="3.14159265"),
        DeclareLaunchArgument("world_rot_yaw", default_value="0.0"),
        DeclareLaunchArgument("right_arm_xyz", default_value="0 0 0"),
        DeclareLaunchArgument("right_arm_rpy", default_value="0 0 0"),
        DeclareLaunchArgument("left_arm_xyz", default_value="0 0 -0.158"),
        DeclareLaunchArgument("left_arm_rpy", default_value="3.14159265 0 0"),
        DeclareLaunchArgument("right_hand_mount_xyz", default_value="0 0 0"),
        DeclareLaunchArgument("right_hand_mount_roll", default_value="0"),
        DeclareLaunchArgument("right_hand_mount_pitch", default_value="0"),
        DeclareLaunchArgument("right_hand_mount_yaw", default_value="0"),
        DeclareLaunchArgument("left_hand_mount_xyz", default_value="0 0 0"),
        DeclareLaunchArgument("left_hand_mount_roll", default_value="0"),
        DeclareLaunchArgument("left_hand_mount_pitch", default_value="0"),
        DeclareLaunchArgument("left_hand_mount_yaw", default_value="0"),
        DeclareLaunchArgument("right_joint_states_topic", default_value="/arm_r/joint_states"),
        DeclareLaunchArgument("left_joint_states_topic", default_value="/arm_l/joint_states"),
        DeclareLaunchArgument("hand_joint_states_topic", default_value="/hand/joint_states"),
        DeclareLaunchArgument("right_real_hand_joint_states_topic", default_value="/arm_r/hand/joint_states"),
        DeclareLaunchArgument("left_real_hand_joint_states_topic", default_value="/arm_l/hand/joint_states"),
        DeclareLaunchArgument("joint_state_output_topic", default_value="/joint_states_full"),
        DeclareLaunchArgument("publish_hand_eye_tf", default_value="true"),
        DeclareLaunchArgument("hand_eye_calibration_yaml", default_value=""),
        DeclareLaunchArgument("hand_eye_robot_base_frame", default_value="AR5-5_07R-W4C1C1_base"),
        DeclareLaunchArgument("hand_eye_camera_link_frame", default_value="camera_link"),
        DeclareLaunchArgument("hand_eye_camera_optical_frame", default_value="camera_color_optical_frame"),
        DeclareLaunchArgument("hand_eye_use_tf_composition", default_value="true"),
        DeclareLaunchArgument("rgb_camera.color_profile", default_value="424x240x15"),
        DeclareLaunchArgument("depth_module.depth_profile", default_value="640x480x15"),
        OpaqueFunction(function=_setup),
    ])
