#!/usr/bin/env python3
"""Phase 2 控制逻辑测试 — 跳过手眼标定直接测 IK/FK/驱动

测试 Lbot 的刀姿态约束控制：线面角 + 刀脊朝前 + 边对齐，
验证 IK 求解 → FK 验证 → 驱动到位 的完整链路。

两种模式:
  attitude  保持当前位置，仅改变法兰姿态
  full      指定 base 坐标系下的 xyz + 姿态约束

运行时持续输出法兰 TCP 实时位姿，Ctrl+C 退出。

export DEXBOT_ARM_BACKEND=lbot

用法:
  python3 test_pose_constraint.py --mode attitude --plane-angle 40
  python3 test_pose_constraint.py --mode full --pos 0.3,-0.1,0.2 --plane-angle 40
  python3 test_pose_constraint.py --mode full --delta 0,0,-0.05 --plane-angle 40 --return
  python3 test_pose_constraint.py --mode full --pos 0.3,0,0.2 --plane-angle 40 --edge-dir 0.707,0.707,0
"""

from __future__ import annotations

import argparse
import sys
import time

import numpy as np
from scipy.spatial.transform import Rotation

from cuttofo_lbot.lbot_arm_adapter import LbotArmAdapter
from cuttofo_lbot.tofu_geometry import (
    build_target_rotation_from_constraints,
    build_rotation_with_edge_dir,
    rotation_to_euler,
)


def _format_pos(pos: tuple[float, ...]) -> str:
    return f"({pos[0]:.4f}, {pos[1]:.4f}, {pos[2]:.4f})"


def _format_eul_deg(eul: tuple[float, ...]) -> str:
    return f"({np.rad2deg(eul[0]):.2f}, {np.rad2deg(eul[1]):.2f}, {np.rad2deg(eul[2]):.2f})"


def _format_joints_deg(joints: np.ndarray) -> str:
    parts = [f"J{i+1}: {q:8.2f}" for i, q in enumerate(np.rad2deg(joints))]
    return "  ".join(parts)


def live_pose_monitor(arm: LbotArmAdapter):
    print("\n[实时法兰位姿] Ctrl+C 退出\n")
    header = f"{'t(s)':>6}  {'pos (base)':>40}  {'euler (deg)':>32}"
    sep = "-" * len(header)
    print(header)
    print(sep)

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
            pos, eul = pose
            print(f"{now-t0:6.1f}  {_format_pos(pos):>40}  {_format_eul_deg(eul):>32}")
    except KeyboardInterrupt:
        print("\n监控结束")


