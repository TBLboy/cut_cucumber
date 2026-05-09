#!/usr/bin/env python3
"""M5.1 v2 — Lbot Euler 约定验证 (主动构造旋转 IK → FK 对比)

真正的测试方法:
1. 从当前关节获取位姿
2. 改变位置，用 特定约定 构造旋转矩阵 → 转成 euler → 传给 Lbot IK
3. FK 回读 Lbot 原生 euler
4. 用 相同约定 把 FK 的 euler 转成旋转矩阵 → 与目标旋转矩阵比较
5. 误差最小的约定 = Lbot 实际使用的 euler 约定

安全: 只调用 IK/FK 计算，不发送运动指令。
"""

from __future__ import annotations

import argparse
import sys

import numpy as np
from scipy.spatial.transform import Rotation

from cuttofo_lbot.lbot_arm_adapter import LbotArmAdapter


def test_one(arm, q_seed, pos_target, eul_target, conv_name, conv):
    """用 conv 约定把 eul 送给 IK, FK 回读后对比旋转矩阵"""
    q = arm.solve_ik(pos_target, eul_target, seed_joints=q_seed, num_retries=10)
    if q is None:
        print(f"    {conv_name:<10} IK 失败")
        return None

    r = arm.compute_fk(q)
    if r is None:
        print(f"    {conv_name:<10} FK 失败")
        return None
    pos_fk, eul_fk = r
    pos_fk = np.array(pos_fk, dtype=float)
    eul_fk = np.array(eul_fk, dtype=float)

    pos_err = float(np.linalg.norm(pos_fk - np.array(pos_target, dtype=float)))

    # 用相同约定把 fk 的 euler 转成旋转矩阵
    R_fk = Rotation.from_euler(conv, eul_fk).as_matrix()

    # 目标旋转矩阵 (也用相同约定)
    R_target = Rotation.from_euler(conv, eul_target).as_matrix()

    rot_err = float(np.linalg.norm(R_fk - R_target, ord="fro"))
    deg_per_axis = float(
        np.linalg.norm(Rotation.from_matrix(R_fk.T @ R_target).as_rotvec())
    )

    print(
        f"    {conv_name:<10} "
        f"pos_err={pos_err:.2e}  rot_err={rot_err:.4f}  "
        f"~{np.rad2deg(deg_per_axis):.2f}°"
    )

    return {
        "convention": conv_name,
        "conv": conv,
        "pos_err": pos_err,
        "rot_err": rot_err,
        "deg_per_axis": deg_per_axis,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default="192.168.10.21")
    parser.add_argument("--arm", default="right")
    parser.add_argument("--delta", type=float, nargs=3, default=[0.0, 0.0, -0.05],
                        help="位置偏移 x y z (m), 默认 Z-5cm")
    parser.add_argument("--rpy", type=float, nargs=3, default=[15.0, 0.0, 0.0],
                        help="euler 角增量 rx ry rz (deg), 按内旋 xyz 施加, 默认绕X转15°")
    args = parser.parse_args()

    print("=" * 60)
    print("M5.1 v2 — Lbot Euler 约定验证")
    print("=" * 60)
    print(f"目标位置偏移: {args.delta} m")
    print(f"euler 增量 (deg, 按 xyz 内旋): {args.rpy}")
    print()

    # 所有要测试的约定
    conventions = [
        ("xyz" ,  "xyz",   "内旋 XYZ (scipy 默认)"),
        ("ZYX" ,  "ZYX",   "外旋 ZYX"),
        ("zyx" ,  "zyx",   "内旋 ZYX"),
        ("XYZ" ,  "XYZ",   "外旋 XYZ"),
        ("xzy" ,  "xzy",   "内旋 XZY"),
        ("XZY" ,  "XZY",   "外旋 XZY"),
        ("yxz" ,  "yxz",   "内旋 YXZ"),
        ("YXZ" ,  "YXZ",   "外旋 YXZ"),
    ]

    # Step 1: 连接
    print("[Step 1/4] 连接 Lbot...")
    arm = LbotArmAdapter(host=args.host, arm=args.arm)
    if not arm.connect():
        print("ERROR: 连接失败")
        sys.exit(1)

    # Step 2: 获取当前状态
    print("[Step 2/4] 获取当前状态...")
    q_cur = arm.get_joints()
    pose = arm.get_pose()
    if q_cur is None or pose is None:
        print("ERROR: 无法获取状态")
        arm.disconnect()
        sys.exit(1)

    pos_cur, eul_cur = pose
    print(f"  关节角 (deg): {np.rad2deg(q_cur).round(3)}")
    print(f"  当前位置: ({pos_cur[0]:.4f}, {pos_cur[1]:.4f}, {pos_cur[2]:.4f})")
    print(f"  当前 euler (Lbot原生): ({np.rad2deg(eul_cur[0]):.2f}, {np.rad2deg(eul_cur[1]):.2f}, {np.rad2deg(eul_cur[2]):.2f}) deg")
    print()

    # Step 3: 为每种约定，把 "相同 euler 增量" 按该约定解释后传给 IK
    print("[Step 3/4] 测试 — 用每种约定解释 (rx,ry,rz) 增量...")
    print()

    results = []

    for name, conv, desc in conventions:
        print(f"  [{name}] {desc}:")

        # 1. 用该约定把当前 euler 转成旋转矩阵
        R0 = Rotation.from_euler(conv, eul_cur).as_matrix()

        # 2. 施加旋转增量 (目前增量是 0, 这里变成一个 delta rotation)
        R_delta = Rotation.from_euler("xyz", np.deg2rad(args.rpy)).as_matrix()

        # 3. 目标旋转矩阵: 先应用 R0 再应用增量
        if np.all(np.abs(args.rpy) < 1e-9):
            # 没有增量, 直接用原旋转矩阵
            R_target = R0
        else:
            R_target = R_delta @ R0

        # 4. 用该约定把目标旋转矩阵转成 euler
        eul_target = Rotation.from_matrix(R_target).as_euler(conv)

        # 5. 位置偏移
        pos_target = np.array(pos_cur, dtype=float) + np.array(args.delta, dtype=float)

        # 6. IK → FK
        r = test_one(arm, q_cur, pos_target, eul_target, name, conv)
        if r is not None:
            results.append(r)

    # Step 4: 分析
    print()
    print("[Step 4/4] 结论:")

    if not results:
        print("  ❌ 所有约定都 IK 失败")
    else:
        # 关键: 找所有结果中 FK euler 和 IK 输入 euler 的误差
        # 但这里有个问题 - 每个约定都用了不同的 eul_target 作为输入
        # 正确的比较方式是对比旋转矩阵
        # 但 rot_err 已经在 test_one 中计算了

        best = min(results, key=lambda r: r["rot_err"])
        print(f"  🏆 最匹配: {best['convention']}  (rot_err={best['rot_err']:.4f}, ~{np.rad2deg(best['deg_per_axis']):.2f}°)")

        if best["rot_err"] < 0.01:
            print(f"  ✅ 建议使用: rotation_to_euler(R, '{best['conv']}')")
        else:
            print("  ⚠️ 最佳匹配误差仍较大, 可能:")
            print("     - Lbot euler 约定不是这 8 种之一")
            print("     - 或者 FK/IK 有数值误差")
            print("     - 或者 b-a 旋转(内旋/外旋)不对")

        print(f"\n  排名 (按 rot_err):")
        for r in sorted(results, key=lambda r: r["rot_err"]):
            marker = "←" if r["convention"] == best["convention"] else " "
            print(f"    {marker} {r['convention']:<8} rot_err={r['rot_err']:.6f}")

    arm.disconnect()
    print("\n测试结束（机械臂未移动）")


if __name__ == "__main__":
    main()