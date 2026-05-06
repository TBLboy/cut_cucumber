#!/usr/bin/env python3
"""New dexbot GUI shell entry point."""

from __future__ import annotations

import tkinter as tk

from app.shell import DexbotGuiShell


def main() -> int:
    root = tk.Tk()
    DexbotGuiShell(root)
    root.mainloop()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
