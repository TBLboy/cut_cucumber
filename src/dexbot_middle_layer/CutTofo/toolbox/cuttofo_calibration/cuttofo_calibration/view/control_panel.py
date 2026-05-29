"""控制面板"""

from __future__ import annotations

import logging
import math
import numbers
import os
import threading
import time
import tkinter as tk
from tkinter import ttk, filedialog
from datetime import datetime

from cuttofo_calibration.business.sample_manager import SampleRecord
from cuttofo_calibration.business.xcore_drag_controller import XcoreDragController

logger = logging.getLogger(__name__)


class ControlPanel(ttk.Frame):
    def __init__(self, parent, sample_mgr, aruco, node,
                 arm_host="192.168.2.161", arm_r_ip="192.168.2.161",
                 arm_l_ip="192.168.2.160", arm_side="right",
                 metrics_bar=None):
        super().__init__(parent)
        self._samples = sample_mgr
        self._aruco = aruco
        self._node = node
        self._metrics = metrics_bar
        self._arm_host = arm_host
        self._arm_r_ip = arm_r_ip
        self._arm_l_ip = arm_l_ip
        self._arm_side = arm_side
        self._arm = XcoreDragController(host=arm_host, arm=arm_side)
        self._last_result: dict | None = None
        self._tree_dirty = True
        self._last_joint_values: tuple[float, ...] | None = None
        self._cached_joints: tuple[float, ...] | None = None
        self._joints_run = True
        self._joints_thread = threading.Thread(target=self._joints_worker, daemon=True)
        self._joints_thread.start()

        logger.info("ControlPanel 初始化: arm_side=%s, arm_host=%s, arm_r_ip=%s, arm_l_ip=%s",
                    arm_side, arm_host, arm_r_ip, arm_l_ip)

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

        joint_frame = ttk.LabelFrame(self, text="关节角度", padding=5)
        self._joint_labels: list[ttk.Label] = []
        for i in range(7):
            lbl = ttk.Label(joint_frame, text=f"J{i+1}: ---\N{DEGREE SIGN}", width=12, anchor=tk.W)
            lbl.grid(row=i // 4, column=i % 4, padx=1, pady=1, sticky=tk.W)
            self._joint_labels.append(lbl)
        joint_frame.pack(fill=tk.X, pady=(0, 5))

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
        self._btn_record = ttk.Button(btn_frame, text="记录采样 [Enter]", command=self.on_record)
        self._btn_record.pack(fill=tk.X)
        self._btn_delete = ttk.Button(btn_frame, text="删除上条 [Backspace]", command=self.on_delete)
        self._btn_delete.pack(fill=tk.X)
        ttk.Separator(btn_frame).pack(fill=tk.X, pady=3)
        self._btn_compute = ttk.Button(btn_frame, text="计算标定结果 [Alt+C]", command=self.on_compute)
        self._btn_compute.pack(fill=tk.X)
        self._btn_save = ttk.Button(btn_frame, text="保存结果", command=self.on_save_result)
        self._btn_save.pack(fill=tk.X)
        self._btn_save_csv = ttk.Button(btn_frame, text="导出 CSV", command=self.on_save_csv)
        self._btn_save_csv.pack(fill=tk.X)
        ttk.Separator(btn_frame).pack(fill=tk.X, pady=3)
        self._btn_clear = ttk.Button(btn_frame, text="清除所有保存点位", command=self.on_clear_saved)
        self._btn_clear.pack(fill=tk.X)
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

        self._load_samples()
        self.after(300, self._connect_arm)

    def set_metrics_bar(self, metrics_bar):
        self._metrics = metrics_bar

    def _load_samples(self):
        n = self._samples.load()
        self._tree_dirty = True
        if n > 0:
            self._status_label.configure(text=f"● 已加载 {n} 个保存的采样", foreground="blue")
            logger.info("启动时加载了 %d 个保存采样", n)

    def _on_arm_switch(self):
        new_side = self._arm_side_var.get()
        if new_side != self._arm_side:
            self._arm_side = new_side
            new_ip = self._arm_r_ip if new_side == "right" else self._arm_l_ip
            self._ip_entry.delete(0, tk.END)
            self._ip_entry.insert(0, new_ip)
            self._arm_host = new_ip
            logger.info("切换机械臂: side=%s, ip=%s", new_side, new_ip)
            self._reset_connection()

    def _joints_worker(self):
        while self._joints_run:
            arm = self._arm
            if arm.connected:
                try:
                    joints = arm.get_joints()
                    if joints is not None and len(joints) >= 7:
                        self._cached_joints = tuple(joints)
                except Exception:
                    pass
            else:
                self._cached_joints = None
            time.sleep(0.1)

    def on_reconnect(self):
        new_ip = self._ip_entry.get().strip()
        if new_ip:
            self._arm_host = new_ip
        logger.info("手动重连: ip=%s", self._arm_host)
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
            logger.info("机械臂连接成功: %s", self._arm_host)
        else:
            self._arm_status_label.configure(text="● 连接失败（重试=重连）", foreground="red")
            logger.error("机械臂连接失败: %s", self._arm_host)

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
            logger.info("拖动模式已开启")
        else:
            self._arm_status_label.configure(text="● 开启拖动失败", foreground="red")
            self._btn_drag_on.configure(state=tk.NORMAL)
            logger.error("开启拖动失败")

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
            logger.info("拖动模式已关闭，机械臂已上电")
        else:
            self._arm_status_label.configure(text="● 关闭拖动失败", foreground="red")
            self._btn_drag_off.configure(state=tk.NORMAL)
            logger.error("关闭拖动失败")

    def refresh(self):
        if self._tree_dirty:
            for item in self._tree.get_children():
                self._tree.delete(item)
            for rec in self._samples.get_list():
                tcp = rec.tcp_position
                self._tree.insert("", tk.END, values=(
                    rec.index,
                    f"{tcp[0]:.2f}, {tcp[1]:.2f}, {tcp[2]:.2f}",
                    "✓" if rec.is_stable else "✗",
                ))
            self._tree_dirty = False
        n = self._samples.count
        max_n = self._max()
        self._progress["maximum"] = max_n
        self._progress["value"] = n
        self._progress_label.configure(text=f"{n}/{max_n}")

        self._refresh_joints()

    def _refresh_joints(self):
        if not self._arm.connected:
            if self._last_joint_values is not None:
                for lbl in self._joint_labels:
                    lbl.configure(foreground="gray")
                self._last_joint_values = None
            return
        joints = self._cached_joints
        if joints is None or len(joints) < 7:
            if self._last_joint_values is not None:
                for lbl in self._joint_labels:
                    lbl.configure(foreground="orange")
                self._last_joint_values = None
            return
        if self._last_joint_values == joints:
            return
        self._last_joint_values = joints
        for i in range(7):
            deg = math.degrees(joints[i])
            self._joint_labels[i].configure(
                text=f"J{i+1}: {deg:.1f}\N{DEGREE SIGN}",
                foreground="black",
            )

    def _max(self) -> int:
        try:
            return int(self._max_entry.get())
        except (ValueError, TypeError):
            return 30

    def on_record(self):
        if self._arm.is_drag:
            self._status_label.configure(
                text="● 请先关闭拖动再记录采样（拖动模式下TCP不可读）",
                foreground="red",
            )
            return
        self._btn_record.configure(state=tk.DISABLED)
        self._status_label.configure(text="● 采集中...", foreground="orange")
        self.after(10, self._do_record)

    def _do_record(self):
        import numpy as np
        from scipy.spatial.transform import Rotation

        if self._samples.count >= self._max():
            self._btn_record.configure(state=tk.NORMAL)
            return

        # 强制稳定性检查
        if not self._aruco.is_stable:
            self._status_label.configure(
                text="● ArUco 不稳定，请保持静止后重试",
                foreground="orange",
            )
            self._btn_record.configure(state=tk.NORMAL)
            return

        # 同步读取 TCP 和 ArUco（同一时刻）
        tcp = (0.0, 0.0, 0.0)
        tcp_ori = (0.0, 0.0, 0.0)
        try:
            pose = self._arm.get_pose()
            if pose is not None:
                pos, eul = pose
                tcp = (float(pos[0]), float(pos[1]), float(pos[2]))
                tcp_ori = (float(eul[0]), float(eul[1]), float(eul[2]))
                logger.info("读取TCP: pos=(%.6f, %.6f, %.6f) eul=(%.6f, %.6f, %.6f)", *tcp, *tcp_ori)
            else:
                self._status_label.configure(text="● 警告: 未读到TCP位姿", foreground="orange")
                logger.warning("get_pose 返回 None")
                self._btn_record.configure(state=tk.NORMAL)
                return
        except Exception as e:
            self._status_label.configure(text=f"● 警告: 读取TCP失败 ({e})", foreground="orange")
            logger.exception("读取TCP失败")
            self._btn_record.configure(state=tk.NORMAL)
            return

        # 使用多帧平均的 ArUco 位姿（精度更高）
        T_avg = self._aruco.get_averaged_pose(min_frames=5)
        if T_avg is None:
            # 回退到单帧
            aruco_pose = self._aruco.get_latest_pose()
            if aruco_pose is None:
                self._status_label.configure(text="● 警告: 未检测到ArUco", foreground="orange")
                logger.warning("ArUco 位姿为 None")
                self._btn_record.configure(state=tk.NORMAL)
                return
            aruco_pos = (aruco_pose.pose.position.x, aruco_pose.pose.position.y,
                         aruco_pose.pose.position.z)
            aruco_ori = (aruco_pose.pose.orientation.x, aruco_pose.pose.orientation.y,
                         aruco_pose.pose.orientation.z, aruco_pose.pose.orientation.w)
        else:
            aruco_pos = tuple(T_avg[:3, 3].tolist())
            q = Rotation.from_matrix(T_avg[:3, :3]).as_quat()  # [x, y, z, w]
            aruco_ori = (float(q[0]), float(q[1]), float(q[2]), float(q[3]))

        is_stable = self._aruco.is_stable
        logger.info("ArUco(avg): pos=(%.6f, %.6f, %.6f) quat=(%.6f, %.6f, %.6f, %.6f) stable=%s",
                    *aruco_pos, *aruco_ori, is_stable)

        # 覆盖度检查：新样本 TCP 位置与已有样本至少相距 3cm
        min_dist = self._check_coverage(tcp)
        if min_dist is not None and min_dist < 0.03:
            self._status_label.configure(
                text=f"● 位置与已有样本太近 ({min_dist*1000:.0f}mm < 30mm)，请移动更远",
                foreground="orange",
            )
            self._btn_record.configure(state=tk.NORMAL)
            return

        joints = self._arm.get_joints()
        joint_angles = tuple(joints) if joints else ()

        rec = SampleRecord(
            index=self._samples.count + 1,
            tcp_position=tcp,
            tcp_euler=tcp_ori,
            aruco_position=aruco_pos,
            aruco_orientation=aruco_ori,
            joint_angles=joint_angles,
            is_stable=is_stable,
        )
        self._samples.add_sample(rec)
        self._tree_dirty = True
        self._status_label.configure(
            text=f"● 已记录 #{rec.index} TCP=({tcp[0]:.3f},{tcp[1]:.3f},{tcp[2]:.3f})",
            foreground="green",
        )
        self._btn_record.configure(state=tk.NORMAL)

    def _check_coverage(self, tcp_pos: tuple) -> float | None:
        """检查新样本与已有样本的最小距离，返回最小距离(m)或None(无已有样本)"""
        import numpy as np
        samples = self._samples.get_list()
        if not samples:
            return None
        new_pos = np.array(tcp_pos)
        min_dist = float("inf")
        for rec in samples:
            dist = float(np.linalg.norm(new_pos - np.array(rec.tcp_position)))
            if dist < min_dist:
                min_dist = dist
        return min_dist

    def on_delete(self):
        if self._samples.count > 0:
            self._samples.delete_last()
            self._tree_dirty = True
            self._status_label.configure(text=f"● 已删除，剩余 {self._samples.count}", foreground="blue")
        else:
            self._status_label.configure(text="● 无可删除的样本", foreground="gray")

    def on_compute(self):
        if self._samples.count < 8:
            self._status_label.configure(text="● 至少需要8个样本（建议15+）", foreground="red")
            return
        self._status_label.configure(text="● 计算中...", foreground="orange")
        self._btn_compute.configure(state=tk.DISABLED)
        self._compute_result = None
        threading.Thread(target=self._do_compute, daemon=True).start()

    def _do_compute(self):
        try:
            result = self._samples.compute_hand_eye()
            self._compute_result = result
        except Exception:
            logger.exception("后台计算失败")
            self._compute_result = None
        self.after(50, self._on_compute_done)

    def _on_compute_done(self):
        try:
            result = self._to_builtin_types(self._compute_result)
            if result is not None:
                self._last_result = result
                rmse_mm = float(result.get("rmse_mm", 0.0))
                rmse_deg = float(result.get("rmse_deg", 0.0))
                self._status_label.configure(text=f"● 计算完成 RMSE={rmse_mm:.2f} mm, {rmse_deg:.2f}°", foreground="green")
                if self._metrics is not None:
                    self._metrics.set_rmse(rmse_mm, rmse_deg)
                T_base_cam = result.get("T_base_cam", [])
                diag = [T_base_cam[i][i] for i in range(min(4, len(T_base_cam)))] if T_base_cam else []
                logger.info("标定结果: rmse_mm=%.4f, rmse_deg=%.4f, T_base_cam 对角线=%s",
                            rmse_mm, rmse_deg,
                            [f"{float(v):.6f}" for v in diag])
            else:
                self._status_label.configure(text="● 计算失败（样本不足或奇异)", foreground="red")
                logger.error("标定计算失败")
        except Exception:
            logger.exception("处理标定结果失败")
            self._status_label.configure(text="● 处理标定结果失败", foreground="red")
        finally:
            self._btn_compute.configure(state=tk.NORMAL)

    def _to_builtin_types(self, value):
        if value is None:
            return None
        if isinstance(value, dict):
            return {k: self._to_builtin_types(v) for k, v in value.items()}
        if isinstance(value, (list, tuple)):
            return [self._to_builtin_types(v) for v in value]
        if hasattr(value, "item"):
            return value.item()
        if isinstance(value, numbers.Real):
            return float(value)
        return value

    def on_save_result(self):
        if self._last_result is None:
            self._status_label.configure(text="● 请先计算标定结果", foreground="red")
            return
        import yaml
        from cuttofo_calibration.business.ws_paths import default_calib_output_dir

        default_dir = default_calib_output_dir(self._arm_side)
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
                yaml.safe_dump(self._to_builtin_types(self._last_result), f,
                               default_flow_style=False, allow_unicode=True)
            self._status_label.configure(text="● 结果已保存", foreground="green")
            logger.info("标定结果已保存: %s", path)
        except Exception as e:
            self._status_label.configure(text=f"● 保存失败: {e}", foreground="red")
            logger.exception("保存结果失败")

    def on_save_csv(self):
        from cuttofo_calibration.business.ws_paths import default_calib_output_dir

        side = self._arm_side
        default_dir = default_calib_output_dir(side)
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
            logger.exception("CSV 导出失败")

    def on_clear_saved(self):
        self._samples.clear_saved()
        self._tree_dirty = True
        self._status_label.configure(text="● 已清除所有保存的点位", foreground="blue")
        logger.info("用户清除所有保存点位")
