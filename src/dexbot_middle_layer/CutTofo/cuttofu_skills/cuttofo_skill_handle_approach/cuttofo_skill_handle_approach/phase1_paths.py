"""Backward-compatible re-exports (see cuttofo_skill_common.arm.xcore_sdk_paths)."""

from cuttofo_skill_common.arm.xcore_sdk_paths import (
    bottom_layer_root,
    default_xcore_sdk_root,
    ensure_linkerbot_sdk_on_path,
    package_dir_as_source,
    resolve_linkerbot_sdk_src,
)

__all__ = [
    "bottom_layer_root",
    "default_xcore_sdk_root",
    "ensure_linkerbot_sdk_on_path",
    "package_dir_as_source",
    "resolve_linkerbot_sdk_src",
]
