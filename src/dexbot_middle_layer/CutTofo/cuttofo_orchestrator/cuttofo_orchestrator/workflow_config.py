from __future__ import annotations

from cuttofo_skill_common.config.skill_config import load_skill_yaml

_PACKAGE = "cuttofo_orchestrator"
_FILE = "tofu_workflow_params.yaml"
_ENV = "CUTTOFO_WORKFLOW_CONFIG"

_cached: dict | None = None


def _config() -> dict:
    global _cached
    if _cached is None:
        _cached = load_skill_yaml(_PACKAGE, _FILE, env_var=_ENV)
    return _cached


def workflow_steps() -> list[dict]:
    steps = _config().get("steps", [])
    if not isinstance(steps, list):
        raise ValueError("tofu_workflow.steps must be a list")
    return [dict(step) for step in steps]


def workflow_defaults() -> dict:
    cfg = _config()
    return {
        "wait_server_timeout_sec": float(cfg.get("wait_server_timeout_sec", 15.0)),
        "send_goal_timeout_sec": float(cfg.get("send_goal_timeout_sec", 60.0)),
        "preflight_timeout_sec": float(cfg.get("preflight_timeout_sec", 120.0)),
        "result_timeout_sec": float(cfg.get("result_timeout_sec", 600.0)),
        "vision_timeout_s": float(cfg.get("vision_timeout_s", 5.0)),
        "feedback": bool(cfg.get("feedback", True)),
        "handle_approach_action_name": str(
            cfg.get("handle_approach_action_name", "/handle_approach/execute")
        ),
        "handle_approach_lock_timeout_s": float(cfg.get("handle_approach_lock_timeout_s", 30.0)),
        "prepare_action_name": str(cfg.get("prepare_action_name", "/tofu_prepare/execute")),
        "cut_round_action_name": str(cfg.get("cut_round_action_name", "/tofu_cut_round/execute")),
        "second_cross_cut_action_name": str(
            cfg.get("second_cross_cut_action_name", "/tofu_second_cross_cut/execute")
        ),
        "vertical_cut_action_name": str(
            cfg.get("vertical_cut_action_name", "/tofu_vertical_cut/execute")
        ),
        "cut_round_resume_service_name": str(
            cfg.get("cut_round_resume_service_name", "/tofu_cut_round/resume")
        ),
        "cucumber_hold_action_name": str(
            cfg.get("cucumber_hold_action_name", "/cucumber_hold/execute")
        ),
        "pick_place_action_name": str(
            cfg.get("pick_place_action_name", "/pick_place/execute")
        ),
        "sauce_pour_action_name": str(
            cfg.get("sauce_pour_action_name", "/sauce_pour/execute")
        ),
        "tofu_perception_node_name": str(
            cfg.get("tofu_perception_node_name", "tofu_perception_node")
        ),
        "tofu_perception_auto_start": bool(
            cfg.get("tofu_perception_auto_start", False)
        ),
        "tofu_perception_startup_timeout_sec": float(
            cfg.get("tofu_perception_startup_timeout_sec", 20.0)
        ),
        "tofu_perception_launch_package": str(
            cfg.get("tofu_perception_launch_package", "cuttofo_skill_tofu_perception")
        ),
        "tofu_perception_launch_file": str(
            cfg.get("tofu_perception_launch_file", "tofu_perception.launch.py")
        ),
        "tofu_perception_launch_args": [
            str(arg)
            for arg in cfg.get(
                "tofu_perception_launch_args",
                [
                    "enable_vision:=false",
                    "enable_rviz:=false",
                    "enable_task_visualizer:=false",
                ],
            )
        ],
        "pose_estimator_node_name": str(cfg.get("pose_estimator_node_name", "pose_estimator_node")),
        "operator_wait": dict(cfg.get("operator_wait", {})),
    }
