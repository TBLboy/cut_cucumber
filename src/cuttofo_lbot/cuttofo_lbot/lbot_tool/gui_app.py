"""Tkinter GUI: arm (lbot_catch arm_api) + TCP hand + optional Linkerbot CAN hand."""

from __future__ import annotations

import json
import os
import re
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk
from typing import Any, Callable, Dict, List, Optional

from paths import (
    dexbot_bottom_layer,
    ensure_sys_path,
    persist_arm_waypoints_path,
    persist_hand_waypoints_path,
    persist_ui_prefs_path,
    save_dexbot_bottom_layer,
    validate_workspace_root,
    workspace_config_path,
)

ensure_sys_path()
from lbot.lbot_api import LbotEuler, LbotPosition

from can_hand_session import CanHandSession
from robot_session import RobotSession


def _zh_side_lr(side: str) -> str:
    return "左" if side == "left" else "右"


def _tcp_hand_finger_labels(n: int) -> List[str]:
    """L6 为拇指两关节 + 四指；L10 为关节编号。"""
    if n == 6:
        return ["拇指屈伸", "拇指侧摆", "食指", "中指", "无名指", "小指"]
    return [f"关节{i}" for i in range(10)]


class LbotToolApp:
    def __init__(self, root: tk.Tk, default_host: str = "192.168.10.21") -> None:
        self.root = root
        root.title("LBot 工具台 — 臂 / 坐标 / 手")
        root.geometry("1480x900")
        self.session = RobotSession()
        self.can_hand = CanHandSession()
        self.waypoints: List[Dict[str, Any]] = []
        self.hand_waypoints: List[Dict[str, Any]] = []
        self._poll_after: Optional[str] = None
        os.environ["DEXBOT_ARM_BACKEND"] = "lbot"

        main = ttk.Panedwindow(root, orient=tk.HORIZONTAL)
        main.pack(fill=tk.BOTH, expand=True, padx=6, pady=6)

        left = ttk.Frame(main, padding=4)
        middle = ttk.Frame(main, padding=4)
        right = ttk.Frame(main, padding=4)
        main.add(left, weight=3)
        main.add(middle, weight=2)
        main.add(right, weight=3)

        self._build_arm_panel(left, default_host)
        self._build_coord_panel(middle)
        self._build_hand_side(right)

        self._persist_load_all()

        root.protocol("WM_DELETE_WINDOW", self._on_close)

    # --- arm (left) ---
    def _build_arm_panel(self, parent: ttk.Frame, default_host: str) -> None:
        pathf = ttk.LabelFrame(parent, text="工作区路径", padding=6)
        pathf.pack(fill=tk.X)
        pathf.columnconfigure(0, weight=1)
        self.var_workspace = tk.StringVar(value=str(dexbot_bottom_layer()))
        ttk.Entry(pathf, textvariable=self.var_workspace).grid(row=0, column=0, sticky=tk.EW, padx=(0, 4))
        ttk.Button(pathf, text="浏览…", command=self._browse_workspace).grid(row=0, column=1, sticky=tk.E)
        pf_btn = ttk.Frame(pathf)
        pf_btn.grid(row=1, column=0, columnspan=2, sticky=tk.W, pady=(6, 0))
        ttk.Button(pf_btn, text="保存路径", command=self._save_workspace_path).pack(side=tk.LEFT, padx=(0, 8))
        ttk.Label(pf_btn, text="写入 dexbot_workspace.json，重启程序后生效", font=("", 8), foreground="gray").pack(
            side=tk.LEFT
        )

        conn = ttk.LabelFrame(parent, text="连接 (lbot)", padding=6)
        conn.pack(fill=tk.X, pady=(8, 0))

        ttk.Label(conn, text="控制器 IP").grid(row=0, column=0, sticky=tk.W)
        self.var_host = tk.StringVar(value=default_host)
        ttk.Entry(conn, textvariable=self.var_host, width=22).grid(row=0, column=1, padx=4)
        ttk.Label(conn, text="后端固定为 lbot", foreground="gray").grid(row=0, column=2, sticky=tk.W, padx=(12, 0))

        bf = ttk.Frame(conn)
        bf.grid(row=1, column=0, columnspan=3, sticky=tk.W, pady=(6, 0))
        ttk.Button(bf, text="连接臂", command=self._arm_connect).pack(side=tk.LEFT, padx=2)
        ttk.Button(bf, text="断开连接", command=self._arm_disconnect).pack(side=tk.LEFT, padx=2)
        self.lbl_arm_status = ttk.Label(bf, text="未连接")
        self.lbl_arm_status.pack(side=tk.LEFT, padx=12)

        arm_sel = ttk.LabelFrame(parent, text="当前臂与上下电", padding=6)
        arm_sel.pack(fill=tk.X, pady=(8, 0))
        self.var_arm_side = tk.StringVar(value="left")
        ttk.Radiobutton(arm_sel, text="左臂", variable=self.var_arm_side, value="left").pack(side=tk.LEFT, padx=4)
        ttk.Radiobutton(arm_sel, text="右臂", variable=self.var_arm_side, value="right").pack(side=tk.LEFT, padx=4)
        ttk.Button(arm_sel, text="上电 (使能)", command=lambda: self._arm_enable(True)).pack(side=tk.LEFT, padx=8)
        ttk.Button(arm_sel, text="下电 (掉使能)", command=lambda: self._arm_enable(False)).pack(side=tk.LEFT, padx=2)

        joints = ttk.LabelFrame(parent, text="七轴关节 (弧度) — 目标与实时", padding=6)
        joints.pack(fill=tk.BOTH, expand=False, pady=(8, 0))

        self.joint_entries: List[tk.Entry] = []
        self.joint_live: List[ttk.Label] = []
        for i in range(7):
            ttk.Label(joints, text=f"J{i}").grid(row=i, column=0, sticky=tk.W, pady=1)
            e = ttk.Entry(joints, width=14)
            e.insert(0, "0.0")
            e.grid(row=i, column=1, padx=4, pady=1)
            self.joint_entries.append(e)
            ttk.Label(joints, text="实时").grid(row=i, column=2, sticky=tk.E, padx=(8, 2))
            lb = ttk.Label(joints, text="—", width=14)
            lb.grid(row=i, column=3, sticky=tk.W)
            self.joint_live.append(lb)

        mv = ttk.Frame(joints)
        mv.grid(row=7, column=0, columnspan=4, sticky=tk.W, pady=(8, 0))
        ttk.Label(mv, text="速度").pack(side=tk.LEFT)
        self.var_speed = tk.StringVar(value="0.5")
        ttk.Entry(mv, textvariable=self.var_speed, width=8).pack(side=tk.LEFT, padx=4)
        ttk.Label(mv, text="加速度").pack(side=tk.LEFT, padx=(8, 0))
        self.var_accel = tk.StringVar(value="0.1")
        ttk.Entry(mv, textvariable=self.var_accel, width=8).pack(side=tk.LEFT, padx=4)
        ttk.Button(mv, text="下发关节运动", command=self._arm_move_joint).pack(side=tk.LEFT, padx=12)
        ttk.Button(mv, text="用实时读数填充目标", command=self._arm_fill_from_live).pack(side=tk.LEFT, padx=4)
        ttk.Button(mv, text="关节目标清零", command=self._arm_clear_joints).pack(side=tk.LEFT, padx=4)

        wp = ttk.LabelFrame(parent, text="路点记录 (关节空间)", padding=6)
        wp.pack(fill=tk.BOTH, expand=True, pady=(8, 0))

        cols = ("note", "arm", "point")
        self.tree = ttk.Treeview(wp, columns=cols, show="headings", height=8)
        self.tree.heading("note", text="备注")
        self.tree.heading("arm", text="臂")
        self.tree.heading("point", text="记录点")
        self.tree.column("note", width=140)
        self.tree.column("arm", width=44)
        self.tree.column("point", width=72)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        sb = ttk.Scrollbar(wp, orient=tk.VERTICAL, command=self.tree.yview)
        sb.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.configure(yscrollcommand=sb.set)

        wf = ttk.Frame(parent)
        wf.pack(fill=tk.X, pady=(4, 0))
        ttk.Label(wf, text="备注").pack(side=tk.LEFT)
        self.var_wp_note = tk.StringVar(value="")
        ttk.Entry(wf, textvariable=self.var_wp_note, width=24).pack(side=tk.LEFT, padx=4)
        ttk.Button(wf, text="记录当前臂弧度", command=self._wp_record).pack(side=tk.LEFT, padx=4)
        ttk.Button(wf, text="移至选中点", command=self._wp_go).pack(side=tk.LEFT, padx=4)
        ttk.Button(wf, text="删除选中", command=self._wp_delete).pack(side=tk.LEFT, padx=4)
        ttk.Button(wf, text="保存 JSON", command=self._wp_save).pack(side=tk.LEFT, padx=8)
        ttk.Button(wf, text="加载 JSON", command=self._wp_load).pack(side=tk.LEFT, padx=2)

        seqf = ttk.Frame(parent)
        seqf.pack(fill=tk.X, pady=(6, 0))
        ttk.Label(seqf, text="顺序执行").pack(side=tk.LEFT)
        self.var_wp_sequence = tk.StringVar(value="")
        ttk.Entry(seqf, textvariable=self.var_wp_sequence, width=22).pack(side=tk.LEFT, padx=4)
        ttk.Button(seqf, text="按顺序执行", command=self._wp_execute_sequence).pack(side=tk.LEFT, padx=4)
        ttk.Label(seqf, text="点编号从 1 起；如 34521 或 3,4,5,10,1", font=("", 8), foreground="gray").pack(
            side=tk.LEFT, padx=(4, 0)
        )

    # --- Cartesian / tool frame (middle) ---
    def _build_coord_panel(self, parent: ttk.Frame) -> None:
        nb = ttk.LabelFrame(parent, text="基坐标系 — 末端目标（先姿态，再位置）", padding=6)
        nb.pack(fill=tk.X)
        nb.columnconfigure(1, weight=1)

        self.var_base_x = tk.StringVar(value="0.0")
        self.var_base_y = tk.StringVar(value="0.0")
        self.var_base_z = tk.StringVar(value="0.0")
        self.var_base_rr = tk.StringVar(value="0.0")
        self.var_base_rp = tk.StringVar(value="0.0")
        self.var_base_ry = tk.StringVar(value="0.0")
        self.var_cart_speed = tk.StringVar(value="0.05")
        self.var_cart_accel = tk.StringVar(value="0.05")

        ttk.Label(nb, text="姿态 RPY (rad)", font=("", 9, "bold")).grid(row=0, column=0, columnspan=2, sticky=tk.W)
        rpy_row = ttk.Frame(nb)
        rpy_row.grid(row=1, column=0, columnspan=2, sticky=tk.EW, pady=1)
        ttk.Label(rpy_row, text="roll").pack(side=tk.LEFT)
        ttk.Entry(rpy_row, textvariable=self.var_base_rr, width=9).pack(side=tk.LEFT, padx=(4, 10))
        ttk.Label(rpy_row, text="pitch").pack(side=tk.LEFT)
        ttk.Entry(rpy_row, textvariable=self.var_base_rp, width=9).pack(side=tk.LEFT, padx=(4, 10))
        ttk.Label(rpy_row, text="yaw").pack(side=tk.LEFT)
        ttk.Entry(rpy_row, textvariable=self.var_base_ry, width=9).pack(side=tk.LEFT, padx=(4, 0))

        ttk.Label(nb, text="位置 x,y,z (m)", font=("", 9, "bold")).grid(row=2, column=0, columnspan=2, sticky=tk.W, pady=(8, 0))
        xyz_row = ttk.Frame(nb)
        xyz_row.grid(row=3, column=0, columnspan=2, sticky=tk.EW, pady=1)
        ttk.Label(xyz_row, text="x").pack(side=tk.LEFT)
        ttk.Entry(xyz_row, textvariable=self.var_base_x, width=9).pack(side=tk.LEFT, padx=(4, 10))
        ttk.Label(xyz_row, text="y").pack(side=tk.LEFT)
        ttk.Entry(xyz_row, textvariable=self.var_base_y, width=9).pack(side=tk.LEFT, padx=(4, 10))
        ttk.Label(xyz_row, text="z").pack(side=tk.LEFT)
        ttk.Entry(xyz_row, textvariable=self.var_base_z, width=9).pack(side=tk.LEFT, padx=(4, 0))

        cr = ttk.Frame(nb)
        cr.grid(row=4, column=0, columnspan=2, sticky=tk.W, pady=(8, 0))
        ttk.Label(cr, text="笛卡尔速度").pack(side=tk.LEFT)
        ttk.Entry(cr, textvariable=self.var_cart_speed, width=8).pack(side=tk.LEFT, padx=4)
        ttk.Label(cr, text="加速度").pack(side=tk.LEFT, padx=(8, 0))
        ttk.Entry(cr, textvariable=self.var_cart_accel, width=8).pack(side=tk.LEFT, padx=4)

        bf = ttk.Frame(nb)
        bf.grid(row=5, column=0, columnspan=2, sticky=tk.W, pady=(8, 0))
        ttk.Button(bf, text="点到点运动 (move_pose)", command=self._cart_move_pose).pack(side=tk.LEFT, padx=2)
        ttk.Button(bf, text="直线运动 (move_linear)", command=self._cart_move_linear).pack(side=tk.LEFT, padx=2)
        ttk.Button(bf, text="用当前实时位姿填充目标", command=self._cart_fill_from_live).pack(side=tk.LEFT, padx=8)

        live = ttk.LabelFrame(parent, text="当前末端位姿（实时）", padding=6)
        live.pack(fill=tk.X, pady=(10, 0))
        self.lbl_pose_live = ttk.Label(
            live,
            text="位置(m): x=—, y=—, z=—\n欧拉角(rad): roll=—, pitch=—, yaw=—",
            justify=tk.LEFT,
        )
        self.lbl_pose_live.pack(anchor=tk.W)

        tf = ttk.LabelFrame(parent, text="工具坐标系 — 相对法兰（定义 TCP）", padding=6)
        tf.pack(fill=tk.X, pady=(10, 0))
        tf.columnconfigure(1, weight=1)

        self.var_tool_name = tk.StringVar(value="tool0")
        self.var_tool_x = tk.StringVar(value="0.0")
        self.var_tool_y = tk.StringVar(value="0.0")
        self.var_tool_z = tk.StringVar(value="0.0")
        self.var_tool_rr = tk.StringVar(value="0.0")
        self.var_tool_rp = tk.StringVar(value="0.0")
        self.var_tool_ry = tk.StringVar(value="0.0")

        ttk.Label(tf, text="工具名称").grid(row=0, column=0, sticky=tk.W)
        ttk.Entry(tf, textvariable=self.var_tool_name, width=12).grid(row=0, column=1, sticky=tk.EW, padx=(4, 0))

        ttk.Label(tf, text="姿态 RPY (rad)", font=("", 9, "bold")).grid(row=1, column=0, columnspan=2, sticky=tk.W, pady=(8, 0))
        trpy_row = ttk.Frame(tf)
        trpy_row.grid(row=2, column=0, columnspan=2, sticky=tk.EW, pady=1)
        ttk.Label(trpy_row, text="roll").pack(side=tk.LEFT)
        ttk.Entry(trpy_row, textvariable=self.var_tool_rr, width=9).pack(side=tk.LEFT, padx=(4, 10))
        ttk.Label(trpy_row, text="pitch").pack(side=tk.LEFT)
        ttk.Entry(trpy_row, textvariable=self.var_tool_rp, width=9).pack(side=tk.LEFT, padx=(4, 10))
        ttk.Label(trpy_row, text="yaw").pack(side=tk.LEFT)
        ttk.Entry(trpy_row, textvariable=self.var_tool_ry, width=9).pack(side=tk.LEFT, padx=(4, 0))

        ttk.Label(tf, text="位置 x,y,z (m)", font=("", 9, "bold")).grid(row=3, column=0, columnspan=2, sticky=tk.W, pady=(8, 0))
        txyz_row = ttk.Frame(tf)
        txyz_row.grid(row=4, column=0, columnspan=2, sticky=tk.EW, pady=1)
        ttk.Label(txyz_row, text="x").pack(side=tk.LEFT)
        ttk.Entry(txyz_row, textvariable=self.var_tool_x, width=9).pack(side=tk.LEFT, padx=(4, 10))
        ttk.Label(txyz_row, text="y").pack(side=tk.LEFT)
        ttk.Entry(txyz_row, textvariable=self.var_tool_y, width=9).pack(side=tk.LEFT, padx=(4, 10))
        ttk.Label(txyz_row, text="z").pack(side=tk.LEFT)
        ttk.Entry(txyz_row, textvariable=self.var_tool_z, width=9).pack(side=tk.LEFT, padx=(4, 0))

        tbf = ttk.Frame(tf)
        tbf.grid(row=5, column=0, columnspan=2, sticky=tk.W, pady=(8, 0))
        ttk.Button(tbf, text="设置工具坐标系", command=self._tool_set_frame).pack(side=tk.LEFT, padx=2)
        ttk.Button(tbf, text="切换到此工具", command=self._tool_change_frame).pack(side=tk.LEFT, padx=2)

        mtn = ttk.Frame(tf)
        mtn.grid(row=6, column=0, columnspan=2, sticky=tk.W, pady=(10, 0))
        ttk.Label(
            mtn,
            text="末端运动：与上方「基坐标系」中的目标位姿及笛卡尔速度/加速度一致（便于在工具区就近下发）。",
            font=("", 8),
            foreground="gray",
            wraplength=320,
            justify=tk.LEFT,
        ).pack(anchor=tk.W)
        mbtn = ttk.Frame(mtn)
        mbtn.pack(anchor=tk.W, pady=(4, 0))
        ttk.Button(mbtn, text="点到点运动", command=self._cart_move_pose).pack(side=tk.LEFT, padx=2)
        ttk.Button(mbtn, text="直线运动", command=self._cart_move_linear).pack(side=tk.LEFT, padx=2)

        hint_box = ttk.LabelFrame(parent, text="说明", padding=6)
        hint_box.pack(fill=tk.X, pady=(10, 0))
        ttk.Label(
            hint_box,
            text="① 基坐标系：填写末端在基/工作系下的目标位姿（先 RPY，再 xyz）。用于点到点或直线运动；速度/加速度为笛卡尔参数。",
            font=("", 8),
            foreground="gray",
            wraplength=310,
            justify=tk.LEFT,
        ).pack(anchor=tk.W)
        ttk.Label(
            hint_box,
            text="② 工具坐标系：填写 TCP 相对法兰的位姿（先 RPY，再 xyz）。用于定义或切换工具，与「移动到空间某点」不是同一含义。",
            font=("", 8),
            foreground="gray",
            wraplength=310,
            justify=tk.LEFT,
        ).pack(anchor=tk.W, pady=(6, 0))
        ttk.Label(
            hint_box,
            text="③ 左右臂：以下命令均使用左栏当前所选左臂或右臂。",
            font=("", 8),
            foreground="gray",
            wraplength=310,
            justify=tk.LEFT,
        ).pack(anchor=tk.W, pady=(6, 0))

    def _parse_pose_from_vars(
        self,
        sx: tk.StringVar,
        sy: tk.StringVar,
        sz: tk.StringVar,
        srr: tk.StringVar,
        srp: tk.StringVar,
        sry: tk.StringVar,
    ) -> tuple[LbotPosition, LbotEuler]:
        x = float(sx.get().strip())
        y = float(sy.get().strip())
        z = float(sz.get().strip())
        rr = float(srr.get().strip())
        rp = float(srp.get().strip())
        ry = float(sry.get().strip())
        pos = LbotPosition(x, y, z)
        euler = LbotEuler(rr, rp, ry)
        return pos, euler

    def _cart_move_pose(self) -> None:
        try:
            pos, euler = self._parse_pose_from_vars(
                self.var_base_x,
                self.var_base_y,
                self.var_base_z,
                self.var_base_rr,
                self.var_base_rp,
                self.var_base_ry,
            )
            sp = float(self.var_cart_speed.get().strip())
            ac = float(self.var_cart_accel.get().strip())
        except ValueError:
            messagebox.showerror("输入错误", "基坐标系数值须为合法数字")
            return
        arm = self.session.arm_enum(self.var_arm_side.get())

        def fn(bot: Any) -> tuple[bool, str]:
            ok = bot.move_to_pose_target(arm, pos, euler, speed=sp, accel=ac, block=True)
            err_msg = ""
            if not ok:
                try:
                    err_msg = str(bot.get_last_error() or "")
                except Exception:
                    err_msg = ""
            return ok, err_msg

        self.session.with_robot(
            fn,
            lambda r: self.root.after(0, lambda: self._handle_cart_result("点到点运动已发送", r)),
            lambda e: self.root.after(0, lambda: self._toast(str(e), err=True)),
        )

    def _cart_move_linear(self) -> None:
        try:
            pos, euler = self._parse_pose_from_vars(
                self.var_base_x,
                self.var_base_y,
                self.var_base_z,
                self.var_base_rr,
                self.var_base_rp,
                self.var_base_ry,
            )
            sp = float(self.var_cart_speed.get().strip())
            ac = float(self.var_cart_accel.get().strip())
        except ValueError:
            messagebox.showerror("输入错误", "基坐标系数值须为合法数字")
            return
        arm = self.session.arm_enum(self.var_arm_side.get())

        def fn(bot: Any) -> tuple[bool, str]:
            ok = bot.linear_move_to_pose(arm, pos, euler, speed=sp, accel=ac, block=True)
            err_msg = ""
            if not ok:
                try:
                    err_msg = str(bot.get_last_error() or "")
                except Exception:
                    err_msg = ""
            return ok, err_msg

        self.session.with_robot(
            fn,
            lambda r: self.root.after(0, lambda: self._handle_cart_result("直线运动已发送", r)),
            lambda e: self.root.after(0, lambda: self._toast(str(e), err=True)),
        )

    def _handle_cart_result(self, ok_msg: str, result: Any) -> None:
        ok = False
        err_msg = ""
        if isinstance(result, tuple) and len(result) >= 2:
            ok = bool(result[0])
            err_msg = str(result[1] or "")
        elif isinstance(result, bool):
            ok = result
        if ok:
            self._toast(ok_msg)
            return
        hint = "坐标控制失败"
        if err_msg:
            hint += f": {err_msg}"
        else:
            hint += "。请检查：已连接、已上电、目标位姿可达、速度/加速度参数合法。"
        self._toast(hint, err=True)

    def _cart_fill_from_live(self) -> None:
        arm = self.session.arm_enum(self.var_arm_side.get())

        def fn(bot: Any) -> Any:
            return bot.get_cartesian_pose(arm)

        def done(pose: Any) -> None:
            if not (isinstance(pose, tuple) and len(pose) == 2):
                self._toast("未读到实时位姿", err=True)
                return
            pos, euler = pose
            self.var_base_x.set(f"{float(pos.x):.6f}")
            self.var_base_y.set(f"{float(pos.y):.6f}")
            self.var_base_z.set(f"{float(pos.z):.6f}")
            self.var_base_rr.set(f"{float(euler.roll):.6f}")
            self.var_base_rp.set(f"{float(euler.pitch):.6f}")
            self.var_base_ry.set(f"{float(euler.yaw):.6f}")
            self._toast("已用实时位姿填充目标")

        self.session.with_robot(
            fn,
            lambda pose: self.root.after(0, lambda: done(pose)),
            lambda e: self.root.after(0, lambda: self._toast(str(e), err=True)),
        )

    def _tool_set_frame(self) -> None:
        try:
            pos, euler = self._parse_pose_from_vars(
                self.var_tool_x,
                self.var_tool_y,
                self.var_tool_z,
                self.var_tool_rr,
                self.var_tool_rp,
                self.var_tool_ry,
            )
            name = self.var_tool_name.get().strip() or "tool0"
        except ValueError:
            messagebox.showerror("输入错误", "工具坐标系数值须为合法数字")
            return
        arm = self.session.arm_enum(self.var_arm_side.get())

        def fn(bot: Any) -> bool:
            return bot.set_tool_frame(arm, name, pos, euler)

        self.session.with_robot(
            fn,
            lambda r: self.root.after(0, lambda: self._toast("工具坐标系已设置" if r else "失败", err=not r)),
            lambda e: self.root.after(0, lambda: self._toast(str(e), err=True)),
        )

    def _tool_change_frame(self) -> None:
        name = self.var_tool_name.get().strip() or "tool0"
        arm = self.session.arm_enum(self.var_arm_side.get())

        def fn(bot: Any) -> bool:
            return bot.change_tool_frame(arm, name)

        self.session.with_robot(
            fn,
            lambda r: self.root.after(0, lambda: self._toast("已切换工具" if r else "失败", err=not r)),
            lambda e: self.root.after(0, lambda: self._toast(str(e), err=True)),
        )

    def _wp_renumber_rows(self) -> None:
        for i, item in enumerate(self.tree.get_children()):
            vals = list(self.tree.item(item, "values"))
            if len(vals) >= 3:
                vals[2] = f"点{i + 1}"
                self.tree.item(item, values=tuple(vals))

    def _wp_refresh_tree(self) -> None:
        for i in self.tree.get_children():
            self.tree.delete(i)
        for i, wp in enumerate(self.waypoints):
            self.tree.insert(
                "",
                tk.END,
                values=(wp.get("note", ""), wp.get("arm", "left"), f"点{i + 1}"),
            )

    def _hand_wp_refresh_tree(self) -> None:
        for i in self.hand_wp_tree.get_children():
            self.hand_wp_tree.delete(i)
        for i, wp in enumerate(self.hand_waypoints):
            self.hand_wp_tree.insert("", tk.END, values=self._hand_wp_row_values(wp, i + 1))

    def _persist_collect_ui_prefs(self) -> Dict[str, Any]:
        joints = [e.get() for e in self.joint_entries]
        hand_tcp: Dict[str, Any] = {}
        if getattr(self, "hand_position_vars", None) and self.hand_position_vars:
            pos_list: List[int] = []
            tor_list: List[str] = []
            for i in range(len(self.hand_position_vars)):
                try:
                    pos_list.append(max(0, min(255, int(self.hand_position_vars[i].get()))))
                except (ValueError, TypeError, tk.TclError):
                    pos_list.append(0)
                try:
                    tor_list.append(str(self.hand_torque_vars[i].get()))
                except tk.TclError:
                    tor_list.append("128")
            hand_tcp = {
                "side": self.var_hand_side_tcp.get(),
                "dof": self.var_hand_dof.get(),
                "positions": pos_list,
                "torques": tor_list,
            }
        hand_can: Dict[str, Any] = {}
        if getattr(self, "can_angle_vars", None) and self.can_angle_vars:
            ang_list: List[float] = []
            ct_list: List[str] = []
            for i in range(len(self.can_angle_vars)):
                try:
                    ang_list.append(float(self.can_angle_vars[i].get()))
                except (ValueError, TypeError, tk.TclError):
                    ang_list.append(0.0)
                try:
                    ct_list.append(str(self.can_torque_vars[i].get()))
                except tk.TclError:
                    ct_list.append("50")
            hand_can = {
                "if": self.var_can_if.get(),
                "kind": self.var_can_kind.get(),
                "side": self.var_can_side.get(),
                "angles": ang_list,
                "torques": ct_list,
            }
        return {
            "host": self.var_host.get(),
            "workspace": self.var_workspace.get(),
            "arm_side": self.var_arm_side.get(),
            "joint_targets": joints,
            "var_speed": self.var_speed.get(),
            "var_accel": self.var_accel.get(),
            "wp_sequence": self.var_wp_sequence.get(),
            "hand_wp_sequence": self.var_hand_wp_sequence.get(),
            "var_wp_note": self.var_wp_note.get(),
            "var_hand_wp_note": self.var_hand_wp_note.get(),
            "base": {
                "x": self.var_base_x.get(),
                "y": self.var_base_y.get(),
                "z": self.var_base_z.get(),
                "rr": self.var_base_rr.get(),
                "rp": self.var_base_rp.get(),
                "ry": self.var_base_ry.get(),
                "cart_speed": self.var_cart_speed.get(),
                "cart_accel": self.var_cart_accel.get(),
            },
            "tool": {
                "name": self.var_tool_name.get(),
                "x": self.var_tool_x.get(),
                "y": self.var_tool_y.get(),
                "z": self.var_tool_z.get(),
                "rr": self.var_tool_rr.get(),
                "rp": self.var_tool_rp.get(),
                "ry": self.var_tool_ry.get(),
            },
            "hand_mode": self.var_hand_mode.get(),
            "hand_tcp": hand_tcp,
            "hand_can": hand_can,
        }

    def _persist_save_all(self) -> None:
        try:
            persist_arm_waypoints_path().write_text(
                json.dumps({"waypoints": self.waypoints}, indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
            persist_hand_waypoints_path().write_text(
                json.dumps({"hand_waypoints": self.hand_waypoints}, indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
            persist_ui_prefs_path().write_text(
                json.dumps(self._persist_collect_ui_prefs(), indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
        except (OSError, TypeError, ValueError, tk.TclError):
            pass

    def _persist_apply_ui_prefs(self, data: Dict[str, Any]) -> None:
        if not data:
            return
        h = str(data.get("host", "")).strip()
        if h:
            self.var_host.set(h)
        ws = str(data.get("workspace", "")).strip()
        if ws:
            self.var_workspace.set(ws)
        side = data.get("arm_side")
        if side in ("left", "right"):
            self.var_arm_side.set(side)
        jt = data.get("joint_targets")
        if isinstance(jt, list) and len(jt) == len(self.joint_entries):
            for e, v in zip(self.joint_entries, jt):
                e.delete(0, tk.END)
                e.insert(0, str(v))
        for key, var in (
            ("var_speed", self.var_speed),
            ("var_accel", self.var_accel),
        ):
            if key in data and data[key] is not None:
                var.set(str(data[key]))
        self.var_wp_sequence.set(str(data.get("wp_sequence", "")))
        self.var_hand_wp_sequence.set(str(data.get("hand_wp_sequence", "")))
        self.var_wp_note.set(str(data.get("var_wp_note", "")))
        self.var_hand_wp_note.set(str(data.get("var_hand_wp_note", "")))
        b = data.get("base")
        if isinstance(b, dict):
            for k, var in (
                ("x", self.var_base_x),
                ("y", self.var_base_y),
                ("z", self.var_base_z),
                ("rr", self.var_base_rr),
                ("rp", self.var_base_rp),
                ("ry", self.var_base_ry),
                ("cart_speed", self.var_cart_speed),
                ("cart_accel", self.var_cart_accel),
            ):
                if k in b and b[k] is not None:
                    var.set(str(b[k]))
        t = data.get("tool")
        if isinstance(t, dict):
            for k, var in (
                ("name", self.var_tool_name),
                ("x", self.var_tool_x),
                ("y", self.var_tool_y),
                ("z", self.var_tool_z),
                ("rr", self.var_tool_rr),
                ("rp", self.var_tool_rp),
                ("ry", self.var_tool_ry),
            ):
                if k in t and t[k] is not None:
                    var.set(str(t[k]))
        hm = data.get("hand_mode")
        if hm in ("arm", "can"):
            self.var_hand_mode.set(hm)
            self._switch_hand_panel()
        ht = data.get("hand_tcp")
        if isinstance(ht, dict):
            s = ht.get("side")
            if s in ("left", "right"):
                self.var_hand_side_tcp.set(s)
            dof = ht.get("dof")
            if dof in ("6", "10"):
                self.var_hand_dof.set(dof)
                self._rebuild_hand_tcp_rows()
            pos = ht.get("positions")
            tor = ht.get("torques")
            if isinstance(pos, list) and isinstance(tor, list):
                n = min(len(pos), len(tor), len(self.hand_position_vars))
                for i in range(n):
                    try:
                        self.hand_position_vars[i].set(max(0, min(255, int(pos[i]))))
                    except (ValueError, TypeError, tk.TclError):
                        pass
                    try:
                        self.hand_torque_vars[i].set(str(tor[i]))
                    except (TypeError, tk.TclError):
                        pass
        hc = data.get("hand_can")
        if isinstance(hc, dict):
            if hc.get("if"):
                self.var_can_if.set(str(hc["if"]))
            k = hc.get("kind")
            if k in ("L6", "L25"):
                self.var_can_kind.set(k)
            cs = hc.get("side")
            if cs in ("left", "right"):
                self.var_can_side.set(cs)
            self._refresh_can_joint_rows()
            ang = hc.get("angles")
            tq = hc.get("torques")
            if isinstance(ang, list) and isinstance(tq, list):
                n = min(len(ang), len(tq), len(self.can_angle_vars))
                for i in range(n):
                    try:
                        self.can_angle_vars[i].set(max(0.0, min(100.0, float(ang[i]))))
                    except (ValueError, TypeError, tk.TclError):
                        pass
                    try:
                        self.can_torque_vars[i].set(str(tq[i]))
                    except (TypeError, tk.TclError):
                        pass

    def _persist_load_all(self) -> None:
        ap = persist_arm_waypoints_path()
        if ap.is_file():
            try:
                raw = json.loads(ap.read_text(encoding="utf-8"))
                self.waypoints = list(raw.get("waypoints", []))
                self._wp_refresh_tree()
            except (OSError, json.JSONDecodeError, TypeError, ValueError):
                pass
        hp = persist_hand_waypoints_path()
        if hp.is_file():
            try:
                raw = json.loads(hp.read_text(encoding="utf-8"))
                self.hand_waypoints = list(raw.get("hand_waypoints", []))
                self._hand_wp_refresh_tree()
            except (OSError, json.JSONDecodeError, TypeError, ValueError):
                pass
        up = persist_ui_prefs_path()
        if up.is_file():
            try:
                prefs = json.loads(up.read_text(encoding="utf-8"))
                if isinstance(prefs, dict):
                    self._persist_apply_ui_prefs(prefs)
            except (OSError, json.JSONDecodeError, TypeError, ValueError):
                pass
        self.root.after_idle(self._hand_canvas_update_scroll)

    # --- hand side (right): mode + scrollable content ---
    def _build_hand_side(self, parent: ttk.Frame) -> None:
        mode_row = ttk.LabelFrame(parent, text="手控制方式", padding=4)
        mode_row.pack(fill=tk.X)
        self.var_hand_mode = tk.StringVar(value="arm")
        ttk.Radiobutton(
            mode_row,
            text="通过臂控制（默认，经控制器 TCP）",
            variable=self.var_hand_mode,
            value="arm",
            command=self._switch_hand_panel,
        ).pack(side=tk.LEFT, padx=4)
        ttk.Radiobutton(
            mode_row,
            text="通过 CAN 控制（linkerbot 直连）",
            variable=self.var_hand_mode,
            value="can",
            command=self._switch_hand_panel,
        ).pack(side=tk.LEFT, padx=4)

        wrap = ttk.Frame(parent)
        wrap.pack(fill=tk.BOTH, expand=True)
        canvas = tk.Canvas(wrap, highlightthickness=0)
        self._hand_canvas = canvas
        sb = ttk.Scrollbar(wrap, orient=tk.VERTICAL, command=canvas.yview)
        scroll_inner = ttk.Frame(canvas)

        def _on_inner_configure(_e: object) -> None:
            canvas.update_idletasks()
            bbox = canvas.bbox("all")
            if bbox:
                canvas.configure(scrollregion=bbox)

        scroll_inner.bind("<Configure>", _on_inner_configure)

        win_id = canvas.create_window((0, 0), window=scroll_inner, anchor="nw")

        def _on_canvas_configure(_e: object) -> None:
            canvas.itemconfigure(win_id, width=max(1, canvas.winfo_width()))

        canvas.bind("<Configure>", _on_canvas_configure)
        canvas.configure(yscrollcommand=sb.set)
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        sb.pack(side=tk.RIGHT, fill=tk.Y)

        def _wheel(event: object) -> str:
            ev = event
            d = getattr(ev, "delta", 0)
            if d:
                canvas.yview_scroll(int(-d / 120), "units")
            elif getattr(ev, "num", 0) == 4:
                canvas.yview_scroll(-2, "units")
            elif getattr(ev, "num", 0) == 5:
                canvas.yview_scroll(2, "units")
            return "break"

        canvas.bind("<MouseWheel>", _wheel)
        canvas.bind("<Button-4>", _wheel)
        canvas.bind("<Button-5>", _wheel)

        self.frame_hand_tcp = ttk.Frame(scroll_inner)
        self.frame_hand_can = ttk.Frame(scroll_inner)
        self._build_hand_tcp_panel(self.frame_hand_tcp)
        self._build_hand_can_panel(self.frame_hand_can)

        self._switch_hand_panel()
        self._build_hand_waypoint_block(parent)

    def _build_hand_waypoint_block(self, parent: ttk.Frame) -> None:
        hw = ttk.LabelFrame(parent, text="手路点记录 (当前面板: 臂 TCP / CAN)", padding=6)
        hw.pack(fill=tk.BOTH, expand=False, pady=(6, 0))

        cols = ("note", "side", "chan", "point")
        tw = ttk.Frame(hw)
        tw.pack(fill=tk.BOTH, expand=True)
        self.hand_wp_tree = ttk.Treeview(tw, columns=cols, show="headings", height=6)
        self.hand_wp_tree.heading("note", text="备注")
        self.hand_wp_tree.heading("side", text="侧")
        self.hand_wp_tree.heading("chan", text="通道")
        self.hand_wp_tree.heading("point", text="记录点")
        self.hand_wp_tree.column("note", width=118)
        self.hand_wp_tree.column("side", width=36)
        self.hand_wp_tree.column("chan", width=52)
        self.hand_wp_tree.column("point", width=60)
        self.hand_wp_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        hwsb = ttk.Scrollbar(tw, orient=tk.VERTICAL, command=self.hand_wp_tree.yview)
        hwsb.pack(side=tk.RIGHT, fill=tk.Y)
        self.hand_wp_tree.configure(yscrollcommand=hwsb.set)

        wf = ttk.Frame(hw)
        wf.pack(fill=tk.X, pady=(4, 0))
        ttk.Label(wf, text="备注").pack(side=tk.LEFT)
        self.var_hand_wp_note = tk.StringVar(value="")
        ttk.Entry(wf, textvariable=self.var_hand_wp_note, width=20).pack(side=tk.LEFT, padx=4)
        ttk.Button(wf, text="记录当前手形", command=self._hand_wp_record).pack(side=tk.LEFT, padx=4)
        ttk.Button(wf, text="移至选中点", command=self._hand_wp_go).pack(side=tk.LEFT, padx=4)
        ttk.Button(wf, text="删除选中", command=self._hand_wp_delete).pack(side=tk.LEFT, padx=4)
        ttk.Button(wf, text="保存 JSON", command=self._hand_wp_save).pack(side=tk.LEFT, padx=8)
        ttk.Button(wf, text="加载 JSON", command=self._hand_wp_load).pack(side=tk.LEFT, padx=2)

        hseqf = ttk.Frame(hw)
        hseqf.pack(fill=tk.X, pady=(6, 0))
        ttk.Label(hseqf, text="顺序执行").pack(side=tk.LEFT)
        self.var_hand_wp_sequence = tk.StringVar(value="")
        ttk.Entry(hseqf, textvariable=self.var_hand_wp_sequence, width=22).pack(side=tk.LEFT, padx=4)
        ttk.Button(hseqf, text="按顺序执行", command=self._hand_wp_execute_sequence).pack(side=tk.LEFT, padx=4)
        ttk.Label(hseqf, text="点编号从 1 起；如 34521 或 3,4,5,10,1", font=("", 8), foreground="gray").pack(
            side=tk.LEFT, padx=(4, 0)
        )

    def _hand_wp_row_values(self, wp: Dict[str, Any], index_one_based: int) -> tuple:
        note = str(wp.get("note", ""))
        side_zh = _zh_side_lr(str(wp.get("side", "left")))
        chan = "臂TCP" if wp.get("mode", "tcp") == "tcp" else "CAN"
        return (note, side_zh, chan, f"点{index_one_based}")

    def _hand_wp_renumber_rows(self) -> None:
        for i, item in enumerate(self.hand_wp_tree.get_children()):
            vals = list(self.hand_wp_tree.item(item, "values"))
            if len(vals) >= 4:
                vals[3] = f"点{i + 1}"
                self.hand_wp_tree.item(item, values=tuple(vals))

    def _hand_wp_apply_tcp_dict(self, bot: Any, wp: Dict[str, Any]) -> bool:
        side = str(wp.get("side", "left"))
        arm = self.session.arm_enum(side)
        dof = int(wp.get("dof", 6))
        n = 10 if dof == 10 else 6
        pos = list(wp.get("positions", []))
        torques = list(wp.get("torques", []))
        if len(pos) != n or len(torques) != n:
            return False
        pos_i = [max(0, min(255, int(x))) for x in pos]
        torques_i = [max(0, min(255, int(x))) for x in torques]
        if n == 6:
            ok1 = bot.l6_set_position(arm, pos_i)
            ok2 = bot.l6_set_effort(arm, torques_i)
            return ok1 and ok2
        ok1 = bot.l10_set_position(arm, pos_i)
        ok2 = bot.l10_set_effort(arm, torques_i)
        return ok1 and ok2

    def _hand_wp_apply_with_cont(self, wp: Dict[str, Any], cont: Callable[[bool, str], None]) -> None:
        mode = wp.get("mode", "tcp")
        if mode == "tcp":

            def fn(bot: Any) -> bool:
                return self._hand_wp_apply_tcp_dict(bot, wp)

            self.session.with_robot(
                fn,
                lambda r: self.root.after(0, lambda: cont(bool(r), "" if r else "TCP 失败")),
                lambda e: self.root.after(0, lambda: cont(False, str(e))),
            )
            return
        if not self.can_hand.is_open:
            cont(False, "CAN 手未连接")
            return
        wk = str(wp.get("kind", "L6"))
        if self.can_hand.current_kind != wk:
            cont(False, f"路点为 {wk}，当前已连接为 {self.can_hand.current_kind}")
            return
        angles = list(wp.get("angles", []))
        torques = list(wp.get("torques", []))
        expect = 16 if wk == "L25" else 6
        if len(angles) != expect or len(torques) != expect:
            cont(False, f"点数据长度应为 {expect}")
            return
        angles_f = [max(0.0, min(100.0, float(a))) for a in angles]
        torques_f = [max(0.0, min(100.0, float(t))) for t in torques]
        self.can_hand.apply_angles_and_torques(
            angles_f,
            torques_f,
            on_ok=lambda _: self.root.after(0, lambda: cont(True, "")),
            on_err=lambda e: self.root.after(0, lambda: cont(False, str(e))),
        )

    def _hand_canvas_update_scroll(self) -> None:
        c = getattr(self, "_hand_canvas", None)
        if c is None:
            return
        try:
            c.update_idletasks()
            bbox = c.bbox("all")
            if bbox:
                c.configure(scrollregion=bbox)
        except tk.TclError:
            pass

    def _switch_hand_panel(self) -> None:
        if self.var_hand_mode.get() == "arm":
            self.frame_hand_can.pack_forget()
            self.frame_hand_tcp.pack(fill=tk.BOTH, expand=True)
        else:
            self.frame_hand_tcp.pack_forget()
            self.frame_hand_can.pack(fill=tk.BOTH, expand=True)
        self.root.after_idle(self._hand_canvas_update_scroll)

    # --- TCP hand (arm path) ---
    def _build_hand_tcp_panel(self, parent: ttk.Frame) -> None:
        f = ttk.LabelFrame(parent, text="通过臂控制 — lbot TCP", padding=6)
        f.pack(fill=tk.BOTH, expand=True, pady=(0, 4))

        self.var_hand_side_tcp = tk.StringVar(value="left")
        ttk.Radiobutton(f, text="左手", variable=self.var_hand_side_tcp, value="left").grid(row=0, column=0, sticky=tk.W)
        ttk.Radiobutton(f, text="右手", variable=self.var_hand_side_tcp, value="right").grid(row=0, column=1, sticky=tk.W)

        self.var_hand_dof = tk.StringVar(value="6")
        ttk.Label(f, text="自由度").grid(row=1, column=0, sticky=tk.W, pady=(6, 0))
        ttk.Radiobutton(f, text="6 (L6)", variable=self.var_hand_dof, value="6", command=self._rebuild_hand_tcp_rows).grid(
            row=1, column=1, sticky=tk.W, pady=(6, 0)
        )
        ttk.Radiobutton(f, text="10 (L10)", variable=self.var_hand_dof, value="10", command=self._rebuild_hand_tcp_rows).grid(
            row=1, column=2, sticky=tk.W, pady=(6, 0)
        )

        self.hand_tcp_frame = ttk.Frame(f)
        self.hand_tcp_frame.grid(row=2, column=0, columnspan=4, sticky=tk.NSEW, pady=(8, 0))
        self.hand_tcp_frame.columnconfigure(1, weight=1)
        self.hand_position_vars: List[tk.IntVar] = []
        self.hand_torque_vars: List[tk.StringVar] = []
        self._rebuild_hand_tcp_rows()

        ttk.Button(f, text="应用手位置与力矩", command=self._hand_tcp_apply).grid(row=3, column=0, columnspan=2, pady=(10, 0), sticky=tk.W)

        f.columnconfigure(3, weight=1)
        f.rowconfigure(2, weight=1)

    def _rebuild_hand_tcp_rows(self) -> None:
        for w in self.hand_tcp_frame.winfo_children():
            w.destroy()
        self.hand_position_vars.clear()
        self.hand_torque_vars.clear()
        n = 10 if self.var_hand_dof.get() == "10" else 6
        labels = _tcp_hand_finger_labels(n)
        ttk.Label(self.hand_tcp_frame, text="手指 / 关节").grid(row=0, column=0, sticky=tk.W)
        ttk.Label(self.hand_tcp_frame, text="张开 (滑块 + 数值, 0–255)").grid(row=0, column=1, sticky=tk.W, padx=(8, 0))
        ttk.Label(self.hand_tcp_frame, text="力矩 (0–255)").grid(row=0, column=2, sticky=tk.W, padx=(8, 0))
        for i in range(n):
            ttk.Label(self.hand_tcp_frame, text=labels[i]).grid(row=i + 1, column=0, sticky=tk.W, pady=1)
            iv = tk.IntVar(value=200)
            row_open = ttk.Frame(self.hand_tcp_frame)
            row_open.grid(row=i + 1, column=1, sticky=tk.EW, padx=(8, 4), pady=1)
            row_open.columnconfigure(0, weight=1)
            sc = tk.Scale(
                row_open,
                variable=iv,
                from_=0,
                to=255,
                orient=tk.HORIZONTAL,
                length=160,
                resolution=1,
                showvalue=1,
            )
            sc.grid(row=0, column=0, sticky=tk.EW)
            en = ttk.Entry(row_open, width=6)

            def _sync_entry_from_iv(*_a: object, _iv: tk.IntVar = iv, _en: ttk.Entry = en) -> None:
                try:
                    _en.delete(0, tk.END)
                    _en.insert(0, str(int(_iv.get())))
                except tk.TclError:
                    pass

            iv.trace_add("write", lambda *_a: _sync_entry_from_iv())

            def _commit_tcp_open(_evt: Optional[object] = None, _iv: tk.IntVar = iv, _en: ttk.Entry = en) -> None:
                try:
                    v = int(_en.get().strip())
                    _iv.set(max(0, min(255, v)))
                except ValueError:
                    _sync_entry_from_iv()

            en.insert(0, str(iv.get()))
            en.grid(row=0, column=1, padx=(6, 0))
            en.bind("<FocusOut>", _commit_tcp_open)
            en.bind("<Return>", _commit_tcp_open)

            self.hand_position_vars.append(iv)
            tv = tk.StringVar(value="128")
            ttk.Entry(self.hand_tcp_frame, textvariable=tv, width=7).grid(row=i + 1, column=2, sticky=tk.W, padx=(8, 0), pady=1)
            self.hand_torque_vars.append(tv)
        self.root.after_idle(self._hand_canvas_update_scroll)

    # --- CAN hand (direct) ---
    def _build_hand_can_panel(self, parent: ttk.Frame) -> None:
        f = ttk.LabelFrame(parent, text="通过 CAN — linkerbot.hand", padding=6)
        f.pack(fill=tk.BOTH, expand=True)

        ttk.Label(f, text="CAN 接口").grid(row=0, column=0, sticky=tk.W)
        self.var_can_if = tk.StringVar(value="can0")
        ttk.Entry(f, textvariable=self.var_can_if, width=10).grid(row=0, column=1, sticky=tk.W)

        self.var_can_kind = tk.StringVar(value="L6")
        ttk.Label(f, text="型号").grid(row=0, column=2, padx=(12, 0), sticky=tk.W)
        self._cb_can_kind = ttk.Combobox(
            f, textvariable=self.var_can_kind, values=("L6", "L25"), width=6, state="readonly"
        )
        self._cb_can_kind.grid(row=0, column=3, sticky=tk.W)
        self._cb_can_kind.bind("<<ComboboxSelected>>", lambda _e: self._refresh_can_joint_rows())

        self.var_can_side = tk.StringVar(value="left")
        ttk.Radiobutton(f, text="左", variable=self.var_can_side, value="left").grid(row=1, column=0, sticky=tk.W, pady=(6, 0))
        ttk.Radiobutton(f, text="右", variable=self.var_can_side, value="right").grid(row=1, column=1, sticky=tk.W, pady=(6, 0))

        bf = ttk.Frame(f)
        bf.grid(row=2, column=0, columnspan=4, sticky=tk.W, pady=(8, 0))
        ttk.Button(bf, text="打开 CAN 手", command=self._can_open).pack(side=tk.LEFT, padx=2)
        ttk.Button(bf, text="关闭 CAN 手", command=self._can_close).pack(side=tk.LEFT, padx=2)

        ttk.Label(f, text="各关节张开与力矩 (0–100 %)").grid(row=3, column=0, columnspan=4, sticky=tk.W, pady=(8, 0))
        self.can_joint_frame = ttk.Frame(f)
        self.can_joint_frame.grid(row=4, column=0, columnspan=4, sticky=tk.NSEW)
        self.can_joint_frame.columnconfigure(1, weight=1)
        self.can_angle_vars: List[tk.DoubleVar] = []
        self.can_torque_vars: List[tk.StringVar] = []
        self._rebuild_can_joint_controls(6)

        ttk.Button(f, text="应用角度", command=self._can_apply_angles).grid(row=5, column=0, pady=(8, 0), sticky=tk.W)
        ttk.Button(f, text="应用力矩", command=self._can_apply_torques).grid(row=5, column=1, pady=(8, 0), sticky=tk.W)
        ttk.Button(f, text="按型号刷新行数", command=self._refresh_can_joint_rows).grid(row=5, column=2, pady=(8, 0), sticky=tk.W)

        f.rowconfigure(4, weight=1)
        f.columnconfigure(3, weight=1)

    def _can_dof_count(self) -> int:
        return 16 if self.var_can_kind.get() == "L25" else 6

    def _can_joint_labels(self, n: int) -> List[str]:
        if n == 6:
            return ["拇指屈伸", "拇指侧摆", "食指", "中指", "无名指", "小指"]
        return [f"关节{i}" for i in range(n)]  # L25: 16 路

    def _rebuild_can_joint_controls(self, n: int) -> None:
        for w in self.can_joint_frame.winfo_children():
            w.destroy()
        self.can_angle_vars.clear()
        self.can_torque_vars.clear()
        labels = self._can_joint_labels(n)
        ttk.Label(self.can_joint_frame, text="关节").grid(row=0, column=0, sticky=tk.W)
        ttk.Label(self.can_joint_frame, text="张开 % (滑块 + 数值)").grid(row=0, column=1, sticky=tk.W, padx=(8, 0))
        ttk.Label(self.can_joint_frame, text="力矩 %").grid(row=0, column=2, sticky=tk.W, padx=(8, 0))
        for i in range(n):
            ttk.Label(self.can_joint_frame, text=labels[i]).grid(row=i + 1, column=0, sticky=tk.W, pady=1)
            dv = tk.DoubleVar(value=60.0)
            row_open = ttk.Frame(self.can_joint_frame)
            row_open.grid(row=i + 1, column=1, sticky=tk.EW, padx=(8, 4), pady=1)
            row_open.columnconfigure(0, weight=1)
            sc = tk.Scale(
                row_open,
                variable=dv,
                from_=0.0,
                to=100.0,
                orient=tk.HORIZONTAL,
                length=140,
                resolution=0.5,
                showvalue=1,
            )
            sc.grid(row=0, column=0, sticky=tk.EW)
            en = ttk.Entry(row_open, width=7)

            def _sync_can_entry(*_a: object, _dv: tk.DoubleVar = dv, _en: ttk.Entry = en) -> None:
                try:
                    _en.delete(0, tk.END)
                    v = float(_dv.get())
                    _en.insert(0, f"{v:g}")
                except tk.TclError:
                    pass

            dv.trace_add("write", lambda *_a: _sync_can_entry())

            def _commit_can_open(_evt: Optional[object] = None, _dv: tk.DoubleVar = dv, _en: ttk.Entry = en) -> None:
                try:
                    v = float(_en.get().strip())
                    _dv.set(max(0.0, min(100.0, v)))
                except ValueError:
                    _sync_can_entry()

            en.insert(0, "60")
            en.grid(row=0, column=1, padx=(6, 0))
            en.bind("<FocusOut>", _commit_can_open)
            en.bind("<Return>", _commit_can_open)

            self.can_angle_vars.append(dv)
            tv = tk.StringVar(value="50")
            ttk.Entry(self.can_joint_frame, textvariable=tv, width=8).grid(row=i + 1, column=2, sticky=tk.W, padx=(8, 0), pady=1)
            self.can_torque_vars.append(tv)
        self.root.after_idle(self._hand_canvas_update_scroll)

    def _refresh_can_joint_rows(self, _event: object = None) -> None:
        self._rebuild_can_joint_controls(self._can_dof_count())

    def _toast(self, msg: str, err: bool = False) -> None:
        self.lbl_arm_status.configure(text=msg, foreground=("red" if err else "green"))

    def _browse_workspace(self) -> None:
        cur = self.var_workspace.get().strip()
        initialdir = cur if cur and Path(cur).is_dir() else str(Path.home())
        d = filedialog.askdirectory(title="选择 dexbot_bottom_layer 目录", initialdir=initialdir)
        if d:
            self.var_workspace.set(d)

    def _save_workspace_path(self) -> None:
        raw = self.var_workspace.get().strip()
        if not raw:
            messagebox.showwarning("提示", "请先填写路径或点击浏览选择目录。")
            return
        p = Path(raw)
        ok, msg = validate_workspace_root(p)
        if not ok:
            messagebox.showerror("路径无效", msg)
            return
        try:
            save_dexbot_bottom_layer(p)
        except OSError as e:
            messagebox.showerror("保存失败", str(e))
            return
        self.var_workspace.set(str(p.resolve()))
        messagebox.showinfo(
            "已保存",
            f"已写入配置文件：\n{workspace_config_path()}\n\n请重新启动本程序后，新的工作区路径才会生效。",
        )
        self._persist_save_all()

    def _arm_connect(self) -> None:
        os.environ["DEXBOT_ARM_BACKEND"] = "lbot"
        host = self.var_host.get().strip()
        if not host:
            messagebox.showwarning("提示", "请填写 IP")
            return
        self.lbl_arm_status.configure(text="正在连接…", foreground="blue")

        def ok(r: bool) -> None:
            if r:
                self._toast("已连接 (lbot)")
                self._start_poll()
            else:
                self._toast("连接失败", err=True)

        def err(e: BaseException) -> None:
            self._toast(f"错误: {e}", err=True)

        self.session.connect(host, lambda r: self.root.after(0, lambda: ok(r)), lambda e: self.root.after(0, lambda: err(e)))

    def _arm_disconnect(self) -> None:
        self._stop_poll()

        def ok(_: None) -> None:
            self._toast("已断开")

        def err(e: BaseException) -> None:
            self._toast(f"断开异常: {e}", err=True)

        self.session.disconnect(ok, err)

    def _start_poll(self) -> None:
        self._stop_poll()
        self._poll_after = self.root.after(150, self._poll_joints)

    def _stop_poll(self) -> None:
        if self._poll_after is not None:
            try:
                self.root.after_cancel(self._poll_after)
            except Exception:
                pass
            self._poll_after = None

    def _poll_joints(self) -> None:
        arm = self.session.arm_enum(self.var_arm_side.get())

        def read_fn(bot: Any) -> tuple[Any, Any]:
            joints = bot.get_joint_positions(arm)
            pose = bot.get_cartesian_pose(arm)
            return joints, pose

        def done(payload: Any) -> None:
            js: Any = None
            pose: Any = None
            if isinstance(payload, tuple) and len(payload) == 2:
                js, pose = payload
            if isinstance(js, list) and len(js) == 7:
                for i, v in enumerate(js):
                    self.joint_live[i].configure(text=f"{v:.4f}")
            if isinstance(pose, tuple) and len(pose) == 2:
                pos, euler = pose
                self.lbl_pose_live.configure(
                    text=(
                        f"位置(m): x={float(pos.x):.4f}, y={float(pos.y):.4f}, z={float(pos.z):.4f}\n"
                        f"欧拉角(rad): roll={float(euler.roll):.4f}, pitch={float(euler.pitch):.4f}, yaw={float(euler.yaw):.4f}"
                    )
                )
            self._poll_after = self.root.after(150, self._poll_joints)

        def on_err(_e: BaseException) -> None:
            self._poll_after = self.root.after(400, self._poll_joints)

        self.session.with_robot(read_fn, lambda js: self.root.after(0, lambda: done(js)), lambda e: self.root.after(0, lambda: on_err(e)))

    def _parse_joints_from_entries(self) -> List[float]:
        out: List[float] = []
        for e in self.joint_entries:
            out.append(float(e.get().strip()))
        return out

    def _arm_fill_from_live(self) -> None:
        for i, lb in enumerate(self.joint_live):
            t = lb.cget("text")
            if t and t != "—":
                self.joint_entries[i].delete(0, tk.END)
                self.joint_entries[i].insert(0, t)

    def _arm_clear_joints(self) -> None:
        for e in self.joint_entries:
            e.delete(0, tk.END)
            e.insert(0, "0.0")
        self._toast("关节目标已清零")
        self._persist_save_all()

    def _arm_move_joint(self) -> None:
        try:
            joints = self._parse_joints_from_entries()
            sp = float(self.var_speed.get())
            ac = float(self.var_accel.get())
        except ValueError:
            messagebox.showerror("输入错误", "关节、速度、加速度需为数字")
            return
        arm = self.session.arm_enum(self.var_arm_side.get())

        def fn(bot: Any) -> bool:
            return bot.move_to_joint_target(arm, joints, speed=sp, accel=ac, block=True)

        self.session.with_robot(fn, lambda r: self.root.after(0, lambda: self._toast("运动指令已发送" if r else "运动失败", err=not r)), lambda e: self.root.after(0, lambda: self._toast(str(e), err=True)))

    def _arm_enable(self, en: bool) -> None:
        arm = self.session.arm_enum(self.var_arm_side.get())

        def fn(bot: Any) -> bool:
            return bot.enable_arm(arm, en)

        self.session.with_robot(fn, lambda r: self.root.after(0, lambda: self._toast("上电成功" if en and r else "下电成功" if r else "指令失败", err=not r)), lambda e: self.root.after(0, lambda: self._toast(str(e), err=True)))

    def _wp_record(self) -> None:
        arm = self.var_arm_side.get()

        def fn(bot: Any) -> Optional[List[float]]:
            return bot.get_joint_positions(self.session.arm_enum(arm))

        def ok(js: Any) -> None:
            if not isinstance(js, list):
                return
            note = self.var_wp_note.get().strip() or "未命名"
            self.waypoints.append({"note": note, "arm": arm, "joints": list(js)})
            n = len(self.waypoints)
            self.tree.insert("", tk.END, values=(note, arm, f"点{n}"))
            self._toast(f"已记录: {note} ({n})")
            self._persist_save_all()

        self.session.with_robot(fn, lambda r: self.root.after(0, lambda: ok(r)), lambda e: self.root.after(0, lambda: self._toast(str(e), err=True)))

    def _wp_go(self) -> None:
        sel = self.tree.selection()
        if not sel:
            messagebox.showinfo("提示", "请先选中一行")
            return
        idx = self.tree.index(sel[0])
        if idx < 0 or idx >= len(self.waypoints):
            messagebox.showerror("错误", "内部索引与列表不一致，请重新加载路点")
            return
        wp = self.waypoints[idx]
        arm_s = str(wp.get("arm", "left"))
        joints = list(wp.get("joints", []))
        if len(joints) != 7:
            messagebox.showerror("错误", "路点需要包含 7 个关节弧度")
            return
        arm = self.session.arm_enum(arm_s)
        try:
            sp = float(self.var_speed.get())
            ac = float(self.var_accel.get())
        except ValueError:
            sp, ac = 0.5, 0.1

        def fn(bot: Any) -> bool:
            return bot.move_to_joint_target(arm, joints, speed=sp, accel=ac, block=True)

        self.session.with_robot(fn, lambda r: self.root.after(0, lambda: self._toast("已到达指令发送" if r else "失败", err=not r)), lambda e: self.root.after(0, lambda: self._toast(str(e), err=True)))

    def _parse_wp_sequence(self, raw: str) -> List[int]:
        """1-based 点编号。含逗号/空格时按分隔解析；否则每位数字表示一个点（仅 1–9）。"""
        s = raw.strip().replace("，", ",")
        if not s:
            return []
        if re.search(r"[,，\s]", s):
            out: List[int] = []
            for p in re.split(r"[,，\s]+", s):
                p = p.strip()
                if not p:
                    continue
                if not p.isdigit():
                    raise ValueError(f"非法编号: {p}")
                n = int(p)
                if n < 1:
                    raise ValueError("点编号须从 1 开始")
                out.append(n)
            return out
        out2: List[int] = []
        for c in s:
            if not c.isdigit():
                raise ValueError(f"非法字符: {c}（无分隔符时每位只能是 1–9）")
            d = int(c)
            if d < 1:
                raise ValueError("点编号须从 1 开始")
            out2.append(d)
        return out2

    def _wp_execute_sequence(self) -> None:
        try:
            seq = self._parse_wp_sequence(self.var_wp_sequence.get())
        except ValueError as e:
            messagebox.showerror("顺序格式错误", str(e))
            return
        if not seq:
            messagebox.showwarning("提示", "请输入执行顺序，例如 34521 或 3,4,5,10,1")
            return
        nw = len(self.waypoints)
        for n in seq:
            if n < 1 or n > nw:
                messagebox.showerror("错误", f"点 {n} 不存在（当前共 {nw} 个点）")
                return
        try:
            sp = float(self.var_speed.get())
            ac = float(self.var_accel.get())
        except ValueError:
            messagebox.showerror("输入错误", "速度与加速度须为数字")
            return

        moves: List[tuple[Any, List[float]]] = []
        for n in seq:
            wp = self.waypoints[n - 1]
            arm_s = str(wp.get("arm", "left"))
            joints = list(wp.get("joints", []))
            if len(joints) != 7:
                messagebox.showerror("错误", f"点{n} 的关节数据异常")
                return
            moves.append((self.session.arm_enum(arm_s), joints))

        def fn(bot: Any) -> bool:
            for arm, joints in moves:
                if not bot.move_to_joint_target(arm, joints, speed=sp, accel=ac, block=True):
                    return False
            return True

        self.session.with_robot(
            fn,
            lambda r: self.root.after(
                0, lambda: self._toast("顺序执行完成" if r else "顺序执行失败", err=not r)
            ),
            lambda e: self.root.after(0, lambda: self._toast(str(e), err=True)),
        )

    def _wp_delete(self) -> None:
        sel = self.tree.selection()
        if not sel:
            return
        idx = self.tree.index(sel[0])
        self.tree.delete(sel[0])
        if 0 <= idx < len(self.waypoints):
            del self.waypoints[idx]
        self._wp_renumber_rows()
        self._persist_save_all()

    def _wp_save(self) -> None:
        path = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON", "*.json")])
        if not path:
            return
        data = {"waypoints": self.waypoints}
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        self._toast(f"已保存 {path}")
        self._persist_save_all()

    def _wp_load(self) -> None:
        path = filedialog.askopenfilename(filetypes=[("JSON", "*.json")])
        if not path:
            return
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        self.waypoints = list(data.get("waypoints", []))
        for i in self.tree.get_children():
            self.tree.delete(i)
        for i, wp in enumerate(self.waypoints):
            self.tree.insert(
                "",
                tk.END,
                values=(wp.get("note", ""), wp.get("arm", "left"), f"点{i + 1}"),
            )
        self._toast(f"已加载 {len(self.waypoints)} 点")
        self._persist_save_all()

    def _hand_wp_record(self) -> None:
        note = self.var_hand_wp_note.get().strip() or "未命名"
        if self.var_hand_mode.get() == "arm":
            side = self.var_hand_side_tcp.get()
            dof = int(self.var_hand_dof.get())
            n = 10 if dof == 10 else 6
            try:
                pos = [max(0, min(255, int(self.hand_position_vars[i].get()))) for i in range(n)]
                torques = [max(0, min(255, int(self.hand_torque_vars[i].get().strip()))) for i in range(n)]
            except (ValueError, IndexError, tk.TclError):
                messagebox.showerror("输入错误", "各指张开/力矩需为 0–255 的整数")
                return
            wp: Dict[str, Any] = {
                "mode": "tcp",
                "note": note,
                "side": side,
                "dof": dof,
                "positions": pos,
                "torques": torques,
            }
        else:
            side = self.var_can_side.get()
            kind = self.var_can_kind.get()
            cn = self._can_dof_count()
            if len(self.can_angle_vars) != cn:
                self._rebuild_can_joint_controls(cn)
            try:
                angles = [max(0.0, min(100.0, float(self.can_angle_vars[i].get()))) for i in range(cn)]
                torques = [max(0.0, min(100.0, float(self.can_torque_vars[i].get().strip()))) for i in range(cn)]
            except (ValueError, IndexError, tk.TclError):
                messagebox.showerror("输入错误", "CAN 手各关节数值需为数字")
                return
            wp = {
                "mode": "can",
                "note": note,
                "side": side,
                "kind": kind,
                "angles": angles,
                "torques": torques,
            }
        self.hand_waypoints.append(wp)
        m = len(self.hand_waypoints)
        self.hand_wp_tree.insert("", tk.END, values=self._hand_wp_row_values(wp, m))
        self._toast(f"已记录手路点: {note} ({m})")
        self._persist_save_all()

    def _hand_wp_go(self) -> None:
        sel = self.hand_wp_tree.selection()
        if not sel:
            messagebox.showinfo("提示", "请先选中一行")
            return
        idx = self.hand_wp_tree.index(sel[0])
        if idx < 0 or idx >= len(self.hand_waypoints):
            messagebox.showerror("错误", "内部索引与列表不一致，请重新加载")
            return
        wp = self.hand_waypoints[idx]

        def cont(ok: bool, msg: str) -> None:
            self._toast("手路点已应用" if ok else (msg or "失败"), err=not ok)

        self._hand_wp_apply_with_cont(wp, cont)

    def _hand_wp_execute_sequence(self) -> None:
        try:
            seq = self._parse_wp_sequence(self.var_hand_wp_sequence.get())
        except ValueError as e:
            messagebox.showerror("顺序格式错误", str(e))
            return
        if not seq:
            messagebox.showwarning("提示", "请输入执行顺序，例如 34521 或 3,4,5,10,1")
            return
        nw = len(self.hand_waypoints)
        for n in seq:
            if n < 1 or n > nw:
                messagebox.showerror("错误", f"点 {n} 不存在（当前共 {nw} 个点）")
                return

        def run_k(k: int) -> None:
            if k >= len(seq):
                self._toast("手顺序执行完成")
                return
            wp = self.hand_waypoints[seq[k] - 1]

            def cont(ok: bool, msg: str) -> None:
                if not ok:
                    self._toast(msg or "手顺序执行中断", err=True)
                    return
                run_k(k + 1)

            self._hand_wp_apply_with_cont(wp, cont)

        run_k(0)

    def _hand_wp_delete(self) -> None:
        sel = self.hand_wp_tree.selection()
        if not sel:
            return
        idx = self.hand_wp_tree.index(sel[0])
        self.hand_wp_tree.delete(sel[0])
        if 0 <= idx < len(self.hand_waypoints):
            del self.hand_waypoints[idx]
        self._hand_wp_renumber_rows()
        self._persist_save_all()

    def _hand_wp_save(self) -> None:
        path = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON", "*.json")])
        if not path:
            return
        data = {"hand_waypoints": self.hand_waypoints}
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        self._toast(f"手路点已保存 {path}")
        self._persist_save_all()

    def _hand_wp_load(self) -> None:
        path = filedialog.askopenfilename(filetypes=[("JSON", "*.json")])
        if not path:
            return
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        self.hand_waypoints = list(data.get("hand_waypoints", []))
        for i in self.hand_wp_tree.get_children():
            self.hand_wp_tree.delete(i)
        for i, wp in enumerate(self.hand_waypoints):
            self.hand_wp_tree.insert("", tk.END, values=self._hand_wp_row_values(wp, i + 1))
        self._toast(f"已加载 {len(self.hand_waypoints)} 个手路点")
        self._persist_save_all()

    def _hand_tcp_apply(self) -> None:
        side = self.var_hand_side_tcp.get()
        arm = self.session.arm_enum(side)
        n = 10 if self.var_hand_dof.get() == "10" else 6
        try:
            pos = []
            torques = []
            for i in range(n):
                pos.append(max(0, min(255, int(self.hand_position_vars[i].get()))))
                torques.append(max(0, min(255, int(self.hand_torque_vars[i].get().strip()))))
        except (ValueError, IndexError, tk.TclError):
            messagebox.showerror("输入错误", "各指张开/力矩需为 0–255 的整数")
            return

        def fn(bot: Any) -> bool:
            if n == 6:
                ok1 = bot.l6_set_position(arm, pos)
                ok2 = bot.l6_set_effort(arm, torques)
                return ok1 and ok2
            ok1 = bot.l10_set_position(arm, pos)
            ok2 = bot.l10_set_effort(arm, torques)
            return ok1 and ok2

        self.session.with_robot(fn, lambda r: self.root.after(0, lambda: self._toast("手指令已发送" if r else "手指令失败", err=not r)), lambda e: self.root.after(0, lambda: self._toast(str(e), err=True)))

    def _can_open(self) -> None:
        kind = self.var_can_kind.get()  # type: ignore[arg-type]
        side = self.var_can_side.get()
        iface = self.var_can_if.get().strip() or "can0"

        def ok(_: None) -> None:
            self._toast("CAN 手已连接")

        def err(e: BaseException) -> None:
            messagebox.showerror("CAN 手", str(e))
            self._toast(f"CAN 失败: {e}", err=True)

        self.can_hand.open_hand(kind, side, iface, lambda _: self.root.after(0, lambda: ok(None)), lambda e: self.root.after(0, lambda: err(e)))

    def _can_close(self) -> None:
        self.can_hand.close_hand(lambda _: self.root.after(0, lambda: self._toast("CAN 手已关闭")), lambda e: self.root.after(0, lambda: self._toast(str(e), err=True)))

    def _can_apply_angles(self) -> None:
        n = self._can_dof_count()
        if len(self.can_angle_vars) != n:
            self._rebuild_can_joint_controls(n)
        try:
            angles = [max(0.0, min(100.0, float(x.get()))) for x in self.can_angle_vars[:n]]
        except (ValueError, tk.TclError):
            messagebox.showerror("输入错误", "各关节张开需为数字")
            return

        self.can_hand.set_angles_percent(angles, lambda _: self.root.after(0, lambda: self._toast("CAN 角度已发送")), lambda e: self.root.after(0, lambda: self._toast(str(e), err=True)))

    def _can_apply_torques(self) -> None:
        n = self._can_dof_count()
        if len(self.can_torque_vars) != n:
            self._rebuild_can_joint_controls(n)
        try:
            tq = [max(0.0, min(100.0, float(x.get().strip()))) for x in self.can_torque_vars[:n]]
        except ValueError:
            messagebox.showerror("输入错误", "力矩需为数字")
            return
        self.can_hand.set_torques_percent(tq, lambda _: self.root.after(0, lambda: self._toast("CAN 力矩已发送")), lambda e: self.root.after(0, lambda: self._toast(str(e), err=True)))

    def _on_close(self) -> None:
        try:
            self._persist_save_all()
        except Exception:
            pass
        self._stop_poll()
        try:
            self.session.shutdown()
        except Exception:
            pass
        try:
            self.can_hand.shutdown()
        except Exception:
            pass
        self.root.destroy()
