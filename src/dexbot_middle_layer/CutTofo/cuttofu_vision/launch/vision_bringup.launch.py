"""Bring up RealSense + SAM3 + pose estimator for CutTofo (cuttofu topic namespace)."""

from __future__ import annotations

import os

import yaml
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, OpaqueFunction
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def _find_ws_root() -> str:
    env_root = os.environ.get("DEXBOT_WS_ROOT", "").strip()
    if env_root and os.path.isdir(os.path.join(env_root, "src", "dexbot_bottom_layer")):
        return os.path.normpath(env_root)
    here = os.path.dirname(os.path.abspath(__file__))
    candidate = here
    for _ in range(14):
        if os.path.isdir(os.path.join(candidate, "src", "dexbot_bottom_layer")):
            return candidate
        parent = os.path.dirname(candidate)
        if parent == candidate:
            break
        candidate = parent
    return env_root or os.path.expanduser("~/Project/cucumber/dexbot_ros2_ws")


def _default_hand_eye_calibration_file() -> str:
    return os.path.join(
        _find_ws_root(),
        "src",
        "dexbot_middle_layer",
        "CutTofo",
        "config",
        "calibration_result_right.yaml",
    )


DEFAULT_CALIBRATION_FILE = _default_hand_eye_calibration_file()


def _load_vision_params(context):
    param_file = LaunchConfiguration("vision_param_file").perform(context)
    if not param_file or not os.path.isfile(param_file):
        share = get_package_share_directory("cuttofu_vision")
        param_file = os.path.join(share, "config", "vision_params.yaml")
    with open(param_file, "r", encoding="utf-8") as handle:
        data = yaml.safe_load(handle) or {}
    sam3 = dict(data.get("sam3_detector_node", {}).get("ros__parameters", {}))
    pose = dict(data.get("pose_estimator_node", {}).get("ros__parameters", {}))
    tofu_state = dict(data.get("tofu_state_node", {}).get("ros__parameters", {}))

    calib_override = LaunchConfiguration("calibration_file").perform(context).strip()
    if calib_override:
        pose["calibration_file"] = calib_override
    elif not str(pose.get("calibration_file", "")).strip():
        default_calib = DEFAULT_CALIBRATION_FILE
        if os.path.isfile(default_calib):
            pose["calibration_file"] = default_calib
        else:
            import warnings

            warnings.warn(
                f"手眼标定文件不存在: {default_calib} "
                "(期望位于 CutTofo/config/calibration_result_right.yaml)"
            )

    # 仅当 launch 显式传入非空路径时覆盖 YAML；勿传 README 占位符 /path/to/...
    model_override = LaunchConfiguration("model_path").perform(context).strip()
    if model_override and not model_override.startswith("/path/to"):
        sam3["model_path"] = model_override
    elif model_override.startswith("/path/to"):
        import warnings

        warnings.warn(
            f"忽略占位 model_path={model_override!r}，使用 vision_params.yaml 中的 "
            f"{sam3.get('model_path', '')!r}"
        )

    depth_qos_arg = LaunchConfiguration("depth_qos_reliable").perform(context).strip().lower()
    if depth_qos_arg in ("true", "1", "yes"):
        pose["depth_qos_reliable"] = True
    elif depth_qos_arg in ("false", "0", "no"):
        pose["depth_qos_reliable"] = False

    tofu_state["objects_topic"] = "/cuttofu/perception/objects_with_pose"
    tofu_state.setdefault("tofu_state_topic", "/tofu_state")

    return sam3, pose, tofu_state


