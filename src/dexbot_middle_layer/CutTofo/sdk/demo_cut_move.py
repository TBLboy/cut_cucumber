#!/usr/bin/env python3
"""
方案B：使用 IK + 关节空间运动保持姿态。

流程：
1) 读取当前位姿
2) 在基坐标系下按 (dx, dy, dz) 生成目标位姿（姿态保持不变）
3) 逆解得到关节角
4) 用关节空间运动执行（避免直接笛卡尔控制带来的姿态漂移）
5) 每步主运动后按目标 Z 做小幅闭环修正（默认开启，抑制链式增量误差）

示例：
  python3 demo_cut_move.py --ip 192.168.10.21 --arm right --dz -0.01 --cut-steps 4 --y-offset 0.03 --num-cycles 4
"""

import sys
import os
from pathlib import Path


def _setup_path():
    candidates = []
    env_override = os.environ.get("LBOT_PYTHON_API_DIR", "").strip()
    if env_override:
        candidates.append(Path(env_override))
    here = Path(__file__).resolve()
    src_root = here.parents[2]
    candidates.append(
        src_root
        / "dexbot_bottom_layer"
        / "dexbot_bottom_layer"
        / "lbot_catch"
        / "arm_api"
        / "Python"
    )
    for c in candidates:
        if c.is_dir():
            p = str(c)
            if p not in sys.path:
                sys.path.insert(0, p)
            return
    raise RuntimeError("未找到 lbot Python API 路径")


_setup_path()
import math
from lbot.lbot_robot import LbotArm, LbotEuler, LbotPosition, LbotRobot

# 默认强制走 lbot 后端，避免误走 xcore
os.environ.setdefault("DEXBOT_ARM_BACKEND", "lbot")

# -------------------- 参数区（按需修改） --------------------
ROBOT_IP = "192.168.10.21"
ARM_SIDE = "right"  # "right" / "left"
STEP_DX = 0.0
STEP_DY = 0.0
STEP_DZ = -0.01
CUT_STEPS = 3
Y_OFFSET = 0.03
NUM_CYCLES = 4
MOVE_SPEED = 0.3
MOVE_ACCEL = 0.1

# 每步 Z 闭环（默认开启）
USE_Z_CLOSE = True
Z_CLOSE_TOL = 0.0003
Z_CLOSE_MAX_STEP = 0.0015
Z_CLOSE_MAX_ITERS = 8

# 循环补偿：从第2轮开始，每轮在“总下切距离”上额外增加 compensation 值
# 例如 STEP_DZ=-0.01, CUT_STEPS=3, CYCLE_Z_COMP_PER_LOOP=0.003：
# 第1轮总下切 30mm，第2轮 33mm，第3轮 36mm ...，再均分到每一步。
CYCLE_Z_COMP_PER_LOOP = 0.003  # (m/cycle)
# ----------------------------------------------------------


def rpy_to_rot(r, p, y):
    cr, sr = math.cos(r), math.sin(r)
    cp, sp = math.cos(p), math.sin(p)
    cy, sy = math.cos(y), math.sin(y)
    return [
        [cy * cp, cy * sp * sr - sy * cr, cy * sp * cr + sy * sr],
        [sy * cp, sy * sp * sr + cy * cr, sy * sp * cr - cy * sr],
        [-sp, cp * sr, cp * cr],
    ]


def compute_ik_and_move(robot, arm, target_pos, target_eul, speed, accel, label):
    """通过IK求解转换为关节空间运动，保持姿态"""
    current_joints = robot.get_joint_positions(arm)
    if not current_joints:
        print(f"[{label}] ERROR: get_joint_positions failed")
        return False

    ik_joints = robot.compute_inverse_kinematics(
        arm, target_pos, target_eul, initial_joints=current_joints
    )
    if not ik_joints:
        print(f"[{label}] ERROR: IK求解失败")
        return False

    print(
        f"[{label}] IK求解成功，关节角: {[f'{j * 180 / math.pi:.2f}' for j in ik_joints]}"
    )

    ok = robot.move_to_joint_target(
        arm, ik_joints, speed=speed, accel=accel, block=True
    )
    if not ok:
        print(f"[{label}] ERROR: move_to_joint_target failed: {robot.get_last_error()}")
        return False
    return True


