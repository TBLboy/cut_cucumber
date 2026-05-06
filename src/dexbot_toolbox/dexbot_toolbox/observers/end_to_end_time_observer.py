#!/usr/bin/env python3
"""
端到端时间观察者节点
===================

订阅任务状态和抓取结果，计算端到端执行时间。

Author: DexRob Team
Date: 2026-02
"""

import rclpy
from rclpy.node import Node
from dexbot_interfaces_mid.msg import GraspResult
from dexbot_interfaces_tool.msg import TaskState
from ..metrics.metrics_publisher import MetricsPublisher


class EndToEndTimeObserver(Node):
    """端到端时间观察者节点"""

    def __init__(self):
        super().__init__("end_to_end_time_observer")

        # 初始化指标发布器
        self.metrics = MetricsPublisher(self)

        # 任务跟踪字典 {task_id: task_info}
        self.active_tasks = {}

        # 订阅任务状态
        self.task_state_sub = self.create_subscription(
            TaskState, "/task/state", self.task_state_callback, 10
        )

        # 订阅抓取结果
        self.grasp_result_sub = self.create_subscription(
            GraspResult, "/grasp/result", self.grasp_result_callback, 10
        )

        self.get_logger().info("端到端时间观察者节点已启动")

    def task_state_callback(self, msg: TaskState):
        """处理任务状态消息"""
        task_id = msg.task_id

        # 如果任务刚开始（从IDLE转换到其他状态）
        if msg.previous_state == "IDLE" and msg.state != "IDLE":
            # 记录任务开始时间
            start_time_ns = (
                msg.state_entry_time.sec * 1_000_000_000 + msg.state_entry_time.nanosec
            )
            self.active_tasks[task_id] = {
                "start_time_ns": start_time_ns,
                "detection_duration": 0.0,
                "grasp_planning_duration": 0.0,
                "grasp_execution_duration": 0.0,
                "place_planning_duration": 0.0,
                "place_execution_duration": 0.0,
            }
            self.get_logger().info(f"任务 {task_id} 开始")

        # 更新阶段耗时
        if task_id in self.active_tasks:
            self.active_tasks[task_id]["detection_duration"] = msg.detection_duration
            self.active_tasks[task_id]["grasp_planning_duration"] = (
                msg.grasp_planning_duration
            )
            self.active_tasks[task_id]["grasp_execution_duration"] = (
                msg.grasp_execution_duration
            )
            self.active_tasks[task_id]["place_planning_duration"] = (
                msg.place_planning_duration
            )
            self.active_tasks[task_id]["place_execution_duration"] = (
                msg.place_execution_duration
            )

    def grasp_result_callback(self, msg: GraspResult):
        """处理抓取结果消息"""
        task_id = msg.task_id

        if task_id not in self.active_tasks:
            self.get_logger().warn(f"收到未跟踪任务的结果: {task_id}")
            return

        # 计算结束时间
        end_time_ns = msg.end_time.sec * 1_000_000_000 + msg.end_time.nanosec

        task_info = self.active_tasks[task_id]
        start_time_ns = task_info["start_time_ns"]

        # 发布端到端时间指标
        self.metrics.publish_end_to_end_time(
            task_id=task_id,
            command_received_time_ns=start_time_ns,
            ready_for_next_time_ns=end_time_ns,
            perception_time_s=task_info["detection_duration"],
            planning_time_s=task_info["grasp_planning_duration"]
            + task_info["place_planning_duration"],
            execution_time_s=task_info["grasp_execution_duration"],
            placement_time_s=task_info["place_execution_duration"],
        )

        total_time_s = (end_time_ns - start_time_ns) / 1e9
        self.get_logger().info(f"任务 {task_id} 完成 - 总耗时: {total_time_s:.2f} 秒")

        # 清理已完成的任务
        del self.active_tasks[task_id]


def main(args=None):
    """主函数"""
    rclpy.init(args=args)

    node = EndToEndTimeObserver()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
