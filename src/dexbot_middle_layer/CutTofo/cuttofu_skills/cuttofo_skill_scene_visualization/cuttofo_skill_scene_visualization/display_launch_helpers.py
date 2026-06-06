from __future__ import annotations

import os
import xml.etree.ElementTree as ET

import numpy as np
import xacro
import yaml
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, OpaqueFunction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

from cuttofo_skill_scene_visualization.scene_visualization_config import defaults


def _extract_T_base_cam(data):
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


def _compute_camera_link_tf(calib_file: str):
    if not calib_file or not os.path.exists(calib_file):
        return None
    try:
        with open(calib_file, "r", encoding="utf-8") as handle:
            data = yaml.safe_load(handle)
        T_base_cam = _extract_T_base_cam(data)
        if T_base_cam is None:
            return None

        T_optical_to_link = np.array(
            [
                [0, -1, 0, 0],
                [0, 0, -1, 0],
                [1, 0, 0, 0],
                [0, 0, 0, 1],
            ],
            dtype=float,
        )
        T_world_camlink = T_base_cam @ T_optical_to_link
        tx, ty, tz = [float(v) for v in T_world_camlink[:3, 3]]
        R = T_world_camlink[:3, :3]
        qw = float(np.sqrt(1.0 + R[0, 0] + R[1, 1] + R[2, 2]) / 2.0)
        qx = float((R[2, 1] - R[1, 2]) / (4.0 * qw))
        qy = float((R[0, 2] - R[2, 0]) / (4.0 * qw))
        qz = float((R[1, 0] - R[0, 1]) / (4.0 * qw))
        return tx, ty, tz, qx, qy, qz, qw
    except Exception:
        return None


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


def _build_robot_description(context) -> str:
    pkg_share = get_package_share_directory("cuttofo_skill_scene_visualization")
    xacro_path = os.path.join(
        pkg_share,
        "description",
        "ar5_dual_arm_bringup",
        "AR5_dual_W4C1C1.urdf.xacro",
    )
    doc = xacro.process_file(xacro_path)
    root = ET.fromstring(doc.toprettyxml(indent="  "))

    _set_fixed_joint_origin(
        root,
        "fixed_right",
        LaunchConfiguration("right_arm_xyz").perform(context).strip(),
        LaunchConfiguration("right_arm_rpy").perform(context).strip(),
    )
    _set_fixed_joint_origin(
        root,
        "fixed_left",
        LaunchConfiguration("left_arm_xyz").perform(context).strip(),
        LaunchConfiguration("left_arm_rpy").perform(context).strip(),
    )

    right_hand_mount_xyz = LaunchConfiguration("right_hand_mount_xyz").perform(context).strip()
    right_hand_mount_roll = LaunchConfiguration("right_hand_mount_roll").perform(context).strip()
    right_hand_mount_pitch = LaunchConfiguration("right_hand_mount_pitch").perform(context).strip()
    right_hand_mount_yaw = LaunchConfiguration("right_hand_mount_yaw").perform(context).strip()
    if right_hand_mount_xyz or right_hand_mount_roll or right_hand_mount_pitch or right_hand_mount_yaw:
        rpy = f"{right_hand_mount_roll or '0'} {right_hand_mount_pitch or '0'} {right_hand_mount_yaw or '0'}"
        _set_fixed_joint_origin(root, "right_tcp_to_hand_mount", right_hand_mount_xyz, rpy)

    return ET.tostring(root, encoding="unicode")


