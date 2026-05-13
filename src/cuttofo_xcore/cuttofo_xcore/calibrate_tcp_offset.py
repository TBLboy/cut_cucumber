#!/usr/bin/env python3
"""TCP 标定脚本 — N点法求解法兰→刀刃中心偏移量

操作流程:
  1. 启动 xcore_controller_node（拖动模式需要）
  2. 固定圆锥标定工具尖端作为参考点
  3. 灵巧手握刀，手指锁定
  4. 运行本脚本
  5. 拖动机械臂让刀刃中心触碰圆锥尖端，按 Enter 记录
  6. 换姿态重复，至少 4 次（建议 6 次以上）
  7. 按 q 结束，脚本自动求解并保存

用法:
  # 前置: 启动控制器
  ros2 run dexbot_bottom_layer xcore_controller_node \\
    --ros-args -p robot_ip:=192.168.2.161 -p arm_side:=right

  # 运行标定
  ros2 run cuttofo_xcore calibrate_tcp_offset --arm right --min-poses 6

  # 标定结果自动写入 cuttofo_config.yaml
"""
from __future__ import annotations

import argparse
import os
import sys
import time
from typing import List, Optional, Tuple

import numpy as np
import yaml
from scipy.spatial.transform import Rotation

import rclpy
from rclpy.node import Node

from dexbot_interfaces_low.srv import GetRobotState


def solve_tool_offset(flange_poses: List[np.ndarray]) -> Tuple[np.ndarray, float]:
    """从多组法兰位姿求解 TCP 偏移量 (N点法最小二乘)

    原理:
      P_ref = flange_pos_i + R_i @ tcp_offset  (所有 i 相同)
      => (R_i - R_j) @ tcp_offset = flange_pos_j - flange_pos_i

    Args:
        flange_poses: N 个 4x4 法兰位姿矩阵 (N >= 3)

    Returns:
        (tcp_offset, rmse): 偏移量 [x,y,z] 米, 残差 RMSE 米
    """
    N = len(flange_poses)
    if N < 3:
        raise ValueError(f"至少需要 3 组位姿，当前 {N} 组")

    A_rows = []
    b_rows = []
    for i in range(N):
        for j in range(i + 1, N):
            R_i = flange_poses[i][:3, :3]
            R_j = flange_poses[j][:3, :3]
            t_i = flange_poses[i][:3, 3]
            t_j = flange_poses[j][:3, 3]
            A_rows.append(R_i - R_j)
            b_rows.append(t_j - t_i)

    A = np.vstack(A_rows)
    b = np.concatenate(b_rows)

    tcp_offset, _, _, _ = np.linalg.lstsq(A, b, rcond=None)

    # 计算残差: 所有触碰点应重合于同一参考点
    ref_points = []
    for T in flange_poses:
        p = T[:3, :3] @ tcp_offset + T[:3, 3]
        ref_points.append(p)
    ref_points = np.array(ref_points)
    centroid = ref_points.mean(axis=0)
    rmse = float(np.sqrt(np.mean(np.sum((ref_points - centroid) ** 2, axis=1))))

    return tcp_offset, rmse


def get_flange_pose(node: Node, service_name: str, timeout: float = 2.0) -> Optional[np.ndarray]:
    """通过 ROS2 Service 获取当前法兰位姿 4x4 矩阵"""
    cli = node.create_client(GetRobotState, service_name)
    if not cli.wait_for_service(timeout_sec=timeout):
        return None

    req = GetRobotState.Request()
    future = cli.call_async(req)
    rclpy.spin_until_future_complete(node, future, timeout_sec=timeout)
    resp = future.result()

    if resp is None or not resp.success:
        return None

    p = resp.cartesian_pose.position
    q = resp.cartesian_pose.orientation
    pos = np.array([p.x, p.y, p.z])
    quat = [q.x, q.y, q.z, q.w]
    R_mat = Rotation.from_quat(quat).as_matrix()

    T = np.eye(4)
    T[:3, :3] = R_mat
    T[:3, 3] = pos
    return T


