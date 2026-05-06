"""Legacy boundary page."""

from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk


class LegacyPage(ttk.Frame):
    def __init__(self, parent: ttk.Notebook) -> None:
        super().__init__(parent, padding=12)
        self._build_ui()

    def _build_ui(self) -> None:
        ttk.Label(
            self,
            text="Legacy GUI migration stays incremental to avoid carrying monolithic coupling into the new structure.",
            wraplength=820,
            justify=tk.LEFT,
        ).grid(row=0, column=0, sticky="w")
        ttk.Button(self, text="Why keep the boundary?", command=self._show_reason).grid(
            row=1,
            column=0,
            sticky="w",
            pady=(10, 0),
        )
        self.columnconfigure(0, weight=1)

    def _show_reason(self) -> None:
        messagebox.showinfo(
            title="Migration boundary",
            message=(
                "The existing arm_hand_gui.py is still monolithic. "
                "Embedding it now would freeze the new architecture around the old coupling."
            ),
        )
