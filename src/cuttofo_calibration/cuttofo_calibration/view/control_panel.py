import tkinter as tk
from tkinter import ttk
from datetime import datetime

from cuttofo_calibration.business.sample_manager import SampleRecord
from cuttofo_lbot.lbot_arm_adapter import LbotArmAdapter


class ControlPanel(ttk.Frame):
    def __init__(self, parent, calib_client, sample_mgr, aruco, node,
                 arm_host="192.168.10.21", arm_type="right"):
        super().__init__(parent)
        self._calib = calib_client
        self._samples = sample_mgr
        self._aruco = aruco
        self._node = node
        self._arm = LbotArmAdapter(host=arm_host, arm=arm_type)

        mode_frame = ttk.LabelFrame(self, text="模式", padding=5)
        self._mode = tk.StringVar(value="manual")
        ttk.Radiobutton(mode_frame, text="手动", variable=self._mode, value="manual").pack(anchor=tk.W)
        mode_frame.pack(fill=tk.X, pady=(0, 5))

        arm_frame = ttk.LabelFrame(self, text="机械臂控制", padding=5)
        self._arm_status_label = ttk.Label(arm_frame, text="● 未连接", foreground="gray")
        self._arm_status_label.pack(anchor=tk.W)
        btn_arm = ttk.Frame(arm_frame)
        self._btn_power_on = ttk.Button(btn_arm, text="⚡ 上电", command=self.on_power_on)
        self._btn_power_on.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=1)
        self._btn_power_off = ttk.Button(btn_arm, text="💤 下电", command=self.on_power_off,
                                          state=tk.DISABLED)
        self._btn_power_off.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=1)
        btn_arm.pack(fill=tk.X)
        arm_frame.pack(fill=tk.X, pady=(0, 5))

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
        self._btn_save = ttk.Button(btn_frame, text="导出 CSV", command=self.on_save_csv)
        self._btn_save.pack(fill=tk.X)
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
            self._arm_status_label.configure(text="● 已连接（已上电）", foreground="green")
            self._btn_power_off.configure(state=tk.NORMAL)
            self._btn_power_on.configure(state=tk.DISABLED)
        else:
            self._arm_status_label.configure(text="● 连接失败（重试=重启GUI）", foreground="red")
            self._btn_power_on.configure(state=tk.DISABLED)

    def on_power_on(self):
        self._btn_power_on.configure(state=tk.DISABLED)
        self._arm_status_label.configure(text="● 上电中...", foreground="orange")
        self.after(50, self._do_power_on)

    def _do_power_on(self):
        try:
            ok = self._arm.enable_arm(True)
        except Exception:
            ok = False
        if ok:
            self._arm_status_label.configure(text="● 已上电", foreground="green")
            self._btn_power_off.configure(state=tk.NORMAL)
        else:
            self._arm_status_label.configure(text="● 上电失败", foreground="red")
            self._btn_power_on.configure(state=tk.NORMAL)

    def on_power_off(self):
        self._btn_power_off.configure(state=tk.DISABLED)
        self._arm_status_label.configure(text="● 下电中...", foreground="orange")
        self.after(50, self._do_power_off)

    def _do_power_off(self):
        try:
            ok = self._arm.enable_arm(False)
        except Exception:
            ok = False
        if ok:
            self._btn_power_on.configure(state=tk.NORMAL)
            self._arm_status_label.configure(text="● 已下电（可拖动机械臂）", foreground="blue")
        else:
            self._arm_status_label.configure(text="● 下电失败", foreground="red")
            self._btn_power_off.configure(state=tk.NORMAL)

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
        t = (0.0, 0.0, 0.0)
        try:
            pose = self._arm.get_pose()
            if pose is not None:
                pos, _ori = pose
                tcp = (float(pos[0]), float(pos[1]), float(pos[2]))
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

        ok = self._calib.record_sample()
        if ok:
            rec = SampleRecord(
                index=self._samples.count + 1,
                tcp_position=tcp,
                aruco_position=aruco_pos,
                aruco_orientation=aruco_ori,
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

    def on_save_csv(self):
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        self._samples.save_csv(f"calibration_samples_{ts}.csv")