def save_to_cuttofo_config(tcp_offset: np.ndarray, arm_side: str) -> bool:
    """将标定结果写入 cuttofo_config.yaml"""
    ws_root = os.environ.get(
        "DEXBOT_WS_ROOT",
        os.path.expanduser("~/Project/dexbot_ros2_ws"),
    )
    config_path = os.path.join(ws_root, "src", "cuttofo_xcore", "config", "cuttofo_config.yaml")

    if not os.path.exists(config_path):
        print(f"  [ERROR] 配置文件不存在: {config_path}")
        return False

    with open(config_path, "r") as f:
        cfg = yaml.safe_load(f)

    if "arms" not in cfg or arm_side not in cfg["arms"]:
        print(f"  [ERROR] 配置文件中找不到 arms.{arm_side}")
        return False

    cfg["arms"][arm_side]["tcp_offset"] = [
        round(float(tcp_offset[0]), 6),
        round(float(tcp_offset[1]), 6),
        round(float(tcp_offset[2]), 6),
    ]

    with open(config_path, "w") as f:
        yaml.dump(cfg, f, default_flow_style=False, allow_unicode=True, sort_keys=False)

    print(f"  [OK] 已写入 {config_path}")
    print(f"       arms.{arm_side}.tcp_offset: {cfg['arms'][arm_side]['tcp_offset']}")
    return True


def interactive_calibration(
    node: Node,
    service_name: str,
    min_poses: int = 4,
) -> Optional[dict]:
    """交互式标定主流程"""
    print(f"\n{'=' * 60}")
    print("  TCP 标定 — N点法 (法兰→刀刃中心)")
    print(f"{'=' * 60}")
    print(f"""
  准备:
    - 圆锥标定工具固定在工作台上
    - 灵巧手已握刀，手指关节锁定
    - 机械臂处于拖动模式

  操作:
    - 拖动机械臂，让刀刃中心触碰圆锥尖端
    - 按 Enter 记录当前法兰位姿
    - 换一个明显不同的姿态（旋转手腕/肘部），再次对准
    - 至少 {min_poses} 次，建议 6 次以上
    - 姿态差异越大越好（绕多个轴旋转）

  命令:
    Enter  — 记录当前位姿
    d      — 删除上一条
    q      — 结束采集并求解
    Ctrl+C — 取消
""")

    flange_poses: List[np.ndarray] = []

    while True:
        prompt = f"  [{len(flange_poses)}/{min_poses}+] Enter=记录 / d=删除 / q=结束: "
        try:
            cmd = input(prompt).strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\n  标定已取消")
            return None

        if cmd == "q":
            if len(flange_poses) < min_poses:
                print(f"  [!] 至少需要 {min_poses} 组，当前 {len(flange_poses)} 组")
                continue
            break
        elif cmd == "d":
            if flange_poses:
                flange_poses.pop()
                print(f"  已删除，剩余 {len(flange_poses)} 组")
            else:
                print("  没有可删除的记录")
            continue
        elif cmd != "":
            print("  无效输入")
            continue

        # 记录法兰位姿
        T = get_flange_pose(node, service_name)
        if T is None:
            print("  [!] 获取法兰位姿失败，请检查控制器连接")
            continue

        flange_poses.append(T)
        pos = T[:3, 3]
        eul = Rotation.from_matrix(T[:3, :3]).as_euler("xyz", degrees=True)
        print(f"  [OK] #{len(flange_poses)}: pos=[{pos[0]:.4f}, {pos[1]:.4f}, {pos[2]:.4f}] "
              f"eul=[{eul[0]:.1f}, {eul[1]:.1f}, {eul[2]:.1f}] deg")

        # 3组以上实时预览
        if len(flange_poses) >= 3:
            offset, rmse = solve_tool_offset(flange_poses)
            print(f"       -> 当前估计: [{offset[0]:.4f}, {offset[1]:.4f}, {offset[2]:.4f}] m, "
                  f"RMSE={rmse * 1000:.2f} mm")

    # 最终求解
    tcp_offset, rmse = solve_tool_offset(flange_poses)

    print(f"\n{'=' * 60}")
    print("  标定结果")
    print(f"{'=' * 60}")
    print(f"  采集位姿数: {len(flange_poses)}")
    print(f"  tcp_offset (法兰坐标系):")
    print(f"    X: {tcp_offset[0]: .6f} m  ({tcp_offset[0] * 1000:.2f} mm)")
    print(f"    Y: {tcp_offset[1]: .6f} m  ({tcp_offset[1] * 1000:.2f} mm)")
    print(f"    Z: {tcp_offset[2]: .6f} m  ({tcp_offset[2] * 1000:.2f} mm)")
    print(f"  RMSE: {rmse * 1000:.2f} mm")

    if rmse > 5.0e-3:
        print(f"\n  [!] RMSE > 5mm，精度较差。可能原因:")
        print(f"      - 刀刃中心未精确对准圆锥尖端")
        print(f"      - 姿态变化不够大（需绕多个轴旋转）")
        print(f"      - 圆锥在采集过程中移动了")
        print(f"      - 握刀姿势在采集过程中变化了")
    elif rmse > 2.0e-3:
        print(f"\n  [OK] RMSE 2~5mm，精度可接受")
    else:
        print(f"\n  [OK] RMSE < 2mm，精度良好")

    # 验证: 打印各触碰点的散布
    ref_points = []
    for T in flange_poses:
        p = T[:3, :3] @ tcp_offset + T[:3, 3]
        ref_points.append(p)
    ref_points = np.array(ref_points)
    centroid = ref_points.mean(axis=0)
    print(f"\n  参考点估计位置 (base): [{centroid[0]:.4f}, {centroid[1]:.4f}, {centroid[2]:.4f}]")
    errors = np.linalg.norm(ref_points - centroid, axis=1) * 1000
    print(f"  各点偏差 (mm): {errors.round(2).tolist()}")

    return {
        "tcp_offset": tcp_offset.tolist(),
        "rmse_mm": round(rmse * 1000, 3),
        "num_poses": len(flange_poses),
        "ref_point_base": centroid.tolist(),
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
    }


