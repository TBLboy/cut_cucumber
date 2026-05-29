import tkinter as tk
from tkinter import ttk


class MetricsBar(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self._status_text = tk.StringVar(value="就绪")

        self._left = ttk.Label(self, textvariable=self._status_text, foreground="gray")
        self._left.pack(side=tk.LEFT, padx=5)

        sep = ttk.Separator(self, orient=tk.VERTICAL)
        sep.pack(side=tk.LEFT, fill=tk.Y, padx=5)

        self._pos_rmse = tk.StringVar(value="-- mm")
        self._rot_rmse = tk.StringVar(value="-- °")
        ttk.Label(self, text="位置 RMSE:").pack(side=tk.LEFT, padx=(5, 2))
        ttk.Label(self, textvariable=self._pos_rmse, foreground="blue").pack(side=tk.LEFT)
        ttk.Label(self, text="旋转 RMSE:").pack(side=tk.LEFT, padx=(10, 2))
        ttk.Label(self, textvariable=self._rot_rmse, foreground="blue").pack(side=tk.LEFT)

        self._sample_count = tk.StringVar(value="样本: 0")
        ttk.Label(self, textvariable=self._sample_count).pack(side=tk.RIGHT, padx=5)

    def set_rmse(self, pos_mm: float, rot_deg: float):
        self._pos_rmse.set(f"{pos_mm:.1f} mm")
        self._rot_rmse.set(f"{rot_deg:.2f}°")

    def set_status(self, text: str, color: str = "gray"):
        self._status_text.set(text)
        self._left.configure(foreground=color)

    def set_sample_count(self, n: int):
        self._sample_count.set(f"样本: {n}")