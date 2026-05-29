import logging
import os
import threading
import tkinter as tk
from tkinter import ttk
from datetime import datetime

import rclpy
from rclpy.executors import MultiThreadedExecutor

import numpy as np
from sensor_msgs.msg import CameraInfo

from cuttofo_calibration.business.camera_stream import CameraStream
from cuttofo_calibration.business.aruco_monitor import ArucoMonitor
from cuttofo_calibration.business.sample_manager import SampleManager
from cuttofo_calibration.view.camera_panel import CameraPanel
from cuttofo_calibration.view.control_panel import ControlPanel
from cuttofo_calibration.view.metrics_bar import MetricsBar

logger = logging.getLogger(__name__)


class CalibrationGUI:
    def __init__(self, root: tk.Tk, node: rclpy.node.Node):
        self.root = root
        self.node = node

        logging.basicConfig(
            level=logging.DEBUG,
            format="%(asctime)s [%(name)s] %(levelname)s: %(message)s",
            datefmt="%H:%M:%S",
        )

        pkg_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        log_dir = os.path.join(pkg_root, "log")
        os.makedirs(log_dir, exist_ok=True)
        log_file = os.path.join(
            log_dir,
            f"calibration_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.log",
        )
        fh = logging.FileHandler(log_file, encoding="utf-8")
        fh.setFormatter(logging.Formatter(
            "%(asctime)s [%(name)s] %(levelname)s: %(message)s"
        ))
        logging.getLogger().addHandler(fh)
        logger.info("日志文件: %s", log_file)

        node.declare_parameter("arm_host", "192.168.2.161")
        node.declare_parameter("arm_r_ip", "192.168.2.161")
        node.declare_parameter("arm_l_ip", "192.168.2.160")
        node.declare_parameter("arm_side", "right")
        node.declare_parameter("camera_image_topic", "/camera/camera/color/image_raw")
        node.declare_parameter("camera_info_topic", "/camera/camera/color/camera_info")
        arm_host = node.get_parameter("arm_host").get_parameter_value().string_value
        arm_r_ip = node.get_parameter("arm_r_ip").get_parameter_value().string_value
        arm_l_ip = node.get_parameter("arm_l_ip").get_parameter_value().string_value
        arm_side = node.get_parameter("arm_side").get_parameter_value().string_value
        camera_topic = node.get_parameter("camera_image_topic").get_parameter_value().string_value
        camera_info_topic = node.get_parameter("camera_info_topic").get_parameter_value().string_value

        logger.info("参数: arm_side=%s, arm_host=%s, arm_r_ip=%s, arm_l_ip=%s",
                    arm_side, arm_host, arm_r_ip, arm_l_ip)

        self.camera = CameraStream(node, topic=camera_topic)
        self.aruco = ArucoMonitor(node)
        pkg_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        data_dir = os.path.join(pkg_dir, "data")
        self.samples = SampleManager(data_dir=data_dir)

        root.title("切豆腐标定工具 v1.1")
        root.geometry("1280x720")
        root.minsize(1024, 600)

        pane = ttk.PanedWindow(root, orient=tk.HORIZONTAL)
        pane.pack(fill=tk.BOTH, expand=True)

        self.cam_panel = CameraPanel(pane, self.camera, self.aruco)
        pane.add(self.cam_panel, weight=75)

        self._sub_cam_info = node.create_subscription(
            CameraInfo, camera_info_topic, self._on_camera_info, 10
        )

        self.ctrl_panel = ControlPanel(pane, self.samples,
                                        self.aruco, node,
                                        arm_host=arm_host,
                                        arm_r_ip=arm_r_ip,
                                        arm_l_ip=arm_l_ip,
                                        arm_side=arm_side)
        pane.add(self.ctrl_panel, weight=25)

        self.metrics = MetricsBar(root)
        self.metrics.pack(side=tk.BOTTOM, fill=tk.X)
        self.ctrl_panel.set_metrics_bar(self.metrics)

        root.bind("<Return>", lambda e: self.ctrl_panel.on_record())
        root.bind("<BackSpace>", lambda e: self.ctrl_panel.on_delete())
        root.bind("<Alt-c>", lambda e: self.ctrl_panel.on_compute())

        logger.info("GUI 初始化完成, data_dir=%s", data_dir)

        self._refresh_interval = 33
        self._schedule_refresh()

    def _on_camera_info(self, msg: CameraInfo):
        K = np.array(msg.k, dtype=float).reshape(3, 3)
        self.cam_panel.set_camera_intrinsics(K)

    def _schedule_refresh(self):
        try:
            self.cam_panel.refresh()
            self.ctrl_panel.refresh()
            self.metrics.set_sample_count(self.samples.count)
        except Exception:
            pass
        self.root.after(self._refresh_interval, self._schedule_refresh)


def main(args=None):
    rclpy.init(args=args)
    node = rclpy.create_node("calibration_gui_node")

    executor = MultiThreadedExecutor()
    executor.add_node(node)
    spin_thread = threading.Thread(target=executor.spin, daemon=True)
    spin_thread.start()

    root = tk.Tk()
    _app = CalibrationGUI(root, node)
    root.mainloop()

    rclpy.shutdown()


if __name__ == "__main__":
    main()