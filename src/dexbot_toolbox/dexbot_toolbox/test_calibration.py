#!/usr/bin/env python3
"""
标定验证测试脚本
================

在桌上放一个 orange，启动感知+控制节点后运行此脚本：
1. SAM3 识别 orange 位置
2. 笛卡尔运动到 orange 正上方 5cm 处
3. 用于验证手眼标定、SAM3 识别、笛卡尔轨迹控制

前置条件：
  ros2 launch dexrob_bringup dexrob_full.launch.py robot_ip:=192.168.10.21 arm_type:=right text_prompt:=orange

运行：
  ros2 run dexrob_orchestration test_calibration
"""

import rclpy
from rclpy.node import Node
from dexbot_interfaces_mid.msg import ObjectStateArray
from dexbot_interfaces_low.srv import MoveCartesian
from geometry_msgs.msg import Pose
from std_msgs.msg import String
import numpy as np


class CalibrationTestNode(Node):
    def __init__(self):
        super().__init__('calibration_test_node')

        # 参数
        self.declare_parameter('hover_height', 0.05)  # 悬停高度（米）
        self.declare_parameter('speed', 0.3)           # 运动速度
        self.declare_parameter('timeout', 15.0)        # 等待检测超时（秒）

        self.hover_height = self.get_parameter('hover_height').value
        self.speed = self.get_parameter('speed').value
        self.timeout = self.get_parameter('timeout').value

        # 发布文本提示，确保 SAM3 检测 orange
        self.prompt_pub = self.create_publisher(String, '/sam3/text_prompt', 10)

        # 订阅感知结果
        self.detected_pose = None
        self.sub = self.create_subscription(
            ObjectStateArray,
            '/objects_with_pose',
            self._on_objects,
            10,
        )

        # 笛卡尔运动服务客户端
        self.move_client = self.create_client(MoveCartesian, '/robot/move_cartesian')

        self.get_logger().info('标定验证测试节点启动')
        self.get_logger().info(f'悬停高度: {self.hover_height*100:.0f} cm, 速度: {self.speed}')

        # 发送文本提示
        prompt_msg = String()
        prompt_msg.data = 'orange'
        self.prompt_pub.publish(prompt_msg)
        self.get_logger().info('已发送检测提示: orange')

        # 启动主流程
        self._waiting = True
        self._start_time = self.get_clock().now()
        self.timer = self.create_timer(0.5, self._tick)

    def _on_objects(self, msg: ObjectStateArray):
        """感知结果回调：找到 orange 就记录位姿"""
        if not self._waiting:
            return

        for obj in msg.objects:
            if obj.confidence < 0.3:
                continue
            # 记录第一个检测到的物体
            pos = obj.pose.position
            self.get_logger().info(
                f'检测到 {obj.class_id} (置信度 {obj.confidence:.2f}): '
                f'x={pos.x:.4f}, y={pos.y:.4f}, z={pos.z:.4f}'
            )
            self.detected_pose = obj.pose
            return

    def _tick(self):
        """主循环：等待检测 → 运动"""
        if not self._waiting:
            return

        elapsed = (self.get_clock().now() - self._start_time).nanoseconds / 1e9

        if self.detected_pose is None:
            if elapsed > self.timeout:
                self.get_logger().error(f'等待 {self.timeout}s 未检测到物体，退出')
                self.timer.cancel()
                rclpy.shutdown()
            return

        # 检测到了，停止等待
        self._waiting = False
        self.timer.cancel()

        pos = self.detected_pose.position
        self.get_logger().info(
            f'目标位置: ({pos.x:.4f}, {pos.y:.4f}, {pos.z:.4f})'
        )
        self.get_logger().info(
            f'运动目标: ({pos.x:.4f}, {pos.y:.4f}, {pos.z + self.hover_height:.4f}) '
            f'(正上方 {self.hover_height*100:.0f} cm)'
        )

        # 调用笛卡尔运动
        self._call_move(pos.x, pos.y, pos.z + self.hover_height)

    def _call_move(self, x, y, z):
        """调用 move_cartesian 服务"""
        if not self.move_client.wait_for_service(timeout_sec=5.0):
            self.get_logger().error('/robot/move_cartesian 服务不可用')
            rclpy.shutdown()
            return

        request = MoveCartesian.Request()
        request.target_pose = Pose()
        request.target_pose.position.x = float(x)
        request.target_pose.position.y = float(y)
        request.target_pose.position.z = float(z)
        # 使用朝下姿态，确保工具偏移生效
        request.use_orientation = True
        # 姿态四元数（欧拉角 rx=-0.9, ry=-0.05, rz=2.0）
        request.target_pose.orientation.x = -0.2159989137
        request.target_pose.orientation.y = -0.3780580781
        request.target_pose.orientation.z = 0.7515886310
        request.target_pose.orientation.w = 0.4955109369
        request.speed = self.speed
        request.label = 'calibration_test'

        self.get_logger().info(f'发送笛卡尔运动指令...')
        future = self.move_client.call_async(request)
        future.add_done_callback(self._on_move_done)

    def _on_move_done(self, future):
        """运动完成回调"""
        try:
            response = future.result()
            if response.success:
                self.get_logger().info(f'运动完成: {response.message}')
                self.get_logger().info('请目视检查：灵巧手抓取点是否在 orange 正上方')
            else:
                self.get_logger().error(f'运动失败: {response.message}')
        except Exception as e:
            self.get_logger().error(f'服务调用异常: {e}')

        self.get_logger().info('测试结束')
        rclpy.shutdown()


def main(args=None):
    rclpy.init(args=args)
    node = CalibrationTestNode()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, SystemExit):
        pass
    finally:
        if rclpy.ok():
            node.destroy_node()
            rclpy.shutdown()


if __name__ == '__main__':
    main()
