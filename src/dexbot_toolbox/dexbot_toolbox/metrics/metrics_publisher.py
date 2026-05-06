#!/usr/bin/env python3
"""
指标发布辅助类
==============

提供便捷的指标发布接口，供其他节点使用。

使用示例:
    from dexrob_metrics.metrics_publisher import MetricsPublisher

    # 在节点中初始化
    self.metrics = MetricsPublisher(self)

    # 发布感知耗时
    self.metrics.publish_perception_latency(
        image_capture_time_ns=...,
        perception_output_time_ns=...,
        num_objects=...
    )

Author: DexRob Team
Date: 2026-02
"""

from rclpy.node import Node
from dexbot_interfaces_tool.msg import (
    PerceptionPositionError,
    PerceptionOrientationError,
    PerceptionLatency,
    ClassificationF1Score,
    GraspSuccessRate,
    EndToEndTime,
    FruitLossRate,
    SystemStability,
    TrajectorySmoothness,
    PlacementAccuracy,
)
from geometry_msgs.msg import Point
from builtin_interfaces.msg import Time
import numpy as np


class MetricsPublisher:
    """指标发布辅助类"""

    def __init__(self, node: Node):
        """
        初始化指标发布器

        Args:
            node: ROS2 节点实例
        """
        self.node = node

        # 创建所有指标发布器
        self.perception_position_error_pub = node.create_publisher(
            PerceptionPositionError, "/metrics/perception/position_error", 10
        )

        self.perception_orientation_error_pub = node.create_publisher(
            PerceptionOrientationError, "/metrics/perception/orientation_error", 10
        )

        self.perception_latency_pub = node.create_publisher(
            PerceptionLatency, "/metrics/perception/latency", 10
        )

        self.classification_f1_pub = node.create_publisher(
            ClassificationF1Score, "/metrics/perception/classification_f1", 10
        )

        self.grasp_success_rate_pub = node.create_publisher(
            GraspSuccessRate, "/metrics/grasp/success_rate", 10
        )

        self.end_to_end_time_pub = node.create_publisher(
            EndToEndTime, "/metrics/grasp/end_to_end_time", 10
        )

        self.fruit_loss_rate_pub = node.create_publisher(
            FruitLossRate, "/metrics/grasp/fruit_loss_rate", 10
        )

        self.system_stability_pub = node.create_publisher(
            SystemStability, "/metrics/grasp/system_stability", 10
        )

        self.trajectory_smoothness_pub = node.create_publisher(
            TrajectorySmoothness, "/metrics/grasp/trajectory_smoothness", 10
        )

        self.placement_accuracy_pub = node.create_publisher(
            PlacementAccuracy, "/metrics/grasp/placement_accuracy", 10
        )

    def publish_perception_position_error(
        self, object_id: str, predicted_position: tuple, ground_truth_position: tuple
    ):
        """
        发布物体中心位置误差

        Args:
            object_id: 物体ID
            predicted_position: 预测位置 (x, y, z)
            ground_truth_position: 真实位置 (x, y, z)
        """
        msg = PerceptionPositionError()
        msg.header.stamp = self.node.get_clock().now().to_msg()
        msg.header.frame_id = "camera_color_optical_frame"

        msg.object_id = object_id

        msg.predicted_position.x = float(predicted_position[0])
        msg.predicted_position.y = float(predicted_position[1])
        msg.predicted_position.z = float(predicted_position[2])

        msg.ground_truth_position.x = float(ground_truth_position[0])
        msg.ground_truth_position.y = float(ground_truth_position[1])
        msg.ground_truth_position.z = float(ground_truth_position[2])

        # 计算欧氏距离
        diff = np.array(predicted_position) - np.array(ground_truth_position)
        msg.position_error = float(np.linalg.norm(diff))

        self.perception_position_error_pub.publish(msg)

    def publish_perception_orientation_error(
        self,
        object_id: str,
        predicted_rotation: np.ndarray,
        ground_truth_rotation: np.ndarray,
    ):
        """
        发布姿态误差

        Args:
            object_id: 物体ID
            predicted_rotation: 预测旋转矩阵 (3x3)
            ground_truth_rotation: 真实旋转矩阵 (3x3)
        """
        msg = PerceptionOrientationError()
        msg.header.stamp = self.node.get_clock().now().to_msg()
        msg.header.frame_id = "camera_color_optical_frame"

        msg.object_id = object_id
        msg.predicted_rotation = predicted_rotation.flatten().tolist()
        msg.ground_truth_rotation = ground_truth_rotation.flatten().tolist()

        # 计算旋转误差矩阵
        R_error = predicted_rotation @ ground_truth_rotation.T

        # 计算轴角表示的旋转角度
        trace = np.trace(R_error)
        angle_rad = np.arccos(np.clip((trace - 1) / 2, -1, 1))

        msg.orientation_error_rad = float(angle_rad)
        msg.orientation_error_deg = float(np.degrees(angle_rad))

        self.perception_orientation_error_pub.publish(msg)

    def publish_perception_latency(
        self,
        image_capture_time_ns: int,
        perception_output_time_ns: int,
        num_objects: int,
        frame_id: str = "",
    ):
        """
        发布感知耗时

        Args:
            image_capture_time_ns: 图像捕获时刻（纳秒）
            perception_output_time_ns: 感知输出时刻（纳秒）
            num_objects: 检测到的物体数量
            frame_id: 帧ID
        """
        msg = PerceptionLatency()
        msg.header.stamp = self.node.get_clock().now().to_msg()

        msg.frame_id = frame_id
        msg.image_capture_time_ns = image_capture_time_ns
        msg.perception_output_time_ns = perception_output_time_ns
        msg.latency_ms = (perception_output_time_ns - image_capture_time_ns) / 1e6
        msg.num_objects = num_objects

        self.perception_latency_pub.publish(msg)

    def publish_classification_f1(
        self,
        fruit_class: str,
        true_positives: int,
        false_positives: int,
        false_negatives: int,
        batch_id: str = "",
    ):
        """
        发布分类F1分数

        Args:
            fruit_class: 水果类别
            true_positives: 真阳性数量
            false_positives: 假阳性数量
            false_negatives: 假阴性数量
            batch_id: 批次ID
        """
        msg = ClassificationF1Score()
        msg.header.stamp = self.node.get_clock().now().to_msg()

        msg.fruit_class = fruit_class
        msg.batch_id = batch_id
        msg.true_positives = true_positives
        msg.false_positives = false_positives
        msg.false_negatives = false_negatives

        # 计算 Precision 和 Recall
        if (true_positives + false_positives) > 0:
            msg.precision = true_positives / (true_positives + false_positives)
        else:
            msg.precision = 0.0

        if (true_positives + false_negatives) > 0:
            msg.recall = true_positives / (true_positives + false_negatives)
        else:
            msg.recall = 0.0

        # 计算 F1 分数
        if (msg.precision + msg.recall) > 0:
            msg.f1_score = (
                2 * (msg.precision * msg.recall) / (msg.precision + msg.recall)
            )
        else:
            msg.f1_score = 0.0

        self.classification_f1_pub.publish(msg)

    def publish_end_to_end_time(
        self,
        task_id: str,
        command_received_time_ns: int,
        ready_for_next_time_ns: int,
        perception_time_s: float = 0.0,
        planning_time_s: float = 0.0,
        execution_time_s: float = 0.0,
        placement_time_s: float = 0.0,
    ):
        """
        发布端到端执行时间

        Args:
            task_id: 任务ID
            command_received_time_ns: 接收指令时刻（纳秒）
            ready_for_next_time_ns: 准备好下一次时刻（纳秒）
            perception_time_s: 感知耗时（秒）
            planning_time_s: 规划耗时（秒）
            execution_time_s: 执行耗时（秒）
            placement_time_s: 放置耗时（秒）
        """
        msg = EndToEndTime()
        msg.header.stamp = self.node.get_clock().now().to_msg()

        msg.task_id = task_id
        msg.command_received_time_ns = command_received_time_ns
        msg.ready_for_next_time_ns = ready_for_next_time_ns
        msg.execution_time_s = (ready_for_next_time_ns - command_received_time_ns) / 1e9

        msg.perception_time_s = perception_time_s
        msg.planning_time_s = planning_time_s
        msg.execution_time_s_detail = execution_time_s
        msg.placement_time_s = placement_time_s

        self.end_to_end_time_pub.publish(msg)

    def publish_placement_accuracy(
        self,
        task_id: str,
        target_position: tuple,
        actual_position: tuple,
        target_angle_rad: float,
        actual_angle_rad: float,
        position_threshold_m: float = 0.01,
        angle_threshold_deg: float = 5.0,
    ):
        """
        发布放置精度

        Args:
            task_id: 任务ID
            target_position: 目标位置 (x, y, z)
            actual_position: 实际位置 (x, y, z)
            target_angle_rad: 目标角度（弧度）
            actual_angle_rad: 实际角度（弧度）
            position_threshold_m: 位置误差阈值（米）
            angle_threshold_deg: 角度误差阈值（度）
        """
        msg = PlacementAccuracy()
        msg.header.stamp = self.node.get_clock().now().to_msg()

        msg.task_id = task_id

        msg.target_position.x = float(target_position[0])
        msg.target_position.y = float(target_position[1])
        msg.target_position.z = float(target_position[2])

        msg.actual_position.x = float(actual_position[0])
        msg.actual_position.y = float(actual_position[1])
        msg.actual_position.z = float(actual_position[2])

        # 计算位置误差
        diff = np.array(target_position) - np.array(actual_position)
        msg.position_error_m = float(np.linalg.norm(diff))

        msg.target_angle_rad = float(target_angle_rad)
        msg.actual_angle_rad = float(actual_angle_rad)

        # 计算角度误差
        angle_diff = actual_angle_rad - target_angle_rad
        # 归一化到 [-pi, pi]
        angle_diff = np.arctan2(np.sin(angle_diff), np.cos(angle_diff))
        msg.angle_error_rad = float(abs(angle_diff))
        msg.angle_error_deg = float(np.degrees(abs(angle_diff)))

        # 判断是否达标
        msg.meets_threshold = (
            msg.position_error_m <= position_threshold_m
            and msg.angle_error_deg <= angle_threshold_deg
        )

        self.placement_accuracy_pub.publish(msg)


def main(args=None):
    """主函数（用于测试）"""
    import rclpy

    rclpy.init(args=args)

    node = Node("metrics_publisher_test")
    metrics = MetricsPublisher(node)

    node.get_logger().info("MetricsPublisher 测试节点已启动")

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
