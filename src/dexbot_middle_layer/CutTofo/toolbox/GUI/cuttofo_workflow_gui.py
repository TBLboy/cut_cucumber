#!/usr/bin/env python3
"""CutTofo 豆腐流程控制台：启动视觉识别 / 全流程编排，并在阶段确认时弹窗。

用法（需已编译并 source 工作空间）：
  python3 cuttofo_workflow_gui.py

或：
  cd .../CutTofo/toolbox/GUI && ./cuttofo_workflow_gui.py

左侧「启动识别」→ cuttofu_vision/vision_bringup.launch.py
右侧「执行全流程」→ cuttofo_orchestrator/tofu_workflow_execute.launch.py

编排等待确认时：终端回车、GUI「确认继续」、或 touch 对应 /tmp/cuttofo_*_continue 均可。
"""

from __future__ import annotations

import json
import os
import signal
import subprocess
import sys
import threading
import time
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, scrolledtext, ttk

try:
    import yaml
except ImportError:
    yaml = None  # type: ignore

OPERATOR_WAIT_STATE_FILE = "/tmp/cuttofo_operator_wait.json"


def find_ws_root() -> Path:
    env = os.environ.get("DEXBOT_WS_ROOT", "").strip()
    if env:
        root = Path(env).expanduser().resolve()
        if (root / "src" / "dexbot_bottom_layer").is_dir():
            return root
    here = Path(__file__).resolve()
    candidate = here.parent
    for _ in range(12):
        if (candidate / "src" / "dexbot_bottom_layer").is_dir():
            return candidate
        if candidate.parent == candidate:
            break
        candidate = candidate.parent
    return Path("/home/a/projects/dexbot_ros2_ws_525/dexbot_ros2_ws")


def default_calibration_file(ws_root: Path) -> Path:
    return (
        ws_root
        / "src"
        / "dexbot_middle_layer"
        / "CutTofo"
        / "config"
        / "calibration_result_right.yaml"
    )


def load_continue_files(ws_root: Path) -> dict[str, str]:
    """从 tofu_workflow_params.yaml 读取 operator_wait 中的 continue 文件路径。"""
    cfg_path = (
        ws_root
        / "src"
        / "dexbot_middle_layer"
        / "CutTofo"
        / "cuttofo_orchestrator"
        / "config"
        / "tofu_workflow_params.yaml"
    )
    mapping: dict[str, str] = {}
    if yaml is None or not cfg_path.is_file():
        return mapping
    with open(cfg_path, encoding="utf-8") as handle:
        data = yaml.safe_load(handle) or {}
    op_wait = data.get("operator_wait") or {}
    if isinstance(op_wait, dict):
        for profile, block in op_wait.items():
            if isinstance(block, dict) and block.get("wait_continue_file"):
                mapping[str(profile)] = str(block["wait_continue_file"])
    return mapping


class ProcessRunner:
    """在后台 bash 中运行 ros2 launch，日志写入 Tk 文本框。"""

    def __init__(self, log: scrolledtext.ScrolledText, tag: str) -> None:
        self._log = log
        self._tag = tag
        self._proc: subprocess.Popen | None = None
        self._lock = threading.Lock()

    @property
    def running(self) -> bool:
        with self._lock:
            return self._proc is not None and self._proc.poll() is None

    def start(self, bash_script: str, label: str) -> bool:
        with self._lock:
            if self._proc is not None and self._proc.poll() is None:
                messagebox.showwarning("已在运行", f"{label} 进程仍在运行，请先停止。")
                return False
        self._append(f"\n=== 启动 {label} ===\n")
        self._proc = subprocess.Popen(
            ["bash", "-lc", bash_script],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
            preexec_fn=os.setsid if hasattr(os, "setsid") else None,
        )
        threading.Thread(target=self._read_loop, daemon=True).start()
        return True

    def stop(self) -> None:
        with self._lock:
            proc = self._proc
        if proc is None or proc.poll() is not None:
            return
        self._append(f"\n=== 停止进程 (pid={proc.pid}) ===\n")
        try:
            os.killpg(os.getpgid(proc.pid), signal.SIGTERM)
        except (ProcessLookupError, OSError):
            proc.terminate()
        try:
            proc.wait(timeout=8)
        except subprocess.TimeoutExpired:
            try:
                os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
            except (ProcessLookupError, OSError):
                proc.kill()

    def _append(self, text: str) -> None:
        def _do() -> None:
            self._log.insert(tk.END, text, (self._tag,))
            self._log.see(tk.END)

        self._log.after(0, _do)

    def _read_loop(self) -> None:
        proc = self._proc
        if proc is None or proc.stdout is None:
            return
        for line in proc.stdout:
            self._append(line)
        code = proc.wait()
        self._append(f"\n=== 进程结束 exit={code} ===\n")


