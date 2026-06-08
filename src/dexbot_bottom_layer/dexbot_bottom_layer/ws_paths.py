"""Resolve dexbot colcon workspace root (supports nested dexbot_ros2_ws under parent repo)."""

from __future__ import annotations

import os

_DEFAULT_WS = os.path.expanduser("~/Project/cucumber/dexbot_ros2_ws")


def find_ws_root() -> str:
    """Return workspace root containing ``src/dexbot_bottom_layer``."""
    env_root = os.environ.get("DEXBOT_WS_ROOT", "").strip()
    if env_root:
        env_root = os.path.normpath(env_root)
        if os.path.isdir(os.path.join(env_root, "src", "dexbot_bottom_layer")):
            return env_root

    here = os.path.dirname(os.path.abspath(__file__))
    candidate = here
    seen: set[str] = set()
    for _ in range(18):
        for root in (candidate, os.path.join(candidate, "dexbot_ros2_ws")):
            root = os.path.normpath(root)
            if root in seen:
                continue
            seen.add(root)
            if os.path.isdir(os.path.join(root, "src", "dexbot_bottom_layer")):
                return root
        parent = os.path.dirname(candidate)
        if parent == candidate:
            break
        candidate = parent

    if env_root:
        return env_root
    return _DEFAULT_WS


def bottom_layer_package_dir() -> str:
    return os.path.join(
        find_ws_root(),
        "src",
        "dexbot_bottom_layer",
        "dexbot_bottom_layer",
    )


def xcore_sdk_root() -> str:
    return os.path.join(bottom_layer_package_dir(), "xcoresdk_python-v0.5.1.ar_12")


def linkerbot_sdk_src_dir() -> str:
    return os.path.join(bottom_layer_package_dir(), "linkerbot-python-sdk", "src")


def lbot_python_dir() -> str:
    return os.path.join(bottom_layer_package_dir(), "lbot_catch", "arm_api", "Python", "lbot")
