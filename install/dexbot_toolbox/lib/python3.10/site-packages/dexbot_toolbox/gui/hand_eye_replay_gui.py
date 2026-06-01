#!/usr/bin/env python3
"""手眼标定逐步回放 GUI（Tkinter）。

用法（需已 source 工作空间）：
  ros2 run dexbot_toolbox hand_eye_replay_gui

前提：
  - xcore_controller_node 已运行（本 GUI 通过 /robot/move_joints 发绝对关节，相当于 MoveJ）
  - hand_eye_calibration_node + aruco + 相机已运行（用于 /calibration/* 采样与计算）
  - 若未起相机：点「后台启动相机链路」执行文本框里的 launch（或自行另开终端）。

说明：本 GUI **不内嵌** RealSense 驱动；后台 launch 会起 ``camera_viewer_node``（OpenCV 窗）与
  ``aruco_detector``。界面内「ArUco 位姿」分组会订阅 **/aruco/pose** 刷新坐标（相机系，无单独系统弹窗）。

流程：
  1) 加载 JSON（dexbot_hand_eye_replay_v1，poses_joint_rad）
  2) 「初始化标定」→ /calibration/start_calibration
  3) 「允许采样」→ 向 /calibration/manual_command 发 "s"（与终端里按 s 相同）
  4) 「下一步位姿」→ /robot/move_joints 当前列表中的下一组关节（弧度）
  5) 「记录样本」→ /calibration/record_sample
  6) 重复 4–5 直至最后一个 pose
  7) 「计算标定」→ /calibration/compute_calibration

机械臂移动与 ``arm_hand_gui`` 中双击 bank id 执行 ``arm_goto`` 的链路一致（``RosServiceBridge`` +
``_arm_motion_lock`` + ``_prepare_arm_for_ros_motion`` + ``/robot/move_joints``）。
"""

from __future__ import annotations

import json
import os
import signal
import subprocess
import threading
import time
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

import numpy as np

from geometry_msgs.msg import PoseStamped
from std_msgs.msg import String

from dexbot_toolbox.gui.arm_hand_gui import RosServiceBridge


def _load_poses_joint_rad(path: str) -> list[list[float]]:
    path = os.path.expanduser(path)
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    poses: list[list[float]] = []
    if isinstance(data, list):
        for row in data:
            poses.append([float(x) for x in row])
    elif isinstance(data, dict):
        if data.get("poses_joint_rad"):
            for row in data["poses_joint_rad"]:
                poses.append([float(x) for x in row])
        elif data.get("poses_joint_deg"):
            for row in data["poses_joint_deg"]:
                poses.append([float(x) * np.pi / 180.0 for x in row])
        else:
            raise ValueError("JSON 需含 poses_joint_rad 或 poses_joint_deg")
    else:
        raise ValueError("不支持的 JSON 格式")
    for i, p in enumerate(poses):
        if len(p) != 7:
            raise ValueError(f"第 {i} 组关节数须为 7")
    return poses


def _default_install_setup_bash() -> str:
    ws = (os.environ.get("DEXBOT_WS") or "").strip()
    if ws:
        p = Path(ws).expanduser() / "install" / "setup.bash"
        if p.is_file():
            return str(p)
    for rel in ("Yiping/dexbot_ros2_ws", "dexbot_ros2_ws"):
        p = Path.home() / rel / "install" / "setup.bash"
        if p.is_file():
            return str(p)
    return str(Path.home() / "Yiping/dexbot_ros2_ws/install/setup.bash")


def _default_camera_bringup_shell() -> str:
    """与 RealSense + 标定 launch 一致；auto_start=false 仅起相机链路，不自动跑臂。

    enable_viewer 默认 true：启动本仓库 ``camera_viewer_node`` 单窗（优先叠显 /aruco/debug_image）。
    若与本机其它 OpenCV/RViz 预览重复，把下行改为 enable_viewer:=false，仅用 RViz 看图。
    """
    ros_distro = os.environ.get("ROS_DISTRO", "humble")
    install_bash = _default_install_setup_bash()
    return f"""set -e
source /opt/ros/{ros_distro}/setup.bash
source "{install_bash}"
ros2 launch dexbot_bringup calibration_manual_withUI.launch.py \\
  enable_camera:=false \\
  launch_realsense:=true \\
  auto_start:=false \\
  manual_enter_to_sample:=false \\
  manual_enable_drag:=false \\
  enable_viewer:=true \\
  camera_image_topic:=/camera/camera/color/image_raw \\
  camera_info_topic:=/camera/camera/color/camera_info
"""


