#!/usr/bin/env python3
"""New dexbot GUI shell entry point."""

from __future__ import annotations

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
