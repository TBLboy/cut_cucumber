"""Internal launch: all nodes needed for Phase1 grab-knife execution.

Launched as a subprocess by phase1_grab_lifecycle_node.py. When the subprocess
dies, all nodes (camera, SAM3, pose_est, recognition, monitor, follow) die
atomically — leaving zero residual ROS nodes, GPU memory, or CAN resources.

Do NOT launch this file directly during demo. Use cuttofu_phase1_grab.launch.py.
"""

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, SetEnvironmentVariable
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def _find_ws_root() -> str:
    p = os.path.dirname(os.path.realpath(__file__))
    for _ in range(10):
        if os.path.isdir(os.path.join(p, "src", "dexbot_bottom_layer")):
            return p
        p = os.path.dirname(p)
    return os.path.expanduser("~/Project/dexbot_ros2_ws")


_WS = _find_ws_root()


def generate_launch_description():
    # Camera topic remaps (std → RealSense topics, shared by all 3 classmate nodes)
    camera_remaps = [
        ("/camera/depth/image_raw", "/camera/camera/aligned_depth_to_color/image_raw"),
        ("/camera/color/camera_info", "/camera/camera/color/camera_info"),
    ]

    return LaunchDescription([
        DeclareLaunchArgument("arm_type", default_value="right",
                              description="left or right"),
        DeclareLaunchArgument("robot_ip", default_value="192.168.2.161",
                              description="Robot controller IP for embedded xCore SDK"),
        DeclareLaunchArgument("calibration_file",
            default_value=os.path.join(
                _WS, "src", "dexbot_middle_layer", "CutTofo", "config",
                "calibration_result_right.yaml",
            ),
            description="Hand-eye calibration file path"),
        DeclareLaunchArgument("xcore_sdk_root",
            default_value=os.path.join(_WS, "src", "dexbot_bottom_layer",
                                       "dexbot_bottom_layer", "xcoresdk_python-v0.5.1.ar_12"),
            description="xCore SDK root directory"),
        DeclareLaunchArgument("sam3_text_prompt", default_value="wooden cleaver handle",
                              description="SAM3 text prompt for knife handle"),
        DeclareLaunchArgument("sam3_detection_rate", default_value="5.0",
                              description="SAM3 detection rate (Hz)"),
        DeclareLaunchArgument("sam3_detection_threshold", default_value="0.30",
                              description="SAM3 detection threshold"),
        DeclareLaunchArgument("pose_smoothing_alpha", default_value="0.5",
                              description="Pose estimator smoothing alpha"),
        DeclareLaunchArgument("recognition_auto_start_delay_sec", default_value="1.0",
                              description="Delay before recognition auto-start"),
        DeclareLaunchArgument("handle_keywords",
                              default_value="wooden cleaver handle,handle,cleaver handle",
                              description="Knife handle keywords"),
        DeclareLaunchArgument("lock_min_samples", default_value="6",
                              description="Minimum samples required before locking handle pose"),
        DeclareLaunchArgument("hand_o6_close_degrees_csv", default_value="0,0,80,0,0,0",
                              description="O6 gripper close angles (6 values, 0-100)"),
        DeclareLaunchArgument("post_grasp_tcp_plus_y_m", default_value="0.35",
                              description="TCP retract distance after O6 grasp"),
        DeclareLaunchArgument("post_grasp_follow_sleep_sec", default_value="0.0",
                              description="Extra wait after post-grasp follow segment"),
        DeclareLaunchArgument("post_grasp_joint_home_rad_csv",
            default_value="0.6771874035628581,1.457569969100333,-1.8302559944183567,"
                        "1.502017901325063,1.335380130230057,0.3556589584147424,0.7204762615021582",
            description="7 joint radians for MoveAbsJ after grasp retract"),
        DeclareLaunchArgument("target_x_compensation_m", default_value="-0.03",
                              description="X compensation for target pose"),
        DeclareLaunchArgument("target_y_compensation_m", default_value="-0.02",
                              description="Y compensation for target pose"),
        DeclareLaunchArgument("target_z_compensation_m", default_value="0.01",
                              description="Z compensation for target pose"),
        DeclareLaunchArgument("y_before_handle_m", default_value="0.13",
                              description="Approach offset before handle along TCP Y"),
        DeclareLaunchArgument("z_before_handle_m", default_value="0.05",
                              description="Approach offset before handle along TCP Z"),
        DeclareLaunchArgument("y_step_after_z_m", default_value="0.11",
                              description="Second approach step after Z alignment"),
        DeclareLaunchArgument("follow_min_interval_sec", default_value="1.6",
                              description="Minimum monitor publish interval between targets"),
        DeclareLaunchArgument("post_reach_sleep_before_next_target_sec", default_value="1.55",
                              description="Extra wait after each reached target before next target"),
        DeclareLaunchArgument("follow_batch_inter_sleep_sec", default_value="0.05",
                              description="Sleep between monitor batch waypoints"),
        DeclareLaunchArgument("sequence_start_tcp_wait_sec", default_value="3.0",
                              description="Wait before reading first TCP pose for sequence"),
        DeclareLaunchArgument("wait_follow_segment_done_timeout_sec", default_value="180.0",
                              description="Timeout waiting follow node segment-done"),
        DeclareLaunchArgument("wait_follow_segment_done_max_retries", default_value="80",
                              description="Max retries waiting follow node segment-done"),
        DeclareLaunchArgument("post_sequence_o6_grasp_enable", default_value="true",
                              description="Enable O6 close command after waypoint sequence"),
        DeclareLaunchArgument("vel_scale", default_value="0.10",
                              description="Joint speed scaling (0.05-1.0)"),
        DeclareLaunchArgument("accel_scale", default_value="0.10",
                              description="Joint acceleration scaling (0.05-1.0)"),
        DeclareLaunchArgument("min_move_interval_sec", default_value="1.5",
                              description="Minimum time between consecutive moves"),
        DeclareLaunchArgument("hand_o6_settle_sec", default_value="0.45",
                              description="Settle time after O6 command"),
        DeclareLaunchArgument("sequence_inter_waypoint_sleep_sec", default_value="0.05",
                              description="Sleep between internal follow waypoints"),
        DeclareLaunchArgument("cartesian_interp_steps", default_value="12",
                              description="Interpolation steps for follow cartesian path"),
        DeclareLaunchArgument("sdk_ik_pos_tol_m", default_value="0.005",
                              description="IK position tolerance in meters"),

        # Fix Q-MIG-002: xcore_follow_tcp_chain_node_movej's _BUNDLED_XCORE_SDK_ROOT
        # resolves incorrectly from install layout.  Set the env var so the node
        # reads the correct SDK path at __init__ time (line 196 of that file).
        SetEnvironmentVariable("DEXBOT_XCORE_SDK_ROOT",
            os.path.join(_WS, "src", "dexbot_bottom_layer", "dexbot_bottom_layer",
                         "xcoresdk_python-v0.5.1.ar_12")),

        # ── 1. RealSense camera ─────────────────────────────────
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

        # ── 2. SAM3 detector (wooden cleaver handle prompt) ─────
        Node(
            package="dexbot_middle_layer",
            executable="sam3_detector_node",
            name="sam3_detector_grab",
            output="screen",
            parameters=[{
                "image_topic": "/camera/camera/color/image_raw",
                "text_prompt": LaunchConfiguration("sam3_text_prompt"),
                "auto_detect": True,
                "detection_rate": ParameterValue(LaunchConfiguration("sam3_detection_rate"), value_type=float),
                "detection_threshold": ParameterValue(LaunchConfiguration("sam3_detection_threshold"), value_type=float),
                "only_max_mask": True,
            }],
        ),

        # ── 3. Pose estimator (6D pose from mask) ───────────────
        Node(
            package="dexbot_middle_layer",
            executable="pose_estimator_node",
            name="pose_estimator_grab",
            output="screen",
            parameters=[{
                "calibration_file": LaunchConfiguration("calibration_file"),
                "depth_topic": "/camera/camera/aligned_depth_to_color/image_raw",
                "camera_info_topic": "/camera/camera/color/camera_info",
                "pose_smoothing_alpha": ParameterValue(LaunchConfiguration("pose_smoothing_alpha"), value_type=float),
            }],
        ),

        # ── 4. Recognition node ─────────────────────────────────
        Node(
            package="dexbot_middle_layer",
            executable="cut_tofu_object_recognition_node",
            name="cut_tofu_object_recognition_node",
            output="screen",
            remappings=camera_remaps,
            parameters=[{
                "arm_type": LaunchConfiguration("arm_type"),
                "calibration_file": LaunchConfiguration("calibration_file"),
                "objects_topic": "/objects_with_pose",
                "depth_topic": "/camera/camera/aligned_depth_to_color/image_raw",
                "camera_info_topic": "/camera/camera/color/camera_info",
                "external_handle_goal_topic": "/task/handle_goal_body",
                "phase1_complete_topic": "/task/phase1_complete",
                "phase2_to_monitor_topic": "/task/recognition/phase2_json",
                "task_run_scope": "phase1",
                "auto_start": True,
                "auto_start_delay_sec": ParameterValue(LaunchConfiguration("recognition_auto_start_delay_sec"), value_type=float),
                "handle_keywords": LaunchConfiguration("handle_keywords"),
                "lock_min_samples": ParameterValue(LaunchConfiguration("lock_min_samples"), value_type=int),
            }],
        ),

        # ── 5. Monitor / Handle sequence node ───────────────────
        Node(
            package="dexbot_middle_layer",
            executable="xcore_monitor_handle_sequence_node",
            name="xcore_monitor_handle_sequence_node",
            output="screen",
            remappings=camera_remaps,
            parameters=[{
                "arm_type": LaunchConfiguration("arm_type"),
                "calibration_file": LaunchConfiguration("calibration_file"),
                "handle_objects_topic": "/objects_with_pose",
                "current_tcp_pose_topic": "/follow/current_tcp_pose",
                "target_topic": "/follow/target_pose",
                "safety_topic": "/follow/safety_status",
                "follow_segment_done_topic": "/follow/segment_done",
                "wait_follow_segment_done_enable": True,
                "wait_follow_segment_done_timeout_sec": ParameterValue(LaunchConfiguration("wait_follow_segment_done_timeout_sec"), value_type=float),
                "wait_follow_segment_done_max_retries": ParameterValue(LaunchConfiguration("wait_follow_segment_done_max_retries"), value_type=int),
                "follow_batch_sequence_enable": True,
                "follow_execute_sequence_topic": "/follow/execute_sequence",
                "follow_batch_inter_sleep_sec": ParameterValue(LaunchConfiguration("follow_batch_inter_sleep_sec"), value_type=float),
                "post_sequence_o6_grasp_enable": LaunchConfiguration("post_sequence_o6_grasp_enable"),
                "hand_o6_degrees_topic": "/follow/hand_o6_deg",
                "hand_o6_close_degrees_csv": LaunchConfiguration("hand_o6_close_degrees_csv"),
                "post_grasp_tcp_plus_y_m": ParameterValue(LaunchConfiguration("post_grasp_tcp_plus_y_m"), value_type=float),
                "post_grasp_follow_sleep_sec": ParameterValue(LaunchConfiguration("post_grasp_follow_sleep_sec"), value_type=float),
                "post_grasp_joint_home_rad_csv": LaunchConfiguration("post_grasp_joint_home_rad_csv"),
                "post_grasp_joint_home_enable": True,
                "target_x_compensation_m": ParameterValue(LaunchConfiguration("target_x_compensation_m"), value_type=float),
                "target_y_compensation_m": ParameterValue(LaunchConfiguration("target_y_compensation_m"), value_type=float),
                "target_z_compensation_m": ParameterValue(LaunchConfiguration("target_z_compensation_m"), value_type=float),
                "y_before_handle_m": ParameterValue(LaunchConfiguration("y_before_handle_m"), value_type=float),
                "z_before_handle_m": ParameterValue(LaunchConfiguration("z_before_handle_m"), value_type=float),
                "y_step_after_z_m": ParameterValue(LaunchConfiguration("y_step_after_z_m"), value_type=float),
                "follow_min_interval_sec": ParameterValue(LaunchConfiguration("follow_min_interval_sec"), value_type=float),
                "post_reach_sleep_before_next_target_sec": ParameterValue(LaunchConfiguration("post_reach_sleep_before_next_target_sec"), value_type=float),
                "sequence_start_tcp_wait_sec": ParameterValue(LaunchConfiguration("sequence_start_tcp_wait_sec"), value_type=float),
                "handle_sequence_single_shot_enable": True,
                "perception_subscribe_enable": True,
                "phase3_enable": False,
                "recognition_phase2_enable": False,
            }],
        ),

        # ── 6. Follow / Execution node (embedded xCore SDK) ─────
        Node(
            package="dexbot_middle_layer",
            executable="xcore_follow_tcp_chain_node_movej",
            name="xcore_follow_tcp_chain_node_movej",
            output="screen",
            parameters=[{
                "robot_ip": LaunchConfiguration("robot_ip"),
                "arm_type": LaunchConfiguration("arm_type"),
                "robot_type": "xcore",
                "xcore_sdk_root": LaunchConfiguration("xcore_sdk_root"),
                "target_topic": "/follow/target_pose",
                "safety_topic": "/follow/safety_status",
                "current_tcp_pose_topic": "/follow/current_tcp_pose",
                "segment_done_topic": "/follow/segment_done",
                "publish_segment_done": True,
                "hand_o6_enable": True,
                "hand_o6_command_topic": "/follow/hand_o6_deg",
                "hand_can_interface": "can0",
                "hand_o6_side": LaunchConfiguration("arm_type"),
                "hand_o6_settle_sec": ParameterValue(LaunchConfiguration("hand_o6_settle_sec"), value_type=float),
                "vel_scale": ParameterValue(LaunchConfiguration("vel_scale"), value_type=float),
                "accel_scale": ParameterValue(LaunchConfiguration("accel_scale"), value_type=float),
                "min_move_interval_sec": ParameterValue(LaunchConfiguration("min_move_interval_sec"), value_type=float),
                "cartesian_interp_enabled": False,
                "cartesian_interp_steps": ParameterValue(LaunchConfiguration("cartesian_interp_steps"), value_type=int),
                "sequence_inter_waypoint_sleep_sec": ParameterValue(LaunchConfiguration("sequence_inter_waypoint_sleep_sec"), value_type=float),
                "align_orientation": True,
                "position_only": True,
                "sdk_joint_move_block": True,
                "sdk_ik_pos_tol_m": ParameterValue(LaunchConfiguration("sdk_ik_pos_tol_m"), value_type=float),
                "interp_ik_fallback_direct": True,
                "zero_escape_preset_enabled": True,
            }],
        ),
    ])
