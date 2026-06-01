#!/usr/bin/env python3
"""
放置精度观察者节点
=================

订阅抓取结果，计算放置精度（位置误差和姿态误差）。

Author: DexRob Team
Date: 2026-02
"""

import rclpy
from rclpy.node import Node
from dexbot_interfaces_mid.msg import GraspResult
from ..metrics.metrics_publisher import MetricsPublisher
import numpy as np


class PlacementAccuracyObserver(Node):
    """放置精度观察者节点"""

    def __init__(self):
        super().__init__("placement_accuracy_observer")

        # 初始化指标发布器
        self.metrics = MetricsPublisher(self)

        # 订阅抓取结果
        self.subscription = self.create_subscription(
            GraspResult, "/grasp/result", self.grasp_result_callback, 10
        )

        self.get_logger().info("放置精度观察者节点已启动")

    def grasp_result_callback(self, msg: GraspResult):
        """处理抓取结果消息"""
        # 只处理成功的抓取（失败的抓取没有有效的放置位姿）
        if not msg.success:
            return

        # 提取目标和实际位置
        target_pos = (
            msg.target_pose.position.x,
            msg.target_pose.position.y,
            msg.target_pose.position.z,
        )

        actual_pos = (
            msg.actual_pose.position.x,
            msg.actual_pose.position.y,
            msg.actual_pose.position.z,
        )

        # 提取目标和实际姿态（四元数）
        target_quat = np.array(
            [
                msg.target_pose.orientation.x,
                msg.target_pose.orientation.y,
                msg.target_pose.orientation.z,
                msg.target_pose.orientation.w,
            ]
        )

        actual_quat = np.array(
            [
                msg.actual_pose.orientation.x,
                msg.actual_pose.orientation.y,
                msg.actual_pose.orientation.z,
                msg.actual_pose.orientation.w,
            ]
        )

        # 计算姿态误差（四元数差异转换为角度）
        target_angle = self.quaternion_to_yaw(target_quat)
        actual_angle = self.quaternion_to_yaw(actual_quat)

        # 发布放置精度指标
        self.metrics.publish_placement_accuracy(
            task_id=msg.task_id,
            target_position=target_pos,
            actual_position=actual_pos,
            target_angle_rad=target_angle,
            actual_angle_rad=actual_angle,
            position_threshold_m=0.01,  # 1cm
            angle_threshold_deg=5.0,  # 5度
        )

        # 计算位置误差用于日志
        pos_error = np.linalg.norm(np.array(target_pos) - np.array(actual_pos))
        angle_diff = np.arctan2(np.sin(actual_angle - target_angle), np.cos(actual_angle - target_angle))
        angle_error_deg = np.degrees(abs(angle_diff))

        self.get_logger().info(
            f"放置精度 - 任务 {msg.task_id}: "
            f"位置误差 {pos_error * 1000:.2f} mm, "
            f"角度误差 {angle_error_deg:.2f}°"
        )

    def quaternion_to_yaw(self, q):
        """
        将四元数转换为yaw角（绕Z轴旋转）

        Args:
            q: 四元数 [x, y, z, w]

        Returns:
            yaw角（弧度）
        """
        # 提取四元数分量
        x, y, z, w = q

        # 计算yaw角
        siny_cosp = 2 * (w * z + x * y)
        cosy_cosp = 1 - 2 * (y * y + z * z)
        yaw = np.arctan2(siny_cosp, cosy_cosp)

        return yaw


def main(args=None):
    """主函数"""
    rclpy.init(args=args)
    node = None
    try:
        node = PlacementAccuracyObserver()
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
