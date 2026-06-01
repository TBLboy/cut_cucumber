"""xCore SDK / linkerbot path resolution (phase-1 handle approach skill)."""

from __future__ import annotations

import os
import sys
from typing import List, Optional

_PKG_DIR = os.path.dirname(os.path.abspath(__file__))


def package_dir_as_source(node_dir: str) -> str:
    norm = os.path.normpath(node_dir)
    sep = os.sep
    needle = f"{sep}build{sep}cuttofo_skill_handle_approach{sep}"
    repl = f"{sep}src{sep}dexbot_middle_layer{sep}CutTofo{sep}cuttofu_skills{sep}cuttofo_skill_handle_approach{sep}"
    if needle in norm:
        return norm.replace(needle, repl, 1)
    needle2 = f"{sep}build{sep}dexbot_middle_layer{sep}"
    repl2 = f"{sep}src{sep}dexbot_middle_layer{sep}"
    if needle2 in norm:
        return norm.replace(needle2, repl2, 1)
    return norm


def bottom_layer_root() -> str:
    src_pkg = package_dir_as_source(_PKG_DIR)
    return os.path.abspath(
        os.path.join(src_pkg, "../../../../../dexbot_bottom_layer/dexbot_bottom_layer")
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
