import os
import tkinter as tk
from tkinter import ttk, filedialog
from datetime import datetime

from cuttofo_calibration.business.sample_manager import SampleRecord
from cuttofo_calibration.business.xcore_drag_controller import XcoreDragController


class ControlPanel(ttk.Frame):
    def __init__(self, parent, calib_client, sample_mgr, aruco, node,
                 arm_host="192.168.2.161", arm_r_ip="192.168.2.161",
                 arm_l_ip="192.168.2.160", arm_side="right"):
        super().__init__(parent)
        self._calib = calib_client
        self._samples = sample_mgr
        self._aruco = aruco
        self._node = node
        self._arm_host = arm_host
        self._arm_r_ip = arm_r_ip
        self._arm_l_ip = arm_l_ip
        self._arm_side = arm_side
        self._arm = XcoreDragController(host=arm_host, arm=arm_side)

        mode_frame = ttk.LabelFrame(self, text="模式", padding=5)
        self._mode = tk.StringVar(value="manual")
        ttk.Radiobutton(mode_frame, text="手动", variable=self._mode, value="manual").pack(anchor=tk.W)
        mode_frame.pack(fill=tk.X, pady=(0, 5))

        arm_select_frame = ttk.LabelFrame(self, text="机械臂选择", padding=5)
        self._arm_side_var = tk.StringVar(value=arm_side)
        btn_sel = ttk.Frame(arm_select_frame)
        ttk.Radiobutton(btn_sel, text="右臂", variable=self._arm_side_var,
                        value="right", command=self._on_arm_switch).pack(side=tk.LEFT, padx=2)
        ttk.Radiobutton(btn_sel, text="左臂", variable=self._arm_side_var,
                        value="left", command=self._on_arm_switch).pack(side=tk.LEFT, padx=2)
        btn_sel.pack(fill=tk.X)
        ip_frame = ttk.Frame(arm_select_frame)
        ttk.Label(ip_frame, text="IP:").pack(side=tk.LEFT)
        self._ip_entry = ttk.Entry(ip_frame)
        self._ip_entry.insert(0, arm_host)
        self._ip_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=2)
        self._btn_reconnect = ttk.Button(ip_frame, text="重连", command=self.on_reconnect, width=6)
        self._btn_reconnect.pack(side=tk.RIGHT)
        ip_frame.pack(fill=tk.X, pady=(2, 0))
        arm_select_frame.pack(fill=tk.X, pady=(0, 5))

        arm_ctrl_frame = ttk.LabelFrame(self, text="机械臂控制", padding=5)
        self._arm_status_label = ttk.Label(arm_ctrl_frame, text="● 未连接", foreground="gray")
        self._arm_status_label.pack(anchor=tk.W)
        btn_drag = ttk.Frame(arm_ctrl_frame)
        self._btn_drag_on = ttk.Button(btn_drag, text="🔓 开启拖动", command=self.on_drag_on)
        self._btn_drag_on.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=1)
        self._btn_drag_off = ttk.Button(btn_drag, text="🔒 关闭拖动", command=self.on_drag_off,
                                        state=tk.DISABLED)
        self._btn_drag_off.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=1)
        btn_drag.pack(fill=tk.X)
        arm_ctrl_frame.pack(fill=tk.X, pady=(0, 5))

        status_frame = ttk.LabelFrame(self, text="状态", padding=5)
        self._status_label = ttk.Label(status_frame, text="● 就绪", foreground="gray")
        self._status_label.pack(anchor=tk.W)
        self._progress = ttk.Progressbar(status_frame, mode="determinate")
        self._progress.pack(fill=tk.X, pady=(2, 0))
        self._progress_label = ttk.Label(status_frame, text="0/30")
        self._progress_label.pack(anchor=tk.E)
        status_frame.pack(fill=tk.X, pady=(0, 5))

        btn_frame = ttk.LabelFrame(self, text="操作", padding=5)
        self._btn_start = ttk.Button(btn_frame, text="开始标定", command=self.on_start)
        self._btn_start.pack(fill=tk.X)
        self._btn_stop = ttk.Button(btn_frame, text="停止", command=self.on_stop, state=tk.DISABLED)
        self._btn_stop.pack(fill=tk.X)
        ttk.Separator(btn_frame).pack(fill=tk.X, pady=3)
        self._btn_record = ttk.Button(btn_frame, text="记录采样 [Enter]", command=self.on_record,
                                      state=tk.DISABLED)
        self._btn_record.pack(fill=tk.X)
        self._btn_delete = ttk.Button(btn_frame, text="删除上条 [Backspace]", command=self.on_delete,
                                      state=tk.DISABLED)
        self._btn_delete.pack(fill=tk.X)
        ttk.Separator(btn_frame).pack(fill=tk.X, pady=3)
        self._btn_compute = ttk.Button(btn_frame, text="计算标定结果 [Ctrl+C]", command=self.on_compute)
        self._btn_compute.pack(fill=tk.X)
        self._btn_save = ttk.Button(btn_frame, text="保存结果", command=self.on_save_result)
        self._btn_save.pack(fill=tk.X)
        self._btn_save_csv = ttk.Button(btn_frame, text="导出 CSV", command=self.on_save_csv)
        self._btn_save_csv.pack(fill=tk.X)
        btn_frame.pack(fill=tk.X, pady=(0, 5))

        param_frame = ttk.LabelFrame(self, text="参数", padding=5)
        ttk.Label(param_frame, text="marker (m):").grid(row=0, column=0, sticky=tk.W)
        self._marker_entry = ttk.Entry(param_frame, width=8)
        self._marker_entry.insert(0, "0.038")
        self._marker_entry.grid(row=0, column=1, sticky=tk.E)
        ttk.Label(param_frame, text="max 样本:").grid(row=1, column=0, sticky=tk.W)
        self._max_entry = ttk.Entry(param_frame, width=8)
        self._max_entry.insert(0, "30")
        self._max_entry.grid(row=1, column=1, sticky=tk.E)
        param_frame.columnconfigure(1, weight=1)
        param_frame.pack(fill=tk.X, pady=(0, 5))

        list_frame = ttk.LabelFrame(self, text="采样列表", padding=5)
        cols = ("#", "TCP (base)", "稳")
        self._tree = ttk.Treeview(list_frame, columns=cols, show="headings", height=10)
        self._tree.heading("#", text="#")
        self._tree.heading("TCP (base)", text="TCP (base)")
        self._tree.heading("稳", text="稳")
        self._tree.column("#", width=30, anchor=tk.CENTER)
        self._tree.column("TCP (base)", width=180)
        self._tree.column("稳", width=30, anchor=tk.CENTER)
        scroll = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self._tree.yview)
        self._tree.configure(yscrollcommand=scroll.set)
        self._tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scroll.pack(side=tk.RIGHT, fill=tk.Y)
        list_frame.pack(fill=tk.BOTH, expand=True)

        self.after(300, self._connect_arm)

    def _on_arm_switch(self):
        new_side = self._arm_side_var.get()
        if new_side != self._arm_side:
            self._arm_side = new_side
            new_ip = self._arm_r_ip if new_side == "right" else self._arm_l_ip
            self._ip_entry.delete(0, tk.END)
            self._ip_entry.insert(0, new_ip)
            self._arm_host = new_ip
            self._reset_connection()

    def on_reconnect(self):
        new_ip = self._ip_entry.get().strip()
        if new_ip:
            self._arm_host = new_ip
        self._reset_connection()

    def _reset_connection(self):
        self._arm.disconnect()
        self._arm = XcoreDragController(host=self._arm_host, arm=self._arm_side)
        self._arm_status_label.configure(text="● 连接中...", foreground="orange")
        self._btn_drag_on.configure(state=tk.DISABLED)
        self._btn_drag_off.configure(state=tk.DISABLED)
        self.update()
        self.after(50, self._do_connect_arm)

    def _connect_arm(self):
        self._arm_status_label.configure(text="● 连接中...", foreground="orange")
        self.update()
        self.after(100, self._do_connect_arm)

    def _do_connect_arm(self):
        try:
            ok = self._arm.connect()
        except Exception:
            ok = False
        if ok:
            self._arm_status_label.configure(text="● 已连接（运动中）", foreground="green")
            self._btn_drag_on.configure(state=tk.NORMAL)
        else:
            self._arm_status_label.configure(text="● 连接失败（重试=重连）", foreground="red")
            self._btn_drag_on.configure(state=tk.DISABLED)

    def on_drag_on(self):
        self._btn_drag_on.configure(state=tk.DISABLED)
        self._arm_status_label.configure(text="● 开启拖动中...", foreground="orange")
        self.update()
        self.after(50, self._do_drag_on)

    def _do_drag_on(self):
        try:
            ok = self._arm.enable_drag()
        except Exception:
            ok = False
        if ok:
            self._arm_status_label.configure(text="● 拖动模式（可移动机械臂）", foreground="blue")
            self._btn_drag_off.configure(state=tk.NORMAL)
        else:
            self._arm_status_label.configure(text="● 开启拖动失败", foreground="red")
            self._btn_drag_on.configure(state=tk.NORMAL)

    def on_drag_off(self):
        self._btn_drag_off.configure(state=tk.DISABLED)
        self._arm_status_label.configure(text="● 关闭拖动中...", foreground="orange")
        self.update()
        self.after(50, self._do_drag_off)

    def _do_drag_off(self):
        try:
            ok = self._arm.disable_drag()
        except Exception:
            ok = False
        if ok:
            self._arm_status_label.configure(text="● 已连接（运动中）", foreground="green")
            self._btn_drag_on.configure(state=tk.NORMAL)
        else:
            self._arm_status_label.configure(text="● 关闭拖动失败", foreground="red")
            self._btn_drag_off.configure(state=tk.NORMAL)

    def refresh(self):
        for item in self._tree.get_children():
            self._tree.delete(item)
        for rec in self._samples.get_list():
            tcp = rec.tcp_position
            self._tree.insert("", tk.END, values=(
                rec.index,
                f"{tcp[0]:.2f}, {tcp[1]:.2f}, {tcp[2]:.2f}",
                "✓" if rec.is_stable else "✗",
            ))
        n = self._samples.count
        max_n = self._max()
        self._progress["maximum"] = max_n
        self._progress["value"] = n
        self._progress_label.configure(text=f"{n}/{max_n}")
        self._update_status_label()

    def _max(self) -> int:
        try:
            return int(self._max_entry.get())
        except (ValueError, TypeError):
            return 30

    def _update_status_label(self):
        st = self._calib.status
        if not st:
            return
        if "computing" in st.lower() or "solving" in st.lower():
            self._status_label.configure(text="● 计算中", foreground="orange")
        elif "sampling" in st.lower() or "recording" in st.lower():
            self._status_label.configure(text="● 采集中", foreground="blue")
        elif "ready" in st.lower() or "idle" in st.lower():
            self._status_label.configure(text="● 就绪", foreground="green")
        elif "error" in st.lower():
            self._status_label.configure(text="● 错误", foreground="red")

    def on_start(self):
        self._btn_start.configure(state=tk.DISABLED)
        self._status_label.configure(text="● 启动中...", foreground="orange")
        self.after(100, self._do_start)

    def _do_start(self):
        ok = self._calib.start_calibration()
        if ok:
            self._status_label.configure(text="● 已启动", foreground="green")
            self._btn_stop.configure(state=tk.NORMAL)
            self._btn_record.configure(state=tk.NORMAL)
            self._btn_delete.configure(state=tk.NORMAL)
        else:
            self._status_label.configure(text="● 启动失败", foreground="red")
            self._btn_start.configure(state=tk.NORMAL)

    def on_stop(self):
        self._btn_stop.configure(state=tk.DISABLED)
        self.after(50, self._do_stop)

    def _do_stop(self):
        self._calib.stop_calibration()
        self._btn_start.configure(state=tk.NORMAL)
        self._btn_stop.configure(state=tk.DISABLED)
        self._btn_record.configure(state=tk.DISABLED)
        self._btn_delete.configure(state=tk.DISABLED)
        self._status_label.configure(text="● 已停止", foreground="gray")

    def on_record(self):
        self._btn_record.configure(state=tk.DISABLED)
        aruco_pose = self._aruco.get_latest_pose()
        is_stable = self._aruco.is_stable
        self.after(50, self._do_record, aruco_pose, is_stable)

    def _do_record(self, aruco_pose, is_stable):
        if self._samples.count >= self._max():
            self._btn_record.configure(state=tk.NORMAL)
            return
        tcp = (0.0, 0.0, 0.0)
        tcp_ori = (0.0, 0.0, 0.0, 1.0)
        try:
            pose = self._arm.get_pose()
            if pose is not None:
                pos, eul = pose
                tcp = (float(pos[0]), float(pos[1]), float(pos[2]))
                tcp_ori = (float(eul[0]), float(eul[1]), float(eul[2]), 0.0)
            else:
                self._status_label.configure(text="● 警告: 未读到TCP位姿", foreground="orange")
        except Exception:
            self._status_label.configure(text="● 警告: 读取TCP失败", foreground="orange")
        aruco_pos = (0.0, 0.0, 0.0)
        aruco_ori = (0.0, 0.0, 0.0, 1.0)
        if aruco_pose is not None:
            aruco_pos = (aruco_pose.pose.position.x, aruco_pose.pose.position.y,
                        aruco_pose.pose.position.z)
            aruco_ori = (aruco_pose.pose.orientation.x, aruco_pose.pose.orientation.y,
                        aruco_pose.pose.orientation.z, aruco_pose.pose.orientation.w)

        joints = self._arm.get_joints()
        joint_angles = tuple(joints) if joints else ()

        ok = self._calib.record_sample()
        if ok:
            rec = SampleRecord(
                index=self._samples.count + 1,
                tcp_position=tcp,
                tcp_orientation=tcp_ori,
                aruco_position=aruco_pos,
                aruco_orientation=aruco_ori,
                joint_angles=joint_angles,
                is_stable=is_stable,
            )
            self._samples.add_sample(rec)
        self._btn_record.configure(state=tk.NORMAL)

    def on_delete(self):
        self._btn_delete.configure(state=tk.DISABLED)
        self.after(50, self._do_delete)

    def _do_delete(self):
        ok = self._calib.delete_last()
        if ok:
            self._samples.delete_last()
        self._btn_delete.configure(state=tk.NORMAL)

    def on_compute(self):
        self._status_label.configure(text="● 计算中...", foreground="orange")
        self._btn_compute.configure(state=tk.DISABLED)
        self.after(100, self._do_compute)

    def _do_compute(self):
        ok = self._calib.compute_calibration()
        if ok:
            self._status_label.configure(text="● 计算完成", foreground="green")
        else:
            self._status_label.configure(text="● 计算失败", foreground="red")
        self._btn_compute.configure(state=tk.NORMAL)

    def on_save_result(self):
        result = self._calib.result
        if not result:
            self._status_label.configure(text="● 无标定结果", foreground="red")
            return
        import yaml
        default_dir = os.path.expanduser(
            f"~/Project/dexbot_ros2_ws/src/config/calib_{self._arm_side}"
        )
        os.makedirs(default_dir, exist_ok=True)
        path = filedialog.asksaveasfilename(
            initialdir=default_dir,
            initialfile=f"calibration_result_{self._arm_side}.yaml",
            defaultextension=".yaml",
            filetypes=[("YAML files", "*.yaml"), ("All files", "*.*")],
        )
        if not path:
            return
        try:
            with open(path, "w") as f:
                yaml.safe_dump(result, f, default_flow_style=False, allow_unicode=True)
            self._status_label.configure(text="● 结果已保存", foreground="green")
        except Exception as e:
            self._status_label.configure(text=f"● 保存失败: {e}", foreground="red")

    def on_save_csv(self):
        side = self._arm_side
        default_dir = os.path.expanduser(
            f"~/Project/dexbot_ros2_ws/src/config/calib_{side}"
        )
        os.makedirs(default_dir, exist_ok=True)
        path = filedialog.asksaveasfilename(
            initialdir=default_dir,
            initialfile=f"calibration_samples_{side}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
        )
        if not path:
            return
        try:
            self._samples.save_csv(path)
            self._status_label.configure(text="● CSV 已导出", foreground="green")
        except Exception as e:
            self._status_label.configure(text=f"● 导出失败: {e}", foreground="red")
