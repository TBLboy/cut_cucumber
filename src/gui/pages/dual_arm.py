"""Dual-arm collaboration page with left/right side panels."""

from __future__ import annotations

import sys
import threading
import tkinter as tk
from pathlib import Path
from tkinter import ttk

from config.modes import AppMode
from services.arm.control import (
    ArmControlService,
    ArmStateSnapshot,
    _parse_seq,
    load_arm_bank,
    make_arm_bank_record,
    next_arm_id,
    pose_dict_to_pose6,
    save_arm_bank,
)
from services.hand.control import HandConfig, HandControlService, HandModel, clamp
from services.logger import tkinter_logger
from services.registry import ServiceRegistry


class ArmSidePanel(ttk.LabelFrame):
    """Reusable side panel controlling one arm + one hand."""

    def __init__(
        self,
        parent: ttk.Frame,
        services: ServiceRegistry,
        side: str,
        arm_ip: str,
        can_iface: str,
        model_var: tk.StringVar,
        hand_model: str,
        pose_dir_override: Path | None = None,
    ) -> None:
        label = f"{side.capitalize()} Side"
        super().__init__(parent, text=label, padding=8)
        self._services = services
        self._side = side
        self._arm_ip = arm_ip
        self._can_iface = can_iface
        self._hand_model_var = model_var
        self._pose_dir_override = pose_dir_override

        self._arm_service = ArmControlService(services, side=side)
        self._hand_service = HandControlService(services.paths.ws_root)
        self._log = tkinter_logger()
        self._busy = False
        self._buttons: list[ttk.Button] = []
        self._safe_buttons: list[ttk.Button] = []

        self._arm_status_var = tk.StringVar(value="arm: ready")
        self._service_var = tk.StringVar(value="service: idle")
        self._drag_status_var = tk.StringVar(value="drag: idle")
        self._hand_status_var = tk.StringVar(value="hand: disconnected")
        self.joint_summary_var = tk.StringVar(value="joints: -")

        self._joint_vars: list[tk.DoubleVar] = []
        self._joint_reading_vars: list[tk.StringVar] = []
        self._slider_vars: dict[str, tk.DoubleVar] = {}
        self._pose_list: tk.Listbox | None = None
        self._arm_ids_list: tk.Listbox | None = None
        self._sliders_frame: ttk.LabelFrame | None = None

        self._nudge_step_var = tk.DoubleVar(value=1.0)
        self._timeout_ms_var = tk.DoubleVar(value=1500.0)
        self._settle_ms_var = tk.DoubleVar(value=120.0)
        self._torque_limit_var = tk.DoubleVar(value=5.0)
        self._send_torque_before_apply_var = tk.BooleanVar(value=True)
        self._note_var = tk.StringVar(value="")
        self._arm_selected_id_var = tk.StringVar(value="")
        self._arm_seq_var = tk.StringVar(value="")
        self._arm_speed_var = tk.DoubleVar(value=0.4)

        self._robot_ip_var = tk.StringVar(value=arm_ip)
        self._robot_class_var = tk.StringVar(value="xMateErProRobot")

        self._xcore_robot = None
        self._xcore_mod = None
        self._poll_count = 0

        self.columnconfigure(0, weight=1)
        self._build_ui()
        self._rebuild_hand_sliders()
        self._refresh_pose_list()
        self._refresh_arm_ids()
        self._poll_joints()

    # ── UI Build ──────────────────────────────────────────────

    def _build_ui(self) -> None:
        self.rowconfigure(4, weight=1)

        joints_fr = ttk.LabelFrame(self, text="Joints", padding=6)
        joints_fr.grid(row=0, column=0, sticky="ew")
        self._joint_vars = [tk.DoubleVar(value=0.0) for _ in range(7)]
        self._joint_reading_vars = [tk.StringVar(value="-") for _ in range(7)]
        for idx in range(7):
            joints_fr.columnconfigure(idx, weight=1)
            ttk.Label(joints_fr, text=f"J{idx + 1}").grid(row=0, column=idx, sticky="w")
            ttk.Entry(joints_fr, textvariable=self._joint_vars[idx], width=7).grid(row=1, column=idx, sticky="ew", padx=(0, 3))
            ttk.Label(joints_fr, textvariable=self._joint_reading_vars[idx], foreground="darkblue").grid(row=2, column=idx, sticky="w")
        btn_row = ttk.Frame(joints_fr)
        btn_row.grid(row=3, column=0, columnspan=7, sticky="ew", pady=(4, 0))
        self._add_button(btn_row, "Apply Joints", self._apply_joints).pack(side=tk.LEFT)
        self._add_button(btn_row, "Fill From Live", self._fill_joints_from_reading).pack(side=tk.LEFT, padx=(4, 0))
        self._add_button(btn_row, "Drag ON", self._drag_enable).pack(side=tk.LEFT, padx=(8, 0))
        self._add_button(btn_row, "Drag OFF", self._drag_disable).pack(side=tk.LEFT, padx=(4, 0))
        ttk.Label(btn_row, textvariable=self._drag_status_var, foreground="gray").pack(side=tk.LEFT, padx=(6, 0))

        preset = ttk.LabelFrame(self, text="Arm Presets", padding=6)
        preset.grid(row=1, column=0, sticky="ew", pady=(4, 0))
        preset.columnconfigure(0, weight=1)
        top = ttk.Frame(preset)
        top.grid(row=0, column=0, sticky="ew")
        ttk.Label(top, text="id").pack(side=tk.LEFT)
        ttk.Entry(top, textvariable=self._arm_selected_id_var, width=8).pack(side=tk.LEFT, padx=(4, 6))
        ttk.Label(top, text="speed").pack(side=tk.LEFT)
        ttk.Entry(top, textvariable=self._arm_speed_var, width=6).pack(side=tk.LEFT, padx=(4, 6))
        ttk.Label(top, text="seq").pack(side=tk.LEFT)
        ttk.Entry(top, textvariable=self._arm_seq_var, width=10).pack(side=tk.LEFT, padx=(4, 0))
        list_wrap = ttk.Frame(preset)
        list_wrap.grid(row=1, column=0, sticky="nsew", pady=(4, 0))
        list_wrap.columnconfigure(0, weight=1)
        self._arm_ids_list = tk.Listbox(list_wrap, height=5)
        self._arm_ids_list.grid(row=0, column=0, sticky="nsew")
        self._arm_ids_list.bind("<<ListboxSelect>>", lambda _e: self._on_arm_select())
        self._arm_ids_list.bind("<Double-Button-1>", lambda _e: self._arm_execute())
        scroll = ttk.Scrollbar(list_wrap, orient="vertical", command=self._arm_ids_list.yview)
        scroll.grid(row=0, column=1, sticky="ns")
        self._arm_ids_list.configure(yscrollcommand=scroll.set)
        btns = ttk.Frame(preset)
        btns.grid(row=2, column=0, sticky="ew", pady=(4, 0))
        for idx, (lbl, cmd) in enumerate((
            ("Record", self._arm_record),
            ("Move-To", self._arm_execute),
            ("Run", self._arm_run),
            ("Delete", self._arm_delete),
            ("Save JSON", self._arm_save_json),
            ("Load JSON", self._arm_load_json),
            ("Refresh", self._refresh_arm_ids),
        )):
            self._add_button(btns, lbl, cmd).grid(row=0, column=idx, sticky="ew", padx=(0 if idx == 0 else 2, 0))

        hand = ttk.LabelFrame(self, text="Hand", padding=4)
        hand.grid(row=2, column=0, sticky="ew", pady=(4, 0))
        for idx in range(4):
            hand.columnconfigure(idx, weight=1)
        self._add_button(hand, "Connect", self._hand_connect).grid(row=0, column=0, sticky="ew")
        self._add_button(hand, "Disconnect", self._hand_disconnect).grid(row=0, column=1, sticky="ew", padx=(4, 0))
        self._add_button(hand, "Open", self._hand_open).grid(row=0, column=2, sticky="ew", padx=(4, 0))
        self._add_button(hand, "Close", self._hand_close).grid(row=0, column=3, sticky="ew", padx=(4, 0))
        op_row = ttk.Frame(hand)
        op_row.grid(row=1, column=0, columnspan=4, sticky="ew", pady=(2, 0))
        self._add_button(op_row, "Apply", self._hand_apply).pack(side=tk.LEFT)
        self._add_button(op_row, "Read", self._hand_readback).pack(side=tk.LEFT, padx=(4, 0))
        ttk.Checkbutton(op_row, text="Send torque first", variable=self._send_torque_before_apply_var).pack(side=tk.LEFT, padx=(10, 0))
        param_row = ttk.Frame(hand)
        param_row.grid(row=2, column=0, columnspan=4, sticky="ew", pady=(2, 0))
        ttk.Label(param_row, text="torque").pack(side=tk.LEFT)
        ttk.Entry(param_row, textvariable=self._torque_limit_var, width=5).pack(side=tk.LEFT, padx=(2, 8))
        ttk.Label(param_row, text="timeout").pack(side=tk.LEFT)
        ttk.Entry(param_row, textvariable=self._timeout_ms_var, width=5).pack(side=tk.LEFT, padx=(2, 8))
        ttk.Label(param_row, text="settle").pack(side=tk.LEFT)
        ttk.Entry(param_row, textvariable=self._settle_ms_var, width=5).pack(side=tk.LEFT, padx=(2, 8))
        ttk.Label(param_row, text="nudge").pack(side=tk.LEFT)
        ttk.Entry(param_row, textvariable=self._nudge_step_var, width=5).pack(side=tk.LEFT, padx=(2, 0))

        sliders_wrap = ttk.LabelFrame(self, text="Hand Angles", padding=6)
        sliders_wrap.grid(row=3, column=0, sticky="ew", pady=(4, 0))
        self._sliders_frame = sliders_wrap

        poses = ttk.LabelFrame(self, text="Hand Poses", padding=6)
        poses.grid(row=4, column=0, sticky="nsew", pady=(4, 0))
        poses.columnconfigure(1, weight=1)
        poses.rowconfigure(1, weight=1)
        ttk.Label(poses, text="note").grid(row=0, column=0, sticky="w")
        ttk.Entry(poses, textvariable=self._note_var).grid(row=0, column=1, sticky="ew", padx=(4, 4))
        self._add_button(poses, "Save", self._hand_save_pose).grid(row=0, column=2, sticky="e")
        self._add_button(poses, "Refresh", self._refresh_pose_list).grid(row=0, column=3, sticky="e", padx=(4, 0))
        self._pose_list = tk.Listbox(poses, height=5)
        self._pose_list.grid(row=1, column=0, columnspan=4, sticky="nsew", pady=(4, 4))
        self._pose_list.bind("<Double-Button-1>", lambda _e: self._hand_load_and_apply())
        row1 = ttk.Frame(poses)
        row1.grid(row=2, column=0, columnspan=4, sticky="ew")
        self._add_button(row1, "Load", self._hand_load_pose).pack(side=tk.LEFT)
        self._add_button(row1, "Load+Apply", self._hand_load_and_apply).pack(side=tk.LEFT, padx=(4, 0))
        self._add_button(row1, "Delete", self._hand_delete_pose).pack(side=tk.LEFT, padx=(4, 0))

    # ── Async dispatch ────────────────────────────────────────

    def _add_button(self, parent, text: str, command, *, safe: bool = False) -> ttk.Button:
        button = ttk.Button(parent, text=text, command=command)
        if safe:
            self._safe_buttons.append(button)
        else:
            self._buttons.append(button)
        return button

    def _run_async(self, start_status: str, worker, on_success, *, status_target: str = "service") -> None:
        if self._busy:
            self._set_status(status_target, f"{status_target}: busy")
            return
        self._busy = True
        for button in self._buttons:
            button.configure(state="disabled")
        self._set_status(status_target, start_status)

        def _target() -> None:
            try:
                result = worker()
            except Exception as exc:
                self.after(0, lambda err=str(exc): self._finish_error(status_target, err))
                return
            self.after(0, lambda: self._finish_success(status_target, result, on_success))

        threading.Thread(target=_target, daemon=True).start()

    def _set_status(self, status_target: str, message: str) -> None:
        if status_target == "hand":
            self._hand_status_var.set(message)
        elif status_target == "drag":
            self._drag_status_var.set(message)
        else:
            self._service_var.set(message)

    def _finish_error(self, status_target: str, error: str) -> None:
        for button in self._buttons:
            button.configure(state="normal")
        self._busy = False
        self._set_status(status_target, f"{status_target}: {error}" if status_target != "service" else f"service: {error}")
        self._log.error("[dual_arm:%s] error: %s", self._side, error)

    def _finish_success(self, status_target: str, result, on_success) -> None:
        self._log.info("[dual_arm:%s] %s success: %s", self._side, status_target, str(result)[:200])
        on_success(result)
        for button in self._buttons:
            button.configure(state="normal")
        self._busy = False

    # ── Joint polling ─────────────────────────────────────────

    def _poll_joints(self) -> None:
        try:
            bridge = self._services.get_ros_bridge(self._side)
            if bridge is None:
                raise RuntimeError("no bridge")
            deg = bridge.get_latest_joint_deg(max_age_s=1.5)
            if deg is not None and len(deg) == 7:
                parts = ", ".join(f"{v:.1f}" for v in deg)
                for i, value in enumerate(deg):
                    self._joint_reading_vars[i].set(f"{value:.1f}°")
                self.joint_summary_var.set(f"{self._side}: {parts}")
            else:
                for v in self._joint_reading_vars:
                    v.set("-")
                self.joint_summary_var.set(f"{self._side}: -")
        except Exception as e:
            import traceback
            traceback.print_exc()
            print(f"[GUI {self._side}] _poll_joints: exception {e}")
            for v in self._joint_reading_vars:
                v.set("-")
            self.joint_summary_var.set(f"{self._side}: -")
        self.after(500, self._poll_joints)

    # ── Hand model helpers ────────────────────────────────────

    def _hand_model(self) -> HandModel:
        model = (self._hand_model_var.get() or "o6").strip().lower()
        return "l20lite" if model == "l20lite" else ("l25" if model == "l25" else "o6")

    def _hand_config(self) -> HandConfig:
        return HandConfig(
            model=self._hand_model(),
            side=self._side,
            iface=self._can_iface,
            timeout_ms=float(self._timeout_ms_var.get()),
            settle_ms=float(self._settle_ms_var.get()),
            torque_limit=float(self._torque_limit_var.get()),
            send_torque_before_apply=bool(self._send_torque_before_apply_var.get()),
        )

    def _model_changed(self) -> None:
        self._rebuild_hand_sliders()
        self._refresh_pose_list()

    def _rebuild_hand_sliders(self) -> None:
        if self._sliders_frame is None:
            return
        for child in self._sliders_frame.winfo_children():
            child.destroy()
        joints = self._hand_service.hand_joints(self._hand_model())
        self._slider_vars = {j: tk.DoubleVar(value=100.0) for j in joints}
        self._sliders_frame.columnconfigure(1, weight=1)
        self._sliders_frame.columnconfigure(6, weight=1)
        half = (len(joints) + 1) // 2
        for index, name in enumerate(joints):
            col = 0 if index < half else 5
            row = index if index < half else index - half
            ttk.Label(self._sliders_frame, text=name).grid(row=row, column=col, sticky="w")
            ttk.Scale(self._sliders_frame, from_=0.0, to=100.0, orient="horizontal", variable=self._slider_vars[name], length=150).grid(row=row, column=col + 1, sticky="ew", padx=(4, 4))
            ttk.Entry(self._sliders_frame, textvariable=self._slider_vars[name], width=5).grid(row=row, column=col + 2, sticky="e")
            ttk.Button(self._sliders_frame, text="-", width=2, command=lambda j=name: self._nudge(j, -max(0.01, float(self._nudge_step_var.get())))).grid(row=row, column=col + 3, sticky="w", padx=(4, 0))
            ttk.Button(self._sliders_frame, text="+", width=2, command=lambda j=name: self._nudge(j, max(0.01, float(self._nudge_step_var.get())))).grid(row=row, column=col + 4, sticky="w", padx=(2, 0))

    def _nudge(self, joint: str, delta: float) -> None:
        self._slider_vars[joint].set(clamp(self._slider_vars[joint].get() + delta))

    # ── Hand pose helpers ─────────────────────────────────────

    def _pose_dir(self) -> Path:
        if self._pose_dir_override is not None:
            return self._pose_dir_override
        model = self._hand_model()
        if model == "o6":
            return self._services.paths.ws_root / "poses" / f"poses_o6_{self._side}"
        return self._services.paths.ws_root / "poses" / f"poses_{model}_{self._side}"

    def _refresh_pose_list(self) -> None:
        if self._pose_list is None:
            return
        self._pose_list.delete(0, tk.END)
        d = self._pose_dir()
        if not d.is_dir():
            return
        files = sorted(p for p in d.glob("pose_*.json") if p.is_file())
        for p in files:
            self._pose_list.insert(tk.END, p.name)

    def _selected_pose_path(self) -> Path | None:
        if self._pose_list is None:
            return None
        sel = self._pose_list.curselection()
        if not sel:
            return None
        d = self._pose_dir()
        files = sorted(p for p in d.glob("pose_*.json") if p.is_file())
        idx = int(sel[0])
        if 0 <= idx < len(files):
            return files[idx]
        return None

    # ── Arm state & joints ────────────────────────────────────

    def _refresh_state(self) -> None:
        self._log.debug("[dual_arm:%s] refresh_state", self._side)

        def on_success(result: ArmStateSnapshot) -> None:
            self._service_var.set(f"service: get_state ok, msg={result.service_message}")
            self._arm_status_var.set(f"arm: {self._side}")

        self._run_async("service: refreshing", self._arm_service.refresh_state, on_success)

    def _apply_joints(self) -> None:
        joints = [float(self._joint_vars[i].get()) for i in range(7)]
        self._log.info("[dual_arm:%s] apply_joints: %s", self._side, joints[:3])

        def on_success(msg: str) -> None:
            self._service_var.set(f"service: {msg}")

        self._run_async("service: moving", lambda: self._arm_service.goto_joint_positions(joints, speed_scale=float(self._arm_speed_var.get())), on_success)

    def _fill_joints_from_reading(self) -> None:
        try:
            bridge = self._services.get_ros_bridge(self._side)
            rad = bridge.get_latest_joint_rad(max_age_s=1.5)
            if rad is not None and len(rad) == 7:
                for i, v in enumerate(rad):
                    self._joint_vars[i].set(float(v))
                self._service_var.set("service: filled from live reading")
            else:
                self._service_var.set("service: no fresh joint reading")
        except Exception as exc:
            self._service_var.set(f"service: fill failed ({exc})")

    # ── Arm presets ───────────────────────────────────────────

    def _arm_bank_path(self) -> Path:
        return self._services.paths.ws_root / "arm_preset" / f"arm_poses_{self._side}.json"

    def _refresh_arm_ids(self) -> None:
        if self._arm_ids_list is None:
            return
        try:
            bank = load_arm_bank(self._arm_bank_path())
            ids = list(bank.keys())
            ids.sort(key=lambda v: int(v) if str(v).isdigit() else 10**9)
            self._arm_ids_list.delete(0, tk.END)
            for v in ids:
                self._arm_ids_list.insert(tk.END, str(v))
            self._arm_status_var.set(f"arm: {len(ids)} presets")
        except Exception as exc:
            self._arm_status_var.set(f"arm: preset list failed ({exc})")

    def _on_arm_select(self) -> None:
        if self._arm_ids_list is None:
            return
        sel = self._arm_ids_list.curselection()
        if not sel:
            return
        self._arm_selected_id_var.set(str(self._arm_ids_list.get(sel[0])))

    def _arm_record(self) -> None:
        def worker() -> tuple[str, str]:
            joints, pose_dict, source = self._arm_service.current_state_record()
            path = self._arm_bank_path()
            bank = load_arm_bank(path)
            pid = next_arm_id(bank)
            bank[pid] = make_arm_bank_record(joints, pose_dict)
            save_arm_bank(path, bank)
            return pid, source

        def on_success(result: tuple[str, str]) -> None:
            pid, source = result
            self._refresh_arm_ids()
            self._arm_selected_id_var.set(pid)
            self._arm_status_var.set(f"arm: recorded id={pid} [{source}]")

        self._run_async("service: arm record", worker, on_success)

    def _arm_execute(self) -> None:
        pid = (self._arm_selected_id_var.get() or "").strip()
        if not pid:
            self._arm_status_var.set("arm: no preset id")
            return
        self._log.info("[dual_arm:%s] arm_execute: id=%s", self._side, pid)

        def worker() -> str:
            bank = load_arm_bank(self._arm_bank_path())
            rec = bank.get(pid)
            if rec is None:
                raise RuntimeError(f"preset id={pid} not found")
            joints = list(rec.get("joint_positions", []))
            if len(joints) != 7:
                raise RuntimeError(f"preset id={pid} has invalid joint count")
            return self._arm_service.goto_joint_positions(joints, speed_scale=float(self._arm_speed_var.get()))

        def on_success(msg: str) -> None:
            self._arm_status_var.set(f"arm: execute id={pid} ok ({msg})")

        self._run_async("service: arm execute", worker, on_success)

    def _arm_run(self) -> None:
        seq = (self._arm_seq_var.get() or "").strip()
        tokens = _parse_seq(seq)
        if not tokens:
            self._arm_status_var.set("arm: empty seq")
            return
        self._log.info("[dual_arm:%s] arm_run: seq=%s", self._side, seq)

        def worker() -> str:
            bank = load_arm_bank(self._arm_bank_path())
            speed = float(self._arm_speed_var.get())
            for pid in tokens:
                rec = bank.get(str(pid))
                if rec is None:
                    raise RuntimeError(f"preset id={pid} not found")
                joints = list(rec.get("joint_positions", []))
                if len(joints) != 7:
                    raise RuntimeError(f"preset id={pid} invalid joints")
                self._arm_service.goto_joint_positions(joints, speed_scale=speed)
            return seq

        def on_success(result: str) -> None:
            self._arm_status_var.set(f"arm: run ok ({result})")

        self._run_async("service: arm run", worker, on_success)

    def _arm_delete(self) -> None:
        pid = (self._arm_selected_id_var.get() or "").strip()
        if not pid:
            self._arm_status_var.set("arm: no preset id")
            return

        def worker() -> str:
            path = self._arm_bank_path()
            bank = load_arm_bank(path)
            bank.pop(pid, None)
            save_arm_bank(path, bank)
            return pid

        def on_success(result: str) -> None:
            self._refresh_arm_ids()
            self._arm_selected_id_var.set("")
            self._arm_status_var.set(f"arm: deleted id={result}")

        self._run_async("service: arm delete", worker, on_success)

    def _arm_save_json(self) -> None:
        path = self._arm_bank_path()

        def on_success(_r: None) -> None:
            self._arm_status_var.set(f"arm: saved {path.name}")

        def worker() -> None:
            bank = load_arm_bank(path)
            save_arm_bank(path, bank)

        self._run_async("service: arm save", worker, on_success)

    def _arm_load_json(self) -> None:
        path = self._arm_bank_path()

        def on_success(_r: None) -> None:
            self._refresh_arm_ids()
            self._arm_status_var.set(f"arm: loaded {path.name}")

        def worker() -> None:
            if path.exists():
                load_arm_bank(path)

        self._run_async("service: arm load", worker, on_success)

    # ── Drag mode (xCoreSDK) ──────────────────────────────────

    def _xcore_import(self):
        if self._xcore_mod is not None:
            return self._xcore_mod
        ws = self._services.paths.ws_root
        sdk_paths = (
            ws / "src" / "dexbot_bottom_layer" / "dexbot_bottom_layer" / "xcoresdk_python-v0.5.1.ar_12",
            ws / "src" / "dexbot_bottom_layer" / "dexbot_bottom_layer" / "xcoresdk_python-v0.5.1.ar_12" / "Release",
            ws / "src" / "dexbot_bottom_layer" / "dexbot_bottom_layer" / "xcoresdk_python-v0.5.1.ar_12" / "Release" / "linux",
        )
        for p in sdk_paths:
            text = str(p)
            if p.is_dir() and text not in sys.path:
                sys.path.insert(0, text)
        from Release.linux import xCoreSDK_python

        self._xcore_mod = xCoreSDK_python
        return self._xcore_mod

    def _xcore_get_robot(self):
        if self._xcore_robot is not None:
            return self._xcore_robot
        xcore = self._xcore_import()
        ctor = getattr(xcore, (self._robot_class_var.get() or "xMateErProRobot").strip(), None)
        if ctor is None:
            raise RuntimeError(f"unknown robot class: {self._robot_class_var.get()}")
        self._xcore_robot = ctor((self._robot_ip_var.get() or "").strip())
        return self._xcore_robot

    def _drag_enable(self) -> None:
        self._log.info("[dual_arm:%s] drag_on", self._side)

        def worker() -> str:
            robot = self._xcore_get_robot()
            xcore = self._xcore_import()
            ec: dict = {}
            robot.setMotionControlMode(xcore.MotionControlMode.NrtCommandMode, ec)
            robot.setOperateMode(xcore.OperateMode.manual, ec)
            robot.setPowerState(False, ec)
            robot.moveReset(ec)
            trials = (
                (xcore.DragParameterSpace.cartesianSpace, xcore.DragParameterType.freely, False),
                (xcore.DragParameterSpace.cartesianSpace, xcore.DragParameterType.freely, True),
                (xcore.DragParameterSpace.jointSpace, xcore.DragParameterType.freely, False),
                (xcore.DragParameterSpace.jointSpace, xcore.DragParameterType.freely, True),
            )
            last_msg = "enableDrag failed"
            for space, dtype, btn in trials:
                tmp: dict = {}
                robot.enableDrag(space, dtype, tmp, btn)
                if tmp.get("ec", -1) == 0:
                    return "drag enabled"
                last_msg = str(tmp.get("message", "enableDrag failed"))
            raise RuntimeError(last_msg)

        self._run_async("drag: enabling", worker, lambda m: self._drag_status_var.set(f"drag: {m}"), status_target="drag")

    def _drag_disable(self) -> None:
        self._log.info("[dual_arm:%s] drag_off", self._side)

        def worker() -> str:
            robot = self._xcore_get_robot()
            ec: dict = {}
            robot.disableDrag(ec)
            return "drag disabled"

        self._run_async("drag: disabling", worker, lambda m: self._drag_status_var.set(f"drag: {m}"), status_target="drag")

    # ── Hand control ──────────────────────────────────────────

    def _hand_angles(self) -> list[float]:
        return [clamp(self._slider_vars[j].get()) for j in self._hand_service.hand_joints(self._hand_model())]

    def _hand_connect(self) -> None:
        self._log.info("[dual_arm:%s] hand connect", self._side)
        self._run_async("hand: connecting", lambda: self._hand_service.connect(self._hand_config()), lambda m: self._hand_status_var.set(f"hand: {m}"), status_target="hand")

    def _hand_disconnect(self) -> None:
        self._log.info("[dual_arm:%s] hand disconnect", self._side)
        self._run_async("hand: disconnecting", self._hand_service.disconnect, lambda m: self._hand_status_var.set(f"hand: {m}"), status_target="hand")

    def _hand_open(self) -> None:
        self._log.info("[dual_arm:%s] hand open", self._side)
        self._run_async("hand: opening", lambda: self._hand_service.apply_angles(self._hand_config(), [0.0] * self._hand_service.hand_dof(self._hand_model())), lambda m: self._hand_status_var.set(f"hand: {m}"), status_target="hand")

    def _hand_close(self) -> None:
        self._log.info("[dual_arm:%s] hand close", self._side)
        self._run_async("hand: closing", lambda: self._hand_service.apply_angles(self._hand_config(), [100.0] * self._hand_service.hand_dof(self._hand_model())), lambda m: self._hand_status_var.set(f"hand: {m}"), status_target="hand")

    def _hand_apply(self) -> None:
        angles = self._hand_angles()
        self._log.info("[dual_arm:%s] hand apply: %s", self._side, angles[:6] if angles else None)
        self._run_async("hand: applying", lambda: self._hand_service.apply_angles(self._hand_config(), angles), lambda m: self._hand_status_var.set(f"hand: {m}"), status_target="hand")

    def _hand_readback(self) -> None:
        self._log.info("[dual_arm:%s] hand readback", self._side)

        def on_success(angles: list[float]) -> None:
            for j, v in zip(self._hand_service.hand_joints(self._hand_model()), angles):
                self._slider_vars[j].set(clamp(v))
            self._hand_status_var.set("hand: readback ok")

        self._run_async("hand: reading", lambda: self._hand_service.readback_angles(self._hand_config()), on_success, status_target="hand")

    def _hand_save_pose(self) -> None:
        def on_success(fname: str) -> None:
            self._refresh_pose_list()
            self._hand_status_var.set(f"hand: saved {fname}")

        self._run_async("hand: saving", lambda: self._hand_service.save_pose(self._hand_config(), self._hand_angles(), self._note_var.get().strip() or None), on_success, status_target="hand")

    def _hand_load_pose(self) -> None:
        path = self._selected_pose_path()
        if path is None:
            self._hand_status_var.set("hand: no pose selected")
            return

        def on_success(angles: list[float]) -> None:
            for j, v in zip(self._hand_service.hand_joints(self._hand_model()), angles):
                self._slider_vars[j].set(clamp(v))
            self._hand_status_var.set(f"hand: loaded {path.name}")

        self._run_async("hand: loading", lambda: self._hand_service.load_pose(path, self._hand_model()), on_success, status_target="hand")

    def _hand_load_and_apply(self) -> None:
        path = self._selected_pose_path()
        if path is None:
            self._hand_status_var.set("hand: no pose selected")
            return

        self._log.info("[dual_arm:%s] hand load_and_apply: %s", self._side, path.name)

        def worker() -> tuple[list[float], str]:
            self._log.info("[dual_arm:%s] loading pose from %s", self._side, path)
            angles = self._hand_service.load_pose(path, self._hand_model())
            self._log.info("[dual_arm:%s] applying angles: %s", self._side, angles[:6] if angles else None)
            msg = self._hand_service.apply_angles(self._hand_config(), angles)
            return angles, msg

        def on_success(result: tuple[list[float], str]) -> None:
            angles, msg = result
            for j, v in zip(self._hand_service.hand_joints(self._hand_model()), angles):
                self._slider_vars[j].set(clamp(v))
            self._hand_status_var.set(f"hand: {msg} {path.name}")

        self._run_async("hand: load+apply", worker, on_success, status_target="hand")

    def _hand_delete_pose(self) -> None:
        path = self._selected_pose_path()
        if path is None:
            self._hand_status_var.set("hand: no pose selected")
            return
        self._run_async("hand: deleting", lambda: self._hand_service.delete_pose(path), lambda fname: (self._refresh_pose_list(), self._hand_status_var.set(f"hand: deleted {fname}")), status_target="hand")

