"""Launch Phase1 grab-knife one-lifecycle wrapper.

Starts the lifecycle node which launches cuttofu_phase1_grab_internal.launch.py
as a single subprocess containing ALL grab resources (RealSense camera + SAM3 +
pose_estimator + recognition + monitor + follow). When grab completes, the
lifecycle wrapper kills the subprocess (all grab nodes die atomically),
broadcasts /task/phase1_complete for 5 seconds, then self-exits.

Usage:
  ros2 launch cuttofo_xcore cuttofu_phase1_grab.launch.py

This is Terminal G in the 2-terminal demo:
  Terminal G: ros2 launch cuttofo_xcore cuttofu_phase1_grab.launch.py
  Terminal M: ros2 launch cuttofo_xcore cuttofu_phase1_monitor.launch.py

Two processes are fully isolated. Zero shared nodes. Communication only via
/task/phase1_complete Bool topic.
"""

import os

from ament_index_python.packages import get_package_share_directory
from cuttofo_xcore.ar5_toolbox_paths import default_hand_eye_calibration_file, find_ws_root
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def _load_cuttofo_config():
    """Load cuttofo_config.yaml for calibration file defaults."""
    ws_root = os.environ.get(
        "DEXBOT_WS_ROOT",
        os.path.expanduser("~/Project/dexbot_ros2_ws"),
    )
    config_path = os.path.join(ws_root, "src", "cuttofo_xcore", "config", "cuttofo_config.yaml")
    if os.path.exists(config_path):
        import yaml
        with open(config_path, "r") as f:
            return yaml.safe_load(f)
    return {}


def _cfg_get(cfg, keys, default):
    cur = cfg
    for key in keys:
        if not isinstance(cur, dict) or key not in cur:
            return default
        cur = cur[key]
    return cur


def _launch_value(value):
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (list, tuple)):
        return ",".join(str(item) for item in value)
    return str(value)