def parse_args():
    parser = argparse.ArgumentParser(
        description="TCP 标定 — N点法求解法兰→刀刃中心偏移量"
    )
    parser.add_argument("--arm", default="right", choices=["right", "left"],
                        help="标定哪只臂 (default: right)")
    parser.add_argument("--min-poses", type=int, default=4,
                        help="最少采集位姿数 (default: 4)")
    parser.add_argument("--no-save", action="store_true",
                        help="不自动写入 cuttofo_config.yaml")
    parser.add_argument("--output", type=str, default=None,
                        help="额外保存标定结果到指定 YAML 文件")
    return parser.parse_args()


def main():
    args = parse_args()

    # 确定 ROS2 service 名称
    ns_map = {"right": "/arm_r", "left": "/arm_l"}
    service_name = f"{ns_map[args.arm]}/robot/get_state"

    rclpy.init()
    node = Node("calibrate_tcp_offset")

    print(f"  臂: {args.arm}")
    print(f"  Service: {service_name}")
    print(f"  等待 service 可用...")

    cli = node.create_client(GetRobotState, service_name)
    if not cli.wait_for_service(timeout_sec=10.0):
        print(f"  [ERROR] Service {service_name} 不可用。请确保 xcore_controller_node 正在运行。")
        rclpy.shutdown()
        return 1
    node.destroy_client(cli)
    print(f"  [OK] Service 已连接\n")

    result = interactive_calibration(node, service_name, min_poses=args.min_poses)

    if result is None:
        rclpy.shutdown()
        return 1

    # 保存到 cuttofo_config.yaml
    if not args.no_save:
        print(f"\n  写入 cuttofo_config.yaml...")
        tcp_offset = np.array(result["tcp_offset"])
        save_to_cuttofo_config(tcp_offset, args.arm)

    # 额外保存到指定文件
    if args.output:
        os.makedirs(os.path.dirname(args.output) or ".", exist_ok=True)
        with open(args.output, "w") as f:
            yaml.dump(result, f, default_flow_style=False, allow_unicode=True)
        print(f"  [OK] 额外保存到: {args.output}")

    print(f"\n  标定完成。重启节点后 tcp_offset 自动生效。\n")

    rclpy.shutdown()
    return 0


if __name__ == "__main__":
    sys.exit(main())