def close_loop_z_to_target(
    robot,
    arm,
    target_z,
    target_eul,
    speed,
    accel,
    label,
    tol,
    max_step,
    max_iters,
):
    """主运动结束后：仅沿基座 Z 向目标 Z 收敛，姿态保持 target_eul。"""
    for k in range(max_iters):
        pose = robot.get_cartesian_pose(arm)
        if not pose:
            print(f"[{label} Z闭环] ERROR: get_cartesian_pose failed")
            return False
        pos, _eul = pose
        err = target_z - pos.z
        if abs(err) <= tol:
            if k > 0:
                print(
                    f"[{label} Z闭环] 收敛 k={k} |Z误差|={abs(err) * 1000:.3f}mm (tol={tol * 1000:.3f}mm)"
                )
            return True
        step = max(-max_step, min(max_step, err))
        next_z = pos.z + step
        tpos = LbotPosition(pos.x, pos.y, next_z)
        sub = f"{label}Z{k + 1}"
        print(
            f"[{label} Z闭环] k={k + 1}/{max_iters} err={err * 1000:.3f}mm "
            f"step={step * 1000:.3f}mm -> z={next_z:.6f}"
        )
        if not compute_ik_and_move(robot, arm, tpos, target_eul, speed, accel, sub):
            return False

    pose = robot.get_cartesian_pose(arm)
    if not pose:
        print(f"[{label} Z闭环] ERROR: get_cartesian_pose failed (收尾)")
        return False
    pos, _eul = pose
    err = target_z - pos.z
    if abs(err) > tol:
        print(
            f"[{label} Z闭环] ERROR: 未收敛 |Z误差|={abs(err) * 1000:.3f}mm "
            f"(tol={tol * 1000:.3f}mm)，已迭代 {max_iters} 次"
        )
        return False
    return True


def move_segment_via_ik(
    robot,
    arm,
    dx,
    dy,
    dz,
    speed,
    accel,
    label,
    *,
    use_z_close=True,
    z_close_tol=0.0003,
    z_close_max_step=0.0015,
    z_close_max_iters=8,
):
    """通过IK转换为关节空间运动（保持当前姿态）；可选每步后 Z 闭环修正。"""
    pose = robot.get_cartesian_pose(arm)
    if not pose:
        print(f"[{label}] ERROR: get_cartesian_pose failed")
        return False
    pos, eul = pose

    target = LbotPosition(pos.x + dx, pos.y + dy, pos.z + dz)
    target_eul = LbotEuler(eul.x, eul.y, eul.z)

    print(
        f"[{label}] -> ({target.x:.4f}, {target.y:.4f}, {target.z:.4f}) | eul=({eul.x:.4f}, {eul.y:.4f}, {eul.z:.4f})"
    )

    if not compute_ik_and_move(robot, arm, target, target_eul, speed, accel, label):
        return False
    if use_z_close:
        return close_loop_z_to_target(
            robot,
            arm,
            target.z,
            target_eul,
            speed,
            accel,
            label,
            z_close_tol,
            z_close_max_step,
            z_close_max_iters,
        )
    return True


def enforce_cycle_cut_depth(
    robot,
    arm,
    start_z,
    dz_per_step,
    cut_steps,
    speed,
    accel,
    *,
    z_close_tol,
    z_close_max_step,
    z_close_max_iters,
):
    """在本轮下切结束后，校验总下切深度，不足时补偿到目标绝对深度。"""
    desired = abs(dz_per_step) * cut_steps
    if desired <= 0.0:
        return True

    pose = robot.get_cartesian_pose(arm)
    if not pose:
        print("[下切总深度] ERROR: get_cartesian_pose failed")
        return False
    pos, eul = pose

    actual = abs(pos.z - start_z)
    deficit = desired - actual
    print(
        f"[下切总深度] 目标={desired * 1000:.3f}mm 实际={actual * 1000:.3f}mm "
        f"差值={deficit * 1000:.3f}mm"
    )
    if deficit <= z_close_tol:
        print(
            f"[下切总深度] 已满足（容差 {z_close_tol * 1000:.3f}mm），无需补偿"
        )
        return True

    direction = 1.0 if dz_per_step >= 0.0 else -1.0
    target_z = start_z + direction * desired
    target_eul = LbotEuler(eul.x, eul.y, eul.z)
    print(
        f"[下切总深度] 不足，补偿到绝对目标 z={target_z:.6f} "
        f"(补偿 {deficit * 1000:.3f}mm)"
    )
    return close_loop_z_to_target(
        robot,
        arm,
        target_z,
        target_eul,
        speed,
        accel,
        "下切总深度补偿",
        z_close_tol,
        z_close_max_step,
        z_close_max_iters,
    )