class CutTofoWorkflowGUI:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("CutTofo 豆腐切割控制台")
        self.root.minsize(720, 480)

        self._ws = find_ws_root()
        self._calib = default_calibration_file(self._ws)
        self._continue_files = load_continue_files(self._ws)
        self._ros_distro = os.environ.get("ROS_DISTRO", "humble")
        self._setup_bash = self._ws / "install" / "setup.bash"

        self._vision_runner: ProcessRunner | None = None
        self._workflow_runner: ProcessRunner | None = None
        self._wait_dialog: tk.Toplevel | None = None
        self._poll_job: str | None = None

        self._build_ui()
        self._poll_operator_wait()

    def _ros_prefix(self) -> str:
        setup = self._setup_bash
        if not setup.is_file():
            return (
                f"# 未找到 {setup}，请先 colcon build 并 source install/setup.bash\n"
                f"export DEXBOT_WS_ROOT={self._ws}\n"
            )
        return (
            f"set -e\n"
            f"source /opt/ros/{self._ros_distro}/setup.bash\n"
            f'source "{setup}"\n'
            f"export DEXBOT_WS_ROOT={self._ws}\n"
        )

    def _vision_launch_cmd(self) -> str:
        calib = self._calib
        return (
            self._ros_prefix()
            + f'ros2 launch cuttofu_vision vision_bringup.launch.py '
            f'calibration_file:="{calib}"\n'
        )

    def _workflow_launch_cmd(self) -> str:
        return (
            self._ros_prefix()
            + "ros2 launch cuttofo_orchestrator tofu_workflow_execute.launch.py\n"
        )

    def _build_ui(self) -> None:
        top = ttk.Frame(self.root, padding=10)
        top.pack(fill=tk.BOTH, expand=True)

        info = ttk.Label(
            top,
            text=f"工作空间: {self._ws}\n手眼标定: {self._calib}",
            justify=tk.LEFT,
        )
        info.pack(anchor=tk.W, pady=(0, 8))

        btn_row = ttk.Frame(top)
        btn_row.pack(fill=tk.X, pady=6)

        left = ttk.LabelFrame(btn_row, text="视觉识别", padding=8)
        left.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 6))
        ttk.Button(left, text="启动识别", command=self._on_start_vision).pack(fill=tk.X, pady=2)
        ttk.Button(left, text="停止识别", command=self._on_stop_vision).pack(fill=tk.X, pady=2)

        right = ttk.LabelFrame(btn_row, text="全流程编排", padding=8)
        right.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(6, 0))
        ttk.Button(right, text="执行全流程", command=self._on_start_workflow).pack(fill=tk.X, pady=2)
        ttk.Button(right, text="停止全流程", command=self._on_stop_workflow).pack(fill=tk.X, pady=2)

        ttk.Label(
            top,
            text="建议：先启动识别，再执行全流程。阶段确认可在本窗口弹窗，或在编排终端按回车。",
            wraplength=680,
        ).pack(anchor=tk.W, pady=4)

        self._log = scrolledtext.ScrolledText(top, height=18, state=tk.NORMAL, wrap=tk.WORD)
        self._log.pack(fill=tk.BOTH, expand=True, pady=6)
        self._log.tag_configure("vision", foreground="#1565c0")
        self._log.tag_configure("workflow", foreground="#2e7d32")

        self._vision_runner = ProcessRunner(self._log, "vision")
        self._workflow_runner = ProcessRunner(self._log, "workflow")

        self._status = ttk.Label(top, text="就绪", relief=tk.SUNKEN, anchor=tk.W)
        self._status.pack(fill=tk.X)

    def _set_status(self, text: str) -> None:
        self._status.config(text=text)

    def _on_start_vision(self) -> None:
        if not self._calib.is_file():
            messagebox.showerror("标定缺失", f"未找到手眼文件:\n{self._calib}")
            return
        if self._vision_runner and self._vision_runner.start(
            self._vision_launch_cmd(), "视觉识别"
        ):
            self._set_status("视觉识别运行中…")

    def _on_stop_vision(self) -> None:
        if self._vision_runner:
            self._vision_runner.stop()
        self._set_status("已停止视觉识别")

    def _on_start_workflow(self) -> None:
        if not self._setup_bash.is_file():
            messagebox.showerror(
                "工作空间",
                f"请先编译并 source:\n{self._setup_bash}",
            )
            return
        if self._workflow_runner and self._workflow_runner.start(
            self._workflow_launch_cmd(), "全流程编排"
        ):
            self._set_status("全流程运行中…（等待确认时会弹窗）")

    def _on_stop_workflow(self) -> None:
        if self._workflow_runner:
            self._workflow_runner.stop()
        self._close_wait_dialog()
        self._set_status("已停止全流程")

    def _touch_continue(self, continue_file: str) -> None:
        Path(continue_file).parent.mkdir(parents=True, exist_ok=True)
        Path(continue_file).touch()
        self._append_log(f"[GUI] 已确认: touch {continue_file}\n")

    def _append_log(self, text: str) -> None:
        self._log.insert(tk.END, text)
        self._log.see(tk.END)

    def _close_wait_dialog(self) -> None:
        if self._wait_dialog is not None:
            try:
                self._wait_dialog.destroy()
            except tk.TclError:
                pass
            self._wait_dialog = None

    def _show_wait_dialog(self, profile: str, message: str, continue_file: str) -> None:
        if self._wait_dialog is not None:
            return
        win = tk.Toplevel(self.root)
        win.title(f"操作确认 — {profile}")
        win.transient(self.root)
        win.grab_set()
        self._wait_dialog = win

        ttk.Label(win, text=message, wraplength=420, justify=tk.CENTER, padding=12).pack(
            padx=16, pady=12
        )
        ttk.Label(
            win,
            text=f"也可在编排终端按回车，或执行:\ntouch {continue_file}",
            foreground="#555",
            justify=tk.CENTER,
        ).pack(padx=16, pady=(0, 8))

        def _confirm() -> None:
            self._touch_continue(continue_file)
            self._close_wait_dialog()

        btn_frame = ttk.Frame(win, padding=8)
        btn_frame.pack()
        ttk.Button(btn_frame, text="确认继续", command=_confirm).pack(side=tk.LEFT, padx=6)
        ttk.Button(btn_frame, text="稍后", command=self._close_wait_dialog).pack(side=tk.LEFT, padx=6)

        win.protocol("WM_DELETE_WINDOW", self._close_wait_dialog)

    def _poll_operator_wait(self) -> None:
        try:
            if os.path.isfile(OPERATOR_WAIT_STATE_FILE):
                with open(OPERATOR_WAIT_STATE_FILE, encoding="utf-8") as handle:
                    state = json.load(handle)
                profile = str(state.get("profile", "operator"))
                message = str(state.get("message", "请确认后继续"))
                continue_file = str(
                    state.get("continue_file")
                    or self._continue_files.get(profile, f"/tmp/cuttofo_{profile}_continue")
                )
                if self._wait_dialog is None:
                    self._show_wait_dialog(profile, message, continue_file)
        except (json.JSONDecodeError, OSError):
            pass
        self._poll_job = self.root.after(250, self._poll_operator_wait)

    def on_close(self) -> None:
        if self._poll_job:
            self.root.after_cancel(self._poll_job)
        if self._vision_runner:
            self._vision_runner.stop()
        if self._workflow_runner:
            self._workflow_runner.stop()
        self._close_wait_dialog()
        self.root.destroy()


def main() -> None:
    root = tk.Tk()
    app = CutTofoWorkflowGUI(root)
    root.protocol("WM_DELETE_WINDOW", app.on_close)
    root.mainloop()


if __name__ == "__main__":
    main()
