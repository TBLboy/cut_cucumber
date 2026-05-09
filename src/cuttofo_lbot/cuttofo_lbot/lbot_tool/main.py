#!/usr/bin/env python3
"""启动 LBot 工具台 GUI（机械臂固定为 lbot TCP 后端）。"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))


def main() -> None:
    parser = argparse.ArgumentParser(description="LBot 臂/手控制面板")
    parser.add_argument("--host", default="192.168.10.21", help="控制器 IP")
    args = parser.parse_args()

    os.environ["DEXBOT_ARM_BACKEND"] = "lbot"

    from paths import ensure_sys_path

    ensure_sys_path()

    import tkinter as tk

    from gui_app import LbotToolApp

    root = tk.Tk()
    LbotToolApp(root, default_host=args.host)
    root.mainloop()


if __name__ == "__main__":
    main()
