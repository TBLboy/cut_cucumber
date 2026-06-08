#!/usr/bin/env python3
"""New dexbot GUI shell entry point."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path


_LIB_PATH_KEYS = ("LD_LIBRARY_PATH", "DYLD_LIBRARY_PATH")
_ENV_BOOTSTRAP_MARKER = "DEXBOT_GUI_ENV_BOOTSTRAPPED"


def _prepend_env_path(key: str, value: str) -> None:
    if not value:
        return
    current = os.environ.get(key, "")
    parts = [part for part in current.split(os.pathsep) if part]
    if value not in parts:
        os.environ[key] = os.pathsep.join([value, *parts]) if parts else value


def _reexec_with_workspace_env(ws_root: Path) -> None:
    if os.environ.get(_ENV_BOOTSTRAP_MARKER) == "1":
        return

    setup_bash = ws_root / "install" / "setup.bash"
    if not setup_bash.is_file():
        return

    command = (
        f'source "{setup_bash}" >/dev/null 2>&1 && '
        f'export {_ENV_BOOTSTRAP_MARKER}=1 && env -0'
    )
    result = subprocess.run(
        ["bash", "-lc", command],
        capture_output=True,
        check=False,
    )
    if result.returncode != 0 or not result.stdout:
        return

    env = {}
    for entry in result.stdout.split(b"\0"):
        if not entry or b"=" not in entry:
            continue
        key, value = entry.split(b"=", 1)
        env[key.decode("utf-8", errors="ignore")] = value.decode("utf-8", errors="ignore")

    os.execve(sys.executable, [sys.executable, str(Path(__file__).resolve()), *sys.argv[1:]], env)


def _bootstrap_workspace_sources() -> None:
    gui_root = Path(__file__).resolve().parent
    ws_root = gui_root.parent.parent
    _reexec_with_workspace_env(ws_root)

    src_root = ws_root / "src"
    bottom_layer_src = src_root / "dexbot_bottom_layer"
    toolbox_src = src_root / "dexbot_toolbox"

    install_python_paths: list[str] = []
    install_library_paths: list[str] = []
    install_root = ws_root / "install"
    if install_root.is_dir():
        for package_dir in install_root.iterdir():
            if not package_dir.is_dir():
                continue
            for relative in (
                Path("lib/python3.10/site-packages"),
                Path("local/lib/python3.10/dist-packages"),
            ):
                candidate = package_dir / relative
                if candidate.is_dir():
                    install_python_paths.append(str(candidate))
            lib_dir = package_dir / "lib"
            if lib_dir.is_dir():
                install_library_paths.append(str(lib_dir))

    for path in (
        str(gui_root),
        str(bottom_layer_src),
        str(toolbox_src),
        str(src_root),
        *install_python_paths,
    ):
        if path not in sys.path:
            sys.path.insert(0, path)

    for lib_path in install_library_paths:
        for key in _LIB_PATH_KEYS:
            _prepend_env_path(key, lib_path)


_bootstrap_workspace_sources()

from dexbot_bottom_layer.ws_paths import linkerbot_sdk_src_dir


def _add_local_sdk_sources() -> None:
    sdk_src_str = linkerbot_sdk_src_dir()
    if sdk_src_str not in sys.path:
        sys.path.insert(0, sdk_src_str)


_add_local_sdk_sources()

import tkinter as tk

from app.shell import DexbotGuiShell
from services.logger import tkinter_logger


def main() -> int:
    logger = tkinter_logger()
    logger.info("Tkinter GUI starting")

    root = tk.Tk()
    shell = DexbotGuiShell(root)

    logger.info("Tkinter GUI shell created, entering mainloop")
    root.mainloop()

    logger.info("Tkinter GUI mainloop exited")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
