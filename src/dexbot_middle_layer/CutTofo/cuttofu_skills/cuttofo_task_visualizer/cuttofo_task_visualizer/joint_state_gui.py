"""Joint State GUI — manual joint sliders for offline RViz visualization.

Provides four slider panels (Right Arm, Left Arm, Right Hand, Left Hand)
that publish JointState messages to the topics consumed by
viz_hand_joint_bridge.

Usage:
  ros2 run cuttofo_task_visualizer joint_state_gui
  # or via launch: enable_joint_gui:=true
"""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState

# ---------------------------------------------------------------------------
# Joint definitions: (joint_name, lower, upper, resolution)
# ---------------------------------------------------------------------------

_ARM_JOINTS = [
    ("joint_1", -3.1067,  3.1067, 0.01),
    ("joint_2", -2.0944,  2.0944, 0.01),
    ("joint_3", -3.1067,  3.1067, 0.01),
    ("joint_4", -1.0472,  2.5307, 0.01),
    ("joint_5", -3.1067,  3.1067, 0.01),
    ("joint_6", -0.9599,  0.9599, 0.01),
    ("joint_7", -0.9599,  0.9599, 0.01),
]

_RH_JOINTS = [
    ("rh_thumb_cmc_yaw",   0.0, 1.36, 0.005),
    ("rh_thumb_cmc_pitch", 0.0, 0.58, 0.005),
    ("rh_thumb_ip",        0.0, 1.08, 0.005),
    ("rh_index_mcp_pitch", 0.0, 1.60, 0.005),
    ("rh_middle_mcp_pitch",0.0, 1.43, 0.005),
    ("rh_ring_mcp_pitch",  0.0, 1.60, 0.005),
    ("rh_pinky_mcp_pitch", 0.0, 1.43, 0.005),
]

_LH_JOINTS = [
    ("lh_thumb_cmc_yaw",   0.0, 1.36, 0.005),
    ("lh_thumb_cmc_pitch", 0.0, 0.58, 0.005),
    ("lh_thumb_ip",        0.0, 1.08, 0.005),
    ("lh_index_mcp_pitch", 0.0, 1.60, 0.005),
    ("lh_middle_mcp_pitch",0.0, 1.43, 0.005),
    ("lh_ring_mcp_pitch",  0.0, 1.60, 0.005),
    ("lh_pinky_mcp_pitch", 0.0, 1.43, 0.005),
]

_PANEL_PAD = {"padx": 4, "pady": 2}


class _SliderRow:
    """One row: label, scale, value readout."""

    def __init__(self, parent: tk.Widget, name: str, lo: float, hi: float,
                 res: float, var_store: dict[str, float]) -> None:
        frame = ttk.Frame(parent)
        frame.pack(fill=tk.X, **_PANEL_PAD)

        self._name = name
        self._var_store = var_store

        var_store[name] = 0.0
        self._var = tk.DoubleVar(value=0.0)

        lbl = ttk.Label(frame, text=name, width=22, anchor=tk.W)
        lbl.pack(side=tk.LEFT)

        self._val_label = ttk.Label(frame, text=" 0.000", width=8, anchor=tk.E)
        self._val_label.pack(side=tk.RIGHT)

        scale = ttk.Scale(frame, from_=lo, to=hi, variable=self._var,
                          orient=tk.HORIZONTAL, length=260,
                          command=self._on_scale)
        scale.pack(side=tk.RIGHT, fill=tk.X, expand=True)

    def _on_scale(self, _event=None) -> None:
        val = round(self._var.get(), 4)
        self._var_store[self._name] = val
        self._val_label.configure(text=f"{val:7.3f}")


def _build_panel(parent: tk.Widget, title: str,
                 joints: list[tuple[str, float, float, float]],
                 var_store: dict[str, float]) -> tk.Widget:
    frame = ttk.LabelFrame(parent, text=title, padding=6)
    for name, lo, hi, res in joints:
        _SliderRow(frame, name, lo, hi, res, var_store)
    btn = ttk.Button(frame, text=f"Zero {title}",
                     command=lambda: _zero_all(var_store, joints))
    btn.pack(fill=tk.X, pady=(6, 2))
    return frame


