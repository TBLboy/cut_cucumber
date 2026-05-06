#!/usr/bin/env python3
"""
手动标定输入脚本
===============

提供交互式命令输入，用于手眼标定流程。

使用方法:
1. 在终端1运行: ros2 launch dexbot_bringup calibration_manual_withUI.launch.py robot_ip:=192.168.2.84 arm_type:=left
   （或先 `source config/robot_defaults.env` 后省略 robot_ip 参数）
2. 在终端2运行: python3 manual_calibration_input.py

命令:
- s: 开始标定并开启机械臂拖动
- Enter: 记录当前姿势并停止机械臂拖动
- d: 删除最后一条记录
- q: 退出标定并计算结果

Author: Generated
Date: 2026-04
"""

import rclpy
from rclpy.node import Node
from std_srvs.srv import Trigger, SetBool
from std_msgs.msg import String
import time


class ManualCalibrationInput(Node):
    """手动标定输入节点"""

    def __init__(self):
        super().__init__('manual_calibration_input')

        # 创建客户端
        self.start_client = self.create_client(Trigger, '/calibration/start_calibration')
        self.enable_drag_client = self.create_client(SetBool, '/calibration/enable_drag')

        # 创建发布器
        self.command_pub = self.create_publisher(String, '/calibration/manual_command', 10)

        self.get_logger().info("手动标定输入节点已启动")

    def wait_for_service(self, client, service_name, timeout=5.0):
        """等待服务可用"""
        if not client.wait_for_service(timeout_sec=timeout):
            self.get_logger().error(f"服务 {service_name} 不可用")
            return False
        return True

    def start_calibration(self):
        """启动标定"""
        if not self.wait_for_service(self.start_client, '/calibration/start_calibration'):
            return False

        req = Trigger.Request()
        future = self.start_client.call_async(req)
        rclpy.spin_until_future_complete(self, future)

        if future.result() is not None:
            response = future.result()
            if response.success:
                self.get_logger().info("标定已启动")
                return True
            else:
                self.get_logger().error(f"启动标定失败: {response.message}")
                return False
        else:
            self.get_logger().error("启动标定服务调用失败")
            return False

    def enable_drag(self, enable):
        """开启或关闭拖动"""
        if not self.wait_for_service(self.enable_drag_client, '/calibration/enable_drag'):
            return

        req = SetBool.Request()
        req.data = enable
        future = self.enable_drag_client.call_async(req)
        rclpy.spin_until_future_complete(self, future)

        if future.result() is not None:
            response = future.result()
            if response.success:
                self.get_logger().info(f"拖动模式已{'开启' if enable else '关闭'}")
            else:
                self.get_logger().error(f"拖动控制失败: {response.message}")

    def publish_command(self, command):
        """发布命令"""
        msg = String()
        msg.data = command
        self.command_pub.publish(msg)
        self.get_logger().info(f"发布命令: {command}")

    def run(self):
        """运行交互循环"""
        print("\n=== 手动标定输入控制 ===")
        print("命令说明:")
        print("  s      - 开始标定并开启机械臂拖动")
        print("  Enter  - 记录当前姿势并停止机械臂拖动")
        print("  d      - 删除最后一条记录")
        print("  q      - 退出标定并计算结果")
        print("========================")

        # 启动标定
        if not self.start_calibration():
            return

        try:
            while rclpy.ok():
                try:
                    command = input("\n输入命令: ").strip().lower()
                except KeyboardInterrupt:
                    print("\n收到中断信号，退出...")
                    break

                if command == 's':
                    # 开始标定并开启拖动
                    self.publish_command('s')
                    time.sleep(0.5)  # 等待命令处理
                    self.enable_drag(True)

                elif command == '' or command == 'enter':
                    # 记录姿势并停止拖动
                    self.publish_command('enter')
                    time.sleep(0.5)  # 等待命令处理
                    self.enable_drag(False)

                elif command == 'd':
                    # 删除最后一条
                    self.publish_command('d')

                elif command == 'q':
                    # 退出并计算
                    self.publish_command('q')
                    print("退出标定...")
                    break

                else:
                    print(f"未知命令: {command}")

        except Exception as e:
            self.get_logger().error(f"运行出错: {e}")


def main(args=None):
    rclpy.init(args=args)

    node = ManualCalibrationInput()

    try:
        node.run()
    except Exception as e:
        node.get_logger().error(f"主循环出错: {e}")
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()