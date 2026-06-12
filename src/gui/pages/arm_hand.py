"""Compact unified Arm + Hand page optimized for maximized windows."""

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
    ComfortParams,
    ServoConfig,
    WorldJogConfig,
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


class ArmHandPage(ttk.Frame):
    def __init__(self, parent: ttk.Notebook, services: ServiceRegistry, mode: AppMode) -> None:
        super().__init__(parent, padding=8)
        self._services = services
        self._mode = mode
        self._arm_service = ArmControlService(services, side="right")
        self._hand_service = HandControlService(services.paths.ws_root)
        self._log = tkinter_logger()
        self._busy = False
        self._buttons: list[ttk.Button] = []
        self._safe_buttons: list[ttk.Button] = []

        self._side_var = tk.StringVar(value="right")
        self._hand_model_var = tk.StringVar(value="o6")
        self._hand_iface_var = tk.StringVar(value="can0")
        self._hand_status_var = tk.StringVar(value="hand: disconnected")
        self._arm_status_var = tk.StringVar(value="arm: ready")
        self._service_var = tk.StringVar(value="service: idle")
        self._joint_var = tk.StringVar(value="joints: -")
        self._pose_var = tk.StringVar(value="pose: -")
        self._world_status_var = tk.StringVar(value="world jog: ready")
        self._servo_status_var = tk.StringVar(value="servo: idle")
        self._drag_status_var = tk.StringVar(value="drag: idle")
        self._comfort_status_var = tk.StringVar(value="comfort: idle")

        self._step_mm_var = tk.DoubleVar(value=2.0)
        self._speed_scale_var = tk.DoubleVar(value=0.35)
        self._max_linear_velocity_var = tk.DoubleVar(value=0.06)
        self._max_angular_velocity_var = tk.DoubleVar(value=0.30)
        self._use_impedance_var = tk.BooleanVar(value=False)
        self._timeout_ms_var = tk.DoubleVar(value=1500.0)
        self._settle_ms_var = tk.DoubleVar(value=120.0)
        self._torque_limit_var = tk.DoubleVar(value=5.0)
        self._send_torque_before_apply_var = tk.BooleanVar(value=True)
        self._note_var = tk.StringVar(value="")
        self._arm_selected_id_var = tk.StringVar(value="")
        self._arm_seq_var = tk.StringVar(value="")
        self._arm_speed_var = tk.DoubleVar(value=0.4)
        self._nudge_step_var = tk.DoubleVar(value=1.0)
        self._hand_seq_var = tk.StringVar(value="")
        self._collision_var = tk.BooleanVar(value=False)

        self._servo_seq_var = tk.StringVar(value="1-3")
        self._servo_speed_var = tk.DoubleVar(value=0.55)
        self._servo_max_lin_v_var = tk.DoubleVar(value=0.10)
        self._servo_max_ang_v_var = tk.DoubleVar(value=0.45)
        self._servo_max_accel_var = tk.DoubleVar(value=0.22)
        self._servo_use_imp_var = tk.BooleanVar(value=False)
        self._rtfollow_hz_var = tk.DoubleVar(value=200.0)
        self._rtfollow_seg_s_var = tk.DoubleVar(value=0.6)
        self._rtfollow_state_ms_var = tk.DoubleVar(value=200.0)

        self._robot_ip_var = tk.StringVar(value="192.168.2.161")
        self._robot_class_var = tk.StringVar(value="xMateErProRobot")
        self._drag_name_var = tk.StringVar(value="record1")
        self._comfort_margin_vars = [tk.DoubleVar(value=10.0) for _ in range(7)]
        self._comfort_max_iter_var = tk.IntVar(value=100)
        self._comfort_lr_var = tk.DoubleVar(value=0.1)
        self._comfort_wlimit_var = tk.DoubleVar(value=100.0)
        self._comfort_wmid_var = tk.DoubleVar(value=0.1)
        self._comfort_wsmooth_var = tk.DoubleVar(value=0.05)
        self._comfort_tol_m_var = tk.DoubleVar(value=0.0001)
        self._comfort_tol_rad_var = tk.DoubleVar(value=0.001)
        self._comfort_speed_var = tk.DoubleVar(value=100.0)
        self._comfort_zone_var = tk.DoubleVar(value=10.0)

        self._joint_vars: list[tk.DoubleVar] = []
        self._joint_reading_vars: list[tk.StringVar] = []
        self._slider_vars: dict[str, tk.DoubleVar] = {}
        self._pose_list: tk.Listbox | None = None
        self._arm_ids_list: tk.Listbox | None = None
        self._sliders_frame: ttk.LabelFrame | None = None
        self._comfort_window: tk.Toplevel | None = None
        self._servo_stop_evt = threading.Event()
        self._xcore_robot = None
        self._xcore_mod = None

        self._build_ui()
        self._rebuild_hand_sliders()
        self._refresh_pose_list()
        self._refresh_arm_ids()
        self._poll_joints()

    def _build_ui(self) -> None:
        self.columnconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)

        top = ttk.Frame(self)
        top.grid(row=0, column=0, sticky="ew")
        top.columnconfigure(12, weight=1)
        ttk.Label(top, text="side").grid(row=0, column=0, sticky="w")
        ttk.Radiobutton(top, text="L", variable=self._side_var, value="left", command=self._on_side_change).grid(row=0, column=1, sticky="w")
        ttk.Radiobutton(top, text="R", variable=self._side_var, value="right", command=self._on_side_change).grid(row=0, column=2, sticky="w", padx=(0, 8))
        ttk.Label(top, text="model").grid(row=0, column=3, sticky="w")
        model_cb = ttk.Combobox(top, textvariable=self._hand_model_var, values=("o6", "l25", "l20lite"), width=8, state="readonly")
        model_cb.grid(row=0, column=4, sticky="w", padx=(4, 8))
        model_cb.bind("<<ComboboxSelected>>", lambda _event: self._on_model_change())
        ttk.Label(top, text="iface").grid(row=0, column=5, sticky="w")
        ttk.Entry(top, textvariable=self._hand_iface_var, width=8).grid(row=0, column=6, sticky="w", padx=(4, 8))
        ttk.Label(top, text="arm_ip").grid(row=0, column=7, sticky="w")
        ttk.Entry(top, textvariable=self._robot_ip_var, width=13).grid(row=0, column=8, sticky="w", padx=(4, 8))
        ttk.Label(top, text="class").grid(row=0, column=9, sticky="w")
        ttk.Combobox(top, textvariable=self._robot_class_var, values=("xMateErProRobot", "xMateRobot", "xMateCr5Robot"), width=14, state="readonly").grid(row=0, column=10, sticky="w", padx=(4, 8))
        self._add_button(top, "Refresh", self._refresh_state).grid(row=0, column=11, sticky="w")
        self._add_button(top, "Stop", self._stop_motion, safe=True).grid(row=0, column=12, sticky="e")

        body = ttk.Frame(self)
        body.grid(row=1, column=0, sticky="nsew", pady=(6, 0))
        for idx in range(3):
            body.columnconfigure(idx, weight=1, uniform="arm_hand_cols")
        body.rowconfigure(0, weight=1)

        left = ttk.Frame(body)
        middle = ttk.Frame(body)
        right = ttk.Frame(body)
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 4))
        middle.grid(row=0, column=1, sticky="nsew", padx=4)
        right.grid(row=0, column=2, sticky="nsew", padx=(4, 0))
        for col in (left, middle, right):
            col.columnconfigure(0, weight=1)

        self._build_left_column(left)
        self._build_middle_column(middle)
        self._build_right_column(right)

    def _build_left_column(self, parent: ttk.Frame) -> None:
        parent.rowconfigure(4, weight=1)

        actions = ttk.LabelFrame(parent, text="Arm Ops", padding=8)
        actions.grid(row=0, column=0, sticky="ew")
        for idx in range(4):
            actions.columnconfigure(idx, weight=1)
        self._add_button(actions, "Enable", lambda: self._toggle_enable(True)).grid(row=0, column=0, sticky="ew")
        self._add_button(actions, "Disable", lambda: self._toggle_enable(False)).grid(row=0, column=1, sticky="ew", padx=(4, 0))
        self._add_button(actions, "Clear", self._clear_errors).grid(row=0, column=2, sticky="ew", padx=(4, 0))
        self._add_button(actions, "E-Stop", lambda: self._toggle_estop(True), safe=True).grid(row=0, column=3, sticky="ew", padx=(4, 0))
        self._add_button(actions, "Recover", lambda: self._toggle_estop(False)).grid(row=1, column=0, sticky="ew", pady=(4, 0))
        self._add_button(actions, "Stop Motion", self._stop_motion, safe=True).grid(row=1, column=1, sticky="ew", padx=(4, 0), pady=(4, 0))
        ttk.Checkbutton(actions, text="Collision", variable=self._collision_var, command=self._toggle_collision).grid(row=1, column=2, columnspan=2, sticky="w", padx=(8, 0), pady=(4, 0))
        ttk.Label(actions, textvariable=self._arm_status_var).grid(row=2, column=0, columnspan=4, sticky="w", pady=(6, 0))

        state = ttk.LabelFrame(parent, text="State", padding=8)
        state.grid(row=1, column=0, sticky="ew", pady=(6, 0))
        state.columnconfigure(0, weight=1)
        ttk.Label(state, textvariable=self._service_var).grid(row=0, column=0, sticky="w")
        ttk.Label(state, textvariable=self._joint_var).grid(row=1, column=0, sticky="w", pady=(4, 0))
        ttk.Label(state, textvariable=self._pose_var).grid(row=2, column=0, sticky="w", pady=(4, 0))

        joints_fr = ttk.LabelFrame(parent, text="Joints + Live Readback", padding=8)
        joints_fr.grid(row=2, column=0, sticky="ew", pady=(6, 0))
        self._joint_vars = [tk.DoubleVar(value=0.0) for _ in range(7)]
        self._joint_reading_vars = [tk.StringVar(value="-") for _ in range(7)]
        for idx in range(7):
            joints_fr.columnconfigure(idx, weight=1)
            ttk.Label(joints_fr, text=f"J{idx + 1}").grid(row=0, column=idx, sticky="w")
            ttk.Entry(joints_fr, textvariable=self._joint_vars[idx], width=7).grid(row=1, column=idx, sticky="ew", padx=(0, 4))
            ttk.Label(joints_fr, textvariable=self._joint_reading_vars[idx], foreground="darkblue").grid(row=2, column=idx, sticky="w")
        btn_row = ttk.Frame(joints_fr)
        btn_row.grid(row=3, column=0, columnspan=7, sticky="ew", pady=(6, 0))
        self._add_button(btn_row, "Apply Joints", self._apply_joints).pack(side=tk.LEFT)
        self._add_button(btn_row, "Fill From Live", self._fill_joints_from_reading).pack(side=tk.LEFT, padx=(4, 0))

        world = ttk.LabelFrame(parent, text="World Jog", padding=8)
        world.grid(row=3, column=0, sticky="ew", pady=(6, 0))
        for idx in range(4):
            world.columnconfigure(idx, weight=1)
        ttk.Label(world, text="step").grid(row=0, column=0, sticky="w")
        ttk.Entry(world, textvariable=self._step_mm_var, width=7).grid(row=0, column=1, sticky="ew", padx=(4, 8))
        ttk.Label(world, text="scale").grid(row=0, column=2, sticky="w")
        ttk.Entry(world, textvariable=self._speed_scale_var, width=7).grid(row=0, column=3, sticky="ew", padx=(4, 0))
        ttk.Label(world, text="lin").grid(row=1, column=0, sticky="w", pady=(6, 0))
        ttk.Entry(world, textvariable=self._max_linear_velocity_var, width=7).grid(row=1, column=1, sticky="ew", padx=(4, 8), pady=(6, 0))
        ttk.Label(world, text="ang").grid(row=1, column=2, sticky="w", pady=(6, 0))
        ttk.Entry(world, textvariable=self._max_angular_velocity_var, width=7).grid(row=1, column=3, sticky="ew", padx=(4, 0), pady=(6, 0))
        ttk.Checkbutton(world, text="Impedance", variable=self._use_impedance_var).grid(row=2, column=0, columnspan=2, sticky="w", pady=(6, 0))
        jog = ttk.Frame(world)
        jog.grid(row=3, column=0, columnspan=4, sticky="ew", pady=(6, 0))
        for idx, (label, axis, direction) in enumerate((("X-", "x", -1), ("X+", "x", 1), ("Y-", "y", -1), ("Y+", "y", 1), ("Z-", "z", -1), ("Z+", "z", 1))):
            self._add_button(jog, label, lambda a=axis, d=direction: self._world_jog(a, d)).grid(row=idx // 3, column=idx % 3, sticky="ew", padx=(0 if idx % 3 == 0 else 4, 0), pady=(0 if idx < 3 else 4, 0))
        ttk.Label(world, textvariable=self._world_status_var).grid(row=4, column=0, columnspan=4, sticky="w", pady=(6, 0))

        preset = ttk.LabelFrame(parent, text="Arm Presets", padding=8)
        preset.grid(row=4, column=0, sticky="nsew", pady=(6, 0))
        preset.columnconfigure(0, weight=1)
        preset.rowconfigure(1, weight=1)
        top = ttk.Frame(preset)
        top.grid(row=0, column=0, sticky="ew")
        ttk.Label(top, text="id").pack(side=tk.LEFT)
        ttk.Entry(top, textvariable=self._arm_selected_id_var, width=8).pack(side=tk.LEFT, padx=(4, 8))
        ttk.Label(top, text="speed").pack(side=tk.LEFT)
        ttk.Entry(top, textvariable=self._arm_speed_var, width=7).pack(side=tk.LEFT, padx=(4, 8))
        ttk.Label(top, text="seq").pack(side=tk.LEFT)
        ttk.Entry(top, textvariable=self._arm_seq_var, width=14).pack(side=tk.LEFT, padx=(4, 0))
        list_wrap = ttk.Frame(preset)
        list_wrap.grid(row=1, column=0, sticky="nsew", pady=(6, 0))
        list_wrap.columnconfigure(0, weight=1)
        list_wrap.rowconfigure(0, weight=1)
        self._arm_ids_list = tk.Listbox(list_wrap)
        self._arm_ids_list.grid(row=0, column=0, sticky="nsew")
        self._arm_ids_list.bind("<<ListboxSelect>>", lambda _event: self._on_arm_select())
        self._arm_ids_list.bind("<Double-Button-1>", lambda _event: self._arm_execute())
        scroll = ttk.Scrollbar(list_wrap, orient="vertical", command=self._arm_ids_list.yview)
        scroll.grid(row=0, column=1, sticky="ns")
        self._arm_ids_list.configure(yscrollcommand=scroll.set)
        btns = ttk.Frame(preset)
        btns.grid(row=2, column=0, sticky="ew", pady=(6, 0))
        btns.columnconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8), weight=1)
        for idx, (label, cmd) in enumerate((
            ("Record", self._arm_record),
            ("Prev", self._arm_prev),
            ("Next", self._arm_next),
            ("Move-To", self._arm_execute),
            ("Run", self._arm_run),
            ("Delete", self._arm_delete),
            ("Save JSON", self._arm_save_json),
            ("Load JSON", self._arm_load_json),
            ("Refresh", self._refresh_arm_ids),
        )):
            self._add_button(btns, label, cmd).grid(row=0, column=idx, sticky="ew", padx=(0 if idx == 0 else 2, 0))

    def _build_middle_column(self, parent: ttk.Frame) -> None:
        servo = ttk.LabelFrame(parent, text="Servo Mode", padding=8)
        servo.grid(row=0, column=0, sticky="ew")
        for idx in range(4):
            servo.columnconfigure(idx, weight=1)
        ttk.Label(servo, text="seq").grid(row=0, column=0, sticky="w")
        ttk.Entry(servo, textvariable=self._servo_seq_var).grid(row=0, column=1, columnspan=3, sticky="ew", padx=(4, 0))
        ttk.Label(servo, text="speed").grid(row=1, column=0, sticky="w", pady=(6, 0))
        ttk.Entry(servo, textvariable=self._servo_speed_var, width=7).grid(row=1, column=1, sticky="ew", padx=(4, 8), pady=(6, 0))
        ttk.Label(servo, text="max_lin").grid(row=1, column=2, sticky="w", pady=(6, 0))
        ttk.Entry(servo, textvariable=self._servo_max_lin_v_var, width=7).grid(row=1, column=3, sticky="ew", padx=(4, 0), pady=(6, 0))
        ttk.Label(servo, text="max_ang").grid(row=2, column=0, sticky="w", pady=(6, 0))
        ttk.Entry(servo, textvariable=self._servo_max_ang_v_var, width=7).grid(row=2, column=1, sticky="ew", padx=(4, 8), pady=(6, 0))
        ttk.Label(servo, text="max_acc").grid(row=2, column=2, sticky="w", pady=(6, 0))
        ttk.Entry(servo, textvariable=self._servo_max_accel_var, width=7).grid(row=2, column=3, sticky="ew", padx=(4, 0), pady=(6, 0))
        ttk.Checkbutton(servo, text="Impedance", variable=self._servo_use_imp_var).grid(row=3, column=0, columnspan=2, sticky="w", pady=(6, 0))
        self._add_button(servo, "Servo Start", self._servo_start).grid(row=3, column=2, sticky="ew", padx=(4, 0), pady=(6, 0))
        self._add_button(servo, "Servo Stop", self._servo_stop).grid(row=3, column=3, sticky="ew", padx=(4, 0), pady=(6, 0))
        ttk.Label(servo, textvariable=self._servo_status_var).grid(row=4, column=0, columnspan=4, sticky="w", pady=(6, 0))

        rtfollow = ttk.LabelFrame(parent, text="RT Follow", padding=8)
        rtfollow.grid(row=1, column=0, sticky="ew", pady=(6, 0))
        for idx in range(4):
            rtfollow.columnconfigure(idx, weight=1)
        ttk.Label(rtfollow, text="seq").grid(row=0, column=0, sticky="w")
        ttk.Entry(rtfollow, textvariable=self._arm_seq_var).grid(row=0, column=1, columnspan=3, sticky="ew", padx=(4, 0))
        ttk.Label(rtfollow, text="hz").grid(row=1, column=0, sticky="w", pady=(6, 0))
        ttk.Entry(rtfollow, textvariable=self._rtfollow_hz_var, width=7).grid(row=1, column=1, sticky="ew", padx=(4, 8), pady=(6, 0))
        ttk.Label(rtfollow, text="seg_s").grid(row=1, column=2, sticky="w", pady=(6, 0))
        ttk.Entry(rtfollow, textvariable=self._rtfollow_seg_s_var, width=7).grid(row=1, column=3, sticky="ew", padx=(4, 0), pady=(6, 0))
        ttk.Label(rtfollow, text="state_ms").grid(row=2, column=0, sticky="w", pady=(6, 0))
        ttk.Entry(rtfollow, textvariable=self._rtfollow_state_ms_var, width=7).grid(row=2, column=1, sticky="ew", padx=(4, 8), pady=(6, 0))
        ttk.Label(rtfollow, text="speed%").grid(row=2, column=2, sticky="w", pady=(6, 0))
        ttk.Entry(rtfollow, textvariable=self._arm_speed_var, width=7).grid(row=2, column=3, sticky="ew", padx=(4, 0), pady=(6, 0))
        self._add_button(rtfollow, "RT Start", self._rtfollow_start).grid(row=3, column=2, sticky="ew", padx=(4, 0), pady=(6, 0))
        self._add_button(rtfollow, "RT Stop", self._rtfollow_stop).grid(row=3, column=3, sticky="ew", padx=(4, 0), pady=(6, 0))

        drag = ttk.LabelFrame(parent, text="Drag (xCoreSDK)", padding=8)
        drag.grid(row=2, column=0, sticky="ew", pady=(6, 0))
        for idx in range(4):
            drag.columnconfigure(idx, weight=1)
        ttk.Label(drag, text="name").grid(row=0, column=0, sticky="w")
        ttk.Entry(drag, textvariable=self._drag_name_var).grid(row=0, column=1, columnspan=3, sticky="ew", padx=(4, 0))
        for idx, (label, cmd) in enumerate((
            ("Drag ON", self._drag_enable),
            ("Drag OFF", self._drag_disable),
            ("Rec Start", self._drag_record_start),
            ("Rec Stop", self._drag_record_stop),
            ("Save", self._drag_save),
            ("Cancel", self._drag_cancel),
        )):
            self._add_button(drag, label, cmd).grid(row=1 + idx // 3, column=idx % 3, sticky="ew", padx=(0 if idx % 3 == 0 else 4, 0), pady=(6 if idx < 3 else 4, 0))
        ttk.Label(drag, textvariable=self._drag_status_var).grid(row=3, column=0, columnspan=4, sticky="w", pady=(6, 0))

        comfort = ttk.LabelFrame(parent, text="Comfort", padding=8)
        comfort.grid(row=3, column=0, sticky="ew", pady=(6, 0))
        comfort.columnconfigure(0, weight=1)
        comfort.columnconfigure(1, weight=1)
        self._add_button(comfort, "Optimize", self._comfort_start).grid(row=0, column=0, sticky="ew")
        self._add_button(comfort, "Parameters", self._comfort_open_params).grid(row=0, column=1, sticky="ew", padx=(4, 0))
        ttk.Label(comfort, textvariable=self._comfort_status_var).grid(row=1, column=0, columnspan=2, sticky="w", pady=(6, 0))

    def _build_right_column(self, parent: ttk.Frame) -> None:
        parent.rowconfigure(2, weight=1)

        hand = ttk.LabelFrame(parent, text="Hand", padding=8)
        hand.grid(row=0, column=0, sticky="ew")
        for idx in range(4):
            hand.columnconfigure(idx, weight=1)
        self._add_button(hand, "Connect", self._hand_connect).grid(row=0, column=0, sticky="ew")
        self._add_button(hand, "Disconnect", self._hand_disconnect).grid(row=0, column=1, sticky="ew", padx=(4, 0))
        self._add_button(hand, "Open", self._hand_open).grid(row=0, column=2, sticky="ew", padx=(4, 0))
        self._add_button(hand, "Close", self._hand_close).grid(row=0, column=3, sticky="ew", padx=(4, 0))
        self._add_button(hand, "Apply", self._hand_apply).grid(row=1, column=0, sticky="ew", pady=(4, 0))
        self._add_button(hand, "Read", self._hand_readback).grid(row=1, column=1, sticky="ew", padx=(4, 0), pady=(4, 0))
        ttk.Label(hand, text="torque").grid(row=1, column=2, sticky="e", pady=(4, 0))
        ttk.Entry(hand, textvariable=self._torque_limit_var, width=7).grid(row=1, column=3, sticky="ew", padx=(4, 0), pady=(4, 0))
        ttk.Label(hand, text="timeout").grid(row=2, column=0, sticky="e", pady=(4, 0))
        ttk.Entry(hand, textvariable=self._timeout_ms_var, width=7).grid(row=2, column=1, sticky="ew", padx=(4, 8), pady=(4, 0))
        ttk.Label(hand, text="settle").grid(row=2, column=2, sticky="e", pady=(4, 0))
        ttk.Entry(hand, textvariable=self._settle_ms_var, width=7).grid(row=2, column=3, sticky="ew", padx=(4, 0), pady=(4, 0))
        ttk.Label(hand, text="nudge").grid(row=3, column=0, sticky="e", pady=(4, 0))
        ttk.Entry(hand, textvariable=self._nudge_step_var, width=7).grid(row=3, column=1, sticky="ew", padx=(4, 8), pady=(4, 0))
        ttk.Checkbutton(hand, text="Send torque first", variable=self._send_torque_before_apply_var).grid(row=3, column=2, columnspan=2, sticky="w", pady=(4, 0))
        ttk.Label(hand, textvariable=self._hand_status_var).grid(row=4, column=0, columnspan=4, sticky="w", pady=(6, 0))

        sliders_wrap = ttk.LabelFrame(parent, text="Hand Angles", padding=8)
        sliders_wrap.grid(row=1, column=0, sticky="ew", pady=(6, 0))
        self._sliders_frame = sliders_wrap

        poses = ttk.LabelFrame(parent, text="Hand Poses", padding=8)
        poses.grid(row=2, column=0, sticky="nsew", pady=(6, 0))
        poses.columnconfigure(1, weight=1)
        poses.rowconfigure(1, weight=1)
        ttk.Label(poses, text="note").grid(row=0, column=0, sticky="w")
        ttk.Entry(poses, textvariable=self._note_var).grid(row=0, column=1, sticky="ew", padx=(4, 4))
        self._add_button(poses, "Save", self._hand_save_pose).grid(row=0, column=2, sticky="e")
        self._add_button(poses, "Refresh", self._refresh_pose_list).grid(row=0, column=3, sticky="e", padx=(4, 0))
        self._pose_list = tk.Listbox(poses, height=12)
        self._pose_list.grid(row=1, column=0, columnspan=4, sticky="nsew", pady=(6, 6))
        self._pose_list.bind("<Double-Button-1>", lambda _event: self._hand_load_and_apply())
        row1 = ttk.Frame(poses)
        row1.grid(row=2, column=0, columnspan=4, sticky="ew")
        self._add_button(row1, "Load", self._hand_load_pose).pack(side=tk.LEFT)
        self._add_button(row1, "Load+Apply", self._hand_load_and_apply).pack(side=tk.LEFT, padx=(4, 0))
        self._add_button(row1, "Delete", self._hand_delete_pose).pack(side=tk.LEFT, padx=(4, 0))
        row2 = ttk.Frame(poses)
        row2.grid(row=3, column=0, columnspan=4, sticky="ew", pady=(6, 0))
        ttk.Label(row2, text="seq").pack(side=tk.LEFT)
        ttk.Entry(row2, textvariable=self._hand_seq_var, width=18).pack(side=tk.LEFT, padx=(4, 8), fill=tk.X, expand=True)
        self._add_button(row2, "Run", self._hand_seq_run).pack(side=tk.LEFT)

    def _add_button(self, parent, text: str, command, *, safe: bool = False) -> ttk.Button:
        button = ttk.Button(parent, text=text, command=command)
        if safe:
            self._safe_buttons.append(button)
        else:
            self._buttons.append(button)
        return button

    def _run_async(self, start_status: str, worker, on_success, *, status_target: str = "service") -> None:
        if self._busy:
            if status_target == "hand":
                self._hand_status_var.set("hand: busy")
            elif status_target == "servo":
                self._servo_status_var.set("servo: busy")
            elif status_target == "drag":
                self._drag_status_var.set("drag: busy")
            elif status_target == "comfort":
                self._comfort_status_var.set("comfort: busy")
            else:
                self._service_var.set("service: busy")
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
        elif status_target == "servo":
            self._servo_status_var.set(message)
        elif status_target == "drag":
            self._drag_status_var.set(message)
        elif status_target == "comfort":
            self._comfort_status_var.set(message)
        else:
            self._service_var.set(message)

    def _finish_error(self, status_target: str, error: str) -> None:
        for button in self._buttons:
            button.configure(state="normal")
        self._busy = False
        self._set_status(status_target, f"{status_target}: {error}" if status_target != "service" else f"service: {error}")
        self._log.error("[error] status_target=%s error=%s", status_target, error)

    def _finish_success(self, status_target: str, result, on_success) -> None:
        self._log.info("[%s] success: %s", status_target, str(result)[:200])
        on_success(result)
        for button in self._buttons:
            button.configure(state="normal")
        self._busy = False

    def _side(self) -> str:
        return (self._side_var.get() or "right").strip().lower()

    def _hand_model(self) -> HandModel:
        model = (self._hand_model_var.get() or "o6").strip().lower()
        if model == "l20lite":
            return "l20lite"
        if model == "l25":
            return "l25"
        return "o6"

    def _hand_iface(self) -> str:
        return (self._hand_iface_var.get() or "can0").strip()

    def _hand_config(self) -> HandConfig:
        return HandConfig(
            model=self._hand_model(),
            side=self._side(),
            iface=(self._hand_iface_var.get() or "can0").strip() or "can0",
            timeout_ms=float(self._timeout_ms_var.get()),
            settle_ms=float(self._settle_ms_var.get()),
            torque_limit=float(self._torque_limit_var.get()),
            send_torque_before_apply=bool(self._send_torque_before_apply_var.get()),
        )

    def _world_jog_config(self) -> WorldJogConfig:
        return WorldJogConfig(
            step_mm=max(0.1, float(self._step_mm_var.get())),
            speed_scale=max(0.05, min(3.0, float(self._speed_scale_var.get()))),
            max_linear_velocity=max(0.0, float(self._max_linear_velocity_var.get())),
            max_angular_velocity=max(0.0, float(self._max_angular_velocity_var.get())),
            use_impedance=bool(self._use_impedance_var.get()),
        )

    def _servo_config(self) -> ServoConfig:
        return ServoConfig(
            speed_scale=max(0.05, min(3.0, float(self._servo_speed_var.get()))),
            max_linear_velocity=max(0.0, float(self._servo_max_lin_v_var.get())),
            max_angular_velocity=max(0.0, float(self._servo_max_ang_v_var.get())),
            max_acceleration=max(0.0, float(self._servo_max_accel_var.get())),
            use_impedance=bool(self._servo_use_imp_var.get()),
            stiffness=[3000.0, 3000.0, 1500.0, 200.0, 200.0, 200.0],
        )

    def _on_side_change(self) -> None:
        side = self._side()
        self._arm_service = ArmControlService(self._services, side=side)
        self._robot_ip_var.set("192.168.2.160" if side == "left" else "192.168.2.161")
        self._hand_iface_var.set("can1" if side == "left" else "can0")
        self._refresh_pose_list()
        self._refresh_arm_ids()
        self._hand_status_var.set(f"hand: side={side}")
        self._arm_status_var.set(f"arm: side={side}")

    def _on_model_change(self) -> None:
        self._rebuild_hand_sliders()
        self._refresh_pose_list()

    def _rebuild_hand_sliders(self) -> None:
        if self._sliders_frame is None:
            return
        for child in self._sliders_frame.winfo_children():
            child.destroy()
        joints = self._hand_service.hand_joints(self._hand_model())
        self._slider_vars = {joint: tk.DoubleVar(value=100.0) for joint in joints}
        self._sliders_frame.columnconfigure(1, weight=1)
        self._sliders_frame.columnconfigure(6, weight=1)
        half = (len(joints) + 1) // 2
        for index, name in enumerate(joints):
            col_base = 0 if index < half else 5
            row = index if index < half else index - half
            ttk.Label(self._sliders_frame, text=name).grid(row=row, column=col_base, sticky="w")
            ttk.Scale(self._sliders_frame, from_=0.0, to=100.0, orient="horizontal", variable=self._slider_vars[name], length=180).grid(row=row, column=col_base + 1, sticky="ew", padx=(4, 4))
            ttk.Entry(self._sliders_frame, textvariable=self._slider_vars[name], width=5).grid(row=row, column=col_base + 2, sticky="e")
            ttk.Button(self._sliders_frame, text="-", width=2, command=lambda joint=name: self._nudge(joint, -max(0.01, float(self._nudge_step_var.get())))).grid(row=row, column=col_base + 3, sticky="w", padx=(4, 0))
            ttk.Button(self._sliders_frame, text="+", width=2, command=lambda joint=name: self._nudge(joint, max(0.01, float(self._nudge_step_var.get())))).grid(row=row, column=col_base + 4, sticky="w", padx=(2, 0))

    def _nudge(self, joint: str, delta: float) -> None:
        self._slider_vars[joint].set(clamp(self._slider_vars[joint].get() + delta))

    def _poll_joints(self) -> None:
        try:
            bridge = self._services.get_ros_bridge(self._side())
            if bridge is None:
                raise RuntimeError("no bridge")
            deg = bridge.get_latest_joint_deg(max_age_s=1.5)
            if deg is not None and len(deg) == 7:
                for i, value in enumerate(deg):
                    self._joint_reading_vars[i].set(f"{value:.1f}°")
            else:
                for value in self._joint_reading_vars:
                    value.set("-")
        except Exception:
            for value in self._joint_reading_vars:
                value.set("-")
        self.after(500, self._poll_joints)

    def _refresh_state(self) -> None:
        self._log.debug("[arm] refresh_state clicked")
        def on_success(result: ArmStateSnapshot) -> None:
            self._service_var.set(f"service: get_state ok, message={result.service_message}")
            self._joint_var.set("joints: " + (", ".join(f"{value:.3f}" for value in result.joints_rad) if result.joints_rad else "-"))
            self._pose_var.set("pose: " + (", ".join(f"{value:.3f}" for value in result.pose6) if result.pose6 else "-"))
            self._arm_status_var.set(f"arm: side={self._side()}")
            self._log.debug("[arm] refresh_state ok: joints=%s pose=%s", result.joints_rad[:3] if result.joints_rad else None, result.pose6[:3] if result.pose6 else None)

        self._run_async("service: refreshing", self._arm_service.refresh_state, on_success)

    def _toggle_enable(self, enable: bool) -> None:
        action = "enable" if enable else "disable"
        self._log.info("[arm] %s clicked", action)
        def on_success(message: str) -> None:
            self._service_var.set(f"service: {action} ok, message={message}")
            self._arm_status_var.set(f"arm: {action} ok")

        self._run_async(f"service: {action}", lambda: self._arm_service.set_enabled(enable), on_success)

    def _toggle_estop(self, enable: bool) -> None:
        action = "estop" if enable else "recover"
        self._log.info("[arm] %s clicked", action)
        def on_success(message: str) -> None:
            self._service_var.set(f"service: {action} ok, message={message}")
            self._arm_status_var.set(f"arm: {action} ok")

        self._run_async(f"service: {action}", lambda: self._arm_service.set_estop(enable), on_success)

    def _stop_motion(self) -> None:
        self._log.info("[arm] stop_motion clicked")
        def on_success(message: str) -> None:
            self._service_var.set(f"service: stop ok, message={message}")
            self._arm_status_var.set("arm: stopped")

        self._run_async("service: stop", self._arm_service.stop_motion, on_success)

    def _clear_errors(self) -> None:
        self._log.info("[arm] clear_errors clicked")
        def on_success(message: str) -> None:
            self._service_var.set(f"service: clear ok, message={message}")
            self._arm_status_var.set("arm: cleared")

        self._run_async("service: clear", self._arm_service.clear_errors, on_success)

    def _toggle_collision(self) -> None:
        enable = bool(self._collision_var.get())
        self._log.info("[arm] collision toggle: enable=%s", enable)
        def on_success(message: str) -> None:
            self._service_var.set(f"service: collision ok, message={message}")
            self._arm_status_var.set(f"arm: collision {'ON' if enable else 'OFF'}")

        self._run_async("service: collision", lambda: self._arm_service.set_collision_detection(enable), on_success)

    def _apply_joints(self) -> None:
        joints = [float(self._joint_vars[idx].get()) for idx in range(7)]
        self._log.info("[arm] apply_joints: joints=%s", joints[:3] if joints else None)
        def on_success(message: str) -> None:
            self._service_var.set(f"service: {message}")

        self._run_async("service: moving", lambda: self._arm_service.goto_joint_positions(joints, speed_scale=float(self._arm_speed_var.get())), on_success)

    def _fill_joints_from_reading(self) -> None:
        try:
            bridge = self._services.get_ros_bridge(self._side())
            rad = bridge.get_latest_joint_rad(max_age_s=1.5)
            if rad is not None and len(rad) == 7:
                for idx, value in enumerate(rad):
                    self._joint_vars[idx].set(float(value))
                self._service_var.set("service: filled from live reading")
            else:
                self._service_var.set("service: no fresh joint reading")
        except Exception as exc:
            self._service_var.set(f"service: fill failed ({exc})")

    def _arm_bank_path(self) -> Path:
        return self._services.paths.ws_root / "arm_preset" / f"arm_poses_{self._side()}.json"

    def _refresh_arm_ids(self) -> None:
        if self._arm_ids_list is None:
            return
        try:
            bank = load_arm_bank(self._arm_bank_path())
            ids = list(bank.keys())
            ids.sort(key=lambda value: int(value) if str(value).isdigit() else 10**9)
            self._arm_ids_list.delete(0, tk.END)
            for value in ids:
                self._arm_ids_list.insert(tk.END, str(value))
            self._arm_status_var.set(f"arm: {len(ids)} presets")
        except Exception as exc:
            self._arm_status_var.set(f"arm: preset list failed ({exc})")

    def _on_arm_select(self) -> None:
        if self._arm_ids_list is None:
            return
        selection = self._arm_ids_list.curselection()
        if not selection:
            return
        self._arm_selected_id_var.set(str(self._arm_ids_list.get(selection[0])))

    def _arm_select_id(self, preset_id: str) -> None:
        if self._arm_ids_list is None:
            self._arm_selected_id_var.set(preset_id)
            return
        items = self._arm_ids_list.get(0, tk.END)
        for index, item in enumerate(items):
            if str(item) == str(preset_id):
                self._arm_ids_list.selection_clear(0, tk.END)
                self._arm_ids_list.selection_set(index)
                self._arm_ids_list.see(index)
                self._arm_selected_id_var.set(preset_id)
                return
        self._arm_selected_id_var.set(preset_id)

    def _arm_prev(self) -> None:
        if self._arm_ids_list is None:
            return
        selection = self._arm_ids_list.curselection()
        if not selection:
            return
        index = max(0, int(selection[0]) - 1)
        new_id = str(self._arm_ids_list.get(index))
        self._log.info("[arm] arm_prev: selecting id=%s", new_id)
        self._arm_select_id(new_id)

    def _arm_next(self) -> None:
        if self._arm_ids_list is None:
            return
        selection = self._arm_ids_list.curselection()
        if not selection:
            return
        index = min(self._arm_ids_list.size() - 1, int(selection[0]) + 1)
        new_id = str(self._arm_ids_list.get(index))
        self._log.info("[arm] arm_next: selecting id=%s", new_id)
        self._arm_select_id(new_id)

    def _arm_record(self) -> None:
        def worker() -> tuple[str, str]:
            joints, pose_dict, source = self._arm_service.current_state_record()
            path = self._arm_bank_path()
            bank = load_arm_bank(path)
            preset_id = next_arm_id(bank)
            bank[preset_id] = make_arm_bank_record(joints, pose_dict)
            save_arm_bank(path, bank)
            return preset_id, source

        def on_success(result: tuple[str, str]) -> None:
            preset_id, source = result
            self._refresh_arm_ids()
            self._arm_select_id(preset_id)
            self._arm_status_var.set(f"arm: recorded id={preset_id} [{source}]")

        self._run_async("service: arm record", worker, on_success)

    def _arm_execute(self) -> None:
        preset_id = (self._arm_selected_id_var.get() or "").strip()
        if not preset_id:
            self._arm_status_var.set("arm: no preset id")
            return
        self._log.info("[arm] arm_execute: preset_id=%s", preset_id)

        def worker() -> str:
            bank = load_arm_bank(self._arm_bank_path())
            record = bank.get(preset_id)
            if record is None:
                raise RuntimeError(f"preset id={preset_id} not found")
            joints = list(record.get("joint_positions", []))
            if len(joints) != 7:
                raise RuntimeError(f"preset id={preset_id} has invalid joint count")
            return self._arm_service.goto_joint_positions(joints, speed_scale=float(self._arm_speed_var.get()))

        def on_success(message: str) -> None:
            self._arm_status_var.set(f"arm: execute id={preset_id} ok ({message})")

        self._run_async("service: arm execute", worker, on_success)

    def _arm_run(self) -> None:
        seq_text = (self._arm_seq_var.get() or "").strip()
        tokens = _parse_seq(seq_text)
        if not tokens:
            self._arm_status_var.set("arm: empty seq")
            return
        self._log.info("[arm] arm_run: seq=%s tokens=%s", seq_text, tokens)

        def worker() -> str:
            bank = load_arm_bank(self._arm_bank_path())
            speed = float(self._arm_speed_var.get())
            for preset_id in tokens:
                record = bank.get(str(preset_id))
                if record is None:
                    raise RuntimeError(f"preset id={preset_id} not found")
                joints = list(record.get("joint_positions", []))
                if len(joints) != 7:
                    raise RuntimeError(f"preset id={preset_id} has invalid joint count")
                self._arm_service.goto_joint_positions(joints, speed_scale=speed)
            return seq_text

        def on_success(result: str) -> None:
            self._arm_status_var.set(f"arm: run ok ({result})")

        self._run_async("service: arm run", worker, on_success)

    def _arm_delete(self) -> None:
        preset_id = (self._arm_selected_id_var.get() or "").strip()
        if not preset_id:
            self._arm_status_var.set("arm: no preset id")
            return
        self._log.info("[arm] arm_delete: preset_id=%s", preset_id)

        def worker() -> str:
            path = self._arm_bank_path()
            bank = load_arm_bank(path)
            bank.pop(preset_id, None)
            save_arm_bank(path, bank)
            return preset_id

        def on_success(result: str) -> None:
            self._refresh_arm_ids()
            self._arm_selected_id_var.set("")
            self._arm_status_var.set(f"arm: deleted id={result}")

        self._run_async("service: arm delete", worker, on_success)

    def _arm_save_json(self) -> None:
        path = self._arm_bank_path()
        self._log.info("[arm] arm_save_json: path=%s", path)

        def on_success(_result: None) -> None:
            self._arm_status_var.set(f"arm: saved {path.name}")

        def worker() -> None:
            bank = load_arm_bank(path)
            save_arm_bank(path, bank)

        self._run_async("service: arm save", worker, on_success)

    def _arm_load_json(self) -> None:
        path = self._arm_bank_path()
        self._log.info("[arm] arm_load_json: path=%s", path)

        def on_success(_result: None) -> None:
            self._refresh_arm_ids()
            self._arm_status_var.set(f"arm: loaded {path.name}")

        def worker() -> None:
            if path.exists():
                load_arm_bank(path)

        self._run_async("service: arm load", worker, on_success)

    def _world_jog(self, axis: str, direction: int) -> None:
        sign = "+" if int(direction) >= 0 else "-"
        self._log.info("[arm] world_jog axis=%s direction=%s", axis, sign)
        def on_success(position_xyz: list[float]) -> None:
            self._world_status_var.set(f"world jog: {axis}{sign} -> ({position_xyz[0]:.4f}, {position_xyz[1]:.4f}, {position_xyz[2]:.4f})")
            self._arm_status_var.set("arm: jog ok")

        self._world_status_var.set(f"world jog: moving {axis}{sign}")
        self._run_async(f"service: jog {axis}{sign}", lambda: self._arm_service.world_jog(axis, direction, self._world_jog_config()), on_success)

    def _servo_start(self) -> None:
        seq_text = (self._servo_seq_var.get() or "").strip()
        tokens = _parse_seq(seq_text)
        if not tokens:
            self._servo_status_var.set("servo: empty seq")
            return
        self._log.info("[arm] servo_start seq=%s tokens=%s", seq_text, tokens)

        def worker() -> str:
            bank = load_arm_bank(self._arm_bank_path())
            config = self._servo_config()
            self._servo_stop_evt.clear()
            for preset_id in tokens:
                if self._servo_stop_evt.is_set():
                    break
                record = bank.get(str(preset_id))
                if record is None:
                    raise RuntimeError(f"id={preset_id} not in bank")
                pose_dict = record.get("cartesian_pose")
                if not isinstance(pose_dict, dict):
                    raise RuntimeError(f"id={preset_id} has no cartesian_pose")
                self._arm_service.servo_move_segment(pose_dict_to_pose6(pose_dict), config)
            return seq_text

        def on_success(result: str) -> None:
            self._servo_status_var.set(f"servo: done ({result})")
            self._arm_status_var.set("arm: servo done")

        self._run_async("servo: starting", worker, on_success, status_target="servo")

    def _servo_stop(self) -> None:
        self._log.info("[arm] servo_stop clicked")
        self._servo_stop_evt.set()
        try:
            self._arm_service.stop_motion()
            self._servo_status_var.set("servo: stop requested")
        except Exception as exc:
            self._log.error("[arm] servo_stop: failed: %s", exc)
            self._servo_status_var.set(f"servo: stop failed ({exc})")

    def _rtfollow_start(self) -> None:
        seq = (self._arm_seq_var.get() or "").strip()
        if not seq:
            self._arm_status_var.set("arm: empty seq")
            return
        self._log.info("[arm] rtfollow_start: seq=%s", seq)

        def on_success(message: str) -> None:
            self._arm_status_var.set(f"arm: rtfollow started ({seq})")
            self._service_var.set(f"service: {message}")

        def worker() -> str:
            speed = max(0.0, min(1.0, float(self._arm_speed_var.get())))
            return self._arm_service.rt_follow_start(seq, float(self._rtfollow_hz_var.get()), float(self._rtfollow_seg_s_var.get()), float(self._rtfollow_state_ms_var.get()), speed)

        self._run_async("service: rtfollow", worker, on_success)

    def _rtfollow_stop(self) -> None:
        self._log.info("[arm] rtfollow_stop clicked")
        def on_success(message: str) -> None:
            self._arm_status_var.set("arm: rtfollow stopped")
            self._service_var.set(f"service: {message}")

        self._run_async("service: rtfollow stop", self._arm_service.rt_follow_stop, on_success)

    def _xcore_import(self):
        if self._xcore_mod is not None:
            return self._xcore_mod
        ws = self._services.paths.ws_root
        sdk_paths = (
            ws / "src" / "dexbot_bottom_layer" / "dexbot_bottom_layer" / "xcoresdk_python-v0.5.1.ar_12",
            ws / "src" / "dexbot_bottom_layer" / "dexbot_bottom_layer" / "xcoresdk_python-v0.5.1.ar_12" / "Release",
            ws / "src" / "dexbot_bottom_layer" / "dexbot_bottom_layer" / "xcoresdk_python-v0.5.1.ar_12" / "Release" / "linux",
        )
        for path in sdk_paths:
            text = str(path)
            if path.is_dir() and text not in sys.path:
                sys.path.insert(0, text)
        from Release.linux import xCoreSDK_python

        self._xcore_mod = xCoreSDK_python
        return self._xcore_mod

    def _xcore_get_robot(self):
        if self._xcore_robot is not None:
            return self._xcore_robot
        xcore = self._xcore_import()
        robot_ctor = getattr(xcore, (self._robot_class_var.get() or "xMateErProRobot").strip(), None)
        if robot_ctor is None:
            raise RuntimeError(f"unknown robot class: {self._robot_class_var.get()}")
        self._xcore_robot = robot_ctor((self._robot_ip_var.get() or "").strip())
        return self._xcore_robot

    def _drag_enable(self) -> None:
        self._log.info("[arm] drag_enable clicked")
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
            last_message = "enableDrag failed"
            for space, drag_type, enable_btn in trials:
                tmp: dict = {}
                robot.enableDrag(space, drag_type, tmp, enable_btn)
                if tmp.get("ec", -1) == 0:
                    return "drag enabled"
                last_message = str(tmp.get("message", "enableDrag failed"))
            raise RuntimeError(last_message)

        self._run_async("drag: enabling", worker, lambda message: self._drag_status_var.set(f"drag: {message}"), status_target="drag")

    def _drag_disable(self) -> None:
        self._log.info("[arm] drag_disable clicked")
        def worker() -> str:
            robot = self._xcore_get_robot()
            ec: dict = {}
            robot.disableDrag(ec)
            return "drag disabled"

        self._run_async("drag: disabling", worker, lambda message: self._drag_status_var.set(f"drag: {message}"), status_target="drag")

    def _drag_record_start(self) -> None:
        self._log.info("[arm] drag_record_start clicked")
        def worker() -> str:
            robot = self._xcore_get_robot()
            ec: dict = {}
            robot.startRecordPath(10, ec)
            return "record started"

        self._run_async("drag: rec start", worker, lambda message: self._drag_status_var.set(f"drag: {message}"), status_target="drag")

    def _drag_record_stop(self) -> None:
        self._log.info("[arm] drag_record_stop clicked")
        def worker() -> str:
            robot = self._xcore_get_robot()
            ec: dict = {}
            robot.stopRecordPath(ec)
            return "record stopped"

        self._run_async("drag: rec stop", worker, lambda message: self._drag_status_var.set(f"drag: {message}"), status_target="drag")

    def _drag_save(self) -> None:
        name = (self._drag_name_var.get() or "").strip()
        if not name:
            self._drag_status_var.set("drag: empty name")
            return
        self._log.info("[arm] drag_save name=%s", name)
        def worker() -> str:
            robot = self._xcore_get_robot()
            ec: dict = {}
            robot.saveRecordPath(name, ec)
            return f"saved {name}"

        self._run_async("drag: saving", worker, lambda message: self._drag_status_var.set(f"drag: {message}"), status_target="drag")

    def _drag_cancel(self) -> None:
        self._log.info("[arm] drag_cancel clicked")
        def worker() -> str:
            robot = self._xcore_get_robot()
            ec: dict = {}
            robot.cancelRecordPath(ec)
            return "canceled"

        self._run_async("drag: cancel", worker, lambda message: self._drag_status_var.set(f"drag: {message}"), status_target="drag")

    def _comfort_start(self) -> None:
        self._log.info("[arm] comfort_start clicked")
        params = ComfortParams(
            margins_deg=[float(value.get()) for value in self._comfort_margin_vars],
            max_iterations=int(self._comfort_max_iter_var.get()),
            learning_rate=float(self._comfort_lr_var.get()),
            weight_limit=float(self._comfort_wlimit_var.get()),
            weight_mid=float(self._comfort_wmid_var.get()),
            weight_smooth=float(self._comfort_wsmooth_var.get()),
            pose_tolerance_m=float(self._comfort_tol_m_var.get()),
            pose_tolerance_rad=float(self._comfort_tol_rad_var.get()),
            speed=float(self._comfort_speed_var.get()),
            zone_mm=float(self._comfort_zone_var.get()),
        )

        def on_success(result: dict) -> None:
            before = result["min_distance_before_deg"]
            after = result["min_distance_after_deg"]
            iterations = result["iterations"]
            all_satisfied = result["all_satisfied"]
            text = f"OK: {before:.1f}deg -> {after:.1f}deg ({iterations}iter)"
            if not all_satisfied:
                text += " | not all satisfied"
            self._comfort_status_var.set(text)

        self._run_async("comfort: optimizing", lambda: self._arm_service.optimize_joint_comfort(params), on_success, status_target="comfort")

    def _comfort_open_params(self) -> None:
        if self._comfort_window is not None:
            try:
                self._comfort_window.lift()
            except Exception:
                pass
            return
        win = tk.Toplevel(self)
        win.title("Comfort Parameters")
        self._comfort_window = win
        win.protocol("WM_DELETE_WINDOW", lambda: self._on_comfort_close(win))
        frm = ttk.Frame(win, padding=10)
        frm.grid(row=0, column=0, sticky="nsew")
        margins = ttk.LabelFrame(frm, text="Safety Margins (deg)", padding=10)
        margins.grid(row=0, column=0, sticky="ew")
        for idx in range(7):
            ttk.Label(margins, text=f"J{idx + 1}").grid(row=0, column=idx, sticky="w")
            ttk.Entry(margins, textvariable=self._comfort_margin_vars[idx], width=6).grid(row=1, column=idx, sticky="w")
        opt = ttk.LabelFrame(frm, text="Optimization", padding=10)
        opt.grid(row=1, column=0, sticky="ew", pady=(10, 0))
        fields = (
            ("max_iter", self._comfort_max_iter_var),
            ("lr", self._comfort_lr_var),
            ("w_limit", self._comfort_wlimit_var),
            ("w_mid", self._comfort_wmid_var),
            ("w_smooth", self._comfort_wsmooth_var),
        )
        for idx, (label, var) in enumerate(fields):
            ttk.Label(opt, text=label).grid(row=idx // 2, column=(idx % 2) * 2, sticky="w", pady=(0 if idx < 2 else 6, 0))
            ttk.Entry(opt, textvariable=var, width=10).grid(row=idx // 2, column=(idx % 2) * 2 + 1, sticky="w", padx=(8, 12), pady=(0 if idx < 2 else 6, 0))
        tol = ttk.LabelFrame(frm, text="Tolerance + Motion", padding=10)
        tol.grid(row=2, column=0, sticky="ew", pady=(10, 0))
        entries = (
            ("pose_tol_m", self._comfort_tol_m_var),
            ("pose_tol_rad", self._comfort_tol_rad_var),
            ("speed%", self._comfort_speed_var),
            ("zone_mm", self._comfort_zone_var),
        )
        for idx, (label, var) in enumerate(entries):
            ttk.Label(tol, text=label).grid(row=idx // 2, column=(idx % 2) * 2, sticky="w", pady=(0 if idx < 2 else 6, 0))
            ttk.Entry(tol, textvariable=var, width=10).grid(row=idx // 2, column=(idx % 2) * 2 + 1, sticky="w", padx=(8, 12), pady=(0 if idx < 2 else 6, 0))
        ttk.Button(frm, text="Close", command=lambda: self._on_comfort_close(win)).grid(row=3, column=0, sticky="e", pady=(10, 0))

    def _on_comfort_close(self, win: tk.Toplevel) -> None:
        self._comfort_window = None
        win.destroy()

    def _hand_angles(self) -> list[float]:
        return [clamp(self._slider_vars[joint].get()) for joint in self._hand_service.hand_joints(self._hand_model())]

    def _hand_connect(self) -> None:
        self._log.info("[hand] connect clicked: side=%s model=%s iface=%s", self._side(), self._hand_model(), self._hand_iface())
        self._run_async("hand: connecting", lambda: self._hand_service.connect(self._hand_config()), lambda message: self._hand_status_var.set(f"hand: {message}"), status_target="hand")

    def _hand_disconnect(self) -> None:
        self._log.info("[hand] disconnect clicked")
        self._run_async("hand: disconnecting", self._hand_service.disconnect, lambda message: self._hand_status_var.set(f"hand: {message}"), status_target="hand")

    def _hand_open(self) -> None:
        self._log.info("[hand] open clicked")
        self._run_async("hand: opening", lambda: self._hand_service.apply_angles(self._hand_config(), [100.0] * self._hand_service.hand_dof(self._hand_model())), lambda message: self._hand_status_var.set(f"hand: {message}"), status_target="hand")

    def _hand_close(self) -> None:
        self._log.info("[hand] close clicked")
        self._run_async("hand: closing", lambda: self._hand_service.apply_angles(self._hand_config(), [0.0] * self._hand_service.hand_dof(self._hand_model())), lambda message: self._hand_status_var.set(f"hand: {message}"), status_target="hand")

    def _hand_apply(self) -> None:
        angles = self._hand_angles()
        self._log.info("[hand] apply clicked: angles=%s", angles[:6] if angles else None)
        self._run_async("hand: applying", lambda: self._hand_service.apply_angles(self._hand_config(), angles), lambda message: self._hand_status_var.set(f"hand: {message}"), status_target="hand")

    def _hand_readback(self) -> None:
        self._log.info("[hand] readback clicked")
        def on_success(angles: list[float]) -> None:
            self._log.info("[hand] readback ok: angles=%s", angles[:6] if angles else None)
            for joint, value in zip(self._hand_service.hand_joints(self._hand_model()), angles):
                self._slider_vars[joint].set(clamp(value))
            self._hand_status_var.set("hand: readback ok")

        self._run_async("hand: reading", lambda: self._hand_service.readback_angles(self._hand_config()), on_success, status_target="hand")

    def _refresh_pose_list(self) -> None:
        if self._pose_list is None:
            return
        self._pose_list.delete(0, tk.END)
        for path in self._hand_service.list_pose_files(self._hand_model(), self._side()):
            self._pose_list.insert(tk.END, path.name)

    def _selected_pose_path(self) -> Path | None:
        if self._pose_list is None:
            return None
        selection = self._pose_list.curselection()
        if not selection:
            return None
        files = self._hand_service.list_pose_files(self._hand_model(), self._side())
        index = int(selection[0])
        if index < 0 or index >= len(files):
            return None
        return files[index]

    def _hand_save_pose(self) -> None:
        def on_success(filename: str) -> None:
            self._refresh_pose_list()
            self._hand_status_var.set(f"hand: saved {filename}")

        self._run_async("hand: saving", lambda: self._hand_service.save_pose(self._hand_config(), self._hand_angles(), self._note_var.get().strip() or None), on_success, status_target="hand")

    def _hand_load_pose(self) -> None:
        path = self._selected_pose_path()
        if path is None:
            self._hand_status_var.set("hand: no pose selected")
            return

        def on_success(angles: list[float]) -> None:
            for joint, value in zip(self._hand_service.hand_joints(self._hand_model()), angles):
                self._slider_vars[joint].set(clamp(value))
            self._hand_status_var.set(f"hand: loaded {path.name}")

        self._run_async("hand: loading", lambda: self._hand_service.load_pose(path, self._hand_model()), on_success, status_target="hand")

    def _hand_load_and_apply(self) -> None:
        path = self._selected_pose_path()
        if path is None:
            self._hand_status_var.set("hand: no pose selected")
            return

        def worker() -> tuple[list[float], str]:
            angles = self._hand_service.load_pose(path, self._hand_model())
            message = self._hand_service.apply_angles(self._hand_config(), angles)
            return angles, message

        def on_success(result: tuple[list[float], str]) -> None:
            angles, message = result
            for joint, value in zip(self._hand_service.hand_joints(self._hand_model()), angles):
                self._slider_vars[joint].set(clamp(value))
            self._hand_status_var.set(f"hand: {message} {path.name}")

        self._run_async("hand: load+apply", worker, on_success, status_target="hand")

    def _hand_delete_pose(self) -> None:
        path = self._selected_pose_path()
        if path is None:
            self._hand_status_var.set("hand: no pose selected")
            return
        self._run_async("hand: deleting", lambda: self._hand_service.delete_pose(path), lambda filename: (self._refresh_pose_list(), self._hand_status_var.set(f"hand: deleted {filename}")), status_target="hand")

    def _hand_seq_run(self) -> None:
        seq_text = (self._hand_seq_var.get() or "").strip()
        tokens = _parse_seq(seq_text)
        if not tokens:
            self._hand_status_var.set("hand: empty seq")
            return
        files = {path.stem: path for path in self._hand_service.list_pose_files(self._hand_model(), self._side())}

        def worker() -> str:
            for token in tokens:
                path = files.get(token)
                if path is None:
                    raise RuntimeError(f"hand pose not found: {token}")
                angles = self._hand_service.load_pose(path, self._hand_model())
                self._hand_service.apply_angles(self._hand_config(), angles)
            return seq_text

        self._run_async("hand: seq run", worker, lambda result: self._hand_status_var.set(f"hand: seq done ({result})"), status_target="hand")
