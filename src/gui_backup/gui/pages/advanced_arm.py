"""Advanced Arm controls: Servo Mode, RT Follow, Drag SDK, Comfort, Collision."""

from __future__ import annotations

import threading
import tkinter as tk
from tkinter import ttk

from config.modes import AppMode
from services.arm.control import (
    ArmControlService,
    ComfortParams,
    ServoConfig,
    _parse_seq,
    load_arm_bank,
)
from services.hand.control import HandConfig, HandControlService
from services.registry import ServiceRegistry


class AdvancedArmPage(ttk.Frame):
    def __init__(self, parent: ttk.Notebook, services: ServiceRegistry, mode: AppMode) -> None:
        super().__init__(parent, padding=8)
        self._services = services
        self._mode = mode
        self._arm_service = ArmControlService(services)
        self._hand_service = HandControlService(services.paths.ws_root)
        self._busy = False
        self._arm_status_var = tk.StringVar(value="arm: ready")
        self._servo_status_var = tk.StringVar(value="servo: idle")
        self._comfort_status_var = tk.StringVar(value="comfort: idle")
        self._drag_status_var = tk.StringVar(value="drag: idle")
        self._collision_var = tk.BooleanVar(value=False)
        self._buttons: list[ttk.Button] = []

        self._arm_seq_var = tk.StringVar(value="1-3")
        self._arm_speed_var = tk.DoubleVar(value=0.4)
        self._servo_seq_var = tk.StringVar(value="1-3")
        self._servo_speed_var = tk.DoubleVar(value=0.55)
        self._servo_max_lin_v_var = tk.DoubleVar(value=0.10)
        self._servo_max_ang_v_var = tk.DoubleVar(value=0.45)
        self._servo_max_accel_var = tk.DoubleVar(value=0.22)
        self._servo_use_imp_var = tk.BooleanVar(value=False)
        self._servo_imp_btn_var = tk.StringVar(value="Impedance: OFF")
        self._rtfollow_hz_var = tk.DoubleVar(value=200.0)
        self._rtfollow_seg_s_var = tk.DoubleVar(value=0.6)
        self._rtfollow_state_ms_var = tk.DoubleVar(value=200.0)
        self._robot_ip_var = tk.StringVar(value="192.168.2.84")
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
        self._comfort_window: tk.Toplevel | None = None
        self._servo_thread: threading.Thread | None = None
        self._servo_stop_evt = threading.Event()
        self._xcore_robot = None
        self._xcore_mod = None
        self._arm_motion_lock = threading.Lock()

        self._build_ui()

    def _build_ui(self) -> None:
        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)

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

        row = 0

        arm = ttk.LabelFrame(content, text="Arm", padding=8)
        arm.grid(row=row, column=0, sticky="ew", pady=(0, 6))
        arm.columnconfigure(0, weight=1)
        self._add_button(arm, "Enable", lambda: self._arm_enable(True)).grid(row=0, column=0, sticky="ew")
        self._add_button(arm, "Disable", lambda: self._arm_enable(False)).grid(row=0, column=1, sticky="ew", padx=(4, 0))
        self._add_button(arm, "Clear", self._arm_clear).grid(row=0, column=2, sticky="ew", padx=(4, 0))
        self._add_button(arm, "E-Stop", self._arm_estop).grid(row=0, column=3, sticky="ew", padx=(4, 0))
        self._add_button(arm, "Stop Motion", self._arm_stop_motion).grid(row=0, column=4, sticky="ew", padx=(4, 0))
        ttk.Checkbutton(arm, text="Collision", variable=self._collision_var, command=self._toggle_collision).grid(row=0, column=5, sticky="w", padx=(8, 0))
        ttk.Label(arm, textvariable=self._arm_status_var).grid(row=0, column=6, sticky="e", padx=(8, 0))

        row += 1
        servo = ttk.LabelFrame(content, text="Servo Mode (RT Cartesian segment/path)", padding=8)
        servo.grid(row=row, column=0, sticky="ew", pady=(0, 6))
        servo.columnconfigure(1, weight=1)
        ttk.Label(servo, text="seq").grid(row=0, column=0, sticky="w")
        ttk.Entry(servo, textvariable=self._servo_seq_var).grid(row=0, column=1, sticky="ew", padx=(8, 8))
        self._add_button(servo, "Start", self._servo_start).grid(row=0, column=2, sticky="e")
        self._add_button(servo, "Stop", self._servo_stop).grid(row=0, column=3, sticky="e", padx=(4, 0))
        ttk.Label(servo, text="speed").grid(row=1, column=0, sticky="w", pady=(6, 0))
        ttk.Entry(servo, textvariable=self._servo_speed_var, width=8).grid(row=1, column=1, sticky="w", padx=(8, 8), pady=(6, 0))
        ttk.Label(servo, text="max_lin_v").grid(row=1, column=2, sticky="w", pady=(6, 0))
        ttk.Entry(servo, textvariable=self._servo_max_lin_v_var, width=8).grid(row=1, column=3, sticky="w", padx=(4, 0), pady=(6, 0))
        ttk.Label(servo, text="max_ang_v").grid(row=2, column=0, sticky="w", pady=(6, 0))
        ttk.Entry(servo, textvariable=self._servo_max_ang_v_var, width=8).grid(row=2, column=1, sticky="w", padx=(8, 8), pady=(6, 0))
        ttk.Label(servo, text="max_accel").grid(row=2, column=2, sticky="w", pady=(6, 0))
        ttk.Entry(servo, textvariable=self._servo_max_accel_var, width=8).grid(row=2, column=3, sticky="w", padx=(4, 0), pady=(6, 0))
        ttk.Button(servo, textvariable=self._servo_imp_btn_var, command=self._servo_toggle_imp).grid(row=1, column=4, rowspan=2, sticky="e", padx=(8, 0))
        ttk.Label(servo, textvariable=self._servo_status_var).grid(row=3, column=0, columnspan=5, sticky="w", pady=(6, 0))

        row += 1
        rtfollow = ttk.LabelFrame(content, text="RT Follow", padding=8)
        rtfollow.grid(row=row, column=0, sticky="ew", pady=(0, 6))
        rtfollow.columnconfigure(1, weight=1)
        ttk.Label(rtfollow, text="seq").grid(row=0, column=0, sticky="w")
        ttk.Entry(rtfollow, textvariable=self._arm_seq_var).grid(row=0, column=1, sticky="ew", padx=(8, 8))
        self._add_button(rtfollow, "Start", self._rtfollow_start).grid(row=0, column=2, sticky="e")
        self._add_button(rtfollow, "Stop", self._rtfollow_stop).grid(row=0, column=3, sticky="e", padx=(4, 0))
        ttk.Label(rtfollow, text="hz").grid(row=1, column=0, sticky="w", pady=(6, 0))
        ttk.Entry(rtfollow, textvariable=self._rtfollow_hz_var, width=8).grid(row=1, column=1, sticky="w", padx=(8, 8), pady=(6, 0))
        ttk.Label(rtfollow, text="seg_s").grid(row=1, column=2, sticky="w", pady=(6, 0))
        ttk.Entry(rtfollow, textvariable=self._rtfollow_seg_s_var, width=8).grid(row=1, column=3, sticky="w", padx=(4, 0), pady=(6, 0))
        ttk.Label(rtfollow, text="state_ms").grid(row=2, column=0, sticky="w", pady=(6, 0))
        ttk.Entry(rtfollow, textvariable=self._rtfollow_state_ms_var, width=8).grid(row=2, column=1, sticky="w", padx=(8, 8), pady=(6, 0))
        ttk.Label(rtfollow, text="speed%").grid(row=2, column=2, sticky="w", pady=(6, 0))
        ttk.Entry(rtfollow, textvariable=self._arm_speed_var, width=8).grid(row=2, column=3, sticky="w", padx=(4, 0), pady=(6, 0))

        row += 1
        drag = ttk.LabelFrame(content, text="Drag (xCoreSDK direct)", padding=8)
        drag.grid(row=row, column=0, sticky="ew", pady=(0, 6))
        drag.columnconfigure(1, weight=1)
        ttk.Label(drag, text="ip").grid(row=0, column=0, sticky="w")
        ttk.Entry(drag, textvariable=self._robot_ip_var, width=14).grid(row=0, column=1, sticky="w", padx=(8, 8))
        ttk.Label(drag, text="class").grid(row=0, column=2, sticky="w")
        ttk.Combobox(drag, textvariable=self._robot_class_var, values=("xMateErProRobot", "xMateRobot", "xMateCr5Robot"), width=14, state="readonly").grid(row=0, column=3, sticky="w", padx=(8, 8))
        self._add_button(drag, "Drag ON", self._drag_enable).grid(row=1, column=0, sticky="ew")
        self._add_button(drag, "Drag OFF", self._drag_disable).grid(row=1, column=1, sticky="ew", padx=(4, 0))
        self._add_button(drag, "Rec Start", self._drag_record_start).grid(row=1, column=2, sticky="ew", padx=(8, 0))
        self._add_button(drag, "Rec Stop", self._drag_record_stop).grid(row=1, column=3, sticky="ew", padx=(4, 0))
        ttk.Label(drag, text="name").grid(row=2, column=0, sticky="w", pady=(6, 0))
        ttk.Entry(drag, textvariable=self._drag_name_var, width=10).grid(row=2, column=1, sticky="w", padx=(8, 8), pady=(6, 0))
        self._add_button(drag, "Save", self._drag_save).grid(row=2, column=2, sticky="ew", padx=(8, 0))
        self._add_button(drag, "Cancel", self._drag_cancel).grid(row=2, column=3, sticky="ew", padx=(4, 0))
        ttk.Label(drag, textvariable=self._drag_status_var).grid(row=3, column=0, columnspan=4, sticky="w", pady=(6, 0))

        row += 1
        comfort = ttk.LabelFrame(content, text="Comfort (Joint Optimization)", padding=8)
        comfort.grid(row=row, column=0, sticky="ew", pady=(0, 6))
        comfort.columnconfigure(0, weight=1)
        self._add_button(comfort, "Optimize", self._comfort_start).grid(row=0, column=0, sticky="ew")
        self._add_button(comfort, "Parameters", self._comfort_open_params).grid(row=0, column=1, sticky="ew", padx=(8, 0))
        ttk.Label(comfort, textvariable=self._comfort_status_var).grid(row=1, column=0, columnspan=2, sticky="w", pady=(6, 0))

        content.columnconfigure(0, weight=1)

    def _add_button(self, parent, text: str, command) -> ttk.Button:
        btn = ttk.Button(parent, text=text, command=command)
        self._buttons.append(btn)
        return btn

    def _run_async(self, start_status: str, worker, on_success, status_var: tk.StringVar) -> None:
        if self._busy:
            status_var.set("busy")
            return
        self._busy = True
        for btn in self._buttons:
            btn.configure(state="disabled")
        status_var.set(start_status)

        def _target():
            try:
                result = worker()
            except Exception as exc:
                self.after(0, lambda err=str(exc): self._finish_error(status_var, err))
                return
            self.after(0, lambda: self._finish_success(status_var, result, on_success))

        threading.Thread(target=_target, daemon=True).start()

    def _finish_error(self, status_var: tk.StringVar, error: str) -> None:
        for btn in self._buttons:
            btn.configure(state="normal")
        self._busy = False
        status_var.set(error)

    def _finish_success(self, status_var: tk.StringVar, result, on_success) -> None:
        on_success(result)
        for btn in self._buttons:
            btn.configure(state="normal")
        self._busy = False

    def _arm_bank_path(self) -> str:
        side = "right"
        return str(self._services.paths.ws_root / f"arm_preset/arm_poses_{side}.json")

    def _arm_enable(self, enable: bool) -> None:
        action = "enable" if enable else "disable"

        def on_success(msg: str) -> None:
            self._arm_status_var.set(f"arm: {action} ok")

        def worker() -> str:
            return self._arm_service.set_enabled(enable)

        self._run_async(action, worker, on_success, self._arm_status_var)

    def _arm_clear(self) -> None:
        def on_success(msg: str) -> None:
            self._arm_status_var.set("arm: cleared")

        def worker() -> str:
            return self._arm_service.clear_errors()

        self._run_async("clear", worker, on_success, self._arm_status_var)

    def _arm_estop(self) -> None:
        def on_success(msg: str) -> None:
            self._arm_status_var.set("arm: estop")

        def worker() -> str:
            return self._arm_service.set_estop(True)

        self._run_async("estop", worker, on_success, self._arm_status_var)

    def _arm_stop_motion(self) -> None:
        def on_success(msg: str) -> None:
            self._arm_status_var.set("arm: stopped")

        def worker() -> str:
            return self._arm_service.stop_motion()

        self._run_async("stop", worker, on_success, self._arm_status_var)

    def _toggle_collision(self) -> None:
        enable = bool(self._collision_var.get())

        def on_success(msg: str) -> None:
            self._arm_status_var.set(f"arm: collision {'ON' if enable else 'OFF'}")

        def worker() -> str:
            return self._arm_service.set_collision_detection(enable)

        self._run_async(f"collision {'ON' if enable else 'OFF'}", worker, on_success, self._arm_status_var)

    def _servo_toggle_imp(self) -> None:
        enabled = not bool(self._servo_use_imp_var.get())
        self._servo_use_imp_var.set(enabled)
        self._servo_imp_btn_var.set(f"Impedance: {'ON' if enabled else 'OFF'}")

    def _servo_start(self) -> None:
        seq_text = (self._servo_seq_var.get() or "").strip()
        tokens = _parse_seq(seq_text)
        if not tokens:
            self._servo_status_var.set("servo: empty seq")
            return

        config = ServoConfig(
            speed_scale=max(0.05, min(3.0, float(self._servo_speed_var.get()))),
            max_linear_velocity=max(0.0, float(self._servo_max_lin_v_var.get())),
            max_angular_velocity=max(0.0, float(self._servo_max_ang_v_var.get())),
            max_acceleration=max(0.0, float(self._servo_max_accel_var.get())),
            use_impedance=bool(self._servo_use_imp_var.get()),
            stiffness=[3000.0, 3000.0, 1500.0, 200.0, 200.0, 200.0],
        )

        def worker() -> str:
            bank = load_arm_bank(self._arm_bank_path())
            for pid in tokens:
                if self._servo_stop_evt.is_set():
                    break
                rec = bank.get(str(pid))
                if rec is None:
                    raise RuntimeError(f"id={pid} not in bank")
                pose_dict = rec.get("cartesian_pose")
                if not pose_dict:
                    raise RuntimeError(f"id={pid} has no cartesian_pose, re-record it")
                from services.arm.control import pose_dict_to_pose6
                pose6 = pose_dict_to_pose6(pose_dict)
                self._arm_service.servo_move_segment(pose6, config)
            return seq_text

        def on_success(result: str) -> None:
            self._servo_status_var.set(f"servo: done ({result})")
            self._arm_status_var.set("arm: servo done")

        self._servo_stop_evt.clear()
        self._run_async("servo: starting", worker, on_success, self._servo_status_var)

    def _servo_stop(self) -> None:
        self._servo_stop_evt.set()
        try:
            self._arm_service.stop_motion()
            self._servo_status_var.set("servo: stop requested")
        except Exception as e:
            self._servo_status_var.set(f"servo: stop failed ({e})")

    def _rtfollow_start(self) -> None:
        seq = (self._arm_seq_var.get() or "").strip()
        if not seq:
            self._arm_status_var.set("arm: empty seq")
            return

        def on_success(msg: str) -> None:
            self._arm_status_var.set(f"arm: rtfollow started ({seq})")

        def worker() -> str:
            speed = max(0.0, min(1.0, float(self._arm_speed_var.get())))
            return self._arm_service.rt_follow_start(
                seq,
                float(self._rtfollow_hz_var.get()),
                float(self._rtfollow_seg_s_var.get()),
                float(self._rtfollow_state_ms_var.get()),
                speed,
            )

        self._run_async(f"rtfollow {seq}", worker, on_success, self._arm_status_var)

    def _rtfollow_stop(self) -> None:
        def on_success(msg: str) -> None:
            self._arm_status_var.set("arm: rtfollow stopped")

        def worker() -> str:
            return self._arm_service.rt_follow_stop()

        self._run_async("rtfollow stop", worker, on_success, self._arm_status_var)

    def _xcore_import(self):
        if self._xcore_mod is not None:
            return self._xcore_mod
        ws = self._services.paths.ws_root
        import sys
        sys.path.insert(0, str(ws / "src" / "dexbot_bottom_layer" / "dexbot_bottom_layer" / "xcoresdk_python-v0.5.1.ar_12" / "Release" / "linux"))
        from Release.linux import xCoreSDK_python
        self._xcore_mod = xCoreSDK_python
        return self._xcore_mod

    def _xcore_get_robot(self):
        if self._xcore_robot is not None:
            return self._xcore_robot
        xcore = self._xcore_import()
        ip = (self._robot_ip_var.get() or "").strip()
        cls = (self._robot_class_var.get() or "xMateErProRobot").strip()
        robot_ctor = getattr(xcore, cls, None)
        if robot_ctor is None:
            raise RuntimeError(f"Unknown robot class: {cls}")
        self._xcore_robot = robot_ctor(ip)
        return self._xcore_robot

    def _drag_enable(self) -> None:
        def worker() -> str:
            robot = self._xcore_get_robot()
            xcore = self._xcore_import()
            ec: dict = {}
            robot.setMotionControlMode(xcore.MotionControlMode.NrtCommandMode, ec)
            robot.setOperateMode(xcore.OperateMode.manual, ec)
            robot.setPowerState(False, ec)
            robot.moveReset(ec)
            trials = [
                (xcore.DragParameterSpace.cartesianSpace, xcore.DragParameterType.freely, True),
                (xcore.DragParameterSpace.cartesianSpace, xcore.DragParameterType.freely, False),
                (xcore.DragParameterSpace.jointSpace, xcore.DragParameterType.freely, True),
                (xcore.DragParameterSpace.jointSpace, xcore.DragParameterType.freely, False),
            ]
            for space, drag_type, enable_btn in trials:
                tmp: dict = {}
                robot.enableDrag(space, drag_type, tmp, enable_btn)
                if tmp.get("ec", -1) == 0:
                    return "drag enabled"
                last_msg = str(tmp.get("message", "enableDrag failed"))
            raise RuntimeError(last_msg or "enableDrag failed")

        def on_success(msg: str) -> None:
            self._drag_status_var.set(f"drag: {msg}")

        self._run_async("drag: enabling", worker, on_success, self._drag_status_var)

    def _drag_disable(self) -> None:
        def worker() -> str:
            robot = self._xcore_get_robot()
            ec: dict = {}
            robot.disableDrag(ec)
            return "drag disabled"

        def on_success(msg: str) -> None:
            self._drag_status_var.set(f"drag: {msg}")

        self._run_async("drag: disabling", worker, on_success, self._drag_status_var)

    def _drag_record_start(self) -> None:
        def worker() -> str:
            robot = self._xcore_get_robot()
            ec: dict = {}
            robot.startRecordPath(10, ec)
            return "record started"

        def on_success(msg: str) -> None:
            self._drag_status_var.set(f"drag: {msg}")

        self._run_async("drag: rec start", worker, on_success, self._drag_status_var)

    def _drag_record_stop(self) -> None:
        def worker() -> str:
            robot = self._xcore_get_robot()
            ec: dict = {}
            robot.stopRecordPath(ec)
            return "record stopped"

        def on_success(msg: str) -> None:
            self._drag_status_var.set(f"drag: {msg}")

        self._run_async("drag: rec stop", worker, on_success, self._drag_status_var)

    def _drag_save(self) -> None:
        name = (self._drag_name_var.get() or "").strip()
        if not name:
            self._drag_status_var.set("drag: empty name")
            return

        def worker() -> str:
            robot = self._xcore_get_robot()
            ec: dict = {}
            robot.saveRecordPath(name, ec)
            return f"saved {name}"

        def on_success(msg: str) -> None:
            self._drag_status_var.set(f"drag: {msg}")

        self._run_async("drag: saving", worker, on_success, self._drag_status_var)

    def _drag_cancel(self) -> None:
        def worker() -> str:
            robot = self._xcore_get_robot()
            ec: dict = {}
            robot.cancelRecordPath(ec)
            return "canceled"

        def on_success(msg: str) -> None:
            self._drag_status_var.set(f"drag: {msg}")

        self._run_async("drag: cancel", worker, on_success, self._drag_status_var)

    def _comfort_start(self) -> None:
        params = ComfortParams(
            margins_deg=[float(v.get()) for v in self._comfort_margin_vars],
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
            iters = result["iterations"]
            all_sat = result["all_satisfied"]
            status = f"OK: {before:.1f}deg -> {after:.1f}deg ({iters}iter)"
            if not all_sat:
                status += " | not all satisfied"
            self._comfort_status_var.set(status)

        def worker() -> dict:
            return self._arm_service.optimize_joint_comfort(params)

        self._run_async("comfort: optimizing", worker, on_success, self._comfort_status_var)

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
        win.columnconfigure(0, weight=1)
        win.rowconfigure(0, weight=1)

        margins = ttk.LabelFrame(frm, text="Safety margins (deg)", padding=10)
        margins.grid(row=0, column=0, sticky="ew")
        for i in range(7):
            ttk.Label(margins, text=f"J{i+1}").grid(row=0, column=i, sticky="w")
            ttk.Entry(margins, textvariable=self._comfort_margin_vars[i], width=6).grid(row=1, column=i, sticky="w")

        opt = ttk.LabelFrame(frm, text="Optimization", padding=10)
        opt.grid(row=1, column=0, sticky="ew", pady=(10, 0))
        ttk.Label(opt, text="max_iter").grid(row=0, column=0, sticky="w")
        ttk.Entry(opt, textvariable=self._comfort_max_iter_var, width=8).grid(row=0, column=1, sticky="w", padx=(8, 0))
        ttk.Label(opt, text="lr").grid(row=0, column=2, sticky="w", padx=(12, 0))
        ttk.Entry(opt, textvariable=self._comfort_lr_var, width=8).grid(row=0, column=3, sticky="w", padx=(8, 0))
        ttk.Label(opt, text="w_limit").grid(row=1, column=0, sticky="w", pady=(6, 0))
        ttk.Entry(opt, textvariable=self._comfort_wlimit_var, width=8).grid(row=1, column=1, sticky="w", padx=(8, 0), pady=(6, 0))
        ttk.Label(opt, text="w_mid").grid(row=1, column=2, sticky="w", padx=(12, 0))
        ttk.Entry(opt, textvariable=self._comfort_wmid_var, width=8).grid(row=1, column=3, sticky="w", padx=(8, 0), pady=(6, 0))
        ttk.Label(opt, text="w_smooth").grid(row=2, column=0, sticky="w", pady=(6, 0))
        ttk.Entry(opt, textvariable=self._comfort_wsmooth_var, width=8).grid(row=2, column=1, sticky="w", padx=(8, 0), pady=(6, 0))

        tol = ttk.LabelFrame(frm, text="Tolerance", padding=10)
        tol.grid(row=2, column=0, sticky="ew", pady=(10, 0))
        ttk.Label(tol, text="pose_tol_m").grid(row=0, column=0, sticky="w")
        ttk.Entry(tol, textvariable=self._comfort_tol_m_var, width=10).grid(row=0, column=1, sticky="w", padx=(8, 0))
        ttk.Label(tol, text="pose_tol_rad").grid(row=0, column=2, sticky="w", padx=(12, 0))
        ttk.Entry(tol, textvariable=self._comfort_tol_rad_var, width=10).grid(row=0, column=3, sticky="w", padx=(8, 0))

        mv = ttk.LabelFrame(frm, text="Motion", padding=10)
        mv.grid(row=3, column=0, sticky="ew", pady=(10, 0))
        ttk.Label(mv, text="speed%").grid(row=0, column=0, sticky="w")
        ttk.Entry(mv, textvariable=self._comfort_speed_var, width=8).grid(row=0, column=1, sticky="w", padx=(8, 0))
        ttk.Label(mv, text="zone_mm").grid(row=0, column=2, sticky="w", padx=(12, 0))
        ttk.Entry(mv, textvariable=self._comfort_zone_var, width=8).grid(row=0, column=3, sticky="w", padx=(8, 0))

        ttk.Button(frm, text="Close", command=lambda: self._on_comfort_close(win)).grid(row=4, column=0, sticky="e", pady=(10, 0))

    def _on_comfort_close(self, win: tk.Toplevel) -> None:
        self._comfort_window = None
        win.destroy()
