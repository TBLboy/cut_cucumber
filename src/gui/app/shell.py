"""Tkinter shell for the new dexbot GUI."""

from __future__ import annotations

import tkinter as tk
from pathlib import Path
from tkinter import ttk

from config.modes import LBOT_MODE, XCORE_MODE, AppMode
from pages import build_pages
from services.registry import ServiceRegistry
from services.logger import tkinter_logger


class DexbotGuiShell:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Dexbot GUI Shell")
        self.root.geometry("1120x760")
        self.services = ServiceRegistry(Path(__file__))
        self.mode_var = tk.StringVar(value=XCORE_MODE.key)
        self._notebook: ttk.Notebook | None = None
        self._log = tkinter_logger()
        self._log.info("DexbotGuiShell created, mode=%s", XCORE_MODE.key)
        self._build_ui()
        self._rebuild_pages()
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)

    def _build_ui(self) -> None:
        outer = ttk.Frame(self.root, padding=10)
        outer.grid(row=0, column=0, sticky="nsew")
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        outer.columnconfigure(1, weight=1)
        outer.rowconfigure(0, weight=1)

        sidebar = ttk.LabelFrame(outer, text="Mode", padding=10)
        sidebar.grid(row=0, column=0, sticky="nsw", padx=(0, 10))
        ttk.Radiobutton(
            sidebar,
            text=XCORE_MODE.title,
            value=XCORE_MODE.key,
            variable=self.mode_var,
            command=self._rebuild_pages,
        ).grid(row=0, column=0, sticky="w")
        ttk.Radiobutton(
            sidebar,
            text=LBOT_MODE.title,
            value=LBOT_MODE.key,
            variable=self.mode_var,
            command=self._rebuild_pages,
        ).grid(row=1, column=0, sticky="w", pady=(6, 0))

        content = ttk.Frame(outer)
        content.grid(row=0, column=1, sticky="nsew")
        content.columnconfigure(0, weight=1)
        content.rowconfigure(0, weight=1)
        self._notebook = ttk.Notebook(content)
        self._notebook.grid(row=0, column=0, sticky="nsew")

    def _current_mode(self) -> AppMode:
        return XCORE_MODE if self.mode_var.get() == XCORE_MODE.key else LBOT_MODE

    def _rebuild_pages(self) -> None:
        if self._notebook is None:
            return
        for tab_id in self._notebook.tabs():
            self._notebook.forget(tab_id)
        mode = self._current_mode()
        self._log.info("Switching mode to %s", mode.key)
        self.root.title(f"Dexbot GUI Shell · {mode.title}")
        for title, page in build_pages(self._notebook, self.services, mode):
            self._notebook.add(page, text=title)

    def _on_close(self) -> None:
        self._log.info("GUI closing")
        self.services.shutdown()
        self.root.destroy()
