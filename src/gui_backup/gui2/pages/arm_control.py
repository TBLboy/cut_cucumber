"""ROS-backed arm control page."""

from __future__ import annotations

import threading
import tkinter as tk
from tkinter import ttk

from config.modes import XCORE_MODE, AppMode
from services.registry import ServiceRegistry
from services.arm.control import ArmControlService, ArmStateSnapshot, WorldJogConfig


class ArmControlPage(ttk.Frame):
    def __init__(self, parent: ttk.Notebook, services: ServiceRegistry, mode: AppMode) -> None:
        super().__init__(parent, padding=12)
        self._services = services
        self._arm_service = ArmControlService(services)
        self._mode = mode
        self._busy = False
        self._status_var = tk.StringVar(value="Ready. Use Refresh to query /robot/get_state.")
        self._service_var = tk.StringVar(value="Service: unchecked")
        self._joint_var = tk.StringVar(value="Joint positions: unavailable")
        self._pose_var = tk.StringVar(value="Cartesian pose: unavailable")
        self._world_status_var = tk.StringVar(value="World jog: ready")
        self._step_mm_var = tk.DoubleVar(value=2.0)
        self._speed_scale_var = tk.DoubleVar(value=0.35)
        self._max_linear_velocity_var = tk.DoubleVar(value=0.06)
        self._max_angular_velocity_var = tk.DoubleVar(value=0.30)
        self._use_impedance_var = tk.BooleanVar(value=False)
        self._buttons: list[ttk.Button] = []
        self._build_ui()

    def _build_ui(self) -> None:
        header = ttk.LabelFrame(self, text="ROS Arm Control", padding=10)
        header.grid(row=0, column=0, sticky="ew")
        header.columnconfigure(1, weight=1)
        ttk.Label(header, text=f"Mode: {self._mode.title}").grid(row=0, column=0, sticky="w")
        ttk.Label(
            header,
            text=(
                "This page intentionally reuses the existing /robot/* service bridge from "
                "dexbot_toolbox instead of introducing new direct SDK calls."
            ),
            wraplength=780,
            justify=tk.LEFT,
        ).grid(row=1, column=0, columnspan=2, sticky="w", pady=(6, 0))

        actions = ttk.LabelFrame(self, text="Actions", padding=10)
        actions.grid(row=1, column=0, sticky="ew", pady=(10, 0))
        actions.columnconfigure(4, weight=1)
        self._add_button(actions, "Refresh", self._refresh_state).grid(row=0, column=0, padx=(0, 6), sticky="w")
        self._add_button(actions, "Enable", lambda: self._toggle_enable(True)).grid(row=0, column=1, padx=6, sticky="w")
        self._add_button(actions, "Disable", lambda: self._toggle_enable(False)).grid(row=0, column=2, padx=6, sticky="w")
        self._add_button(actions, "Clear Errors", self._clear_errors).grid(row=0, column=3, padx=6, sticky="w")
        self._add_button(actions, "E-Stop", lambda: self._toggle_estop(True)).grid(row=0, column=4, padx=6, sticky="w")
        self._add_button(actions, "Recover", lambda: self._toggle_estop(False)).grid(row=0, column=5, padx=(6, 0), sticky="w")

        status = ttk.LabelFrame(self, text="State", padding=10)
        status.grid(row=2, column=0, sticky="nsew", pady=(10, 0))
        status.columnconfigure(0, weight=1)
        ttk.Label(status, textvariable=self._service_var, justify=tk.LEFT).grid(row=0, column=0, sticky="w")
        ttk.Label(status, textvariable=self._joint_var, justify=tk.LEFT).grid(row=1, column=0, sticky="w", pady=(8, 0))
        ttk.Label(status, textvariable=self._pose_var, justify=tk.LEFT, wraplength=900).grid(
            row=2,
            column=0,
            sticky="w",
            pady=(8, 0),
        )
        ttk.Label(status, textvariable=self._status_var, justify=tk.LEFT, wraplength=900).grid(
            row=3,
            column=0,
            sticky="w",
            pady=(12, 0),
        )

        world = ttk.LabelFrame(self, text="World Jog", padding=10)
        world.grid(row=3, column=0, sticky="ew", pady=(10, 0))
        for index in range(8):
            world.columnconfigure(index, weight=0)
        world.columnconfigure(8, weight=1)

        ttk.Label(world, text="Step (mm)").grid(row=0, column=0, sticky="w")
        ttk.Entry(world, textvariable=self._step_mm_var, width=8).grid(row=0, column=1, padx=(6, 10), sticky="w")
        ttk.Label(world, text="Speed scale").grid(row=0, column=2, sticky="w")
        ttk.Entry(world, textvariable=self._speed_scale_var, width=8).grid(row=0, column=3, padx=(6, 10), sticky="w")
        ttk.Label(world, text="Max lin vel").grid(row=0, column=4, sticky="w")
        ttk.Entry(world, textvariable=self._max_linear_velocity_var, width=8).grid(row=0, column=5, padx=(6, 10), sticky="w")
        ttk.Label(world, text="Max ang vel").grid(row=0, column=6, sticky="w")
        ttk.Entry(world, textvariable=self._max_angular_velocity_var, width=8).grid(row=0, column=7, padx=(6, 0), sticky="w")

        ttk.Checkbutton(world, text="Use impedance", variable=self._use_impedance_var).grid(
            row=1,
            column=0,
            columnspan=2,
            sticky="w",
            pady=(10, 0),
        )

        jog_row = ttk.Frame(world)
        jog_row.grid(row=2, column=0, columnspan=9, sticky="w", pady=(10, 0))
        self._add_button(jog_row, "X-", lambda: self._world_jog("x", -1)).pack(side=tk.LEFT)
        self._add_button(jog_row, "X+", lambda: self._world_jog("x", 1)).pack(side=tk.LEFT, padx=(6, 12))
        self._add_button(jog_row, "Y-", lambda: self._world_jog("y", -1)).pack(side=tk.LEFT)
        self._add_button(jog_row, "Y+", lambda: self._world_jog("y", 1)).pack(side=tk.LEFT, padx=(6, 12))
        self._add_button(jog_row, "Z-", lambda: self._world_jog("z", -1)).pack(side=tk.LEFT)
        self._add_button(jog_row, "Z+", lambda: self._world_jog("z", 1)).pack(side=tk.LEFT, padx=(6, 0))

        ttk.Label(world, textvariable=self._world_status_var, justify=tk.LEFT, wraplength=900).grid(
            row=3,
            column=0,
            columnspan=9,
            sticky="w",
            pady=(10, 0),
        )

        self.columnconfigure(0, weight=1)
        self.rowconfigure(2, weight=1)

        if self._mode.key != XCORE_MODE.key:
            self._status_var.set(
                "Lbot mode keeps this page visible for shell consistency, but the current implementation targets the existing ROS xCore control path."
            )

    def _add_button(self, parent: ttk.LabelFrame, text: str, command) -> ttk.Button:
        button = ttk.Button(parent, text=text, command=command)
        self._buttons.append(button)
        return button

    def _set_busy(self, busy: bool, status: str) -> None:
        self._busy = busy
        for button in self._buttons:
            button.configure(state="disabled" if busy else "normal")
        self._status_var.set(status)

    def _run_async(self, start_status: str, worker, on_success) -> None:
        if self._busy:
            self._status_var.set("Busy. Wait for the current action to finish.")
            return

        self._set_busy(True, start_status)

        def _target() -> None:
            try:
                result = worker()
            except Exception as exc:
                self.after(0, lambda err=str(exc): self._set_busy(False, f"Failed: {err}"))
                return
            self.after(0, lambda: self._finish_success(on_success, result))

        threading.Thread(target=_target, daemon=True).start()

    def _finish_success(self, on_success, result) -> None:
        on_success(result)
        self._set_busy(False, self._status_var.get())

    def _refresh_state(self) -> None:
        def on_success(result: ArmStateSnapshot) -> None:
            self._service_var.set(
                "Service: /robot/get_state reachable"
                + f", message={result.service_message}"
            )
            if result.joints_rad:
                self._joint_var.set(
                    "Joint positions (rad): " + ", ".join(f"{value:.4f}" for value in result.joints_rad)
                )
            else:
                self._joint_var.set("Joint positions: unavailable from response")
            if result.pose6:
                self._pose_var.set(
                    "Cartesian pose topic cache (x,y,z,rx,ry,rz): "
                    + ", ".join(f"{value:.4f}" for value in result.pose6)
                )
            else:
                self._pose_var.set("Cartesian pose: no fresh /robot/cartesian_pose cache yet")
            self._status_var.set("Refresh complete.")

        self._run_async("Refreshing state ...", self._arm_service.refresh_state, on_success)

    def _toggle_enable(self, enable: bool) -> None:
        action = "Enable" if enable else "Disable"

        def on_success(message: str) -> None:
            self._service_var.set(f"Service: /robot/enable_arm succeeded, message={message}")
            self._status_var.set(f"{action} complete.")

        self._run_async(
            f"{action} arm ...",
            lambda: self._arm_service.set_enabled(enable),
            on_success,
        )

    def _toggle_estop(self, enable: bool) -> None:
        action = "E-Stop" if enable else "Recover"

        def on_success(message: str) -> None:
            self._service_var.set(f"Service: /robot/emergency_stop succeeded, message={message}")
            self._status_var.set(f"{action} complete.")

        self._run_async(
            f"{action} ...",
            lambda: self._arm_service.set_estop(enable),
            on_success,
        )

    def _clear_errors(self) -> None:
        def on_success(message: str) -> None:
            self._service_var.set(f"Service: /robot/clear_errors succeeded, message={message}")
            self._status_var.set("Clear errors complete.")

        self._run_async("Clearing errors ...", self._arm_service.clear_errors, on_success)

    def _world_jog_config(self) -> WorldJogConfig:
        return WorldJogConfig(
            step_mm=max(0.1, float(self._step_mm_var.get())),
            speed_scale=max(0.05, min(3.0, float(self._speed_scale_var.get()))),
            max_linear_velocity=max(0.0, float(self._max_linear_velocity_var.get())),
            max_angular_velocity=max(0.0, float(self._max_angular_velocity_var.get())),
            use_impedance=bool(self._use_impedance_var.get()),
        )

    def _world_jog(self, axis: str, direction: int) -> None:
        axis_name = str(axis).lower()
        sign_text = "+" if int(direction) >= 0 else "-"

        def on_success(position_xyz: list[float]) -> None:
            self._world_status_var.set(
                f"World jog: {axis_name}{sign_text} ok -> ({position_xyz[0]:.4f}, {position_xyz[1]:.4f}, {position_xyz[2]:.4f})"
            )
            self._status_var.set("World jog complete.")

        self._world_status_var.set(
            f"World jog: moving {axis_name}{sign_text} (impedance={'on' if self._use_impedance_var.get() else 'off'}) ..."
        )
        self._run_async(
            f"World jog {axis_name}{sign_text} ...",
            lambda: self._arm_service.world_jog(axis_name, direction, self._world_jog_config()),
            on_success,
        )
