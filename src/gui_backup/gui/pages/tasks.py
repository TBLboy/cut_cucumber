"""Task-specific workflows: Slice Cycle, etc."""

from __future__ import annotations

import math
import threading
import tkinter as tk
from tkinter import ttk

from config.modes import AppMode
from services.arm.control import ArmControlService
from services.registry import ServiceRegistry


class TasksPage(ttk.Frame):
    def __init__(self, parent: ttk.Notebook, services: ServiceRegistry, mode: AppMode) -> None:
        super().__init__(parent, padding=8)
        self._services = services
        self._arm_service = ArmControlService(services)
        self._busy = False
        self._buttons: list[ttk.Button] = []
        self._slice_thread: threading.Thread | None = None
        self._slice_stop_evt = threading.Event()
        self._arm_motion_lock = threading.Lock()
        self._slice_status_var = tk.StringVar(value="slice: idle")
        self._arm_status_var = tk.StringVar(value="arm: ready")

        self._slice_cycles_var = tk.IntVar(value=70)
        self._slice_cut_drag_x_mm_var = tk.DoubleVar(value=-40.0)
        self._slice_cut_depth_y_mm_var = tk.DoubleVar(value=40.0)
        self._slice_cut_duration_s_var = tk.DoubleVar(value=0.30)
        self._slice_step_z_mm_var = tk.DoubleVar(value=-3.0)
        self._slice_return_duration_s_var = tk.DoubleVar(value=0.30)
        self._slice_step_z_duration_s_var = tk.DoubleVar(value=0.1)
        self._slice_end_hold_s_var = tk.DoubleVar(value=2.0)
        self._slice_total_z_mm_var = tk.StringVar(value="0.0")

        self._build_ui()
        self._sync_total_z()

    def _build_ui(self) -> None:
        self.columnconfigure(0, weight=1)

        canvas = tk.Canvas(self, highlightthickness=0, borderwidth=0)
        scroll = ttk.Scrollbar(self, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=scroll.set)
        canvas.grid(row=0, column=0, sticky="nsew")
        scroll.grid(row=0, column=1, sticky="ns")
        self.rowconfigure(0, weight=1)

        content = ttk.Frame(canvas)
        content_window = canvas.create_window((0, 0), window=content, anchor="nw")

        def _on_configure(event):
            canvas.configure(scrollregion=canvas.bbox("all"))

        def _on_canvas_configure(event):
            canvas.itemconfigure(content_window, width=event.width)

        content.bind("<Configure>", _on_configure)
        canvas.bind("<Configure>", _on_canvas_configure)
        content.columnconfigure(0, weight=1)

        arm_status = ttk.LabelFrame(content, text="Arm", padding=8)
        arm_status.grid(row=0, column=0, sticky="ew", pady=(0, 6))
        ttk.Label(arm_status, textvariable=self._arm_status_var).grid(row=0, column=0, sticky="w")

        slice_fr = ttk.LabelFrame(content, text="Slice Cycle (single RT path, impedance ON)", padding=10)
        slice_fr.grid(row=1, column=0, sticky="ew", pady=(0, 6))
        for c in range(8):
            slice_fr.columnconfigure(c, weight=1 if c in (1, 3, 5, 7) else 0)

        def _update_total_z(*_args):
            try:
                cycles = int(self._slice_cycles_var.get())
                step_mm = float(self._slice_step_z_mm_var.get())
                self._slice_total_z_mm_var.set(f"{cycles * step_mm:.2f}")
            except Exception:
                self._slice_total_z_mm_var.set("--")

        self._slice_cycles_var.trace_add("write", _update_total_z)
        self._slice_step_z_mm_var.trace_add("write", _update_total_z)

        row = 0
        ttk.Label(slice_fr, text="cycles").grid(row=row, column=0, sticky="w")
        ttk.Entry(slice_fr, textvariable=self._slice_cycles_var, width=8).grid(row=row, column=1, sticky="w", padx=(6, 12))
        ttk.Label(slice_fr, text="cut_drag_x_mm").grid(row=row, column=2, sticky="w")
        ttk.Entry(slice_fr, textvariable=self._slice_cut_drag_x_mm_var, width=8).grid(row=row, column=3, sticky="w", padx=(6, 12))
        ttk.Label(slice_fr, text="cut_depth_y_mm").grid(row=row, column=4, sticky="w")
        ttk.Entry(slice_fr, textvariable=self._slice_cut_depth_y_mm_var, width=8).grid(row=row, column=5, sticky="w", padx=(6, 12))
        self._add_button(slice_fr, "Start", self._slice_start).grid(row=row, column=6, sticky="ew")
        self._add_button(slice_fr, "Stop", self._slice_stop).grid(row=row, column=7, sticky="ew", padx=(6, 0))

        row += 1
        ttk.Label(slice_fr, text="cut_duration_s").grid(row=row, column=0, sticky="w", pady=(6, 0))
        ttk.Entry(slice_fr, textvariable=self._slice_cut_duration_s_var, width=8).grid(row=row, column=1, sticky="w", padx=(6, 12), pady=(6, 0))
        ttk.Label(slice_fr, text="return_dur_s").grid(row=row, column=2, sticky="w", pady=(6, 0))
        ttk.Entry(slice_fr, textvariable=self._slice_return_duration_s_var, width=8).grid(row=row, column=3, sticky="w", padx=(6, 12), pady=(6, 0))
        ttk.Label(slice_fr, text="step_z_mm").grid(row=row, column=4, sticky="w", pady=(6, 0))
        ttk.Entry(slice_fr, textvariable=self._slice_step_z_mm_var, width=8).grid(row=row, column=5, sticky="w", padx=(6, 12), pady=(6, 0))
        ttk.Label(slice_fr, text="step_z_dur_s").grid(row=row, column=6, sticky="w", pady=(6, 0))
        ttk.Entry(slice_fr, textvariable=self._slice_step_z_duration_s_var, width=8).grid(row=row, column=7, sticky="w", padx=(6, 0), pady=(6, 0))

        row += 1
        ttk.Label(slice_fr, text="end_hold_s").grid(row=row, column=0, sticky="w", pady=(6, 0))
        ttk.Entry(slice_fr, textvariable=self._slice_end_hold_s_var, width=8).grid(row=row, column=1, sticky="w", padx=(6, 12), pady=(6, 0))
        ttk.Label(slice_fr, text="total_z_mm (=cycles*step_z, derived)").grid(row=row, column=2, columnspan=3, sticky="w", pady=(6, 0))
        ttk.Label(slice_fr, textvariable=self._slice_total_z_mm_var, foreground="gray").grid(row=row, column=5, sticky="w", padx=(6, 12), pady=(6, 0))
        ttk.Label(slice_fr, text="X=drag, Y=depth, Z=step/cycle").grid(row=row, column=6, columnspan=2, sticky="w", pady=(6, 0))

        row += 1
        ttk.Label(slice_fr, textvariable=self._slice_status_var).grid(row=row, column=0, columnspan=8, sticky="w", pady=(8, 0))

        row += 1
        ttk.Label(
            slice_fr,
            text=(
                "Axes: drag=Base.X, depth=Base.Y, step=Base.Z. "
                "Each cycle: anchor_i -> cut_target(X+drag, Y+depth) -> anchor_i. "
                "Between cycles: anchor_i -> anchor_{i+1} along Z. "
                "Impedance always ON with stiffness [3000,3000,3000,300,300,300]. "
                "Confirm axis signs with World Jog buttons before running."
            ),
            font=("Arial", 8),
            foreground="gray",
            wraplength=900,
            justify="left",
        ).grid(row=row, column=0, columnspan=8, sticky="w", pady=(4, 0))

    def _add_button(self, parent, text: str, command) -> ttk.Button:
        btn = ttk.Button(parent, text=text, command=command)
        self._buttons.append(btn)
        return btn

    def _sync_total_z(self) -> None:
        try:
            cycles = int(self._slice_cycles_var.get())
            step_mm = float(self._slice_step_z_mm_var.get())
            self._slice_total_z_mm_var.set(f"{cycles * step_mm:.2f}")
        except Exception:
            self._slice_total_z_mm_var.set("--")

    def _slice_stop(self) -> None:
        self._slice_stop_evt.set()
        try:
            self._arm_service.stop_motion()
            self._slice_status_var.set("slice: stop requested")
        except Exception as e:
            self._slice_status_var.set(f"slice: stop failed ({e})")

    def _slice_start(self) -> None:
        if self._slice_thread is not None and self._slice_thread.is_alive():
            self._slice_status_var.set("slice: already running")
            return

        try:
            cycles = max(1, int(self._slice_cycles_var.get()))
            drag_x_m = float(self._slice_cut_drag_x_mm_var.get()) / 1000.0
            depth_y_m = float(self._slice_cut_depth_y_mm_var.get()) / 1000.0
            step_z_m = float(self._slice_step_z_mm_var.get()) / 1000.0
            cut_duration_s = max(0.05, float(self._slice_cut_duration_s_var.get()))
        except Exception as e:
            self._slice_status_var.set(f"slice: bad args ({e})")
            return

        cut_seg_len = math.sqrt(drag_x_m**2 + depth_y_m**2)
        if cut_seg_len < 1e-6:
            self._slice_status_var.set("slice: drag_x and depth_y cannot both be 0")
            return

        return_duration_s = max(0.05, float(self._slice_return_duration_s_var.get()))
        step_seg_s = max(0.05, float(self._slice_step_z_duration_s_var.get()))
        end_hold_s = max(0.0, float(self._slice_end_hold_s_var.get()))

        self._slice_stop_evt.clear()

        def worker() -> None:
            try:
                with self._arm_motion_lock:
                    bridge = self._services.get_ros_bridge()
                    if not bridge.wait_clients([bridge.cli_rt_path, bridge.cli_state], timeout_s=5.0):
                        raise RuntimeError("RT path or get_state service not reachable")

                    pose6 = bridge.get_latest_cart_pose6(max_age_s=1.2)
                    if pose6 is not None and len(pose6) == 6:
                        anchor0 = [float(v) for v in pose6]
                    else:
                        resp = bridge.call(bridge.cli_state, bridge.GetRobotState.Request(), timeout_s=3.0)
                        if not getattr(resp, "success", False):
                            raise RuntimeError("get_state failed")
                        from services.arm.control import pose_msg_to_dict, pose_dict_to_pose6
                        anchor0 = pose_dict_to_pose6(pose_msg_to_dict(resp.cartesian_pose))

                    waypoints: list[list[float]] = []
                    total_path_len = 0.0
                    for ci in range(cycles):
                        anchor_i = list(anchor0)
                        anchor_i[2] += step_z_m * ci
                        cut_target = list(anchor_i)
                        cut_target[0] += drag_x_m
                        cut_target[1] += depth_y_m
                        waypoints.append(cut_target)
                        waypoints.append(anchor_i)
                        total_path_len += 2.0 * cut_seg_len
                        if (ci + 1) < cycles:
                            next_anchor = list(anchor0)
                            next_anchor[2] += step_z_m * (ci + 1)
                            waypoints.append(next_anchor)
                            total_path_len += abs(step_z_m)

                    T_total = cut_duration_s * total_path_len / cut_seg_len
                    T_total = max(0.5, min(T_total, 600.0))
                    expected_min = cycles * (cut_duration_s + return_duration_s) + max(0, cycles - 1) * step_seg_s
                    T_total = max(T_total, expected_min)

                    stiffness = [3000.0, 3000.0, 3000.0, 300.0, 300.0, 300.0]

                    self.after(0, lambda: self._slice_status_var.set(
                        f"slice: running cycles={cycles} T={T_total:.1f}s drag_X={drag_x_m*1000:+.0f}mm depth_Y={depth_y_m*1000:+.0f}mm step_Z={step_z_m*1000:+.1f}mm/cyc"
                    ))
                    self.after(0, lambda: self._arm_status_var.set("arm: slice running (single RT path) ..."))

                    if self._slice_stop_evt.is_set():
                        self.after(0, lambda: self._slice_status_var.set("slice: stopped"))
                        self.after(0, lambda: self._arm_status_var.set("arm: slice stopped"))
                        return

                    resp = self._arm_service.servo_move_path(
                        waypoints,
                        T_total,
                        __import__("services.arm.control", fromlist=["ServoConfig"]).ServoConfig(
                            speed_scale=1.0,
                            max_linear_velocity=0.0,
                            max_angular_velocity=0.0,
                            max_acceleration=0.0,
                            use_impedance=True,
                            stiffness=list(stiffness),
                        ),
                    )

                    if self._slice_stop_evt.is_set():
                        self.after(0, lambda: self._slice_status_var.set("slice: stopped"))
                        self.after(0, lambda: self._arm_status_var.set("arm: slice stopped"))
                    else:
                        steps = resp.get("executed_steps", 0)
                        elapsed = resp.get("elapsed_s", 0.0)
                        self.after(0, lambda: self._slice_status_var.set(f"slice: done steps={steps} elapsed={elapsed:.2f}s"))
                        self.after(0, lambda: self._arm_status_var.set("arm: slice done"))
            except Exception as e:
                import traceback
                traceback.print_exc()
                self.after(0, lambda err=str(e): self._slice_status_var.set(f"slice: failed ({err})"))
                self.after(0, lambda err=str(e): self._arm_status_var.set(f"arm: slice failed ({err})"))

        self._slice_status_var.set("slice: starting ...")
        self._slice_thread = threading.Thread(target=worker, daemon=True)
        self._slice_thread.start()