#!/usr/bin/env python3
"""
IK + 关节PTP版切割往复 demo（不做关节角回放控制）。

说明：
1) 每一步先读取当前笛卡尔位姿
2) 按给定位移 (dx, dy, dz) 生成目标位姿（可选按工具坐标系解释）
3) 通过 IK 求解目标关节角
4) 使用 move_to_joint_target 执行关节 PTP 运动
"""

import os
import sys
import math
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
from lbot.lbot_robot import LbotArm, LbotEuler, LbotPosition, LbotRobot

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

# False: 按基坐标位移；True: 按当前工具姿态方向位移
MOVE_IN_TOOL_FRAME = True

# IK 选解偏好：尽量少动 5/7 轴，优先让 2/4/6 多参与
PREFER_LOCK_JOINTS = True
LOCK_JOINT_IDS = (5, 7)  # 1-based，“锁住”关节的索引
PREFER_MOVE_JOINT_IDS = (2, 4, 6)  # 1-based，“偏好”关节的索引
IK_SEED_DELTA_DEG = 6.0  #IK求解种子角度偏移量
IK_SEED_PASSES = 2  #IK求解种子角度偏移量
LOCK_JOINT_WEIGHT = 8.0  #“锁住”关节的权重，越大更不希望动，以下同理
NON_PREFER_JOINT_WEIGHT = 2.0  #“不偏好”关节的权重
PREFER_JOINT_WEIGHT = 1.0  #“偏好”关节的权重

# 回程直线路径回放：按下移的实际笛卡尔点逆序插值
RETURN_LINEAR_REPLAY = True
RETURN_INTERP_SEGMENTS = 5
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


def get_cartesian_snapshot(robot, arm, label):
    pose = robot.get_cartesian_pose(arm)
    if not pose:
        print(f"[{label}] ERROR: get_cartesian_pose failed")
        return None
    pos, eul = pose
    return (
        LbotPosition(pos.x, pos.y, pos.z),
        LbotEuler(eul.x, eul.y, eul.z),
    )


def build_ik_seed_candidates(current_joints):
    seeds = [list(current_joints)]
    if not PREFER_LOCK_JOINTS:
        return seeds

    delta = math.radians(IK_SEED_DELTA_DEG)
    prefer_idxs = [i - 1 for i in PREFER_MOVE_JOINT_IDS]
    patterns = []
    for idx in prefer_idxs:
        patterns.append([(idx, delta)])
        patterns.append([(idx, -delta)])
    if IK_SEED_PASSES >= 2:
        patterns.extend(
            [
                [(prefer_idxs[0], delta), (prefer_idxs[1], -delta)],
                [(prefer_idxs[0], -delta), (prefer_idxs[1], delta)],
                [(prefer_idxs[1], delta), (prefer_idxs[2], -delta)],
                [(prefer_idxs[1], -delta), (prefer_idxs[2], delta)],
                [(prefer_idxs[0], delta), (prefer_idxs[2], delta)],
                [(prefer_idxs[0], -delta), (prefer_idxs[2], -delta)],
            ]
        )

    for pattern in patterns:
        seed = list(current_joints)
        for idx, d in pattern:
            seed[idx] += d
        seeds.append(seed)
    return seeds


def score_ik_solution(current_joints, candidate_joints):
    score = 0.0
    lock_idxs = {i - 1 for i in LOCK_JOINT_IDS}
    prefer_idxs = {i - 1 for i in PREFER_MOVE_JOINT_IDS}
    for idx, (cur, cand) in enumerate(zip(current_joints, candidate_joints)):
        delta = abs(cand - cur)
        if idx in lock_idxs:
            weight = LOCK_JOINT_WEIGHT
        elif idx in prefer_idxs:
            weight = PREFER_JOINT_WEIGHT
        else:
            weight = NON_PREFER_JOINT_WEIGHT
        score += weight * delta
    return score


def solve_preferred_ik(robot, arm, target_pos, target_eul, current_joints, label):
    best = None
    best_score = None
    for seed_idx, seed in enumerate(build_ik_seed_candidates(current_joints), start=1):
        candidate = robot.compute_inverse_kinematics(
            arm, target_pos, target_eul, initial_joints=seed
        )
        if not candidate:
            continue
        score = score_ik_solution(current_joints, candidate)
        if best is None or score < best_score:
            best = candidate
            best_score = score
            print(f"[{label}] IK候选{seed_idx} score={score:.6f}")
    return best


def compute_ik_and_move(robot, arm, target_pos, target_eul, speed, accel, label):
    current_joints = robot.get_joint_positions(arm)
    if not current_joints:
        print(f"[{label}] ERROR: get_joint_positions failed")
        return False

    if PREFER_LOCK_JOINTS:
        ik_joints = solve_preferred_ik(
            robot, arm, target_pos, target_eul, current_joints, label
        )
    else:
        ik_joints = robot.compute_inverse_kinematics(
            arm, target_pos, target_eul, initial_joints=current_joints
        )
    if not ik_joints:
        print(f"[{label}] ERROR: IK求解失败")
        return False

    print(f"[{label}] IK成功，关节角: {[f'{j * 180 / math.pi:.2f}' for j in ik_joints]}")
    ok = robot.move_to_joint_target(arm, ik_joints, speed=speed, accel=accel, block=True)
    if not ok:
        print(f"[{label}] ERROR: move_to_joint_target failed: {robot.get_last_error()}")
        return False
    return True


