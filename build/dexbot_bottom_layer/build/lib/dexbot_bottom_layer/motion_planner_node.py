#!/usr/bin/env python3
"""
Motion Planner Node - 运动规划节点

封装 lbot_planner 的 IK、插值、验证功能，提供 ROS2 服务接口
"""

import sys
import os
import numpy as np

import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy, HistoryPolicy

from dexbot_interfaces_low.srv import ComputeIK, ValidateTrajectory
from dexbot_interfaces_low.msg import TrajectoryCommand
from geometry_msgs.msg import Pose

from .lbot_catch import (
    WeightedIK,
    CartesianInterpolator,
    TrajectoryValidator,
    TrapezoidalTimeParameterization,
    IKConfig,
    TrajectoryConfig,
)
from .lbot_catch.config import NUM_JOINTS, JOINT_LIMITS_RAD


class MotionPlannerNode(Node):
    """运动规划节点 - 提供 IK 求解和轨迹规划服务"""

    def __init__(self):
        super().__init__("motion_planner_node")

        # 声明参数
        # robot_ip 的默认值遵循单一真相源：优先读取环境变量 DEXBOT_ROBOT_IP，
        # fallback 到 192.168.2.84。集中修改请见 config/robot_defaults.env。
        self.declare_parameter(
            "robot_ip", os.environ.get("DEXBOT_ROBOT_IP", "192.168.2.84")
        )
        self.declare_parameter("arm_type", "right")
        self.declare_parameter("ik_solver_type", "weighted_damped_ls")
        self.declare_parameter("max_velocity_deg", 150.0)
        self.declare_parameter("max_acceleration_deg", 300.0)

        # 获取参数
        self.robot_ip = self.get_parameter("robot_ip").value
        self.arm_type = self.get_parameter("arm_type").value

        self.get_logger().info(
            f"初始化运动规划节点: {self.robot_ip}, arm={self.arm_type}"
        )

        # 初始化 lbot_planner 组件
        self._init_lbot_components()

        # 创建 ROS2 服务
        self.ik_service = self.create_service(
            ComputeIK, "/dexbot/motion/compute_ik", self.compute_ik_callback
        )

        self.validate_service = self.create_service(
            ValidateTrajectory,
            "/dexbot/motion/validate_trajectory",
            self.validate_trajectory_callback,
        )

        # 创建轨迹指令发布器
        qos = QoSProfile(
            reliability=ReliabilityPolicy.RELIABLE,
            history=HistoryPolicy.KEEP_LAST,
            depth=10,
        )
        self.trajectory_pub = self.create_publisher(
            TrajectoryCommand, "/dexbot/trajectory_command", qos
        )

        self.get_logger().info("运动规划节点初始化完成")

    def _init_lbot_components(self):
        """初始化 lbot_planner 组件，从 RobotController 获取真实 FK 函数"""
        try:
            from .xcore_controller.robot_controller import RobotController

            # 连接真实机器人，获取 FK 函数
            self.robot_controller = RobotController(self.robot_ip, arm=self.arm_type)
            self.robot_controller.connect()
            fk_func = self.robot_controller.make_fk_func()

            self.get_logger().info(f'已连接机器人 {self.robot_ip}，获取真实 FK 函数')

            # 初始化 IK 求解器
            ik_config = IKConfig()
            # WeightedIK 签名: __init__(fk_func, null_space_config=None)
            self.ik_solver = WeightedIK(fk_func=fk_func)

            # 初始化轨迹插值器
            traj_config = TrajectoryConfig()
            self.interpolator = CartesianInterpolator(
                fk_func=fk_func, ik_solver=self.ik_solver, config=traj_config
            )

            # 初始化轨迹验证器
            self.validator = TrajectoryValidator()

            # 初始化时间参数化器
            self.time_param = TrapezoidalTimeParameterization()

            self.get_logger().info('lbot_planner 组件初始化成功（真实 FK）')

        except Exception as e:
            self.get_logger().error(f'lbot_planner 组件初始化失败: {e}')
            raise

    def compute_ik_callback(self, request, response):
        """IK 求解服务回调"""
        try:
            start_time = self.get_clock().now()

            # 提取目标位姿
            target_pos = np.array(
                [
                    request.target_pose.position.x,
                    request.target_pose.position.y,
                    request.target_pose.position.z,
                ]
            )

            # 从四元数转换为欧拉角
            from scipy.spatial.transform import Rotation as R

            quat = [
                request.target_pose.orientation.x,
                request.target_pose.orientation.y,
                request.target_pose.orientation.z,
                request.target_pose.orientation.w,
            ]
            target_ori = R.from_quat(quat).as_euler("xyz")

            # 调用 IK 求解器
            if len(request.seed_state) > 0:
                seed_state = np.array(request.seed_state)
            else:
                seed_state = np.zeros(7)

            # WeightedIK.solve() 签名: solve(target_pose, seed_joints, mode, ..., pos_tolerance, ori_tolerance)
            # target_pose 是 6 维 [x, y, z, rx, ry, rz]
            target_pose = np.concatenate([target_pos, target_ori])
            solution = self.ik_solver.solve(
                target_pose=target_pose,
                seed_joints=seed_state,
                pos_tolerance=request.position_tolerance,
                ori_tolerance=request.orientation_tolerance,
            )

            # 构造响应
            if solution is not None:
                response.success = True
                response.joint_positions = solution.tolist()
                response.message = "IK 求解成功"
            else:
                response.success = False
                response.joint_positions = []
                response.message = "IK 求解失败：无解"

            # 计算求解时间
            elapsed = (self.get_clock().now() - start_time).nanoseconds / 1e6
            response.solving_time_ms = float(elapsed)

            self.get_logger().info(
                f"IK 求解: {'成功' if response.success else '失败'}, "
                f"耗时: {response.solving_time_ms:.2f}ms"
            )

        except Exception as e:
            response.success = False
            response.message = f"IK 求解异常: {str(e)}"
            self.get_logger().error(response.message)

        return response

    def destroy_node(self):
        """清理机器人连接资源"""
        if hasattr(self, 'robot_controller') and self.robot_controller is not None:
            self.robot_controller.disconnect()
        super().destroy_node()

    def validate_trajectory_callback(self, request, response):
        """轨迹验证服务回调"""
        try:
            start_time = self.get_clock().now()

            # 从 TrajectoryCommand 提取轨迹数据
            traj_msg = request.trajectory
            num_points = traj_msg.num_points
            num_joints = traj_msg.num_joints

            # 重构轨迹数组
            positions = np.array(traj_msg.positions).reshape(num_points, num_joints)
            velocities = np.array(traj_msg.velocities).reshape(num_points, num_joints)

            # 调用轨迹验证器
            from .lbot_catch.trajectory_interpolator import Trajectory, TrajectoryPoint

            trajectory = Trajectory()
            for i in range(num_points):
                point = TrajectoryPoint(
                    time=traj_msg.timestamps[i],
                    positions=positions[i],
                    velocities=velocities[i],
                )
                trajectory.points.append(point)

            validation_result = self.validator.validate(trajectory)

            # 构造响应
            response.valid = validation_result.is_valid
            response.message = validation_result.message
            response.violations = validation_result.violations

            elapsed = (self.get_clock().now() - start_time).nanoseconds / 1e6
            response.validation_time_ms = float(elapsed)

            self.get_logger().info(
                f"轨迹验证: {'通过' if response.valid else '失败'}, "
                f"耗时: {response.validation_time_ms:.2f}ms"
            )

        except Exception as e:
            response.valid = False
            response.message = f"轨迹验证异常: {str(e)}"
            self.get_logger().error(response.message)

        return response


def main(args=None):
    rclpy.init(args=args)

    node = None
    try:
        node = MotionPlannerNode()
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    except Exception as e:
        print(f"节点异常: {e}")
    finally:
        if node is not None:
            node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