def _launch_setup(context, *args, **kwargs):
    sam3_params, pose_params, tofu_state_params = _load_vision_params(context)
    enable_rs = LaunchConfiguration("enable_realsense").perform(context).lower() == "true"
    use_legacy = LaunchConfiguration("use_legacy_topics").perform(context).lower() == "true"
    enable_tofu_state = LaunchConfiguration("enable_tofu_state").perform(context).lower() == "true"

    sam3_remappings = [
        ("/sam3/text_prompt", "/cuttofu/vision/text_prompt"),
        ("/detected_objects", "/cuttofu/perception/detected_objects"),
        ("/sam3/segmentation_result", "/cuttofu/perception/segmentation_result"),
    ]
    pose_remappings = [
        ("/detected_objects", "/cuttofu/perception/detected_objects"),
        ("/objects_with_pose", "/cuttofu/perception/objects_with_pose"),
    ]

    actions = []
    if enable_rs:
        rs_share = get_package_share_directory("realsense2_camera")
        actions.append(
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    os.path.join(rs_share, "launch", "rs_launch.py")
                ),
                launch_arguments={
                    "enable_color": "true",
                    "enable_depth": "true",
                    "rgb_camera.color_profile": LaunchConfiguration("rs_color_profile"),
                    "depth_module.depth_profile": LaunchConfiguration("rs_depth_profile"),
                    "pointcloud.enable": LaunchConfiguration("rs_pointcloud"),
                    "enable_sync": "true",
                    "align_depth.enable": "true",
                }.items(),
            )
        )

    show_display = (
        LaunchConfiguration("show_camera_display").perform(context).lower() == "true"
    )
    if show_display:
        viewer_topic = LaunchConfiguration("viewer_raw_topic").perform(context).strip()
        if not viewer_topic:
            viewer_topic = "/camera/camera/color/image_raw"
        viewer_rate = float(LaunchConfiguration("viewer_display_rate").perform(context))
        viewer_stale = float(LaunchConfiguration("viewer_stale_threshold").perform(context))
        calib_for_viewer = LaunchConfiguration("calibration_file").perform(context).strip()
        if not calib_for_viewer:
            calib_for_viewer = DEFAULT_CALIBRATION_FILE
        # 与 dexbot_bringup/vision_stack.launch.py 相同：dexbot_toolbox/camera_viewer_node
        actions.append(
            Node(
                package="dexbot_toolbox",
                executable="camera_viewer_node",
                name="camera_viewer_node",
                output="screen",
                parameters=[
                    {
                        "raw_image_topic": viewer_topic,
                        "display_rate": viewer_rate,
                        "stale_threshold": viewer_stale,
                        "calibration_file": calib_for_viewer,
                        "sam3_result_topic": "/cuttofu/perception/segmentation_result",
                        "pose_topic": "/cuttofu/perception/objects_with_pose",
                    }
                ],
            )
        )

    actions.extend(
        [
            Node(
                package="dexbot_middle_layer",
                executable="sam3_detector_node",
                name="sam3_detector_node",
                output="screen",
                parameters=[sam3_params],
                remappings=sam3_remappings,
            ),
            Node(
                package="dexbot_middle_layer",
                executable="pose_estimator_node",
                name="pose_estimator_node",
                output="screen",
                parameters=[pose_params],
                remappings=pose_remappings,
            ),
            Node(
                package="cuttofo_xcore",
                executable="tofu_state_node",
                name="tofu_state_node",
                output="screen",
                parameters=[tofu_state_params],
                remappings=[("/objects_with_pose", "/cuttofu/perception/objects_with_pose")],
                condition=IfCondition(LaunchConfiguration("enable_tofu_state")),
            ),
            Node(
                package="cuttofu_vision",
                executable="legacy_topic_relay",
                name="cuttofu_legacy_topic_relay",
                output="screen",
                condition=IfCondition(LaunchConfiguration("use_legacy_topics")),
            ),
        ]
    )
    return actions


def generate_launch_description() -> LaunchDescription:
    share = get_package_share_directory("cuttofu_vision")
    default_param = os.path.join(share, "config", "vision_params.yaml")

    return LaunchDescription(
        [
            DeclareLaunchArgument(
                "vision_param_file",
                default_value=default_param,
                description="YAML with sam3_detector_node / pose_estimator_node parameters.",
            ),
            DeclareLaunchArgument(
                "calibration_file",
                default_value=DEFAULT_CALIBRATION_FILE,
                description=(
                    "Hand-eye YAML (default: CutTofo/config/calibration_result_right.yaml)."
                ),
            ),
            DeclareLaunchArgument(
                "model_path",
                default_value="",
                description="Override SAM3 model_path.",
            ),
            DeclareLaunchArgument(
                "depth_qos_reliable",
                default_value="false",
                description=(
                    "pose_estimator depth subscription QoS. RealSense 请用 false (BEST_EFFORT)."
                ),
            ),
            DeclareLaunchArgument(
                "enable_realsense",
                default_value="true",
                description="Launch realsense2_camera in this file.",
            ),
            DeclareLaunchArgument(
                "rs_color_profile",
                default_value="424x240x15",
                description="RealSense color stream profile (USB2 D435 常用 424x240x15).",
            ),
            DeclareLaunchArgument(
                "rs_depth_profile",
                default_value="640x480x15",
                description="RealSense depth stream profile.",
            ),
            DeclareLaunchArgument(
                "rs_pointcloud",
                default_value="true",
                description="Enable RealSense pointcloud output.",
            ),
            DeclareLaunchArgument(
                "use_legacy_topics",
                default_value="false",
                description="Relay cuttofu topics to /objects_with_pose, /detected_objects, /sam3/text_prompt.",
            ),
            DeclareLaunchArgument(
                "enable_tofu_state",
                default_value="true",
                description="Launch tofu_state_node to publish /tofu_state from /cuttofu/perception/objects_with_pose.",
            ),
            DeclareLaunchArgument(
                "show_camera_display",
                default_value="true",
                description="Auto-launch dexbot_toolbox camera_viewer_node (OpenCV window).",
            ),
            DeclareLaunchArgument(
                "viewer_raw_topic",
                default_value="/camera/camera/color/image_raw",
                description="camera_viewer raw_image_topic (RealSense default).",
            ),
            DeclareLaunchArgument(
                "viewer_display_rate",
                default_value="12.0",
                description="camera_viewer refresh rate (Hz).",
            ),
            DeclareLaunchArgument(
                "viewer_stale_threshold",
                default_value="3.0",
                description="camera_viewer overlay stale time (s).",
            ),
            OpaqueFunction(function=_launch_setup),
        ]
    )