class DualArmPage(ttk.Frame):
    """Dual-arm collaboration page with two side panels."""

    def __init__(self, parent: ttk.Notebook, services: ServiceRegistry, mode: AppMode) -> None:
        super().__init__(parent, padding=8)
        self._services = services
        self._mode = mode
        self._log = tkinter_logger()
        self._model_var = tk.StringVar(value="o6")

        self.columnconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)

        top = ttk.Frame(self)
        top.grid(row=0, column=0, sticky="ew", pady=(0, 6))
        ttk.Label(top, text="Hand Model:").pack(side=tk.LEFT)
        model_cb = ttk.Combobox(top, textvariable=self._model_var, values=("o6", "l25", "l20lite"), width=8, state="readonly")
        model_cb.pack(side=tk.LEFT, padx=(4, 12))
        ttk.Button(top, text="Refresh All", command=self._refresh_all).pack(side=tk.LEFT)

        body = ttk.Frame(self)
        body.grid(row=1, column=0, sticky="nsew")
        body.columnconfigure(0, weight=1)
        body.columnconfigure(1, weight=1)
        body.rowconfigure(0, weight=1)

        left_dir = services.paths.ws_root / "poses" / "poses_o6_left"
        right_dir = services.paths.ws_root / "poses" / "poses_o6_right"

        self._left = ArmSidePanel(body, services, side="left", arm_ip="192.168.2.160", can_iface="can1", model_var=self._model_var, hand_model="o6", pose_dir_override=left_dir)
        self._left.grid(row=0, column=0, sticky="nsew", padx=(0, 4))

        self._right = ArmSidePanel(body, services, side="right", arm_ip="192.168.2.161", can_iface="can0", model_var=self._model_var, hand_model="o6", pose_dir_override=right_dir)
        self._right.grid(row=0, column=1, sticky="nsew", padx=(4, 0))

        # Eagerly start both ROS bridges so /arm_l and /arm_r joint_states subscriptions spin immediately.
        services.get_ros_bridge("left")
        services.get_ros_bridge("right")

        ttk.Separator(top, orient="vertical").pack(side=tk.LEFT, fill=tk.Y, padx=(10, 6))
        ttk.Label(top, textvariable=self._left.joint_summary_var, font=("Arial", 8), foreground="gray").pack(side=tk.LEFT, padx=(0, 6))
        ttk.Label(top, textvariable=self._right.joint_summary_var, font=("Arial", 8), foreground="gray").pack(side=tk.LEFT)

        self._model_var.trace_add("write", lambda *_: self._on_model_change())

    def _on_model_change(self) -> None:
        self._left._model_changed()
        self._right._model_changed()

    def _refresh_all(self) -> None:
        self._left._refresh_state()
        self._right._refresh_state()
        self._left._refresh_arm_ids()
        self._right._refresh_arm_ids()
        self._left._refresh_pose_list()
        self._right._refresh_pose_list()