class HandEyeReplayGUI:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("手眼标定 · JSON 逐步回放")
        self._ros: RosServiceBridge | None = None
        self._camera_proc: subprocess.Popen | None = None
        # 与 arm_hand_gui.arm_goto 一致：串行化 move_joints
        self._arm_motion_lock = threading.Lock()
        # 保护 RosServiceBridge 的并发创建（_warm_ros 与 _on_next_pose 可能同时触发）
        self._ros_init_lock = threading.Lock()
        # 本 GUI 无本机 xCore SDK 句柄；与 arm_goto 中 _prepare 逻辑对齐时此恒为 None
        self._xcore_robot = None
        self._manual_pub = None
        self._aruco_sub = None
        self._aruco_pose_msg: object | None = None
        self._aruco_pose_ts = 0.0
        self._cli_calib_start = None
        self._cli_calib_record = None
        self._cli_calib_compute = None

        self._poses: list[list[float]] = []
        self._cursor = 0  # 下一个要执行的 pose 下标

        default_json = (
            Path.home()
            / "Yiping/dexbot_ros2_ws/src/config1/calibration_result_samples.json"
        )
        self.path_var = tk.StringVar(value=str(default_json))
        self.speed_var = tk.DoubleVar(value=0.4)
        self.status_var = tk.StringVar(
            value="就绪：若默认路径下存在 JSON 将自动加载；否则请点「加载」。"
            " 再点「3 下一步位姿」走 /robot/move_joints（需 xcore_controller_node；"
            "若开了 RT 笛卡尔流须先停掉否则 move_joints 会拒绝）。"
        )

        frm = ttk.Frame(root, padding=10)
        frm.grid(row=0, column=0, sticky="nsew")
        root.columnconfigure(0, weight=1)
        root.rowconfigure(0, weight=1)

        r0 = ttk.Frame(frm)
        r0.grid(row=0, column=0, sticky="ew")
        ttk.Label(r0, text="回放 JSON:").pack(side=tk.LEFT)
        ttk.Entry(r0, textvariable=self.path_var, width=72).pack(
            side=tk.LEFT, padx=6, fill=tk.X, expand=True
        )
        ttk.Button(r0, text="浏览…", command=self._browse).pack(side=tk.LEFT)
        ttk.Button(r0, text="加载", command=self._load_file).pack(side=tk.LEFT, padx=(6, 0))

        r1 = ttk.Frame(frm)
        r1.grid(row=1, column=0, sticky="ew", pady=(8, 0))
        ttk.Label(r1, text="move_joints 速度 scale (0~1):").pack(side=tk.LEFT)
        ttk.Entry(r1, textvariable=self.speed_var, width=8).pack(side=tk.LEFT, padx=6)

        cam = ttk.LabelFrame(frm, text="相机 / ArUco / 标定节点（本 GUI 默认不自动起，需手动或下面一键）", padding=8)
        cam.grid(row=2, column=0, sticky="ew", pady=(10, 0))
        ttk.Label(
            cam,
            text=(
                "说明：移动机械臂只走 /robot/move_joints；相机与 /calibration/* 需单独进程。"
                " 点「后台启动…」执行下方 shell（calibration_manual_withUI + RealSense + ArUco + hand_eye；"
                "默认会起一个 OpenCV 相机窗，有 Aruco 时叠加调试图）。"
                " 勿与已运行的同名节点重复。"
            ),
            wraplength=920,
            justify=tk.LEFT,
        ).grid(row=0, column=0, columnspan=2, sticky="w")
        self._camera_cmd = tk.Text(cam, height=6, width=100, wrap="none")
        self._camera_cmd.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(6, 4))
        self._camera_cmd.insert("1.0", _default_camera_bringup_shell())
        cam.columnconfigure(0, weight=1)
        bf = ttk.Frame(cam)
        bf.grid(row=2, column=0, columnspan=2, sticky="w")
        ttk.Button(bf, text="后台启动相机链路", command=self._on_camera_start).pack(
            side=tk.LEFT, padx=(0, 8)
        )
        ttk.Button(bf, text="停止相机子进程", command=self._on_camera_stop).pack(side=tk.LEFT)

        r2 = ttk.LabelFrame(frm, text="标定 / 运动", padding=8)
        r2.grid(row=3, column=0, sticky="ew", pady=(10, 0))
        ttk.Button(r2, text="1 初始化标定 (start_calibration)", command=self._on_start_calib).grid(
            row=0, column=0, padx=4, pady=4, sticky="w"
        )
        ttk.Button(r2, text="2 允许采样 (发 manual_command=s)", command=self._on_allow_sample).grid(
            row=0, column=1, padx=4, pady=4, sticky="w"
        )
        ttk.Button(
            r2,
            text="3 下一步位姿 (move_joints → 当前 JSON 中的下一组关节)",
            command=self._on_next_pose,
        ).grid(row=1, column=0, columnspan=2, padx=4, pady=4, sticky="w")
        ttk.Button(r2, text="4 记录样本 (record_sample)", command=self._on_record).grid(
            row=2, column=0, columnspan=2, padx=4, pady=4, sticky="w"
        )
        ttk.Button(r2, text="5 计算标定 (compute_calibration)", command=self._on_compute).grid(
            row=3, column=0, columnspan=2, padx=4, pady=4, sticky="w"
        )

        self.info_var = tk.StringVar(value="未加载")
        ttk.Label(frm, textvariable=self.info_var, wraplength=900, justify=tk.LEFT).grid(
            row=4, column=0, sticky="w", pady=(10, 0)
        )

        ttk.Label(frm, textvariable=self.status_var, wraplength=900, justify=tk.LEFT).grid(
            row=5, column=0, sticky="w", pady=(8, 0)
        )

        # ArUco：无单独「系统弹窗」，在界面内用等宽字体持续刷新（与 /aruco/pose 同源）
        aruco_fr = ttk.LabelFrame(
            frm,
            text="ArUco 位姿（本窗口内显示 · 话题 /aruco/pose · 坐标为相机系）",
            padding=8,
        )
        aruco_fr.grid(row=6, column=0, sticky="ew", pady=(12, 0))
        aruco_fr.columnconfigure(0, weight=1)
        self.aruco_var = tk.StringVar(
            value="ArUco: 尚未收到数据（后台启动相机链路后，此处约每 250ms 刷新）"
        )
        _aruco_lbl_kw: dict = {
            "master": aruco_fr,
            "textvariable": self.aruco_var,
            "wraplength": 900,
            "justify": tk.LEFT,
        }
        try:
            _sty = ttk.Style()
            _sty.configure("ArucoMono.TLabel", font=("TkFixedFont", 11), foreground="#004a7a")
            _aruco_lbl_kw["style"] = "ArucoMono.TLabel"
        except Exception:
            pass
        ttk.Label(**_aruco_lbl_kw).grid(row=0, column=0, sticky="ew")

        self.root.protocol("WM_DELETE_WINDOW", self._on_close)
        self.root.after(300, self._warm_ros)
        self.root.after(350, self._try_autoload_default_json)
        self._poll_aruco()

    def _warm_ros(self) -> None:
        try:
            self._ensure_ros()
        except Exception as e:
            self._set_status(f"ROS 预热失败: {e}")

    def _try_autoload_default_json(self) -> None:
        """启动时若路径框指向的文件存在，则自动加载（避免只改了路径却忘点「加载」）。"""
        if self._poses:
            return
        path = self.path_var.get().strip()
        if not path:
            return
        p = Path(path).expanduser()
        if not p.is_file():
            self._set_status(f"默认 JSON 不存在，请改路径后点「加载」: {p}")
            return
        try:
            self._poses = _load_poses_joint_rad(str(p))
            self._cursor = 0
            self.info_var.set(
                f"已自动加载 {len(self._poses)} 组关节（{p.name}）。"
                f"「下一步位姿」将依次发送第 1…{len(self._poses)} 组（与当前臂位重复时可能几乎不动）。"
            )
            self._set_status(f"自动加载成功: {p}")
        except Exception as e:
            self._set_status(f"自动加载失败（请手动点「加载」）: {e}")

    def _poll_aruco(self) -> None:
        try:
            if self._ros is not None:
                self.aruco_var.set(self._aruco_pose_summary(max_age_s=5.0))
            else:
                self.aruco_var.set("ArUco: 正在连接 ROS …")
        except Exception as e:
            self.aruco_var.set(f"ArUco: 查询失败 ({e})")
        self.root.after(250, self._poll_aruco)

    def _aruco_pose_summary(self, max_age_s: float = 2.0) -> str:
        if self._aruco_pose_msg is None:
            return "ArUco: 尚未收到 /aruco/pose（请先起相机+aruco_detector）"
        age = time.time() - float(self._aruco_pose_ts)
        if age > float(max_age_s):
            return f"ArUco: /aruco/pose 已 {age:.1f}s 无更新"
        m = self._aruco_pose_msg
        try:
            px = float(m.pose.position.x)
            py = float(m.pose.position.y)
            pz = float(m.pose.position.z)
            qx = float(m.pose.orientation.x)
            qy = float(m.pose.orientation.y)
            qz = float(m.pose.orientation.z)
            qw = float(m.pose.orientation.w)
            fid = str(getattr(m.header, "frame_id", "") or "?")
            return (
                f"ArUco(cam) [{fid}]: pos=({px:.4f},{py:.4f},{pz:.4f})m "
                f"quat=({qx:.3f},{qy:.3f},{qz:.3f},{qw:.3f})  age={age*1000:.0f}ms"
            )
        except Exception:
            return "ArUco: 消息解析失败"

    def _ensure_ros(self) -> RosServiceBridge:
        # 关键：_warm_ros 与 _on_next_pose/_on_record 可能并发首次创建，必须串行
        with self._ros_init_lock:
            if self._ros is None:
                from std_srvs.srv import Trigger

                self._ros = RosServiceBridge(node_name="hand_eye_replay_gui_client")
                self._manual_pub = self._ros.node.create_publisher(
                    String, "/calibration/manual_command", 10
                )
                self._cli_calib_start = self._ros.node.create_client(
                    Trigger, "/calibration/start_calibration"
                )
                self._cli_calib_record = self._ros.node.create_client(
                    Trigger, "/calibration/record_sample"
                )
                self._cli_calib_compute = self._ros.node.create_client(
                    Trigger, "/calibration/compute_calibration"
                )

                def _on_aruco_pose(msg: PoseStamped) -> None:
                    try:
                        self._aruco_pose_msg = msg
                        self._aruco_pose_ts = time.time()
                    except Exception:
                        return

                self._aruco_sub = self._ros.node.create_subscription(
                    PoseStamped, "/aruco/pose", _on_aruco_pose, 10
                )
            return self._ros

    def _prepare_arm_for_ros_motion(self, ros: RosServiceBridge) -> None:
        """与 arm_hand_gui.ArmHandGUI._prepare_arm_for_ros_motion 相同（见 arm_goto 调用前）。"""
        try:
            if self._xcore_robot is not None:
                ec: dict = {}
                self._xcore_robot.disableDrag(ec)
        except Exception:
            pass
        try:
            if ros.cli_enable.wait_for_service(timeout_sec=2.0):
                req = ros.EnableArm.Request()
                req.enable = True
                resp = ros.call(ros.cli_enable, req, timeout_s=10.0)
                if not getattr(resp, "success", False):
                    pass  # 可能已上电，忽略
        except Exception:
            pass

    def _replay_movej_speed(self) -> float:
        """MoveJoints.speed：0~1，与 arm_hand 的 _arm_speed_factor 语义对齐（本 GUI 直接填 0~1）。"""
        try:
            return max(0.0, min(1.0, float(self.speed_var.get())))
        except Exception:
            return 0.4

    def _browse(self) -> None:
        p = filedialog.askopenfilename(
            title="选择 calibration_result_samples.json",
            filetypes=[("JSON", "*.json"), ("All", "*")],
        )
        if p:
            self.path_var.set(p)

    def _load_file(self) -> None:
        try:
            path = self.path_var.get().strip()
            self._poses = _load_poses_joint_rad(path)
            self._cursor = 0
            self.info_var.set(
                f"已加载 {len(self._poses)} 组关节。点「3 下一步位姿」："
                "第 1 次发送第 1 组，第 2 次发送第 2 组…（当前臂若已在第 1 组附近，可能看不出运动）。"
            )
            self._set_status(f"加载成功: {path}")
        except Exception as e:
            messagebox.showerror("加载失败", str(e))
            self._set_status(f"加载失败: {e}")

    def _set_status(self, text: str) -> None:
        self.status_var.set(text)

    def _on_start_calib(self) -> None:
        def work() -> None:
            try:
                from std_srvs.srv import Trigger

                ros = self._ensure_ros()
                assert self._cli_calib_start is not None
                if not ros.wait_clients([self._cli_calib_start], timeout_s=10.0):
                    raise RuntimeError("等待 /calibration/start_calibration 超时（hand_eye 节点是否在跑？）")
                req = Trigger.Request()
                resp = ros.call(self._cli_calib_start, req, timeout_s=30.0)
                ok = bool(getattr(resp, "success", False))
                msg = str(getattr(resp, "message", ""))
                self.root.after(
                    0,
                    lambda: self._set_status(
                        f"start_calibration: {'OK' if ok else 'FAIL'} — {msg}"
                    ),
                )
            except Exception as e:
                self.root.after(0, lambda: self._set_status(f"start_calibration 失败: {e}"))

        threading.Thread(target=work, daemon=True).start()

    def _on_allow_sample(self) -> None:
        try:
            self._ensure_ros()
            assert self._manual_pub is not None
            m = String()
            m.data = "s"
            self._manual_pub.publish(m)
            self._set_status('已发布 manual_command "s"，可点击「记录样本」。')
        except Exception as e:
            self._set_status(f"发布失败: {e}")

    def _on_next_pose(self) -> None:
        if not self._poses:
            messagebox.showwarning(
                "提示",
                "关节列表为空：路径框里的 JSON 尚未加载成功。\n"
                "请点「加载」，或确认启动后自动加载是否成功（见状态栏）。",
            )
            return
        if self._cursor >= len(self._poses):
            messagebox.showinfo("提示", "已是最后一个 pose，无需再 Next")
            return

        joints = list(self._poses[self._cursor])
        idx = int(self._cursor)
        total = len(self._poses)
        self._set_status(
            f"正在请求 /robot/move_joints：发送第 {idx + 1}/{total} 组关节（请稍候，最多约 120s）…"
        )

        def work() -> None:
            try:
                # 与 arm_hand_gui.arm_goto 完全一致（关节来自 JSON 而非 bank）
                with self._arm_motion_lock:
                    joints_f = [float(x) for x in joints]
                    ros = self._ensure_ros()
                    if not ros.wait_clients([ros.cli_movej], timeout_s=5.0):
                        raise RuntimeError("等待 /robot/move_joints 超时")
                    self._prepare_arm_for_ros_motion(ros)
                    req = ros.MoveJoints.Request()
                    req.target_joints = joints_f
                    req.speed = float(self._replay_movej_speed())
                    req.label = f"replay:{idx + 1}"
                    resp = ros.call(ros.cli_movej, req, timeout_s=120.0)
                    if not getattr(resp, "success", False):
                        raise RuntimeError(getattr(resp, "message", "move_joints failed"))
                    msg = str(getattr(resp, "message", ""))
                self.root.after(
                    0,
                    lambda m=msg, i=idx, j=joints: self._after_next(True, m, i, j),
                )
            except Exception as e:
                self.root.after(
                    0,
                    lambda err=str(e), i=idx, j=joints: self._after_next(False, err, i, j),
                )

        threading.Thread(target=work, daemon=True).start()

    def _after_next(
        self,
        ok: bool,
        msg: str,
        idx_executed: int,
        joints: list[float],
    ) -> None:
        total = len(self._poses)
        done_1based = idx_executed + 1
        if ok:
            self._cursor = idx_executed + 1
        deg = np.degrees(np.asarray(joints, dtype=float))
        self.info_var.set(
            f"上次执行: 第 {done_1based}/{total} 组 | 关节(deg): "
            + ", ".join([f"{v:.1f}" for v in deg])
        )
        if ok and self._cursor < total:
            self._set_status(
                f"move_joints OK — {msg} | 下一将执行第 {self._cursor + 1}/{total} 组"
            )
        elif ok and self._cursor >= total:
            self._set_status(f"move_joints OK — {msg} | 已是最后一组，可继续「记录样本」或「计算标定」")
        else:
            self._set_status(f"move_joints FAIL — {msg}（cursor 未前进，可重试）")
            messagebox.showwarning(
                "move_joints 失败",
                f"{msg}\n\n与 arm_hand 双击 bank 相同：已 _prepare_arm_for_ros_motion + /robot/move_joints。\n"
                "请检查 xcore_controller 日志、RT 流是否占用、或另一路运动未释放。",
            )

    def _on_record(self) -> None:
        def work() -> None:
            try:
                from std_srvs.srv import Trigger

                ros = self._ensure_ros()
                assert self._cli_calib_record is not None
                if not ros.wait_clients([self._cli_calib_record], timeout_s=8.0):
                    raise RuntimeError("等待 /calibration/record_sample 超时")
                req = Trigger.Request()
                resp = ros.call(self._cli_calib_record, req, timeout_s=15.0)
                ok = bool(getattr(resp, "success", False))
                msg = str(getattr(resp, "message", ""))
                self.root.after(
                    0,
                    lambda: self._set_status(
                        f"record_sample: {'OK' if ok else 'FAIL'} — {msg}"
                    ),
                )
            except Exception as e:
                self.root.after(0, lambda: self._set_status(f"record_sample 失败: {e}"))

        threading.Thread(target=work, daemon=True).start()

    def _on_compute(self) -> None:
        def work() -> None:
            try:
                from std_srvs.srv import Trigger

                ros = self._ensure_ros()
                assert self._cli_calib_compute is not None
                if not ros.wait_clients([self._cli_calib_compute], timeout_s=8.0):
                    raise RuntimeError("等待 /calibration/compute_calibration 超时")
                req = Trigger.Request()
                resp = ros.call(self._cli_calib_compute, req, timeout_s=120.0)
                ok = bool(getattr(resp, "success", False))
                msg = str(getattr(resp, "message", ""))
                self.root.after(
                    0,
                    lambda: self._set_status(
                        f"compute_calibration: {'OK' if ok else 'FAIL'} — {msg}"
                    ),
                )
            except Exception as e:
                self.root.after(0, lambda: self._set_status(f"compute 失败: {e}"))

        threading.Thread(target=work, daemon=True).start()

    def _on_camera_start(self) -> None:
        if self._camera_proc is not None and self._camera_proc.poll() is None:
            messagebox.showinfo("提示", "相机子进程已在运行；请先「停止相机子进程」再重试。")
            return
        script = self._camera_cmd.get("1.0", "end").strip()
        if not script:
            messagebox.showwarning("提示", "启动脚本为空")
            return

        def work() -> None:
            try:
                proc = subprocess.Popen(
                    ["/bin/bash", "-lc", script],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                    start_new_session=True,
                )
                self.root.after(0, lambda: self._camera_proc_started(proc))
            except Exception as e:
                self.root.after(0, lambda err=str(e): self._set_status(f"启动相机链路失败: {err}"))

        threading.Thread(target=work, daemon=True).start()

    def _camera_proc_started(self, proc: subprocess.Popen) -> None:
        self._camera_proc = proc
        self._set_status(
            "已后台启动相机链路子进程（含 RealSense + ArUco + 标定节点等，视 launch 而定）。"
            " 调试图像见 /aruco/debug_image；ArUco 位姿见 /aruco/pose。"
        )

    def _on_camera_stop(self) -> None:
        p = self._camera_proc
        if p is None or p.poll() is not None:
            self._camera_proc = None
            self._set_status("无运行中的相机子进程。")
            return
        try:
            os.killpg(p.pid, signal.SIGTERM)
        except Exception:
            try:
                p.terminate()
            except Exception:
                pass
        self._camera_proc = None
        self._set_status("已发送 SIGTERM 结束相机子进程组。")

    def _on_close(self) -> None:
        self._on_camera_stop()
        if self._ros is not None:
            self._ros.shutdown()
            self._ros = None
        self._manual_pub = None
        self._aruco_sub = None
        self._cli_calib_start = None
        self._cli_calib_record = None
        self._cli_calib_compute = None
        self.root.destroy()


def main() -> None:
    root = tk.Tk()
    HandEyeReplayGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