def main():
    parser = argparse.ArgumentParser(description="Phase 2 控制逻辑测试")
    parser.add_argument("--host", default="192.168.10.21")
    parser.add_argument("--arm", default="right")
    parser.add_argument("--mode", default="attitude", choices=["attitude", "full"])
    parser.add_argument("--pos", type=float, nargs=3, default=None,
                        help="目标位置 x y z (m), mode=full 时使用")
    parser.add_argument("--delta", type=float, nargs=3, default=None,
                        help="相对当前位置偏移 x y z (m)")
    parser.add_argument("--plane-angle", type=float, default=40.0,
                        help="刀面线面角 (deg), 默认 40")
    parser.add_argument("--edge-dir", type=float, nargs=3, default=None,
                        help="边对齐方向向量, 3分量 (e_x e_y e_z), Z强制为0")
    parser.add_argument("--return", action="store_true", dest="return_to_start",
                        help="测试完成后回到初始关节位置")
    parser.add_argument("--speed", type=float, default=0.3,
                        help="关节运动速度 (rad/s)")
    parser.add_argument("--no-confirm", action="store_true",
                        help="跳过安全确认直接移动")
    args = parser.parse_args()

    mode_label = {"attitude": "仅姿态约束（保持当前位置）", "full": "完整位姿约束"}
    print("=" * 72)
    print("Phase 2 控制逻辑测试")
    print("=" * 72)
    print(f"模式: {mode_label[args.mode]}")
    print(f"刀面线面角: {args.plane_angle}°")
    if args.edge_dir:
        print(f"边对齐方向: {args.edge_dir}")
    if args.pos:
        print(f"目标位置: {args.pos}")
    if args.delta:
        print(f"位置偏移: {args.delta}")
    print()

    # ── Step 1: 连接 ──
    print("[Step 1/6] 连接 Lbot 控制器...")
    arm = LbotArmAdapter(host=args.host, arm=args.arm)
    if not arm.connect():
        print("ERROR: 连接失败")
        sys.exit(1)
    print("  连接成功")

    # ── Step 2: 获取当前状态 ──
    print("[Step 2/6] 获取当前法兰位姿...")
    q_cur = arm.get_joints()
    pose = arm.get_pose()
    if q_cur is None or pose is None:
        print("ERROR: 无法获取状态")
        arm.disconnect()
        sys.exit(1)
    pos_cur, eul_cur = pose
    q_initial = q_cur.copy()
    pos_initial = pos_cur
    eul_initial = eul_cur

    print(f"  法兰位置 (base): {_format_pos(pos_cur)}")
    print(f"  法兰 euler (ZYX deg, rz/ry/rx): {_format_eul_deg(eul_cur)}")
    print(f"  关节角 (deg): {np.rad2deg(q_cur).round(2)}")

    # ── Step 3: 构造目标 ──
    print(f"\n[Step 3/6] 构造目标位姿...")
    if args.mode == "attitude":
        target_pos = np.array(pos_cur, dtype=float)
        if args.delta:
            target_pos += np.array(args.delta, dtype=float)
    else:
        if args.pos:
            target_pos = np.array(args.pos, dtype=float)
        elif args.delta:
            target_pos = np.array(pos_cur, dtype=float) + np.array(args.delta, dtype=float)
        else:
            print("ERROR: mode=full 需要 --pos 或 --delta")
            arm.disconnect()
            sys.exit(1)

    if args.edge_dir:
        target_R = build_rotation_with_edge_dir(args.plane_angle, np.array(args.edge_dir))
    else:
        target_R = build_target_rotation_from_constraints(args.plane_angle)
    target_eul = rotation_to_euler(target_R)

    print(f"  目标位置 (base): {_format_pos(target_pos)}")
    print(f"  目标 euler (ZYX, deg): ({np.rad2deg(target_eul[0]):.2f}, "
          f"{np.rad2deg(target_eul[1]):.2f}, {np.rad2deg(target_eul[2]):.2f})")
    print(f"  目标旋转矩阵:")
    for row in target_R:
        print(f"    [{row[0]:8.4f} {row[1]:8.4f} {row[2]:8.4f}]")

    # ── Step 4: IK ──
    print(f"\n[Step 4/6] IK 求解...")
    t0 = time.time()
    q_ik = arm.solve_ik(target_pos, target_eul, seed_joints=q_cur, num_retries=20)
    ik_dt = time.time() - t0
    if q_ik is None:
        print("ERROR: IK 求解失败，目标位姿不可达")
        arm.disconnect()
        sys.exit(1)
    print(f"  IK 成功 (耗时 {ik_dt:.2f}s)")
    print(f"  关节角 (deg):")
    print(f"    {_format_joints_deg(q_ik)}")

    # ── Step 5: FK 验证 ──
    print(f"\n[Step 5/6] FK 验证...")
    fk_result = arm.compute_fk(q_ik)
    if fk_result is None:
        print("  FK 失败")
    else:
        pos_fk, eul_fk = fk_result
        pos_err = float(np.linalg.norm(np.array(pos_fk) - target_pos)) * 1000.0
        R_fk = Rotation.from_euler("ZYX", eul_fk).as_matrix()
        rot_err = float(np.linalg.norm(R_fk - target_R, ord="fro"))
        print(f"  FK 位置: {_format_pos(pos_fk)}")
        print(f"  FK euler (deg): {_format_eul_deg(eul_fk)}")
        print(f"  位置误差: {pos_err:.4f} mm {'✓' if pos_err < 1.0 else '✗'}")
        print(f"  旋转误差: {rot_err:.6f} {'✓' if rot_err < 0.01 else '✗'}")

    # ── Step 6: 安全确认 + 移动 ──
    print()
    if not args.no_confirm:
        resp = input("安全确认 — 输入 yes 以移动机械臂 (yes/No): ").strip().lower()
        if resp != "yes":
            print("已取消")
            arm.disconnect()
            sys.exit(0)

    print("\n[Step 6/6] 移动机械臂到目标位姿...")
    ok = arm.move_to_joints(q_ik, speed=args.speed, accel=0.5, block=True)
    if not ok:
        print("ERROR: 移动指令发送失败")
        arm.disconnect()
        sys.exit(1)

    arrived, error_deg = arm.verify_arrival(q_ik, tolerance_deg=2.0, timeout_s=15.0)
    if arrived:
        print(f"  ✔ 到位验证通过 (误差 {error_deg:.3f}°)")
    else:
        print(f"  ⚠ 到位未完全收敛 (最大误差 {error_deg:.3f}°)")

    # ── 进入实时监控 ──
    live_pose_monitor(arm)

    # ── Ctrl+C 后的清理 ──
    if args.return_to_start:
        print("\n[归位] 回到初始关节位置...")
        arm.move_to_joints(q_initial, speed=args.speed, accel=0.5, block=True)
        arm.verify_arrival(q_initial, tolerance_deg=2.0, timeout_s=10.0)
        print("  已归位")

    arm.disconnect()


if __name__ == "__main__":
    main()