def move_segment_via_ik(robot, arm, dx, dy, dz, speed, accel, label):
    snapshot = get_cartesian_snapshot(robot, arm, label)
    if not snapshot:
        return False
    pos, eul = snapshot

    if MOVE_IN_TOOL_FRAME:
        rot = rpy_to_rot(eul.x, eul.y, eul.z)
        base_dx = rot[0][0] * dx + rot[0][1] * dy + rot[0][2] * dz
        base_dy = rot[1][0] * dx + rot[1][1] * dy + rot[1][2] * dz
        base_dz = rot[2][0] * dx + rot[2][1] * dy + rot[2][2] * dz
    else:
        base_dx, base_dy, base_dz = dx, dy, dz

    target = LbotPosition(pos.x + base_dx, pos.y + base_dy, pos.z + base_dz)
    target_eul = LbotEuler(eul.x, eul.y, eul.z)
    print(
        f"[{label}] d_base=({base_dx:.4f}, {base_dy:.4f}, {base_dz:.4f}) -> "
        f"({target.x:.4f}, {target.y:.4f}, {target.z:.4f})"
    )
    return compute_ik_and_move(robot, arm, target, target_eul, speed, accel, label)


def move_to_pose_via_ik(robot, arm, target_pos, target_eul, speed, accel, label):
    print(
        f"[{label}] -> ({target_pos.x:.4f}, {target_pos.y:.4f}, {target_pos.z:.4f})"
    )
    return compute_ik_and_move(robot, arm, target_pos, target_eul, speed, accel, label)


def replay_return_path_linear(robot, arm, path_points, speed, accel):
    if len(path_points) < 2:
        return True

    reverse_points = list(reversed(path_points))
    for seg_idx in range(len(reverse_points) - 1):
        start_pos, start_eul = reverse_points[seg_idx]
        end_pos, end_eul = reverse_points[seg_idx + 1]
        for interp_idx in range(1, RETURN_INTERP_SEGMENTS + 1):
            t = interp_idx / RETURN_INTERP_SEGMENTS
            target_pos = LbotPosition(
                start_pos.x + (end_pos.x - start_pos.x) * t,
                start_pos.y + (end_pos.y - start_pos.y) * t,
                start_pos.z + (end_pos.z - start_pos.z) * t,
            )
            target_eul = LbotEuler(
                start_eul.x + (end_eul.x - start_eul.x) * t,
                start_eul.y + (end_eul.y - start_eul.y) * t,
                start_eul.z + (end_eul.z - start_eul.z) * t,
            )
            if not move_to_pose_via_ik(
                robot,
                arm,
                target_pos,
                target_eul,
                speed,
                accel,
                f"上行回放{seg_idx + 1}-{interp_idx}",
            ):
                return False
    return True


def main():
    if CUT_STEPS < 1 or NUM_CYCLES < 1:
        print("[ERROR] CUT_STEPS / NUM_CYCLES 必须 >= 1")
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
            f"[起点] pos=({pos0.x:.4f}, {pos0.y:.4f}, {pos0.z:.4f}) "
            f"eul=({eul0.x:.4f}, {eul0.y:.4f}, {eul0.z:.4f})"
        )

        for cycle in range(NUM_CYCLES):
            print(f"\n===== 循环 {cycle + 1}/{NUM_CYCLES} =====")
            cycle_path_points = []
            start_snapshot = get_cartesian_snapshot(robot, arm, "循环起点")
            if not start_snapshot:
                raise SystemExit(1)
            cycle_path_points.append(start_snapshot)
            for i in range(CUT_STEPS):
                if not move_segment_via_ik(
                    robot, arm, STEP_DX, STEP_DY, STEP_DZ, MOVE_SPEED, MOVE_ACCEL, f"下行{i + 1}"
                ):
                    raise SystemExit(1)
                step_snapshot = get_cartesian_snapshot(robot, arm, f"下行{i + 1}结束")
                if not step_snapshot:
                    raise SystemExit(1)
                cycle_path_points.append(step_snapshot)

            if RETURN_LINEAR_REPLAY:
                print(
                    f"[循环 {cycle + 1}] 上行采用直线路径逆序回放，"
                    f"段数={len(cycle_path_points) - 1}，每段插值={RETURN_INTERP_SEGMENTS}"
                )
                if not replay_return_path_linear(
                    robot, arm, cycle_path_points, MOVE_SPEED, MOVE_ACCEL
                ):
                    raise SystemExit(1)
            else:
                for i in range(CUT_STEPS):
                    if not move_segment_via_ik(
                        robot,
                        arm,
                        -STEP_DX,
                        -STEP_DY,
                        -STEP_DZ,
                        MOVE_SPEED,
                        MOVE_ACCEL,
                        f"上行{i + 1}",
                    ):
                        raise SystemExit(1)

            if cycle < NUM_CYCLES - 1:
                if not move_segment_via_ik(
                    robot, arm, 0.0, Y_OFFSET, 0.0, MOVE_SPEED, MOVE_ACCEL, "平移"
                ):
                    raise SystemExit(1)

        print("\n[完成] 全部循环结束")
    finally:
        robot.disconnect()


if __name__ == "__main__":
    main()
