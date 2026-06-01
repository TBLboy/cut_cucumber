"""robot_controller_interaction.py - RobotController 交互辅助 mixin。"""

import numpy as np


class RobotControllerInteractionMixin:
    @staticmethod
    def _confirm_execution(trajectory, label=""):
        """打印轨迹信息并等待用户确认"""
        joints = trajectory.joint_matrix
        print(f"\n{'=' * 50}")
        print(f"准备执行: {label}")
        print(f"  轨迹点数: {trajectory.num_points}")
        print(f"  总时长: {trajectory.total_time:.2f}s")
        print(f"  起始关节 (度): {np.degrees(joints[0]).round(1)}")
        print(f"  目标关节 (度): {np.degrees(joints[-1]).round(1)}")
        delta = np.degrees(joints[-1] - joints[0])
        print(f"  变化量 (度):   {delta.round(1)}")
        print(f"  最大变化: {np.max(np.abs(delta)):.1f} 度")
        print(f"{'=' * 50}")
        resp = input("执行? [y/N]: ").strip().lower()
        return resp == "y"