def main():
    if CUT_STEPS < 1 or NUM_CYCLES < 1:
        print("[ERROR] cut-steps 和 num-cycles 必须 >= 1")
        raise SystemExit(2)
    if Z_CLOSE_TOL <= 0 or Z_CLOSE_MAX_STEP <= 0 or Z_CLOSE_MAX_ITERS < 1:
        print("[ERROR] z-close-tol / z-close-max-step 须 > 0，z-close-max-iters 须 >= 1")
        raise SystemExit(2)
    if CYCLE_Z_COMP_PER_LOOP < 0:
        print("[ERROR] CYCLE_Z_COMP_PER_LOOP 必须 >= 0")
        raise SystemExit(2)

    arm = LbotArm.RIGHT_ARM if ARM_SIDE == "right" else LbotArm.LEFT_ARM

    robot = LbotRobot(ROBOT_IP)
    if not robot.connect():
        print(f"[ERROR] connect failed: {robot.get_last_error()}")
        raise SystemExit(1)

    try:
        pose = robot.get_cartesian_pose(arm)
        if not pose:
            print("[ERROR] get_cartesian_pose failed")
            raise SystemExit(1)
        pos0, eul0 = pose
        print(
            f"[起点] pos=({pos0.x:.4f}, {pos0.y:.4f}, {pos0.z:.4f}) eul=({eul0.x:.4f}, {eul0.y:.4f}, {eul0.z:.4f})"
        )
        if USE_Z_CLOSE:
            print(
                f"[Z闭环] 开启 tol={Z_CLOSE_TOL * 1000:.3f}mm "
                f"max_step={Z_CLOSE_MAX_STEP * 1000:.3f}mm max_iters={Z_CLOSE_MAX_ITERS}"
            )
        else:
            print("[Z闭环] 关闭 (USE_Z_CLOSE=False)")

        for cycle in range(NUM_CYCLES):
            print(f"\n===== 循环 {cycle + 1}/{NUM_CYCLES} =====")
            cycle_comp = CYCLE_Z_COMP_PER_LOOP * cycle
            dz_sign = -1.0 if STEP_DZ < 0 else 1.0
            base_total_depth = abs(STEP_DZ) * CUT_STEPS
            cycle_total_depth = base_total_depth + cycle_comp
            cycle_step_dz = dz_sign * (cycle_total_depth / CUT_STEPS)
            print(
                f"[循环{cycle + 1}] Z总补偿={cycle_comp * 1000:.3f}mm, "
                f"本轮总下切={cycle_total_depth * 1000:.3f}mm, "
                f"本轮Z单步位移={cycle_step_dz * 1000:.3f}mm"
            )
            cycle_start_pose = robot.get_cartesian_pose(arm)
            if not cycle_start_pose:
                print("[ERROR] 本轮开始前 get_cartesian_pose failed")
                raise SystemExit(1)
            cycle_start_pos, _cycle_start_eul = cycle_start_pose
            cycle_start_z = cycle_start_pos.z
            cycle_down_target_z = cycle_start_z + cycle_step_dz * CUT_STEPS
            if cycle_step_dz < 0:
                print(
                    f"[循环{cycle + 1}] 计划下切目标Z={cycle_down_target_z:.6f} "
                    f"(起点Z={cycle_start_z:.6f}, 总下切={abs(cycle_step_dz * CUT_STEPS) * 1000:.3f}mm)"
                )

            for i in range(CUT_STEPS):
                if not move_segment_via_ik(
                    robot,
                    arm,
                    STEP_DX,
                    STEP_DY,
                    cycle_step_dz,
                    MOVE_SPEED,
                    MOVE_ACCEL,
                    f"下行{i + 1}",
                    use_z_close=USE_Z_CLOSE,
                    z_close_tol=Z_CLOSE_TOL,
                    z_close_max_step=Z_CLOSE_MAX_STEP,
                    z_close_max_iters=Z_CLOSE_MAX_ITERS,
                ):
                    raise SystemExit(1)

            if not enforce_cycle_cut_depth(
                robot,
                arm,
                cycle_start_z,
                cycle_step_dz,
                CUT_STEPS,
                MOVE_SPEED,
                MOVE_ACCEL,
                z_close_tol=Z_CLOSE_TOL,
                z_close_max_step=Z_CLOSE_MAX_STEP,
                z_close_max_iters=Z_CLOSE_MAX_ITERS,
            ):
                raise SystemExit(1)

            ready_return_pose = robot.get_cartesian_pose(arm)
            if not ready_return_pose:
                print("[ERROR] 回退前 get_cartesian_pose failed")
                raise SystemExit(1)
            ready_return_pos, _ready_return_eul = ready_return_pose
            if cycle_step_dz < 0:
                print(
                    f"[循环{cycle + 1}] 下切完成准备回退，当前Z={ready_return_pos.z:.6f}"
                )

            for i in range(CUT_STEPS):
                if not move_segment_via_ik(
                    robot,
                    arm,
                    -STEP_DX,
                    -STEP_DY,
                    -cycle_step_dz,
                    MOVE_SPEED,
                    MOVE_ACCEL,
                    f"上行{i + 1}",
                    use_z_close=USE_Z_CLOSE,
                    z_close_tol=Z_CLOSE_TOL,
                    z_close_max_step=Z_CLOSE_MAX_STEP,
                    z_close_max_iters=Z_CLOSE_MAX_ITERS,
                ):
                    raise SystemExit(1)

            if cycle < NUM_CYCLES - 1:
                if not move_segment_via_ik(
                    robot,
                    arm,
                    0.0,
                    Y_OFFSET,
                    0.0,
                    MOVE_SPEED,
                    MOVE_ACCEL,
                    "平移",
                    use_z_close=USE_Z_CLOSE,
                    z_close_tol=Z_CLOSE_TOL,
                    z_close_max_step=Z_CLOSE_MAX_STEP,
                    z_close_max_iters=Z_CLOSE_MAX_ITERS,
                ):
                    raise SystemExit(1)

        print("\n[完成] 全部循环结束")

    finally:
        robot.disconnect()


if __name__ == "__main__":
    main()