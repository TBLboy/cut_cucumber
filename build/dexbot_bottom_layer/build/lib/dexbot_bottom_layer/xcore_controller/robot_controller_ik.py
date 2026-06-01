"""robot_controller_ik.py - RobotController IK 与轨迹修正相关 mixin。"""

import logging
import time

import numpy as np

from ..lbot_catch.arm_api.Python.lbot.lbot_robot import LbotEuler, LbotPosition
from ..lbot_catch.config import JOINT_LIMITS_RAD
from ..lbot_catch.weighted_ik import WeightedIK

logger = logging.getLogger(__name__)


class RobotControllerIKMixin:
    def _ik_grid_search(
        self,
        ik_solver,
        target_pose,
        seed_joints,
        num_seeds=4,
        timeout=8.0,
        max_joint_change_deg=90.0,
    ):
        """网格搜索 IK：多随机 seed 尝试求解，返回最优解（优先选择关节距离近的）

        策略:
          1. 先用当前 seed 尝试 full solve（位置+姿态，放宽容差）
          2. 再用 num_seeds 个随机 seed 尝试 full solve
          3. 全部失败则用 solve_position_only（姿态自由）
          4. 总超时 timeout 秒
          5. 多个候选解时，优先选择关节距离最近的（避免臂型翻转）
          6. 拒绝任何单关节变化超过 max_joint_change_deg 的解

        返回:
            (joints, pos_err_mm, method) 或 (None, inf, None)
        """
        target = np.array(target_pose, dtype=float)
        best_q = None
        best_err = float("inf")
        best_jdist = float("inf")
        best_method = None
        t0 = time.time()
        fast_iter = self._ik_grid_fast_iter

        def _joint_dist(q):
            """当前 seed 到候选解的关节距离（弧度）"""
            return float(np.linalg.norm(np.array(q) - np.array(seed_joints)))

        def _max_single_joint_change(q):
            """最大单关节变化量（度）"""
            return float(
                np.max(np.abs(np.degrees(np.array(q) - np.array(seed_joints))))
            )

        # --- 阶段 1: 当前 seed full solve ---
        q = ik_solver.solve(
            target,
            seed_joints,
            max_iter=fast_iter,
            pos_tolerance=0.003,
            ori_tolerance=np.radians(5.0),
        )
        if q is not None:
            err = ik_solver.stats["position_error_mm"]
            jd = _joint_dist(q)
            if err < best_err or (err < 5.0 and jd < best_jdist):
                best_q, best_err, best_jdist = q, err, jd
                best_method = "full(current_seed)"
            if err < 3.0:
                return best_q, best_err, best_method  # 精度足够

        # --- 阶段 2: 随机 seed full solve ---
        rng = np.random.default_rng()
        candidates = []
        for i in range(num_seeds):
            if time.time() - t0 > timeout:
                print(f"  ⏱ 网格搜索超时 ({timeout}s)")
                break
            rand_seed = rng.uniform(
                [lo * 0.8 for lo, hi in JOINT_LIMITS_RAD],
                [hi * 0.8 for lo, hi in JOINT_LIMITS_RAD],
            )  # 在 80% 关节范围内采样
            q = ik_solver.solve(
                target,
                rand_seed,
                max_iter=fast_iter,
                pos_tolerance=0.003,
                ori_tolerance=np.radians(5.0),
            )
            if q is not None:
                err = ik_solver.stats["position_error_mm"]
                jd = _joint_dist(q)
                candidates.append((q, err, jd, f"full(seed#{i})"))

        # 从候选解中选最优：位置误差<5mm的按关节距离排序，否则按位置误差排序
        # 同时过滤掉单关节变化超过阈值的解（防止臂型翻转导致走飞）
        if best_q is not None:
            candidates.append((best_q, best_err, best_jdist, best_method))

        # 过滤: 拒绝单关节变化过大的解
        safe = [
            c
            for c in candidates
            if _max_single_joint_change(c[0]) <= max_joint_change_deg
        ]
        if not safe and candidates:
            # 所有解都超限，打印警告但不返回（继续到 position-only）
            worst = min(candidates, key=lambda c: _max_single_joint_change(c[0]))
            print(
                f"  ⚠ 所有IK解单关节变化>{max_joint_change_deg:.0f}°"
                f"（最小={_max_single_joint_change(worst[0]):.0f}°），拒绝"
            )
        elif safe:
            good = [c for c in safe if c[1] < 5.0]
            if good:
                # 位置精度都够，选关节距离最近的（避免臂型翻转）
                good.sort(key=lambda c: c[2])
                best_q, best_err, best_jdist, best_method = good[0]
                return best_q, best_err, best_method
            else:
                # 没有精度<5mm的，选位置误差最小的
                safe.sort(key=lambda c: c[1])
                best_q, best_err, best_jdist, best_method = safe[0]
                return best_q, best_err, best_method

        # --- 阶段 3: position-only fallback（姿态自由）---
        pos_candidates = []
        if time.time() - t0 < timeout:
            q = ik_solver.solve_position_only(
                target[:3], seed_joints, pos_tolerance=0.005
            )
            if q is not None:
                pos_candidates.append(
                    (
                        q,
                        ik_solver.stats["position_error_mm"],
                        "position_only(current_seed)",
                    )
                )

        # 随机 seed position-only
        for i in range(num_seeds):
            if time.time() - t0 > timeout:
                break
            rand_seed = rng.uniform(
                [lo * 0.8 for lo, hi in JOINT_LIMITS_RAD],
                [hi * 0.8 for lo, hi in JOINT_LIMITS_RAD],
            )  # 在 80% 关节范围内采样
            q = ik_solver.solve_position_only(
                target[:3], rand_seed, pos_tolerance=0.005
            )
            if q is not None:
                pos_candidates.append(
                    (
                        q,
                        ik_solver.stats["position_error_mm"],
                        f"position_only(seed#{i})",
                    )
                )

        # 过滤 position-only 候选解：同样拒绝单关节变化过大的
        pos_safe = [
            c
            for c in pos_candidates
            if _max_single_joint_change(c[0]) <= max_joint_change_deg
        ]
        if pos_safe:
            pos_safe.sort(key=lambda c: _max_single_joint_change(c[0]))
            return pos_safe[0]
        elif pos_candidates:
            best_pc = min(pos_candidates, key=lambda c: _max_single_joint_change(c[0]))
            chg = _max_single_joint_change(best_pc[0])
            print(
                f"  ⚠ position-only解单关节变化={chg:.0f}°>{max_joint_change_deg:.0f}°，拒绝"
            )

        return None, float("inf"), None

    def _spatial_nearest_search(
        self,
        ik_solver,
        target_xyz,
        seed_joints,
        rx=0.0,
        ry=0.0,
        rz=0.0,
        position_only=False,
        max_radius=0.05,
        num_shells=5,
        timeout=6.0,
    ):
        """目标点不可达时，在附近空间网格搜索最近可达点

        从目标点出发，按球壳层（半径递增）搜索偏移位置，
        找到离原始目标最近的可达点。

        返回:
            (joints, actual_xyz, offset_mm, method) 或 (None, None, inf, None)
        """
        target = np.array(target_xyz, dtype=float)
        t0 = time.time()
        best_q = None
        best_xyz = None
        best_dist = float("inf")
        best_method = None

        radii = np.linspace(max_radius / num_shells, max_radius, num_shells)

        for r_idx, radius in enumerate(radii):
            if time.time() - t0 > timeout:
                break

            # 在球壳上均匀采样偏移方向（6面 + 12棱 + 8角 = 26方向）
            offsets = []
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    for dz in (-1, 0, 1):
                        if dx == 0 and dy == 0 and dz == 0:
                            continue
                        d = np.array([dx, dy, dz], dtype=float)
                        d /= np.linalg.norm(d)
                        offsets.append(d * radius)

            for offset in offsets:
                if time.time() - t0 > timeout:
                    break
                trial_pos = target + offset

                if position_only:
                    q = ik_solver.solve_position_only(
                        trial_pos, seed_joints, pos_tolerance=0.005
                    )
                else:
                    trial_pose = np.array(
                        [trial_pos[0], trial_pos[1], trial_pos[2], rx, ry, rz]
                    )
                    q = ik_solver.solve(
                        trial_pose,
                        seed_joints,
                        max_iter=30,
                        pos_tolerance=0.005,
                        ori_tolerance=np.radians(8.0),
                    )

                if q is not None:
                    dist = np.linalg.norm(trial_pos - target)
                    if dist < best_dist:
                        best_q = q
                        best_xyz = trial_pos
                        best_dist = dist
                        best_method = f"spatial_nearest(r={radius * 1000:.0f}mm)"
                        # 找到最内层就够了，不需要继续搜索更远的
                        return best_q, best_xyz, best_dist * 1000, best_method

        return (
            best_q,
            best_xyz,
            best_dist * 1000 if best_xyz is not None else float("inf"),
            best_method,
        )

    # ----------------------------------------------------------
    # 6) 运动执行主接口（笛卡尔）
    def _apply_floor_limits(
        self, trajectory, z_floor, x_floor, rx, ry, rz, y_floor=None
    ):
        """检测并修正关节空间插值中违反限位的轨迹点

        对每个轨迹点做FK:
          - 如果末端 Z < z_floor，将 Z 抬到 z_floor
          - 如果末端 X < x_floor，将 X 推到 x_floor
          - 如果末端 Y > y_floor，将 Y 拉到 y_floor（防止右臂伸到身体左侧）
        用 WeightedIK 求解替换该点的关节角。只修正违规点，不影响其他点。

        Args:
            trajectory: 关节空间插值后的 Trajectory
            z_floor: 最低允许Z高度 (m)，None=不检查
            x_floor: 最低允许X距离 (m)，None=不检查
            rx, ry, rz: 目标姿态 (rad)
            y_floor: 最大允许Y值 (m)，None=不检查。右臂设正值防止伸到身体左侧

        Returns:
            修正后的 Trajectory（原地修改）
        """
        fk_func = self.make_fk_func()
        if fk_func is None:
            print("  ⚠ floor_limits: 无法创建FK函数，跳过防抄底检查")
            return trajectory

        ik_solver = WeightedIK(fk_func)
        z_fixed = 0
        x_fixed = 0
        y_fixed = 0
        margin = 0.002  # 2mm 容差，避免浮点误差导致反复修正

        for idx, pt in enumerate(trajectory.points):
            # 跳过首尾点（它们的IK已经由主流程求解过）
            if idx == 0 or idx == len(trajectory.points) - 1:
                continue

            # 跳过关节变化小的点，不可能违反 floor
            prev_joints = trajectory.points[idx - 1].joints
            if np.max(np.abs(np.degrees(pt.joints - prev_joints))) < 5.0:
                continue

            pose = fk_func(pt.joints)
            if pose is None:
                continue

            cur_x, cur_y, cur_z = pose[0], pose[1], pose[2]
            need_fix = False
            fix_x, fix_y, fix_z = cur_x, cur_y, cur_z
            reasons = []

            if z_floor is not None and cur_z < z_floor - margin:
                fix_z = z_floor
                need_fix = True
                reasons.append(f"Z下沉{(z_floor - cur_z) * 1000:.1f}mm")

            if x_floor is not None and cur_x < x_floor - margin:
                fix_x = x_floor
                need_fix = True
                reasons.append(f"X内缩{(x_floor - cur_x) * 1000:.1f}mm")

            if y_floor is not None and cur_y > y_floor + margin:
                fix_y = y_floor
                need_fix = True
                reasons.append(f"Y越界{(cur_y - y_floor) * 1000:.1f}mm")
            if not need_fix:
                continue

            # 用当前点的实际姿态（而非函数参数传入的目标姿态）做修正
            corrected_pose = np.array([fix_x, fix_y, fix_z, pose[3], pose[4], pose[5]])
            prev_joints = trajectory.points[idx - 1].joints
            jump_limit = 45  # 度

            # 尝试多个种子: 当前点关节角、前一点关节角
            seeds = [pt.joints, prev_joints]
            best_q = None
            best_jdist = 999.0
            for seed in seeds:
                q = ik_solver.solve_fast(corrected_pose, seed)
                if q is not None:
                    jd = np.max(np.abs(np.degrees(q - prev_joints)))
                    if jd < best_jdist:
                        best_jdist = jd
                        best_q = q

            if best_q is not None and best_jdist < jump_limit:
                pt.joints = best_q.copy()
                if z_floor is not None and cur_z < z_floor - margin:
                    z_fixed += 1
                if x_floor is not None and cur_x < x_floor - margin:
                    x_fixed += 1
                if y_floor is not None and cur_y > y_floor + margin:
                    y_fixed += 1
            else:
                reason_str = "+".join(reasons)
                if best_q is not None:
                    print(
                        f"  floor: 点{idx} {reason_str}，"
                        f"但修正后关节跳变{best_jdist:.0f}°>{jump_limit}°，跳过"
                    )
                else:
                    print(f"  floor: 点{idx} {reason_str}，IK修正失败，跳过")

        parts = []
        if z_fixed > 0:
            parts.append(f"Z下沉{z_fixed}点(z_floor={z_floor:.3f}m)")
        if x_fixed > 0:
            parts.append(f"X内缩{x_fixed}点(x_floor={x_floor:.3f}m)")
        if y_fixed > 0:
            parts.append(f"Y越界{y_fixed}点(y_floor={y_floor:.3f}m)")
        if parts:
            print(f"  防抄底: 修正了 {', '.join(parts)}")

        return trajectory

    # ----------------------------------------------------------
    # 7.3) IK 求解策略（内部）
    # ----------------------------------------------------------

    def _solve_position_only(self, x, y, z, current):
        """仅位置 IK 求解（姿态自由）

        返回:
            (joints, method) 或 (None, None)
        """
        arm = self.arm_enum
        fk_func = self.make_fk_func()
        ik_solver = WeightedIK(fk_func)
        target_pos = np.array([x, y, z])

        # 优先用上一段终点作为 seed（连续性更好，收敛率更高）
        seeds = []
        if arm in self._last_target_joints:
            seeds.append(("last_target", self._last_target_joints[arm]))
        seeds.append(("current", current))

        for seed_name, seed in seeds:
            q = ik_solver.solve_position_only(target_pos, seed, pos_tolerance=0.003)
            if q is not None:
                err_mm = ik_solver.stats["position_error_mm"]
                logger.info(f"仅位置IK ({seed_name}): 误差={err_mm:.1f}mm")
                return q, f"position_only({seed_name})"
            else:
                logger.info(f"仅位置IK ({seed_name}): 失败")

        # 随机 seed（更多尝试提高成功率）
        rng = np.random.default_rng()
        for i in range(self._ik_pos_random_seeds):
            rand_seed = rng.uniform(
                [lo * 0.8 for lo, hi in JOINT_LIMITS_RAD],
                [hi * 0.8 for lo, hi in JOINT_LIMITS_RAD],
            )  # 在 80% 关节范围内采样
            q = ik_solver.solve_position_only(
                target_pos, rand_seed, pos_tolerance=0.005
            )
            if q is not None:
                err_mm = ik_solver.stats["position_error_mm"]
                logger.info(f"仅位置IK (随机种子#{i}): 误差={err_mm:.1f}mm")
                return q, f"position_only(rand#{i})"
        logger.info("所有 seed IK 均失败，开始空间搜索...")

        # 空间搜索（扩大到 100mm 范围）
        logger.info("精确目标不可达，搜索附近最近可达点...")
        q, near_xyz, offset_mm, method = self._spatial_nearest_search(
            ik_solver,
            target_pos,
            current,
            position_only=True,
            max_radius=self._ik_nearby_radius_m,
            num_shells=self._ik_nearby_num_shells,
            timeout=self._ik_nearby_timeout_pos_s,
        )
        if q is not None:
            logger.info(
                f"找到附近可达点: 偏移={offset_mm:.1f}mm, "
                f"位置=({near_xyz[0]:.4f}, {near_xyz[1]:.4f}, {near_xyz[2]:.4f})"
            )
            return q, method

        logger.error("附近也无可达点，跳过")
        return None, None

    def _solve_full_ik(self, x, y, z, rx, ry, rz, current):
        """6-DOF IK 求解（位置+姿态）

        求解策略:
          1. SDK IK
          2. WeightedIK 网格搜索
          3. 空间搜索（6-DOF）
          4. 空间搜索（position-only fallback）

        返回:
            (joints, method) 或 (None, None)
        """
        arm = self.arm_enum
        target_pos = LbotPosition(x=x, y=y, z=z)
        target_euler = LbotEuler(x=rx, y=ry, z=rz)

        # 提前创建 fk_func 和 ik_solver，后续网格搜索复用
        fk_func = self.make_fk_func()
        ik_solver = WeightedIK(fk_func)

        # 热启动：优先用上一段终点关节角作为 seed
        if arm in self._last_target_joints:
            target_pose = np.array([x, y, z, rx, ry, rz])
            last_psi = self._last_psi.get(arm, None)
            q = ik_solver.solve(target_pose, self._last_target_joints[arm],
                                max_iter=50, pos_tolerance=0.003,
                                ori_tolerance=np.radians(5.0),
                                target_psi=last_psi)
            if q is not None and ik_solver.stats.get("position_error_mm", 999) < 3.0:
                logger.info(f"IK热启动成功: 位置误差={ik_solver.stats['position_error_mm']:.1f}mm")
                return q, "WeightedIK(hot_start)"

        # SDK IK（需要 FK 验证，SDK 可能返回全零等无效解）
        target_joints = self.robot.compute_inverse_kinematics(
            arm, target_pos, target_euler, initial_joints=list(current)
        )
        if target_joints is not None:
            # FK 验证 SDK 结果（位置+姿态+关节距离）
            fk_check = self.robot.compute_forward_kinematics(arm, target_joints)
            if fk_check is not None:
                pos_c, euler_c = fk_check
                pos_err = (
                    (pos_c.x - x) ** 2 + (pos_c.y - y) ** 2 + (pos_c.z - z) ** 2
                ) ** 0.5
                from ..lbot_catch.math_utils import orientation_error_axis_angle

                ori_err_vec = orientation_error_axis_angle(
                    np.array([euler_c.x, euler_c.y, euler_c.z]), np.array([rx, ry, rz])
                )
                ori_err = np.linalg.norm(ori_err_vec)
                # 关节距离检查：避免 SDK 返回完全不同的臂型
                jdist = float(np.linalg.norm(np.array(target_joints) - current))
                jdist_deg = np.degrees(jdist)
                if pos_err < 0.003 and ori_err < np.radians(15) and jdist_deg < 120:
                    return target_joints, "SDK"
                else:
                    reasons = []
                    if pos_err >= 0.003:
                        reasons.append(f"位置={pos_err * 1000:.1f}mm")
                    if ori_err >= np.radians(15):
                        reasons.append(f"姿态={np.degrees(ori_err):.1f}°")
                    if jdist_deg >= 120:
                        reasons.append(f"关节距离={jdist_deg:.0f}°")
                    logger.warning(
                        f"SDK IK 结果偏差过大（{'，'.join(reasons)}），回退到 WeightedIK"
                    )
            else:
                logger.warning("SDK IK 结果 FK 验证失败，回退到 WeightedIK")

        # WeightedIK 网格搜索（复用上面已创建的 fk_func 和 ik_solver）
        logger.info("SDK IK失败，尝试WeightedIK网格搜索...")
        target_pose = np.array([x, y, z, rx, ry, rz])

        q, err_mm, method = self._ik_grid_search(
            ik_solver,
            target_pose,
            current,
            num_seeds=self._ik_grid_num_seeds,
            timeout=self._ik_grid_timeout_s,
        )
        if q is not None:
            logger.info(f"WeightedIK求解成功: {method}, 位置误差={err_mm:.1f}mm")
            return q, method

        # 空间搜索（6-DOF）
        logger.info("精确目标不可达，搜索附近最近可达点...")
        q, near_xyz, offset_mm, method = self._spatial_nearest_search(
            ik_solver,
            np.array([x, y, z]),
            current,
            rx=rx,
            ry=ry,
            rz=rz,
            position_only=False,
            max_radius=self._ik_nearby_radius_m,
            num_shells=self._ik_nearby_num_shells,
            timeout=self._ik_nearby_timeout_full_s,
        )
        if q is not None:
            logger.info(
                f"找到附近可达点: 偏移={offset_mm:.1f}mm, "
                f"位置=({near_xyz[0]:.4f}, {near_xyz[1]:.4f}, {near_xyz[2]:.4f})"
            )
            return q, method

        # 最后尝试 position-only（放弃姿态约束）
        logger.info("6自由度附近也不可达，尝试仅位置附近搜索...")
        q, near_xyz, offset_mm, method = self._spatial_nearest_search(
            ik_solver,
            np.array([x, y, z]),
            current,
            position_only=True,
            max_radius=self._ik_nearby_radius_m,
            num_shells=self._ik_nearby_num_shells,
            timeout=self._ik_nearby_timeout_pos_s,
        )
        if q is not None:
            logger.info(f"找到附近可达点（仅位置）: 偏移={offset_mm:.1f}mm")
            return q, f"{method}(pos_only)"

        logger.error("附近也无可达点，IK 全部失败")
        return None, None

    def _solve_full_ik_relaxed(
        self, x, y, z, rx, ry, rz, current, max_ori_tolerance_deg=10.0
    ):
        """渐进放宽姿态容差的 6-DOF IK 求解

        先尝试精确姿态，失败后逐步放宽 ori_tolerance（2°→5°→max），
        保证位置精确的前提下尽量接近目标姿态。

        参数:
            max_ori_tolerance_deg: 最大允许姿态偏差（度）

        返回:
            (joints, method) 或 (None, None)
        """
        # 第一步：精确求解
        target_joints, method = self._solve_full_ik(x, y, z, rx, ry, rz, current)
        if target_joints is not None:
            return target_joints, method

        # 第二步：逐步放宽姿态容差
        fk_func = self.make_fk_func()
        ik_solver = WeightedIK(fk_func)
        target_pose = np.array([x, y, z, rx, ry, rz])

        # 支持分轴容差: (5, 5, 90) 或标量 10
        is_per_axis = (
            hasattr(max_ori_tolerance_deg, "__len__")
            and len(max_ori_tolerance_deg) == 3
        )
        if is_per_axis:
            max_tol_arr = np.array(max_ori_tolerance_deg, dtype=float)
            # 渐进比例: 20%, 50%, 100% 的最终容差
            scale_steps = [0.2, 0.5, 1.0]
        else:
            max_scalar = float(max_ori_tolerance_deg)
            scale_steps = []
            for s in [2.0, 5.0]:
                if s < max_scalar:
                    scale_steps.append(s / max_scalar)
            scale_steps.append(1.0)

        rng = np.random.default_rng()
        for scale in scale_steps:
            if is_per_axis:
                tol_deg_vec = max_tol_arr * scale
                tol_rad = np.radians(tol_deg_vec)
                tol_label = (
                    f"Rx±{tol_deg_vec[0]:.0f}° "
                    f"Ry±{tol_deg_vec[1]:.0f}° "
                    f"Rz±{tol_deg_vec[2]:.0f}°"
                )
            else:
                tol_deg = max_scalar * scale
                tol_rad = np.radians(tol_deg)
                tol_label = f"±{tol_deg:.0f}°"
            print(f"  放宽姿态容差到 {tol_label}...")

            seeds = [current]
            for _ in range(self._ik_relaxed_extra_seeds):
                seeds.append(
                    rng.uniform(
                        [lo * 0.8 for lo, hi in JOINT_LIMITS_RAD],
                        [hi * 0.8 for lo, hi in JOINT_LIMITS_RAD],
                    )
                )

            for seed in seeds:
                q = ik_solver.solve(
                    target_pose, seed, pos_tolerance=0.001, ori_tolerance=tol_rad
                )
                if q is not None:
                    actual_pose = fk_func(q)
                    from ..lbot_catch.math_utils import orientation_error_axis_angle

                    ori_err_vec = orientation_error_axis_angle(
                        actual_pose[3:6], target_pose[3:6]
                    )
                    ori_err = np.linalg.norm(ori_err_vec)
                    ori_err_deg = np.degrees(ori_err)
                    pos_err_mm = (
                        np.linalg.norm(actual_pose[0:3] - target_pose[0:3]) * 1000
                    )
                    print(
                        f"  姿态放宽求解成功: 位置误差={pos_err_mm:.1f}mm, "
                        f"姿态偏差={ori_err_deg:.1f}°"
                    )
                    return q, f"relaxed({tol_label})"

        print("  姿态放宽后仍不可达，跳过")
        return None, None

    # ----------------------------------------------------------
    # 8) 可达性与放置搜索
    # ----------------------------------------------------------
