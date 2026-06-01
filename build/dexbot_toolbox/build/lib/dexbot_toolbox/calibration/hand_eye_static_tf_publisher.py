#!/usr/bin/env python3
"""Publish static TF: robot base -> RealSense camera_link from hand-eye YAML.

标定文件中的 T_base_cam 为 **基座 -> 彩色相机光学系**（与 ArUco / OpenCV 一致）。
RealSense 驱动已发布 camera_link -> camera_color_optical_frame，本节点发布
base -> camera_link = T_base_opt @ inv(T_link<-opt)，避免 optical 帧出现双父节点。
"""

from __future__ import annotations

import os
from typing import Optional

import numpy as np
import rclpy
import yaml
from geometry_msgs.msg import TransformStamped
from rclpy.node import Node
from scipy.spatial.transform import Rotation
from tf2_ros import Buffer, TransformException, TransformListener
from tf2_ros.static_transform_broadcaster import StaticTransformBroadcaster


def _T_from_yaml(data: dict) -> np.ndarray:
    tbc = data.get("T_base_cam")
    if isinstance(tbc, dict) and "matrix" in tbc:
        return np.asarray(tbc["matrix"], dtype=float).reshape(4, 4)
    if isinstance(tbc, list):
        return np.asarray(tbc, dtype=float).reshape(4, 4)

    cr = data.get("calibration_result")
    if isinstance(cr, dict):
        if isinstance(cr.get("T_base_cam"), list):
            return np.asarray(cr["T_base_cam"], dtype=float).reshape(4, 4)
        if "rotation_matrix" in cr and "translation_vector" in cr:
            T = np.eye(4, dtype=float)
            T[:3, :3] = np.asarray(cr["rotation_matrix"], dtype=float)
            T[:3, 3] = np.asarray(cr["translation_vector"], dtype=float).reshape(3)
            return T

    raise KeyError("YAML 中未找到可识别的 T_base_cam 标定数据")


def _transform_msg_to_mat(msg) -> np.ndarray:
    t = msg.transform.translation
    q = msg.transform.rotation
    r = Rotation.from_quat([q.x, q.y, q.z, q.w])
    T = np.eye(4)
    T[:3, :3] = r.as_matrix()
    T[:3, 3] = (t.x, t.y, t.z)
    return T


def _mat_to_transform_stamped(
    T: np.ndarray, parent: str, child: str, stamp
) -> TransformStamped:
    ts = TransformStamped()
    ts.header.stamp = stamp
    ts.header.frame_id = parent
    ts.child_frame_id = child
    ts.transform.translation.x = float(T[0, 3])
    ts.transform.translation.y = float(T[1, 3])
    ts.transform.translation.z = float(T[2, 3])
    quat = Rotation.from_matrix(T[:3, :3]).as_quat()
    ts.transform.rotation.x = float(quat[0])
    ts.transform.rotation.y = float(quat[1])
    ts.transform.rotation.z = float(quat[2])
    ts.transform.rotation.w = float(quat[3])
    return ts


class HandEyeStaticTfPublisher(Node):
    def __init__(self):
        super().__init__("hand_eye_static_tf_publisher")

        self.declare_parameter("calibration_yaml", "")
        self.declare_parameter("robot_base_frame", "AR5-5_07R-W4C1C1_base")
        self.declare_parameter("camera_link_frame", "camera_link")
        self.declare_parameter("camera_optical_frame", "camera_color_optical_frame")
        self.declare_parameter("poll_period_sec", 0.2)
        self.declare_parameter("tf_lookup_timeout_sec", 0.5)
        self.declare_parameter("use_tf_composition", True)

        path = str(self.get_parameter("calibration_yaml").value).strip()
        if not path:
            path = os.path.join(
                os.path.expanduser("~"),
                "Yiping",
                "dexbot_ros2_ws",
                "src",
                "config1",
                "calibration_result.yaml",
            )
        self._yaml_path = os.path.expanduser(path)
        self._robot_base = str(self.get_parameter("robot_base_frame").value)
        self._camera_link = str(self.get_parameter("camera_link_frame").value)
        self._camera_optical = str(self.get_parameter("camera_optical_frame").value)
        self._poll_period = float(self.get_parameter("poll_period_sec").value)
        self._lookup_timeout = float(self.get_parameter("tf_lookup_timeout_sec").value)
        self._use_tf_composition = bool(self.get_parameter("use_tf_composition").value)

        if not os.path.isfile(self._yaml_path):
            self.get_logger().fatal(f"标定文件不存在: {self._yaml_path}")
            raise RuntimeError("calibration yaml missing")

        with open(self._yaml_path, "r", encoding="utf-8") as f:
            y = yaml.safe_load(f)
        self._T_base_opt = _T_from_yaml(y)
        self.get_logger().info(f"已加载 T_base_cam(opt) 自: {self._yaml_path}")

        self._tf_buffer = Buffer(cache_time=rclpy.duration.Duration(seconds=10.0))
        self._tf_listener = TransformListener(self._tf_buffer, self)
        self._static_broadcaster = StaticTransformBroadcaster(self)

        self._published = False
        self._timer = self.create_timer(self._poll_period, self._try_publish)

    def _try_publish(self):
        if self._published:
            return

        stamp = self.get_clock().now().to_msg()
        T_pub: Optional[np.ndarray] = None
        child: str

        if self._use_tf_composition:
            try:
                msg = self._tf_buffer.lookup_transform(
                    self._camera_link,
                    self._camera_optical,
                    rclpy.time.Time(),
                    timeout=rclpy.duration.Duration(seconds=self._lookup_timeout),
                )
                T_link_opt = _transform_msg_to_mat(msg)
                T_pub = self._T_base_opt @ np.linalg.inv(T_link_opt)
                child = self._camera_link
            except TransformException as ex:
                self.get_logger().warn(
                    f"等待 TF {self._camera_link}<-{self._camera_optical}: {ex}"
                )
                return
        else:
            T_pub = self._T_base_opt
            child = self._camera_optical
            self.get_logger().warn(
                "use_tf_composition=false：直接发布 base->optical，若同时启用 RealSense "
                "TF，optical 可能存在多父帧冲突"
            )

        ts = _mat_to_transform_stamped(T_pub, self._robot_base, child, stamp)
        self._static_broadcaster.sendTransform(ts)
        self._published = True
        self.destroy_timer(self._timer)
        self.get_logger().info(
            f"已发布静态 TF: {self._robot_base} -> {child}（手眼标定）"
        )


def main(args=None):
    rclpy.init(args=args)
    try:
        node = HandEyeStaticTfPublisher()
    except RuntimeError:
        rclpy.shutdown()
        return 1
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
