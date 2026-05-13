import threading
import time
import tkinter as tk
from tkinter import ttk

import cv2
import numpy as np
from PIL import Image, ImageTk
from scipy.spatial.transform import Rotation


class CameraPanel(ttk.Frame):
    def __init__(self, parent, camera_stream, aruco_monitor):
        super().__init__(parent)
        self._camera = camera_stream
        self._aruco = aruco_monitor

        self._mode = tk.StringVar(value="overlay")
        self._show_axes = tk.BooleanVar(value=True)

        # Worker-safe caches (written by main thread, read by worker)
        self._current_mode = "overlay"
        self._current_show_axes = True
        self._canvas_width = 640
        self._canvas_height = 480
        self._K = None
        self._axis_length = 0.03

        def _on_mode_changed(*_):
            self._current_mode = self._mode.get()
        def _on_axes_changed(*_):
            self._current_show_axes = bool(self._show_axes.get())

        self._mode.trace_add("write", _on_mode_changed)
        self._show_axes.trace_add("write", _on_axes_changed)

        topbar = ttk.Frame(self)
        ttk.Radiobutton(topbar, text="原始", variable=self._mode, value="raw").pack(side=tk.LEFT, padx=2)
        ttk.Radiobutton(topbar, text="ArUco叠加", variable=self._mode, value="overlay").pack(side=tk.LEFT, padx=2)
        ttk.Radiobutton(topbar, text="调试", variable=self._mode, value="debug").pack(side=tk.LEFT, padx=2)

        ttk.Checkbutton(topbar, text="坐标系", variable=self._show_axes).pack(side=tk.LEFT, padx=10)

        self._fps_label = ttk.Label(topbar, text="FPS: --")
        self._fps_label.pack(side=tk.RIGHT, padx=5)
        topbar.pack(fill=tk.X)

        self._canvas = tk.Canvas(self, bg="black", highlightthickness=0)
        self._canvas.pack(fill=tk.BOTH, expand=True)
        self._photo = None

        self._processed_frame: np.ndarray | None = None
        self._frame_lock = threading.Lock()

        self._running = True
        self._worker = threading.Thread(target=self._worker_loop, daemon=True)
        self._worker.start()
        self._canvas_image_id = None
        self._last_canvas_size: tuple[int, int] = (0, 0)

    def set_camera_intrinsics(self, K: np.ndarray):
        self._K = np.asarray(K, dtype=float).reshape(3, 3)

    def _worker_loop(self):
        while self._running:
            raw = self._camera.get_latest_frame()
            if raw is None:
                time.sleep(0.01)
                continue
            processed = self._process_frame(raw.copy())
            with self._frame_lock:
                self._processed_frame = processed

    def _process_frame(self, frame: np.ndarray) -> np.ndarray:
        mode = self._current_mode
        show_axes = self._current_show_axes

        if mode == "debug":
            dbg = self._aruco.get_latest_debug_image()
            if dbg is not None:
                frame = dbg.copy()
        elif mode == "overlay":
            frame = self._draw_hud(frame)

        if show_axes and self._K is not None:
            pose = self._aruco.get_latest_pose()
            if pose is not None:
                self._draw_axes(frame, pose)
            else:
                self._draw_missing_aruco(frame)

        frame = self._resize(frame)
        return cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    def refresh(self):
        with self._frame_lock:
            frame = self._processed_frame

        self._canvas_width = self._canvas.winfo_width() or 640
        self._canvas_height = self._canvas.winfo_height() or 480

        if frame is not None:
            img = Image.fromarray(frame)
            self._photo = ImageTk.PhotoImage(img)
            cw = self._canvas_width
            ch = self._canvas_height
            current_size = (cw, ch)
            needs_recreate = (
                self._canvas_image_id is None
                or current_size != self._last_canvas_size
            )
            if needs_recreate:
                if self._canvas_image_id is not None:
                    self._canvas.delete(self._canvas_image_id)
                self._canvas_image_id = self._canvas.create_image(
                    cw // 2, ch // 2, image=self._photo
                )
                self._last_canvas_size = current_size
            else:
                self._canvas.itemconfig(self._canvas_image_id, image=self._photo)

        self._fps_label.configure(text=f"FPS: {self._camera.fps:.0f}")

    def _draw_hud(self, frame: np.ndarray) -> np.ndarray:
        pose = self._aruco.get_latest_pose()
        if pose is None:
            self._draw_missing_aruco(frame)
            return frame
        h = frame.shape[0]
        age = self._aruco.pose_age_sec
        lines = [
            f"Aruco X:{pose.pose.position.x:.4f} Y:{pose.pose.position.y:.4f} Z:{pose.pose.position.z:.4f}",
            f"stable: {'YES' if self._aruco.is_stable else 'NO'} age:{age:.2f}s",
        ]
        for i, line in enumerate(lines):
            cv2.putText(frame, line, (10, h - 30 + i * 20),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
        return frame

    def _draw_missing_aruco(self, frame: np.ndarray) -> None:
        age = self._aruco.pose_age_sec
        if np.isinf(age):
            text = "NO ARUCO POSE"
        else:
            text = f"ARUCO STALE: {age:.1f}s"
        cv2.putText(
            frame,
            text,
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 0, 255),
            2,
        )

    def _draw_axes(self, frame: np.ndarray, pose):
        t = np.array([
            pose.pose.position.x,
            pose.pose.position.y,
            pose.pose.position.z,
        ])
        q = np.array([
            pose.pose.orientation.x,
            pose.pose.orientation.y,
            pose.pose.orientation.z,
            pose.pose.orientation.w,
        ])
        R_marker_cam = Rotation.from_quat(q).as_matrix()

        L = self._axis_length
        pts_local = np.array([
            [0, 0, 0],
            [L, 0, 0],
            [0, L, 0],
            [0, 0, L],
        ])
        pts_cam = (R_marker_cam @ pts_local.T).T + t
        pts_2d = (self._K @ pts_cam.T).T
        depths = pts_cam[:, 2]

        u = pts_2d[:, 0] / depths
        v = pts_2d[:, 1] / depths
        valid = depths > 0.001

        if not valid.all():
            return

        origin = (int(round(u[0])), int(round(v[0])))
        px = (int(round(u[1])), int(round(v[1])))
        py = (int(round(u[2])), int(round(v[2])))
        pz = (int(round(u[3])), int(round(v[3])))

        cv2.line(frame, origin, px, (0, 0, 255), 2)
        cv2.line(frame, origin, py, (0, 255, 0), 2)
        cv2.line(frame, origin, pz, (255, 0, 0), 2)
        cv2.circle(frame, origin, 3, (0, 255, 255), -1)

        cv2.putText(frame, "X", px, cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1)
        cv2.putText(frame, "Y", py, cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
        cv2.putText(frame, "Z", pz, cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 1)

    def _resize(self, frame: np.ndarray) -> np.ndarray:
        cw = self._canvas_width
        ch = self._canvas_height
        if cw < 10 or ch < 10:
            return frame
        fh, fw = frame.shape[:2]
        scale = min(cw / fw, ch / fh)
        return cv2.resize(frame, (int(fw * scale), int(fh * scale)))
