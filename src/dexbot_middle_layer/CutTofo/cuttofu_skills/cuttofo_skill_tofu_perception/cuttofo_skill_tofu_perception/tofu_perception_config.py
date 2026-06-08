from __future__ import annotations

from cuttofo_skill_common.config.skill_config import load_skill_yaml

_PACKAGE = "cuttofo_skill_tofu_perception"
_FILE = "tofu_perception_params.yaml"
_OVERRIDE_FILE = "tofu_perception_overrides.yaml"
_ENV = "CUTTOFO_TOFU_PERCEPTION_CONFIG"
_OVERRIDE_ENV = "CUTTOFO_TOFU_PERCEPTION_OVERRIDE_CONFIG"

_cached: dict | None = None
_override_cached: dict | None = None

_RUNTIME_PARAM_NAMES = {
    "prompt",
    "class_filter",
    "offset_a",
    "vertical_offset",
    "valid_timeout",
    "buffer_size",
    "min_buffer_frames",
    "jump_threshold",
    "corner_mode",
    "y_filter_percentile",
    "x_percentile_low",
    "x_percentile_high",
    "z_percentile_low",
    "z_percentile_high",
    "top_y_percentile",
    "mask_erode_px",
    "obb_margin",
    "obb_angle_step_deg",
    "obb_voxel_size",
    "obb_sor_nb_neighbors",
    "obb_sor_std_ratio",
    "obb_ror_radius",
    "obb_ror_nb_points",
    "obb_dbscan_eps",
    "obb_dbscan_min_points",
    "obb_depth_decimate_factor",
    "obb_depth_spatial_filter_d",
    "obb_depth_spatial_sigma_color",
    "obb_depth_spatial_sigma_space",
    "obb_depth_hole_fill_kernel",
    "obb_depth_median_frames",
    "obb_bounds_top_keep_ratio",
    "obb_top_y_percentile",
    "obb_bounds_u_percentile_low",
    "obb_bounds_u_percentile_high",
    "obb_bounds_v_percentile_low",
    "obb_bounds_v_percentile_high",
    "enable_fixed_tofu_dims",
    "fixed_tofu_long_side",
    "fixed_tofu_short_side",
}


def _config() -> dict:
    global _cached
    if _cached is None:
        _cached = load_skill_yaml(_PACKAGE, _FILE, env_var=_ENV)
    return _cached


def _override_config() -> dict:
    global _override_cached
    if _override_cached is None:
        _override_cached = load_skill_yaml(_PACKAGE, _OVERRIDE_FILE, env_var=_OVERRIDE_ENV)
    return _override_cached


def runtime_defaults() -> dict:
    cfg = _config()
    node_cfg = dict(cfg.get("tofu_perception_node", {}))
    ros_params = dict(node_cfg.get("ros__parameters", {}))
    return ros_params


def phase6_vision_override() -> dict:
    cfg = _override_config()
    override = dict(cfg.get("phase6_vision", {}))
    defaults = runtime_defaults()
    merged = dict(defaults)
    merged.update(override)
    return {name: merged[name] for name in _RUNTIME_PARAM_NAMES if name in merged}


def runtime_override(override_name: str) -> dict:
    key = (override_name or "").strip().lower()
    if not key:
        return {}
    if key == "phase6":
        return phase6_vision_override()
    raise KeyError(f"Unknown tofu perception override '{override_name}'")
