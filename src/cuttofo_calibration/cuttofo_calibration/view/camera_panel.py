import tkinter as tk
from tkinter import ttk

import cv2
import numpy as np
from PIL import Image, ImageTk


class CameraPanel(ttk.Frame):
    def __init__(self, parent, camera_stream, aruco_monitor):
        super().__init__(parent)
        self._camera = camera_stream
        self._aruco = aruco_monitor

        self._mode = tk.StringVar(value="overlay")

        topbar = ttk.Frame(self)
        ttk.Radiobutton(topbar, text="原始", variable=self._mode, value="raw").pack(side=tk.LEFT, padx=2)
        ttk.Radiobutton(topbar, text="ArUco叠加", variable=self._mode, value="overlay").pack(side=tk.LEFT, padx=2)
        ttk.Radiobutton(topbar, text="调试", variable=self._mode, value="debug").pack(side=tk.LEFT, padx=2)

        self._fps_label = ttk.Label(topbar, text="FPS: --")
        self._fps_label.pack(side=tk.RIGHT, padx=5)
        topbar.pack(fill=tk.X)

        self._canvas = tk.Canvas(self, bg="black", highlightthickness=0)
        self._canvas.pack(fill=tk.BOTH, expand=True)
        self._photo = None

    def refresh(self):
        frame = self._camera.get_latest_frame()
        if frame is None:
            return

        if self._mode.get() == "debug":
            dbg = self._aruco.get_latest_debug_image()
            if dbg is not None:
                frame = dbg.copy()
        elif self._mode.get() == "overlay":
            frame = self._draw_hud(frame.copy())

        display = self._resize(frame)
        img = Image.fromarray(cv2.cvtColor(display, cv2.COLOR_BGR2RGB))
        self._photo = ImageTk.PhotoImage(img)
        cw = self._canvas.winfo_width()
        ch = self._canvas.winfo_height()
        self._canvas.delete("all")
        self._canvas.create_image(cw // 2, ch // 2, image=self._photo)

        self._fps_label.configure(text=f"FPS: {self._camera.fps:.0f}")

    def _draw_hud(self, frame: np.ndarray) -> np.ndarray:
        pose = self._aruco.get_latest_pose()
        if pose is None:
            return frame
        h = frame.shape[0]
        lines = [
            f"Aruco X:{pose.pose.position.x:.4f} Y:{pose.pose.position.y:.4f} Z:{pose.pose.position.z:.4f}",
            f"stable: {'YES' if self._aruco.is_stable else 'NO'}",
        ]
        for i, line in enumerate(lines):
            cv2.putText(frame, line, (10, h - 30 + i * 20),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
        return frame

    def _resize(self, frame: np.ndarray) -> np.ndarray:
        cw = self._canvas.winfo_width() or 640
        ch = self._canvas.winfo_height() or 480
        if cw < 10 or ch < 10:
            return frame
        fh, fw = frame.shape[:2]
        scale = min(cw / fw, ch / fh)
        return cv2.resize(frame, (int(fw * scale), int(fh * scale)))