def build_display_actions(context):
    cfg = defaults()
    robot_description = _build_robot_description(context)
    rviz_config = os.path.join(
        get_package_share_directory("cuttofo_skill_scene_visualization"),
        "rviz",
        "scene_visualization.rviz",
    )

    enable_rs = LaunchConfiguration("enable_realsense").perform(context).lower() == "true"
    use_real_hand = LaunchConfiguration("use_real_hand").perform(context).lower() == "true"
    publish_camera_tf = LaunchConfiguration("publish_camera_tf").perform(context).lower() == "true"

    actions = [
        Node(
            package="tf2_ros",
            executable="static_transform_publisher",
            name="scene_world_display_tf",
            output="log",
            arguments=[
                "--frame-id", "world_display",
                "--child-frame-id", "world",
                "--x", "0", "--y", "0", "--z", "0",
                "--roll", LaunchConfiguration("world_rot_roll").perform(context),
                "--pitch", LaunchConfiguration("world_rot_pitch").perform(context),
                "--yaw", LaunchConfiguration("world_rot_yaw").perform(context),
            ],
        ),
        Node(
            package="robot_state_publisher",
            executable="robot_state_publisher",
            output="screen",
            parameters=[{"robot_description": robot_description}],
            remappings=[("joint_states", "/joint_states_full")],
        ),
        Node(
            package="cuttofo_skill_scene_visualization",
            executable="viz_hand_joint_bridge",
            name="scene_viz_hand_joint_bridge",
            output="screen",
            parameters=[
                {
                    "use_real_hand": use_real_hand,
                    "right_input_topic": LaunchConfiguration("right_input_topic").perform(context),
                    "left_input_topic": LaunchConfiguration("left_input_topic").perform(context),
                    "hand_input_topic": LaunchConfiguration("hand_input_topic").perform(context),
                    "output_topic": LaunchConfiguration("output_topic").perform(context),
                }
            ],
        ),
        Node(
            package="cuttofo_skill_scene_visualization",
            executable="scene_visualization_node",
            name="scene_visualization_node",
            output="screen",
            parameters=[
                {
                    "tofu_state_topic": LaunchConfiguration("tofu_state_topic").perform(context),
                    "marker_topic": LaunchConfiguration("marker_topic").perform(context),
                    "frame_id": LaunchConfiguration("frame_id").perform(context),
                    "plane_angle_deg": float(LaunchConfiguration("plane_angle_deg").perform(context)),
                    "edge_align": LaunchConfiguration("edge_align").perform(context).lower() == "true",
                    "knife_length": float(LaunchConfiguration("knife_length").perform(context)),
                    "show_uv_axes": LaunchConfiguration("show_uv_axes").perform(context).lower() == "true",
                }
            ],
        ),
    ]

    if enable_rs:
        rs_pkg = get_package_share_directory("realsense2_camera")
        rs_launch = os.path.join(rs_pkg, "launch", "rs_launch.py")
        actions.append(
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(rs_launch),
                launch_arguments={
                    "serial_no": LaunchConfiguration("realsense_serial").perform(context),
                    "enable_color": "true",
                    "enable_depth": "true",
                    "enable_gyro": "false",
                    "enable_accel": "false",
                    "pointcloud.enable": LaunchConfiguration("realsense_pointcloud").perform(context),
                    "align_depth.enable": LaunchConfiguration("realsense_align_depth").perform(context),
                    "rgb_camera.color_profile": LaunchConfiguration("realsense_color_profile").perform(context),
                    "depth_module.depth_profile": LaunchConfiguration("realsense_depth_profile").perform(context),
                }.items(),
            )
        )

    if publish_camera_tf:
        cam_tf = None
        calibration_enabled = (
            LaunchConfiguration("camera_tf_from_calibration").perform(context).lower() == "true"
        )
        calibration_file = LaunchConfiguration("calibration_file").perform(context).strip()
        if calibration_enabled:
            cam_tf = _compute_camera_link_tf(calibration_file)
        if cam_tf is None:
            if calibration_enabled:
                print(
                    "[cuttofo_skill_scene_visualization] Warning: failed to compute "
                    f"world->camera_link from calibration_file='{calibration_file}', "
                    "falling back to approximate camera TF."
                )
            cam_tf = (
                float(LaunchConfiguration("approx_cam_x").perform(context)),
                float(LaunchConfiguration("approx_cam_y").perform(context)),
                float(LaunchConfiguration("approx_cam_z").perform(context)),
                float(LaunchConfiguration("approx_cam_qx").perform(context)),
                float(LaunchConfiguration("approx_cam_qy").perform(context)),
                float(LaunchConfiguration("approx_cam_qz").perform(context)),
                float(LaunchConfiguration("approx_cam_qw").perform(context)),
            )
        tx, ty, tz, qx, qy, qz, qw = cam_tf
        actions.append(
            Node(
                package="tf2_ros",
                executable="static_transform_publisher",
                name="scene_world_to_camera_link",
                output="log",
                arguments=[
                    "--frame-id", "world",
                    "--child-frame-id", "camera_link",
                    "--x", f"{tx:.6f}",
                    "--y", f"{ty:.6f}",
                    "--z", f"{tz:.6f}",
                    "--qx", f"{qx:.9f}",
                    "--qy", f"{qy:.9f}",
                    "--qz", f"{qz:.9f}",
                    "--qw", f"{qw:.9f}",
                ],
            )
        )

    actions.append(
        Node(
            package="rviz2",
            executable="rviz2",
            name="scene_visualization_rviz2",
            output="screen",
            arguments=["-d", rviz_config, "-f", "world_display"],
        )
    )

    return actions


