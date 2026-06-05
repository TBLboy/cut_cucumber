"""Configuration loader for sauce_pour skill."""

import logging
import os
from typing import Any, Dict, Optional

import yaml

from cuttofo_skill_common.config.paths import cuttofo_root, find_ws_root

logger = logging.getLogger(__name__)

_CONFIG_FILENAME = "sauce_pour_params.yaml"
_FLANGE_CANDIDATES_FILENAME = "flange_pose_candidates.yaml"


def config_file_path() -> str:
    """Return the absolute path to sauce_pour_params.yaml."""
    return os.path.join(
        cuttofo_root(find_ws_root()),
        "cuttofu_skills",
        "cuttofo_skill_sauce_pour",
        "config",
        _CONFIG_FILENAME,
    )


def flange_pose_candidates_file_path() -> str:
    """Return the absolute path to flange_pose_candidates.yaml."""
    return os.path.join(os.path.dirname(config_file_path()), _FLANGE_CANDIDATES_FILENAME)


def load_sauce_pour_params(config_path: Optional[str] = None) -> Dict[str, Any]:
    """
    Load sauce_pour_params.yaml configuration.

    Args:
        config_path: Path to sauce_pour_params.yaml.
                     If None, resolves from package share directory.

    Returns:
        Dictionary of configuration parameters.

    Raises:
        FileNotFoundError: If config file not found.
        yaml.YAMLError: If YAML parsing fails.
    """
    if config_path is None:
        config_path = config_file_path()

    if not os.path.isfile(config_path):
        raise FileNotFoundError(f"Config file not found: {config_path}")

    try:
        with open(config_path, "r", encoding="utf-8") as fh:
            config = yaml.safe_load(fh) or {}
        logger.info(f"Loaded sauce_pour config from {config_path}")
        return config
    except yaml.YAMLError as e:
        logger.error(f"Failed to parse YAML config: {e}")
        raise


def get_sauce_pour_profile(
    profile_name: str = "default", config: Optional[Dict[str, Any]] = None
) -> Dict[str, Any]:
    """
    Get a specific profile from sauce_pour config.

    Args:
        profile_name: Name of the profile (e.g., "default").
        config: Pre-loaded config dict. If None, loads from file.

    Returns:
        Profile configuration dict.

    Raises:
        KeyError: If profile not found in config.
    """
    if config is None:
        config = load_sauce_pour_params()

    profile = config.get("profiles", {}).get(profile_name)
    if profile is None:
        raise KeyError(f"Profile '{profile_name}' not found in config")

    return profile


def validate_replay_waypoints(waypoints) -> bool:
    """
    Validate arm trajectory replay waypoints.

    Args:
        waypoints: List of joint angle lists (each should have 7 elements).

    Returns:
        True if valid, False otherwise.
    """
    if not isinstance(waypoints, list):
        return False
    if len(waypoints) == 0:
        return False
    for wp in waypoints:
        if not isinstance(wp, (list, tuple)) or len(wp) != 7:
            return False
    return True
