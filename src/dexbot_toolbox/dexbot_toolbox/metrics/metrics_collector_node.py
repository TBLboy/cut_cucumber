#!/usr/bin/env python3
"""
指标收集节点
============

中心化收集所有指标数据并存储到数据库。

订阅话题:
    /metrics/perception/position_error
    /metrics/perception/orientation_error
    /metrics/perception/latency
    /metrics/perception/classification_f1
    /metrics/grasp/success_rate
    /metrics/grasp/end_to_end_time
    /metrics/grasp/fruit_loss_rate
    /metrics/grasp/system_stability
    /metrics/grasp/trajectory_smoothness
    /metrics/grasp/placement_accuracy

存储:
    SQLite 数据库: metrics.db

Author: DexRob Team
Date: 2026-02
"""

import rclpy
from rclpy.node import Node
import sqlite3
import json
from datetime import datetime
from pathlib import Path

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


class MetricsCollectorNode(Node):
    """指标收集节点"""

    def __init__(self):
        super().__init__("metrics_collector_node")

        # 参数
        self.declare_parameter("database_path", "metrics.db")
        self.declare_parameter("enable_logging", True)

        db_path = self.get_parameter("database_path").value
        self.enable_logging = self.get_parameter("enable_logging").value

        # 初始化数据库
        self.db_path = Path(db_path)
        self.init_database()

        # 订阅所有指标话题
        self.create_subscriptions()

        self.get_logger().info(f"指标收集节点已启动，数据库: {self.db_path}")

    def init_database(self):
        """初始化 SQLite 数据库"""
        conn = sqlite3.connect(str(self.db_path))
        cursor = conn.cursor()

        # 感知层 - 位置误差
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS perception_position_error (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp REAL,
                object_id TEXT,
                predicted_x REAL,
                predicted_y REAL,
                predicted_z REAL,
                ground_truth_x REAL,
                ground_truth_y REAL,
                ground_truth_z REAL,
                position_error REAL
            )
        """)

        # 感知层 - 姿态误差
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS perception_orientation_error (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp REAL,
                object_id TEXT,
                predicted_rotation TEXT,
                ground_truth_rotation TEXT,
                orientation_error_rad REAL,
                orientation_error_deg REAL
            )
        """)

        # 感知层 - 感知耗时
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS perception_latency (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp REAL,
                frame_id TEXT,
                image_capture_time_ns INTEGER,
                perception_output_time_ns INTEGER,
                latency_ms REAL,
                num_objects INTEGER
            )
        """)

        # 感知层 - 分类F1分数
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS classification_f1_score (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp REAL,
                fruit_class TEXT,
                batch_id TEXT,
                true_positives INTEGER,
                false_positives INTEGER,
                false_negatives INTEGER,
                precision REAL,
                recall REAL,
                f1_score REAL
            )
        """)

        # 执行层 - 抓取成功率
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS grasp_success_rate (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp REAL,
                start_time REAL,
                end_time REAL,
                total_attempts INTEGER,
                successful_grasps INTEGER,
                failed_grasps INTEGER,
                missed_grasps INTEGER,
                drops INTEGER,
                damages INTEGER,
                placement_errors INTEGER,
                success_rate REAL
            )
        """)

        # 执行层 - 端到端时间
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS end_to_end_time (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp REAL,
                task_id TEXT,
                command_received_time_ns INTEGER,
                ready_for_next_time_ns INTEGER,
                execution_time_s REAL,
                perception_time_s REAL,
                planning_time_s REAL,
                execution_time_s_detail REAL,
                placement_time_s REAL
            )
        """)

        # 执行层 - 水果损失率
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS fruit_loss_rate (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp REAL,
                start_time REAL,
                end_time REAL,
                total_fruits INTEGER,
                damaged_fruits INTEGER,
                crushed_fruits INTEGER,
                dropped_fruits INTEGER,
                loss_rate REAL
            )
        """)

        # 执行层 - 系统稳定性
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS system_stability (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp REAL,
                start_time REAL,
                end_time REAL,
                total_runtime_hours REAL,
                num_failures INTEGER,
                mtbf_hours REAL,
                intervention_frequency REAL,
                software_crashes INTEGER,
                hardware_failures INTEGER,
                emergency_stops INTEGER,
                manual_resets INTEGER
            )
        """)

        # 执行层 - 轨迹平滑度
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS trajectory_smoothness (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp REAL,
                trajectory_id TEXT,
                jerk_rms REAL,
                num_samples INTEGER,
                sampling_interval_s REAL,
                max_jerk REAL,
                mean_jerk REAL
            )
        """)

        # 执行层 - 放置精度
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS placement_accuracy (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp REAL,
                task_id TEXT,
                target_x REAL,
                target_y REAL,
                target_z REAL,
                actual_x REAL,
                actual_y REAL,
                actual_z REAL,
                position_error_m REAL,
                target_angle_rad REAL,
                actual_angle_rad REAL,
                angle_error_rad REAL,
                angle_error_deg REAL,
                meets_threshold INTEGER
            )
        """)

        conn.commit()
        conn.close()

        self.get_logger().info("数据库初始化完成")

    def create_subscriptions(self):
        """创建所有指标订阅"""
        self.create_subscription(
            PerceptionPositionError,
            "/metrics/perception/position_error",
            self.perception_position_error_callback,
            10,
        )

        self.create_subscription(
            PerceptionOrientationError,
            "/metrics/perception/orientation_error",
            self.perception_orientation_error_callback,
            10,
        )

        self.create_subscription(
            PerceptionLatency,
            "/metrics/perception/latency",
            self.perception_latency_callback,
            10,
        )

        self.create_subscription(
            ClassificationF1Score,
            "/metrics/perception/classification_f1",
            self.classification_f1_callback,
            10,
        )

        self.create_subscription(
            GraspSuccessRate,
            "/metrics/grasp/success_rate",
            self.grasp_success_rate_callback,
            10,
        )

        self.create_subscription(
            EndToEndTime,
            "/metrics/grasp/end_to_end_time",
            self.end_to_end_time_callback,
            10,
        )

        self.create_subscription(
            FruitLossRate,
            "/metrics/grasp/fruit_loss_rate",
            self.fruit_loss_rate_callback,
            10,
        )

        self.create_subscription(
            SystemStability,
            "/metrics/grasp/system_stability",
            self.system_stability_callback,
            10,
        )

        self.create_subscription(
            TrajectorySmoothness,
            "/metrics/grasp/trajectory_smoothness",
            self.trajectory_smoothness_callback,
            10,
        )

        self.create_subscription(
            PlacementAccuracy,
            "/metrics/grasp/placement_accuracy",
            self.placement_accuracy_callback,
            10,
        )

    def perception_position_error_callback(self, msg):
        """处理位置误差指标"""
        conn = sqlite3.connect(str(self.db_path))
        try:
            cursor = conn.cursor()

            timestamp = msg.header.stamp.sec + msg.header.stamp.nanosec * 1e-9

            cursor.execute(
                """
                INSERT INTO perception_position_error
                (timestamp, object_id, predicted_x, predicted_y, predicted_z,
                 ground_truth_x, ground_truth_y, ground_truth_z, position_error)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
                (
                    timestamp,
                    msg.object_id,
                    msg.predicted_position.x,
                    msg.predicted_position.y,
                    msg.predicted_position.z,
                    msg.ground_truth_position.x,
                    msg.ground_truth_position.y,
                    msg.ground_truth_position.z,
                    msg.position_error,
                ),
            )

            conn.commit()
        finally:
            conn.close()

        if self.enable_logging:
            self.get_logger().info(
                f"位置误差: {msg.position_error:.4f}m (物体: {msg.object_id})"
            )

    def perception_orientation_error_callback(self, msg):
        """处理姿态误差指标"""
        conn = sqlite3.connect(str(self.db_path))
        try:
            cursor = conn.cursor()

            timestamp = msg.header.stamp.sec + msg.header.stamp.nanosec * 1e-9

            cursor.execute(
                """
                INSERT INTO perception_orientation_error
                (timestamp, object_id, predicted_rotation, ground_truth_rotation,
                 orientation_error_rad, orientation_error_deg)
                VALUES (?, ?, ?, ?, ?, ?)
            """,
                (
                    timestamp,
                    msg.object_id,
                    json.dumps(list(msg.predicted_rotation)),  # array.array 需转 list 才能序列化
                    json.dumps(list(msg.ground_truth_rotation)),
                    msg.orientation_error_rad,
                    msg.orientation_error_deg,
                ),
            )

            conn.commit()
        finally:
            conn.close()

        if self.enable_logging:
            self.get_logger().info(
                f"姿态误差: {msg.orientation_error_deg:.2f}° (物体: {msg.object_id})"
            )

    def perception_latency_callback(self, msg):
        """处理感知耗时指标"""
        conn = sqlite3.connect(str(self.db_path))
        try:
            cursor = conn.cursor()

            timestamp = msg.header.stamp.sec + msg.header.stamp.nanosec * 1e-9

            cursor.execute(
                """
                INSERT INTO perception_latency
                (timestamp, frame_id, image_capture_time_ns, perception_output_time_ns,
                 latency_ms, num_objects)
                VALUES (?, ?, ?, ?, ?, ?)
            """,
                (
                    timestamp,
                    msg.frame_id,
                    msg.image_capture_time_ns,
                    msg.perception_output_time_ns,
                    msg.latency_ms,
                    msg.num_objects,
                ),
            )

            conn.commit()
        finally:
            conn.close()

        if self.enable_logging:
            self.get_logger().info(
                f"感知耗时: {msg.latency_ms:.1f}ms ({msg.num_objects}个物体)"
            )

    def classification_f1_callback(self, msg):
        """处理分类F1分数指标"""
        conn = sqlite3.connect(str(self.db_path))
        try:
            cursor = conn.cursor()

            timestamp = msg.header.stamp.sec + msg.header.stamp.nanosec * 1e-9

            cursor.execute(
                """
                INSERT INTO classification_f1_score
                (timestamp, fruit_class, batch_id, true_positives, false_positives,
                 false_negatives, precision, recall, f1_score)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
                (
                    timestamp,
                    msg.fruit_class,
                    msg.batch_id,
                    msg.true_positives,
                    msg.false_positives,
                    msg.false_negatives,
                    msg.precision,
                    msg.recall,
                    msg.f1_score,
                ),
            )

            conn.commit()
        finally:
            conn.close()

        if self.enable_logging:
            self.get_logger().info(f"F1分数: {msg.f1_score:.3f} ({msg.fruit_class})")

    def grasp_success_rate_callback(self, msg):
        """处理抓取成功率指标"""
        conn = sqlite3.connect(str(self.db_path))
        try:
            cursor = conn.cursor()

            timestamp = msg.header.stamp.sec + msg.header.stamp.nanosec * 1e-9
            start_time = msg.start_time.sec + msg.start_time.nanosec * 1e-9
            end_time = msg.end_time.sec + msg.end_time.nanosec * 1e-9

            cursor.execute(
                """
                INSERT INTO grasp_success_rate
                (timestamp, start_time, end_time, total_attempts, successful_grasps,
                 failed_grasps, missed_grasps, drops, damages, placement_errors, success_rate)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
                (
                    timestamp,
                    start_time,
                    end_time,
                    msg.total_attempts,
                    msg.successful_grasps,
                    msg.failed_grasps,
                    msg.missed_grasps,
                    msg.drops,
                    msg.damages,
                    msg.placement_errors,
                    msg.success_rate,
                ),
            )

            conn.commit()
        finally:
            conn.close()

        if self.enable_logging:
            self.get_logger().info(
                f"抓取成功率: {msg.success_rate * 100:.1f}% "
                f"({msg.successful_grasps}/{msg.total_attempts})"
            )

    def end_to_end_time_callback(self, msg):
        """处理端到端时间指标"""
        conn = sqlite3.connect(str(self.db_path))
        try:
            cursor = conn.cursor()

            timestamp = msg.header.stamp.sec + msg.header.stamp.nanosec * 1e-9

            cursor.execute(
                """
                INSERT INTO end_to_end_time
                (timestamp, task_id, command_received_time_ns, ready_for_next_time_ns,
                 execution_time_s, perception_time_s, planning_time_s,
                 execution_time_s_detail, placement_time_s)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
                (
                    timestamp,
                    msg.task_id,
                    msg.command_received_time_ns,
                    msg.ready_for_next_time_ns,
                    msg.execution_time_s,
                    msg.perception_time_s,
                    msg.planning_time_s,
                    msg.execution_time_s_detail,
                    msg.placement_time_s,
                ),
            )

            conn.commit()
        finally:
            conn.close()

        if self.enable_logging:
            self.get_logger().info(
                f"端到端时间: {msg.execution_time_s:.2f}s (任务: {msg.task_id})"
            )

    def fruit_loss_rate_callback(self, msg):
        """处理水果损失率指标"""
        conn = sqlite3.connect(str(self.db_path))
        try:
            cursor = conn.cursor()

            timestamp = msg.header.stamp.sec + msg.header.stamp.nanosec * 1e-9
            start_time = msg.start_time.sec + msg.start_time.nanosec * 1e-9
            end_time = msg.end_time.sec + msg.end_time.nanosec * 1e-9

            cursor.execute(
                """
                INSERT INTO fruit_loss_rate
                (timestamp, start_time, end_time, total_fruits, damaged_fruits,
                 crushed_fruits, dropped_fruits, loss_rate)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
                (
                    timestamp,
                    start_time,
                    end_time,
                    msg.total_fruits,
                    msg.damaged_fruits,
                    msg.crushed_fruits,
                    msg.dropped_fruits,
                    msg.loss_rate,
                ),
            )

            conn.commit()
        finally:
            conn.close()

        if self.enable_logging:
            self.get_logger().info(
                f"水果损失率: {msg.loss_rate * 100:.1f}% "
                f"({msg.damaged_fruits}/{msg.total_fruits})"
            )

    def system_stability_callback(self, msg):
        """处理系统稳定性指标"""
        conn = sqlite3.connect(str(self.db_path))
        try:
            cursor = conn.cursor()

            timestamp = msg.header.stamp.sec + msg.header.stamp.nanosec * 1e-9
            start_time = msg.start_time.sec + msg.start_time.nanosec * 1e-9
            end_time = msg.end_time.sec + msg.end_time.nanosec * 1e-9

            cursor.execute(
                """
                INSERT INTO system_stability
                (timestamp, start_time, end_time, total_runtime_hours, num_failures,
                 mtbf_hours, intervention_frequency, software_crashes, hardware_failures,
                 emergency_stops, manual_resets)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
                (
                    timestamp,
                    start_time,
                    end_time,
                    msg.total_runtime_hours,
                    msg.num_failures,
                    msg.mtbf_hours,
                    msg.intervention_frequency,
                    msg.software_crashes,
                    msg.hardware_failures,
                    msg.emergency_stops,
                    msg.manual_resets,
                ),
            )

            conn.commit()
        finally:
            conn.close()

        if self.enable_logging:
            self.get_logger().info(
                f"MTBF: {msg.mtbf_hours:.1f}小时 (故障: {msg.num_failures}次)"
            )

    def trajectory_smoothness_callback(self, msg):
        """处理轨迹平滑度指标"""
        conn = sqlite3.connect(str(self.db_path))
        try:
            cursor = conn.cursor()

            timestamp = msg.header.stamp.sec + msg.header.stamp.nanosec * 1e-9

            cursor.execute(
                """
                INSERT INTO trajectory_smoothness
                (timestamp, trajectory_id, jerk_rms, num_samples, sampling_interval_s,
                 max_jerk, mean_jerk)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
                (
                    timestamp,
                    msg.trajectory_id,
                    msg.jerk_rms,
                    msg.num_samples,
                    msg.sampling_interval_s,
                    msg.max_jerk,
                    msg.mean_jerk,
                ),
            )

            conn.commit()
        finally:
            conn.close()

        if self.enable_logging:
            self.get_logger().info(
                f"加加速度RMS: {msg.jerk_rms:.3f} m/s³ (轨迹: {msg.trajectory_id})"
            )

    def placement_accuracy_callback(self, msg):
        """处理放置精度指标"""
        conn = sqlite3.connect(str(self.db_path))
        try:
            cursor = conn.cursor()

            timestamp = msg.header.stamp.sec + msg.header.stamp.nanosec * 1e-9

            cursor.execute(
                """
                INSERT INTO placement_accuracy
                (timestamp, task_id, target_x, target_y, target_z, actual_x, actual_y,
                 actual_z, position_error_m, target_angle_rad, actual_angle_rad,
                 angle_error_rad, angle_error_deg, meets_threshold)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
                (
                    timestamp,
                    msg.task_id,
                    msg.target_position.x,
                    msg.target_position.y,
                    msg.target_position.z,
                    msg.actual_position.x,
                    msg.actual_position.y,
                    msg.actual_position.z,
                    msg.position_error_m,
                    msg.target_angle_rad,
                    msg.actual_angle_rad,
                    msg.angle_error_rad,
                    msg.angle_error_deg,
                    1 if msg.meets_threshold else 0,
                ),
            )

            conn.commit()
        finally:
            conn.close()

        if self.enable_logging:
            status = "✓" if msg.meets_threshold else "✗"
            self.get_logger().info(
                f"放置精度 {status}: 位置误差={msg.position_error_m * 1000:.1f}mm, "
                f"角度误差={msg.angle_error_deg:.1f}° (任务: {msg.task_id})"
            )


def main(args=None):
    rclpy.init(args=args)
    node = None
    try:
        node = MetricsCollectorNode()
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    except Exception as e:
        print(f"Error: {e}")
    finally:
        if node is not None:
            node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
