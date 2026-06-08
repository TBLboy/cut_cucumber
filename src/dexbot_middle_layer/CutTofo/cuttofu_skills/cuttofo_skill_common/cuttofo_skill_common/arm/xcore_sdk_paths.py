"""xCore SDK / linkerbot path resolution for direct arm control."""

from __future__ import annotations

import os
import sys
from typing import Optional

from dexbot_bottom_layer.ws_paths import bottom_layer_package_dir, linkerbot_sdk_src_dir, xcore_sdk_root

_PKG_DIR = os.path.dirname(os.path.abspath(__file__))


def package_dir_as_source(node_dir: str) -> str:
    norm = os.path.normpath(node_dir)
    sep = os.sep
    needle = f"{sep}build{sep}cuttofo_skill_common{sep}"
    repl = f"{sep}src{sep}dexbot_middle_layer{sep}CutTofo{sep}cuttofu_skills{sep}cuttofo_skill_common{sep}"
    if needle in norm:
        return norm.replace(needle, repl, 1)
    needle2 = f"{sep}build{sep}dexbot_middle_layer{sep}"
    repl2 = f"{sep}src{sep}dexbot_middle_layer{sep}"
    if needle2 in norm:
        return norm.replace(needle2, repl2, 1)
    return norm


def bottom_layer_root() -> str:
    return bottom_layer_package_dir()


def default_xcore_sdk_root() -> str:
    return xcore_sdk_root()


def resolve_linkerbot_sdk_src(
    xcore_sdk_root: str = "", linkerbot_sdk_src_param: str = ""
) -> str:
    for raw in (
        linkerbot_sdk_src_param.strip(),
        os.environ.get("DEXBOT_LINKERBOT_SDK_SRC", "").strip(),
    ):
        if raw and os.path.isdir(raw):
            return os.path.abspath(raw)
    xc = xcore_sdk_root.strip()
    if xc:
        candidate = os.path.join(
            os.path.dirname(os.path.normpath(xc)), "linkerbot-python-sdk", "src"
        )
        if os.path.isdir(candidate):
            return os.path.abspath(candidate)
    return os.path.abspath(linkerbot_sdk_src_dir())


def ensure_linkerbot_sdk_on_path(sdk_src: Optional[str] = None) -> str:
    path = os.path.abspath((sdk_src or resolve_linkerbot_sdk_src()).strip())
    if os.path.isdir(path) and path not in sys.path:
        sys.path.insert(0, path)
    return path
