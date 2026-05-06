"""Migration planning page."""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from config.modes import AppMode


class MigrationPlanPage(ttk.Frame):
    def __init__(self, parent: ttk.Notebook, mode: AppMode) -> None:
        super().__init__(parent, padding=12)
        self._mode = mode
        self._build_ui()

    def _build_ui(self) -> None:
        ttk.Label(
            self,
            text="The shell is in place; features are migrated in small vertical slices.",
        ).grid(row=0, column=0, sticky="w")

        plan = tk.Text(self, height=14, width=96, wrap="word")
        plan.grid(row=1, column=0, sticky="nsew", pady=(8, 0))
        plan.insert(
            "1.0",
            (
                f"Current mode: {self._mode.title}\n\n"
                "1. Keep the new GUI shell separate from the legacy monolith.\n"
                "2. Reuse layered packages first: dexbot_toolbox, dexbot_middle_layer, dexbot_high_layer.\n"
                "3. Split code by responsibility: app, pages, services, config.\n"
                "4. Add dedicated pages per task instead of one giant class.\n"
                "5. Keep direct SDK usage isolated behind adapters when unavoidable.\n"
            ),
        )
        plan.configure(state="disabled")

        self.columnconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)
