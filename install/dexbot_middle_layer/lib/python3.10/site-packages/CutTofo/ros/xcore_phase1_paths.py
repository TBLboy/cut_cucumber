"""路径解析：xCore SDK 与 linkerbot（阶段一拔刀节点共用）。"""

from __future__ import annotations

import os
import sys
from typing import List, Optional

_ROS_DIR = os.path.dirname(os.path.abspath(__file__))


def ros_dir_as_source(node_dir: str) -> str:
    norm = os.path.normpath(node_dir)
    sep = os.sep
    needle = f"{sep}build{sep}dexbot_middle_layer{sep}"
    repl = f"{sep}src{sep}dexbot_middle_layer{sep}"
    if needle in norm:
        return norm.replace(needle, repl, 1)
    return norm


def bottom_layer_root() -> str:
    src_ros = ros_dir_as_source(_ROS_DIR)
    return os.path.abspath(
        os.path.join(src_ros, "../../../dexbot_bottom_layer/dexbot_bottom_layer")
    )


def default_xcore_sdk_root() -> str:
    return os.path.join(bottom_layer_root(), "xcoresdk_python-v0.5.1.ar_12")


def resolve_linkerbot_sdk_src(
    xcore_sdk_root: str = "", linkerbot_sdk_src_param: str = ""
) -> str:
    candidates: List[str] = []
    for raw in (
        linkerbot_sdk_src_param.strip(),
        os.environ.get("DEXBOT_LINKERBOT_SDK_SRC", "").strip(),
    ):
        if raw:
            candidates.append(os.path.abspath(raw))
    xc = xcore_sdk_root.strip()
    if xc:
        bl = os.path.dirname(os.path.normpath(xc))
        candidates.append(os.path.join(bl, "linkerbot-python-sdk", "src"))
    candidates.append(os.path.join(bottom_layer_root(), "linkerbot-python-sdk", "src"))
    for path in candidates:
        if os.path.isdir(path):
            return os.path.abspath(path)
    return os.path.abspath(candidates[-1])


def ensure_linkerbot_sdk_on_path(sdk_src: Optional[str] = None) -> str:
    path = os.path.abspath((sdk_src or resolve_linkerbot_sdk_src()).strip())
    if os.path.isdir(path) and path not in sys.path:
        sys.path.insert(0, path)
    return path