def launch_arguments():
    cfg = defaults()
    return [
        DeclareLaunchArgument("tofu_state_topic", default_value=str(cfg.get("tofu_state_topic", "/tofu_state"))),
        DeclareLaunchArgument("marker_topic", default_value=str(cfg.get("marker_topic", "/tofu_visualization"))),
        DeclareLaunchArgument("frame_id", default_value=str(cfg.get("frame_id", "world"))),
        DeclareLaunchArgument("plane_angle_deg", default_value=str(cfg.get("plane_angle_deg", 40.0))),
        DeclareLaunchArgument("edge_align", default_value=str(cfg.get("edge_align", False)).lower()),
        DeclareLaunchArgument("knife_length", default_value=str(cfg.get("knife_length", 0.12))),
        DeclareLaunchArgument("show_uv_axes", default_value=str(cfg.get("show_uv_axes", False)).lower()),
        DeclareLaunchArgument("right_input_topic", default_value=str(cfg.get("right_input_topic", "/arm_r/joint_states"))),
        DeclareLaunchArgument("left_input_topic", default_value=str(cfg.get("left_input_topic", "/arm_l/joint_states"))),
        DeclareLaunchArgument("hand_input_topic", default_value=str(cfg.get("hand_input_topic", "/hand/joint_states"))),
        DeclareLaunchArgument("output_topic", default_value=str(cfg.get("output_topic", "/joint_states_full"))),
        DeclareLaunchArgument("use_real_hand", default_value=str(cfg.get("use_real_hand", False)).lower()),
        DeclareLaunchArgument("right_arm_xyz", default_value=str(cfg.get("right_arm_xyz", "0 0 0"))),
        DeclareLaunchArgument("right_arm_rpy", default_value=str(cfg.get("right_arm_rpy", "0 0 0"))),
        DeclareLaunchArgument("left_arm_xyz", default_value=str(cfg.get("left_arm_xyz", "0 0 -0.158"))),
        DeclareLaunchArgument("left_arm_rpy", default_value=str(cfg.get("left_arm_rpy", "3.14159265 0 0"))),
        DeclareLaunchArgument("right_hand_mount_xyz", default_value=str(cfg.get("right_hand_mount_xyz", "0 0 0"))),
        DeclareLaunchArgument("right_hand_mount_roll", default_value=str(cfg.get("right_hand_mount_roll", "0"))),
        DeclareLaunchArgument("right_hand_mount_pitch", default_value=str(cfg.get("right_hand_mount_pitch", "0"))),
        DeclareLaunchArgument("right_hand_mount_yaw", default_value=str(cfg.get("right_hand_mount_yaw", "0"))),
        DeclareLaunchArgument("world_rot_roll", default_value=str(cfg.get("world_rot_roll", "-1.5707963267948966"))),
        DeclareLaunchArgument("world_rot_pitch", default_value=str(cfg.get("world_rot_pitch", "3.14159265"))),
        DeclareLaunchArgument("world_rot_yaw", default_value=str(cfg.get("world_rot_yaw", "0.0"))),
        DeclareLaunchArgument("enable_realsense", default_value=str(cfg.get("enable_realsense", True)).lower()),
        DeclareLaunchArgument("realsense_serial", default_value=str(cfg.get("realsense_serial", ""))),
        DeclareLaunchArgument("realsense_color_profile", default_value=str(cfg.get("realsense_color_profile", "1280x720x30"))),
        DeclareLaunchArgument("realsense_depth_profile", default_value=str(cfg.get("realsense_depth_profile", "848x480x30"))),
        DeclareLaunchArgument("realsense_pointcloud", default_value=str(cfg.get("realsense_pointcloud", True)).lower()),
        DeclareLaunchArgument("realsense_align_depth", default_value=str(cfg.get("realsense_align_depth", True)).lower()),
        DeclareLaunchArgument("publish_camera_tf", default_value=str(cfg.get("publish_camera_tf", True)).lower()),
        DeclareLaunchArgument("camera_tf_from_calibration", default_value=str(cfg.get("camera_tf_from_calibration", False)).lower()),
        DeclareLaunchArgument("calibration_file", default_value=str(cfg.get("calibration_file", ""))),
        DeclareLaunchArgument("approx_cam_x", default_value=str(cfg.get("approx_cam_x", "0.246382"))),
        DeclareLaunchArgument("approx_cam_y", default_value=str(cfg.get("approx_cam_y", "0.184995"))),
        DeclareLaunchArgument("approx_cam_z", default_value=str(cfg.get("approx_cam_z", "-0.173261"))),
        DeclareLaunchArgument("approx_cam_qx", default_value=str(cfg.get("approx_cam_qx", "-0.51890945"))),
        DeclareLaunchArgument("approx_cam_qy", default_value=str(cfg.get("approx_cam_qy", "0.47048780"))),
        DeclareLaunchArgument("approx_cam_qz", default_value=str(cfg.get("approx_cam_qz", "-0.37032558"))),
        DeclareLaunchArgument("approx_cam_qw", default_value=str(cfg.get("approx_cam_qw", "0.61010915"))),
    ]
