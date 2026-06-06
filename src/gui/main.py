#!/usr/bin/env python3
"""New dexbot GUI shell entry point."""

from __future__ import annotations

import sys
import tkinter as tk
from pathlib import Path


def _add_local_sdk_sources() -> None:
    gui_root = Path(__file__).resolve().parent
    ws_root = gui_root.parent.parent
    sdk_src = (
        ws_root
        / "src"
        / "dexbot_bottom_layer"
        / "dexbot_bottom_layer"
        / "linkerbot-python-sdk"
        / "src"
    )
    sdk_src_str = str(sdk_src)
    if sdk_src.is_dir() and sdk_src_str not in sys.path:
        sys.path.insert(0, sdk_src_str)


_add_local_sdk_sources()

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
