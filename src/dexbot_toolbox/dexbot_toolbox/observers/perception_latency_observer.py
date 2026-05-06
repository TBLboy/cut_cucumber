#!/usr/bin/env python3
"""
感知延迟观察者节点
=================

订阅物体检测结果，用当前时间减去消息中的图像时间戳计算端到端感知延迟。

注意：检测结果的 header.stamp 保留了原始图像的时间戳，因此
latency = now() - msg.header.stamp 即为从图像采集到检测输出的端到端延迟。

Author: DexRob Team
Date: 2026-02
"""

import rclpy
from rclpy.node import Node
from dexbot_interfaces_mid.msg import ObjectStateArray
from ..metrics.metrics_publisher import MetricsPublisher


class PerceptionLatencyObserver(Node):
    """感知延迟观察者节点"""

    def __init__(self):
        super().__init__("perception_latency_observer")

        # 初始化指标发布器
        self.metrics = MetricsPublisher(self)

        # 只订阅检测结果，不再使用 ApproximateTimeSynchronizer
        # 因为检测结果保留了原始图像时间戳，同步后两者时间戳几乎相同，延迟恒为 ~0
        self.subscription = self.create_subscription(
            ObjectStateArray, "/objects_with_pose", self.objects_callback, 10
        )

        self.get_logger().info("感知延迟观察者节点已启动")

    def objects_callback(self, msg: ObjectStateArray):
        """处理物体检测消息，计算端到端感知延迟"""
        # 图像采集时间（保留在检测结果的 header.stamp 中）
        image_time_ns = (
            msg.header.stamp.sec * 1_000_000_000 + msg.header.stamp.nanosec
        )

        # 当前时间作为感知输出完成时间
        now = self.get_clock().now()
        now_ns = now.nanoseconds

        num_objects = len(msg.objects)

        # 发布感知延迟指标
        self.metrics.publish_perception_latency(
            image_capture_time_ns=image_time_ns,
            perception_output_time_ns=now_ns,
            num_objects=num_objects,
            frame_id=msg.header.frame_id,
        )

        latency_ms = (now_ns - image_time_ns) / 1e6
        self.get_logger().info(
            f"感知延迟: {latency_ms:.2f} ms, 检测到 {num_objects} 个物体"
        )


def main(args=None):
    """主函数"""
    rclpy.init(args=args)
    node = None
    try:
        node = PerceptionLatencyObserver()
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
