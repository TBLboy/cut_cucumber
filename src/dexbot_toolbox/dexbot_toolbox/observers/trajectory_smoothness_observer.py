#!/usr/bin/env python3
"""
轨迹平滑度观察者节点
===================

订阅关节状态，计算轨迹平滑度（加加速度RMS）。

Author: DexRob Team
Date: 2026-02
"""

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
from ..metrics.metrics_publisher import MetricsPublisher
import numpy as np
from collections import deque


class TrajectorySmoothnessObserver(Node):
    """轨迹平滑度观察者节点"""

    def __init__(self):
        super().__init__("trajectory_smoothness_observer")

        # 初始化指标发布器
        self.metrics = MetricsPublisher(self)

        # 关节状态缓冲区 (存储最近的状态用于计算导数)
        self.buffer_size = 10
        self.joint_buffer = deque(maxlen=self.buffer_size)

        # 订阅关节状态
        self.subscription = self.create_subscription(
            JointState, "/joint_states", self.joint_state_callback, 10
        )

        # 发布频率控制 (每秒发布一次)
        self.publish_timer = self.create_timer(1.0, self.publish_metrics)

        self.get_logger().info("轨迹平滑度观察者节点已启动")

    def joint_state_callback(self, msg: JointState):
        """处理关节状态消息"""
        # 提取时间戳
        timestamp = msg.header.stamp.sec + msg.header.stamp.nanosec / 1e9

        # 存储关节位置和时间戳
        self.joint_buffer.append(
            {
                "timestamp": timestamp,
                "positions": np.array(msg.position),
                "velocities": np.array(msg.velocity) if msg.velocity else None,
            }
        )

    def publish_metrics(self):
        """计算并发布轨迹平滑度指标"""
        if len(self.joint_buffer) < 4:
            # 需要至少4个数据点来计算加加速度
            return

        # 计算加加速度
        jerk_values = self.calculate_jerk()

        if jerk_values is None or len(jerk_values) == 0:
            return

        # 计算RMS
        jerk_rms = np.sqrt(np.mean(jerk_values**2))

        # 发布指标 (使用内部方法直接发布)
        from dexbot_interfaces_tool.msg import TrajectorySmoothness

        metric_msg = TrajectorySmoothness()
        metric_msg.header.stamp = self.get_clock().now().to_msg()
        metric_msg.jerk_rms = float(jerk_rms)
        metric_msg.max_jerk = float(np.max(np.abs(jerk_values)))
        metric_msg.mean_jerk = float(np.mean(np.abs(jerk_values)))
        metric_msg.num_samples = len(self.joint_buffer)
        # 采样间隔：用缓冲区首尾时间差除以间隔数
        buffer_list = list(self.joint_buffer)
        total_duration = buffer_list[-1]['timestamp'] - buffer_list[0]['timestamp']
        metric_msg.sampling_interval_s = float(total_duration / (len(buffer_list) - 1)) if len(buffer_list) > 1 else 0.0
        metric_msg.trajectory_id = ""  # 可选

        self.metrics.trajectory_smoothness_pub.publish(metric_msg)

        self.get_logger().info(f"轨迹平滑度 - Jerk RMS: {jerk_rms:.4f} m/s³")

    def calculate_jerk(self):
        """计算加加速度（位置的三阶导数）"""
        if len(self.joint_buffer) < 4:
            return None

        # 转换为列表以便索引
        buffer_list = list(self.joint_buffer)

        # 提取时间戳和位置
        times = np.array([item["timestamp"] for item in buffer_list])
        positions = np.array([item["positions"] for item in buffer_list])

        # 计算速度 (一阶导数)
        velocities = np.diff(positions, axis=0) / np.diff(times)[:, np.newaxis]

        # 计算加速度 (二阶导数)
        if len(velocities) < 2:
            return None
        time_diffs_vel = (times[1:] + times[:-1]) / 2  # 速度对应的时间点
        accelerations = (
            np.diff(velocities, axis=0) / np.diff(time_diffs_vel)[:, np.newaxis]
        )

        # 计算加加速度 (三阶导数)
        if len(accelerations) < 2:
            return None
        time_diffs_acc = (time_diffs_vel[1:] + time_diffs_vel[:-1]) / 2
        jerks = np.diff(accelerations, axis=0) / np.diff(time_diffs_acc)[:, np.newaxis]

        # 返回所有关节的加加速度范数
        jerk_norms = np.linalg.norm(jerks, axis=1)

        return jerk_norms


def main(args=None):
    """主函数"""
    rclpy.init(args=args)
    node = None
    try:
        node = TrajectorySmoothnessObserver()
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        if node is not None:
            node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
