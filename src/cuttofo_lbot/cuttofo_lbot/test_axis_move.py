#!/usr/bin/env python3
"""Base 坐标系轴方向验证脚本

控制法兰沿 base 坐标系的 X/Y/Z 轴平移指定距离，
用于手动验证 base 坐标系的轴向定义是否正确。

保持法兰姿态不变，仅改变位置。

用法:
  python3 test_axis_move.py --axis x --dist 5     # 沿 base X+ 平移 5cm
  python3 test_axis_move.py --axis y --dist -3    # 沿 base Y- 平移 3cm
  python3 test_axis_move.py --axis z --dist 10    # 沿 base Z+ 平移 10cm
"""

from __future__ import annotations

import argparse
import sys
import time

import numpy as np
from scipy.spatial.transform import Rotation

from cuttofo_lbot.lbot_arm_adapter import LbotArmAdapter


def _format_pos(pos):
    return f"({pos[0]:.4f}, {pos[1]:.4f}, {pos[2]:.4f})"


def _format_joints_deg(joints):
    parts = [f"J{i+1}: {q:8.2f}" for i, q in enumerate(np.rad2deg(joints))]
    return "  ".join(parts)


def main():
    parser = argparse.ArgumentParser(description="Base 坐标系轴方向验证")
    parser.add_argument("--host", default="192.168.10.21")
    parser.add_argument("--arm", default="right")
    parser.add_argument("--axis", required=True, choices=["x", "y", "z"],
                        help="沿哪个坐标轴平移 (x / y / z)")
    parser.add_argument("--dist", type=float, required=True,
                        help="平移距离 (cm), 正=正方向, 负=负方向")
    parser.add_argument("--speed", type=float, default=0.2,
                        help="关节运动速度 (rad/s)")
    parser.add_argument("--no-confirm", action="store_true")
    args = parser.parse_args()

    axis_map = {"x": 0, "y": 1, "z": 2}
    axis_idx = axis_map[args.axis]
    offset_m = args.dist / 100.0
    sign = "+" if offset_m >= 0 else ""

    print("=" * 60)
    print("Base 坐标系轴方向验证")
    print("=" * 60)
    print(f"移动方向: base {args.axis.upper()}{sign}{args.dist:.1f} cm")
    print()

    # ── 连接 ──
    print("[1/4] 连接 Lbot...")
    arm = LbotArmAdapter(host=args.host, arm=args.arm)
    if not arm.connect():
        print("ERROR: 连接失败")
        sys.exit(1)
    print("  连接成功")

    # ── 获取当前位姿 ──
    print("[2/4] 获取当前位姿...")
    q_cur = arm.get_joints()
    pose = arm.get_pose()
    if q_cur is None or pose is None:
        print("ERROR: 无法获取状态")
        arm.disconnect()
        sys.exit(1)
    pos_cur, eul_cur = pose
    q_initial = q_cur.copy()

    print(f"  当前法兰位置 (base): {_format_pos(pos_cur)}")
    print(f"  当前关节角 (deg):")
    print(f"    {_format_joints_deg(q_cur)}")
    print()

    # ── 目标位置 ──
    target_pos = np.array(pos_cur, dtype=float)
    target_pos[axis_idx] += offset_m
    target_eul = np.array(eul_cur, dtype=float)

    print(f"  目标法兰位置 (base): {_format_pos(target_pos)}")
    print(f"  姿态保持不变")

    # ── IK ──
    print(f"\n[3/4] IK 求解...")
    q_target = arm.solve_ik(target_pos, target_eul, seed_joints=q_cur, num_retries=20)
    if q_target is None:
        print("ERROR: IK 求解失败，位移可能超出工作空间")
        arm.disconnect()
        sys.exit(1)
    print(f"  IK 成功")
    print(f"  目标关节角 (deg):")
    print(f"    {_format_joints_deg(q_target)}")

    # ── FK 验证 ──
    fk_result = arm.compute_fk(q_target)
    if fk_result is not None:
        pos_fk, eul_fk = fk_result
        err = float(np.linalg.norm(np.array(pos_fk) - target_pos)) * 1000.0
        print(f"  FK 位置误差: {err:.3f} mm")

    # ── 确认 ──
    print()
    if not args.no_confirm:
        resp = input(f"安全确认 — 将沿 base {args.axis.upper()}{sign}{args.dist:.1f}cm 移动 (yes/No): ").strip().lower()
        if resp != "yes":
            print("已取消")
            arm.disconnect()
            sys.exit(0)

    # ── 移动 ──
    print("\n[4/4] 移动中...")
    ok = arm.move_to_joints(q_target, speed=args.speed, accel=0.5, block=True)
    if not ok:
        print("ERROR: 移动失败")
        arm.disconnect()
        sys.exit(1)

    arrived, err_deg = arm.verify_arrival(q_target, tolerance_deg=2.0, timeout_s=10.0)
    if arrived:
        print(f"  ✔ 到位 (误差 {err_deg:.3f}°)")
    else:
        print(f"  ⚠ 到位未完全收敛 (误差 {err_deg:.3f}°)")

    # ── 实时监控 ──
    print(f"\n[实时法兰位姿] Ctrl+C 退出\n")
    print(f"{'t(s)':>6}  {'pos (base)':>40}  {'offset vs start':>30}")
    print("-" * 78)

    t0 = time.time()
    last_print = 0.0
    try:
        while True:
            now = time.time()
            if now - last_print < 0.5:
                time.sleep(0.05)
                continue
            last_print = now

            pose = arm.get_pose()
            if pose is None:
                print(f"{now-t0:6.1f}  {'(读取失败)':>40}")
                continue
            pos_now, _ = pose
            offset_now = np.array(pos_now) - np.array(pos_cur)
            offset_str = f"Δ=({offset_now[0]:.4f}, {offset_now[1]:.4f}, {offset_now[2]:.4f})"
            print(f"{now-t0:6.1f}  {_format_pos(pos_now):>40}  {offset_str:>30}")
    except KeyboardInterrupt:
        print("\n监控结束")

    arm.disconnect()


if __name__ == "__main__":
    main()