def generate_launch_description():
    cfg = _load_cuttofo_config()
    vision_cfg = cfg.get("vision", {})
    phase1_cfg = cfg.get("phase1_grab", {})

    active_arm = os.environ.get("CUTTOFO_ACTIVE_ARM", "").strip()
    if not active_arm:
        active_arm = cfg.get("active_arm", "right")

    if active_arm == "left":
        default_robot_ip = _cfg_get(phase1_cfg, ("robot", "left_ip"), "192.168.2.160")
        default_calib = vision_cfg.get(
            "calibration_file_left",
            os.path.expanduser("~/Project/dexbot_ros2_ws/src/config/calib_left/calibration_result_left.yaml"),
        )
    else:
        default_robot_ip = _cfg_get(phase1_cfg, ("robot", "right_ip"), "192.168.2.161")
        default_calib = vision_cfg.get(
            "calibration_file_right",
            default_hand_eye_calibration_file(find_ws_root()),
        )

    pkg_root = os.path.normpath(
        os.path.join(get_package_share_directory("cuttofo_xcore"), "..", "..")
    )
    # When installed, get_package_share_directory returns .../install/cuttofo_xcore/share/...
    # Going up 2 levels gives .../install/cuttofo_xcore/ which is NOT the workspace root.
    # Use DEXBOT_WS_ROOT or find the workspace by searching for src/dexbot_bottom_layer.
    def _find_ws_root() -> str:
        p = os.path.dirname(os.path.realpath(__file__))
        for _ in range(10):
            if os.path.isdir(os.path.join(p, "src", "dexbot_bottom_layer")):
                return p
            p = os.path.dirname(p)
        return os.path.join(pkg_root, "..", "..")
    ws_root = _find_ws_root()
    sdk_default = os.path.join(
        ws_root, "src", "dexbot_bottom_layer", "dexbot_bottom_layer",
        "xcoresdk_python-v0.5.1.ar_12"
    )
    wait_before_broadcast_s = _launch_value(_cfg_get(
        phase1_cfg, ("lifecycle", "wait_before_broadcast_s"), 0.5
    ))
    broadcast_duration_s = _launch_value(_cfg_get(
        phase1_cfg, ("lifecycle", "broadcast_duration_s"), 5.0
    ))
    sam3_text_prompt = _launch_value(_cfg_get(
        phase1_cfg, ("perception", "sam3_text_prompt"), "wooden cleaver handle"
    ))
    sam3_detection_rate = _launch_value(_cfg_get(
        phase1_cfg, ("perception", "sam3_detection_rate"), 5.0
    ))
    sam3_detection_threshold = _launch_value(_cfg_get(
        phase1_cfg, ("perception", "sam3_detection_threshold"), 0.30
    ))
    pose_smoothing_alpha = _launch_value(_cfg_get(
        phase1_cfg, ("perception", "pose_smoothing_alpha"), 0.5
    ))
    recognition_auto_start_delay_sec = _launch_value(_cfg_get(
        phase1_cfg, ("perception", "recognition_auto_start_delay_sec"), 1.0
    ))
    handle_keywords = _launch_value(_cfg_get(
        phase1_cfg, ("perception", "handle_keywords"),
        "wooden cleaver handle,handle,cleaver handle"
    ))
    lock_min_samples = _launch_value(_cfg_get(
        phase1_cfg, ("perception", "lock_min_samples"), 6
    ))
    hand_o6_close_degrees_csv = _launch_value(_cfg_get(
        phase1_cfg, ("monitor", "hand_o6_close_degrees_csv"), "0,0,80,0,0,0"
    ))
    post_grasp_tcp_plus_y_m = _launch_value(_cfg_get(
        phase1_cfg, ("monitor", "post_grasp_tcp_plus_y_m"), 0.35
    ))
    post_grasp_follow_sleep_sec = _launch_value(_cfg_get(
        phase1_cfg, ("monitor", "post_grasp_follow_sleep_sec"), 0.0
    ))
    post_grasp_joint_home_rad_csv = _launch_value(_cfg_get(
        phase1_cfg,
        ("monitor", "post_grasp_joint_home_rad_csv"),
        "0.6771874035628581,1.457569969100333,-1.8302559944183567,"
        "1.502017901325063,1.335380130230057,0.3556589584147424,0.7204762615021582",
    ))
    target_x_compensation_m = _launch_value(_cfg_get(
        phase1_cfg, ("monitor", "target_x_compensation_m"), -0.03
    ))
    target_y_compensation_m = _launch_value(_cfg_get(
        phase1_cfg, ("monitor", "target_y_compensation_m"), -0.02
    ))
    target_z_compensation_m = _launch_value(_cfg_get(
        phase1_cfg, ("monitor", "target_z_compensation_m"), 0.01
    ))
    y_before_handle_m = _launch_value(_cfg_get(
        phase1_cfg, ("monitor", "y_before_handle_m"), 0.13
    ))
    z_before_handle_m = _launch_value(_cfg_get(
        phase1_cfg, ("monitor", "z_before_handle_m"), 0.05
    ))
    y_step_after_z_m = _launch_value(_cfg_get(
        phase1_cfg, ("monitor", "y_step_after_z_m"), 0.11
    ))
    follow_min_interval_sec = _launch_value(_cfg_get(
        phase1_cfg, ("monitor", "follow_min_interval_sec"), 1.6
    ))
    post_reach_sleep_before_next_target_sec = _launch_value(_cfg_get(
        phase1_cfg, ("monitor", "post_reach_sleep_before_next_target_sec"), 1.55
    ))
    follow_batch_inter_sleep_sec = _launch_value(_cfg_get(
        phase1_cfg, ("monitor", "follow_batch_inter_sleep_sec"), 0.05
    ))
    sequence_start_tcp_wait_sec = _launch_value(_cfg_get(
        phase1_cfg, ("monitor", "sequence_start_tcp_wait_sec"), 3.0
    ))
    wait_follow_segment_done_timeout_sec = _launch_value(_cfg_get(
        phase1_cfg, ("monitor", "wait_follow_segment_done_timeout_sec"), 180.0
    ))
    wait_follow_segment_done_max_retries = _launch_value(_cfg_get(
        phase1_cfg, ("monitor", "wait_follow_segment_done_max_retries"), 80
    ))
    post_sequence_o6_grasp_enable = _launch_value(_cfg_get(
        phase1_cfg, ("monitor", "post_sequence_o6_grasp_enable"), True
    ))
    vel_scale = _launch_value(_cfg_get(
        phase1_cfg, ("follow", "vel_scale"), 0.10
    ))
    accel_scale = _launch_value(_cfg_get(
        phase1_cfg, ("follow", "accel_scale"), 0.10
    ))
    min_move_interval_sec = _launch_value(_cfg_get(
        phase1_cfg, ("follow", "min_move_interval_sec"), 1.5
    ))
    hand_o6_settle_sec = _launch_value(_cfg_get(
        phase1_cfg, ("follow", "hand_o6_settle_sec"), 0.45
    ))
    sequence_inter_waypoint_sleep_sec = _launch_value(_cfg_get(
        phase1_cfg, ("follow", "sequence_inter_waypoint_sleep_sec"), 0.05
    ))
    cartesian_interp_steps = _launch_value(_cfg_get(
        phase1_cfg, ("follow", "cartesian_interp_steps"), 12
    ))
    sdk_ik_pos_tol_m = _launch_value(_cfg_get(
        phase1_cfg, ("follow", "sdk_ik_pos_tol_m"), 0.005
    ))

    return LaunchDescription([
        DeclareLaunchArgument("arm_type", default_value=active_arm,
                              description="left or right"),
        DeclareLaunchArgument("robot_ip", default_value=str(default_robot_ip),
                              description="Robot controller IP"),
        DeclareLaunchArgument("calibration_file", default_value=default_calib,
                              description="Hand-eye calibration file path"),
        DeclareLaunchArgument("xcore_sdk_root", default_value=sdk_default,
                              description="xCore SDK root directory"),
        DeclareLaunchArgument("wait_before_broadcast_s", default_value=wait_before_broadcast_s,
                              description="Buffer time after receiving /task/phase1_complete"),
        DeclareLaunchArgument("broadcast_duration_s", default_value=broadcast_duration_s,
                              description="Duration to broadcast /task/phase1_complete"),
        DeclareLaunchArgument("sam3_text_prompt", default_value=sam3_text_prompt,
                              description="SAM3 text prompt for knife handle"),
        DeclareLaunchArgument("sam3_detection_rate", default_value=sam3_detection_rate,
                              description="SAM3 detection rate (Hz)"),
        DeclareLaunchArgument("sam3_detection_threshold", default_value=sam3_detection_threshold,
                              description="SAM3 detection threshold"),
        DeclareLaunchArgument("pose_smoothing_alpha", default_value=pose_smoothing_alpha,
                              description="Pose estimator smoothing alpha"),
        DeclareLaunchArgument("recognition_auto_start_delay_sec",
                              default_value=recognition_auto_start_delay_sec,
                              description="Delay before recognition auto-start"),
        DeclareLaunchArgument("handle_keywords", default_value=handle_keywords,
                              description="Knife handle keywords for recognition/monitor"),
        DeclareLaunchArgument("lock_min_samples", default_value=lock_min_samples,
                              description="Minimum samples required before locking handle pose"),
        DeclareLaunchArgument("hand_o6_close_degrees_csv", default_value=hand_o6_close_degrees_csv,
                              description="O6 gripper close angles (6 values, 0-100)"),
        DeclareLaunchArgument("post_grasp_tcp_plus_y_m", default_value=post_grasp_tcp_plus_y_m,
                              description="TCP retract distance after O6 grasp"),
        DeclareLaunchArgument("post_grasp_follow_sleep_sec", default_value=post_grasp_follow_sleep_sec,
                              description="Extra wait after post-grasp follow segment"),
        DeclareLaunchArgument("post_grasp_joint_home_rad_csv",
            default_value=post_grasp_joint_home_rad_csv,
            description="7 joint radians for MoveAbsJ after grasp retract"),
        DeclareLaunchArgument("target_x_compensation_m", default_value=target_x_compensation_m,
                              description="X compensation for target pose"),
        DeclareLaunchArgument("target_y_compensation_m", default_value=target_y_compensation_m,
                              description="Y compensation for target pose"),
        DeclareLaunchArgument("target_z_compensation_m", default_value=target_z_compensation_m,
                              description="Z compensation for target pose"),
        DeclareLaunchArgument("y_before_handle_m", default_value=y_before_handle_m,
                              description="Approach offset before handle along TCP Y"),
        DeclareLaunchArgument("z_before_handle_m", default_value=z_before_handle_m,
                              description="Approach offset before handle along TCP Z"),
        DeclareLaunchArgument("y_step_after_z_m", default_value=y_step_after_z_m,
                              description="Second approach step after Z alignment"),
        DeclareLaunchArgument("follow_min_interval_sec", default_value=follow_min_interval_sec,
                              description="Minimum monitor publish interval between targets"),
        DeclareLaunchArgument("post_reach_sleep_before_next_target_sec",
                              default_value=post_reach_sleep_before_next_target_sec,
                              description="Extra wait after each reached target before next target"),
        DeclareLaunchArgument("follow_batch_inter_sleep_sec",
                              default_value=follow_batch_inter_sleep_sec,
                              description="Sleep between monitor batch waypoints"),
        DeclareLaunchArgument("sequence_start_tcp_wait_sec", default_value=sequence_start_tcp_wait_sec,
                              description="Wait before reading first TCP pose for sequence"),
        DeclareLaunchArgument("wait_follow_segment_done_timeout_sec",
                              default_value=wait_follow_segment_done_timeout_sec,
                              description="Timeout waiting follow node segment-done"),
        DeclareLaunchArgument("wait_follow_segment_done_max_retries",
                              default_value=wait_follow_segment_done_max_retries,
                              description="Max retries waiting follow node segment-done"),
        DeclareLaunchArgument("post_sequence_o6_grasp_enable",
                              default_value=post_sequence_o6_grasp_enable,
                              description="Enable O6 close command after waypoint sequence"),
        DeclareLaunchArgument("vel_scale", default_value=vel_scale,
                              description="Joint speed scaling (0.05-1.0)"),
        DeclareLaunchArgument("accel_scale", default_value=accel_scale,
                              description="Joint acceleration scaling (0.05-1.0)"),
        DeclareLaunchArgument("min_move_interval_sec", default_value=min_move_interval_sec,
                              description="Minimum time between consecutive moves"),
        DeclareLaunchArgument("hand_o6_settle_sec", default_value=hand_o6_settle_sec,
                              description="Settle time after O6 command"),
        DeclareLaunchArgument("sequence_inter_waypoint_sleep_sec",
                              default_value=sequence_inter_waypoint_sleep_sec,
                              description="Sleep between internal follow waypoints"),
        DeclareLaunchArgument("cartesian_interp_steps", default_value=cartesian_interp_steps,
                              description="Interpolation steps for follow cartesian path"),
        DeclareLaunchArgument("sdk_ik_pos_tol_m", default_value=sdk_ik_pos_tol_m,
                              description="IK position tolerance in meters"),

        Node(
            package="cuttofo_xcore",
            executable="phase1_grab_lifecycle_node",
            name="phase1_grab_lifecycle",
            output="screen",
            parameters=[{
                "arm_type": LaunchConfiguration("arm_type"),
                "robot_ip": LaunchConfiguration("robot_ip"),
                "calibration_file": LaunchConfiguration("calibration_file"),
                "xcore_sdk_root": LaunchConfiguration("xcore_sdk_root"),
                "wait_before_broadcast_s": LaunchConfiguration("wait_before_broadcast_s"),
                "broadcast_duration_s": LaunchConfiguration("broadcast_duration_s"),
                "sam3_text_prompt": LaunchConfiguration("sam3_text_prompt"),
                "sam3_detection_rate": LaunchConfiguration("sam3_detection_rate"),
                "sam3_detection_threshold": LaunchConfiguration("sam3_detection_threshold"),
                "pose_smoothing_alpha": LaunchConfiguration("pose_smoothing_alpha"),
                "recognition_auto_start_delay_sec": LaunchConfiguration("recognition_auto_start_delay_sec"),
                "handle_keywords": LaunchConfiguration("handle_keywords"),
                "lock_min_samples": LaunchConfiguration("lock_min_samples"),
                "hand_o6_close_degrees_csv": LaunchConfiguration("hand_o6_close_degrees_csv"),
                "post_grasp_tcp_plus_y_m": LaunchConfiguration("post_grasp_tcp_plus_y_m"),
                "post_grasp_follow_sleep_sec": LaunchConfiguration("post_grasp_follow_sleep_sec"),
                "post_grasp_joint_home_rad_csv": LaunchConfiguration("post_grasp_joint_home_rad_csv"),
                "target_x_compensation_m": LaunchConfiguration("target_x_compensation_m"),
                "target_y_compensation_m": LaunchConfiguration("target_y_compensation_m"),
                "target_z_compensation_m": LaunchConfiguration("target_z_compensation_m"),
                "y_before_handle_m": LaunchConfiguration("y_before_handle_m"),
                "z_before_handle_m": LaunchConfiguration("z_before_handle_m"),
                "y_step_after_z_m": LaunchConfiguration("y_step_after_z_m"),
                "follow_min_interval_sec": LaunchConfiguration("follow_min_interval_sec"),
                "post_reach_sleep_before_next_target_sec": LaunchConfiguration("post_reach_sleep_before_next_target_sec"),
                "follow_batch_inter_sleep_sec": LaunchConfiguration("follow_batch_inter_sleep_sec"),
                "sequence_start_tcp_wait_sec": LaunchConfiguration("sequence_start_tcp_wait_sec"),
                "wait_follow_segment_done_timeout_sec": LaunchConfiguration("wait_follow_segment_done_timeout_sec"),
                "wait_follow_segment_done_max_retries": LaunchConfiguration("wait_follow_segment_done_max_retries"),
                "post_sequence_o6_grasp_enable": LaunchConfiguration("post_sequence_o6_grasp_enable"),
                "vel_scale": LaunchConfiguration("vel_scale"),
                "accel_scale": LaunchConfiguration("accel_scale"),
                "min_move_interval_sec": LaunchConfiguration("min_move_interval_sec"),
                "hand_o6_settle_sec": LaunchConfiguration("hand_o6_settle_sec"),
                "sequence_inter_waypoint_sleep_sec": LaunchConfiguration("sequence_inter_waypoint_sleep_sec"),
                "cartesian_interp_steps": LaunchConfiguration("cartesian_interp_steps"),
                "sdk_ik_pos_tol_m": LaunchConfiguration("sdk_ik_pos_tol_m"),
            }],
        ),
    ])