def _zero_all(var_store: dict[str, float],
              joints: list[tuple[str, float, float, float]]) -> None:
    for name, _, _, _ in joints:
        var_store[name] = 0.0


class JointStateGui(Node):
    """Publish manual joint states via tkinter sliders."""

    def __init__(self) -> None:
        super().__init__("joint_state_gui")

        self.declare_parameter("publish_rate", 30.0)
        self.declare_parameter("arm_r_topic", "/arm_r/joint_states")
        self.declare_parameter("arm_l_topic", "/arm_l/joint_states")
        self.declare_parameter("hand_topic", "/hand/joint_states")

        rate = self.get_parameter("publish_rate").value
        arm_r_topic = self.get_parameter("arm_r_topic").value
        arm_l_topic = self.get_parameter("arm_l_topic").value
        hand_topic = self.get_parameter("hand_topic").value

        # Per-panel value stores
        self._ra_vals: dict[str, float] = {}
        self._la_vals: dict[str, float] = {}
        self._rh_vals: dict[str, float] = {}
        self._lh_vals: dict[str, float] = {}

        # Publishers
        self._pub_ra = self.create_publisher(JointState, arm_r_topic, 10)
        self._pub_la = self.create_publisher(JointState, arm_l_topic, 10)
        self._pub_hand = self.create_publisher(JointState, hand_topic, 10)

        # Timer
        self.create_timer(1.0 / max(rate, 1.0), self._publish_cb)

        # ---- Build GUI ----
        self._root = root = tk.Tk()
        root.title("Joint State GUI — cuttofo_task_visualizer")
        root.resizable(True, True)
        root.protocol("WM_DELETE_WINDOW", self._on_close)

        notebook = ttk.Notebook(root)
        notebook.pack(fill=tk.BOTH, expand=True, padx=4, pady=4)

        ra = _build_panel(notebook, "Right Arm", _ARM_JOINTS, self._ra_vals)
        notebook.add(ra, text="Right Arm")
        la = _build_panel(notebook, "Left Arm", _ARM_JOINTS, self._la_vals)
        notebook.add(la, text="Left Arm")
        rh = _build_panel(notebook, "Right Hand", _RH_JOINTS, self._rh_vals)
        notebook.add(rh, text="Right Hand")
        lh = _build_panel(notebook, "Left Hand", _LH_JOINTS, self._lh_vals)
        notebook.add(lh, text="Left Hand")

        self._spin_interval_ms = int(1000.0 / max(rate, 1.0))
        self._root.after(self._spin_interval_ms, self._ros_spin_once)

        self.get_logger().info("Joint State GUI started")

    # ------------------------------------------------------------------
    def _publish_cb(self) -> None:
        now = self.get_clock().now().to_msg()

        def _msg(names, vals):
            js = JointState()
            js.header.stamp = now
            js.name = list(names)
            js.position = [vals[n] for n in names]
            return js

        self._pub_ra.publish(_msg([j[0] for j in _ARM_JOINTS], self._ra_vals))
        self._pub_la.publish(_msg([j[0] for j in _ARM_JOINTS], self._la_vals))
        all_hand_names = [j[0] for j in _RH_JOINTS] + [j[0] for j in _LH_JOINTS]
        all_hand_vals = {**self._rh_vals, **self._lh_vals}
        self._pub_hand.publish(_msg(all_hand_names, all_hand_vals))

    # ------------------------------------------------------------------
    def _ros_spin_once(self) -> None:
        if rclpy.ok():
            try:
                rclpy.spin_once(self, timeout_sec=0.0)
            except Exception:
                pass
        if self._root.winfo_exists():
            self._root.after(self._spin_interval_ms, self._ros_spin_once)

    def _on_close(self) -> None:
        self._root.destroy()

    def run(self) -> None:
        self._root.mainloop()
        self.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


def main() -> None:
    rclpy.init()
    gui = JointStateGui()
    try:
        gui.run()
    except KeyboardInterrupt:
        pass
