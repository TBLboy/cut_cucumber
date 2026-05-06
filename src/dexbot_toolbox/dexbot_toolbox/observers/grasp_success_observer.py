#!/usr/bin/env python3
"""
抓取成功率观察者节点
===================

订阅 /grasp/result 话题，统计抓取成功率和失败类型分布。

Author: DexRob Team
Date: 2026-02
"""

import rclpy
from rclpy.node import Node
from dexbot_interfaces_mid.msg import GraspResult
from ..metrics.metrics_publisher import MetricsPublisher


class GraspSuccessObserver(Node):
    """抓取成功率观察者节点"""

    def __init__(self):
        super().__init__("grasp_success_observer")

        # 初始化指标发布器
        self.metrics = MetricsPublisher(self)

        # 统计数据
        self.total_attempts = 0
        self.successes = 0
        self.failures = {"MISSED": 0, "DROP": 0, "DAMAGE": 0, "PLACEMENT": 0}

        # 记录统计窗口开始时间
        self.window_start_time = self.get_clock().now()

        # 订阅抓取结果
        self.subscription = self.create_subscription(
            GraspResult, "/grasp/result", self.grasp_result_callback, 10
        )

        self.get_logger().info("抓取成功率观察者节点已启动")

    def grasp_result_callback(self, msg: GraspResult):
        """处理抓取结果消息"""
        self.total_attempts += 1

        if msg.success:
            self.successes += 1
        else:
            # 统计失败类型
            if msg.failure_type in self.failures:
                self.failures[msg.failure_type] += 1
            else:
                self.get_logger().warn(f"未知的失败类型: {msg.failure_type}")

        # 计算成功率
        success_rate = (
            self.successes / self.total_attempts if self.total_attempts > 0 else 0.0
        )

        # 发布指标 (使用内部方法直接发布)
        from dexbot_interfaces_tool.msg import GraspSuccessRate

        metric_msg = GraspSuccessRate()
        metric_msg.header.stamp = self.get_clock().now().to_msg()
        metric_msg.start_time = self.window_start_time.to_msg()
        metric_msg.end_time = self.get_clock().now().to_msg()
        metric_msg.total_attempts = self.total_attempts
        metric_msg.successful_grasps = self.successes
        metric_msg.failed_grasps = self.total_attempts - self.successes
        metric_msg.success_rate = success_rate
        metric_msg.missed_grasps = self.failures["MISSED"]
        metric_msg.drops = self.failures["DROP"]
        metric_msg.damages = self.failures["DAMAGE"]
        metric_msg.placement_errors = self.failures["PLACEMENT"]

        self.metrics.grasp_success_rate_pub.publish(metric_msg)

        self.get_logger().info(
            f"抓取统计 - 总次数: {self.total_attempts}, "
            f"成功: {self.successes}, 成功率: {success_rate:.2%}"
        )


def main(args=None):
    """主函数"""
    rclpy.init(args=args)
    node = None
    try:
        node = GraspSuccessObserver()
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
