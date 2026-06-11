"""robot_controller_motion.py - RobotController 运动执行相关 mixin。"""

import logging
import os
import time
from typing import Optional

import numpy as np

from ..lbot_catch.arm_api.Python.lbot.lbot_robot import LbotEuler, LbotPosition
from ..lbot_catch.config import JOINT_LIMITS_RAD, NUM_JOINTS, ToolOffsetConfig
from ..lbot_catch.s_curve_time_parameterization import SCurveTimeParameterization
from ..lbot_catch.stream_executor import StreamExecutor
from ..lbot_catch.tool_offset_utils import resolve_grasp_orientation_hint
from ..lbot_catch.trajectory_interpolator import (
    CartesianInterpolator,
    DecoupledInterpolator,
    JointSpaceInterpolator,
    Trajectory,
    TrajectoryPoint,
)
from ..lbot_catch.trajectory_validator import TrajectoryValidator
from ..lbot_catch.weighted_ik import WeightedIK

logger = logging.getLogger(__name__)


class RobotControllerMotionMixin:
    @staticmethod
    def _parse_bool(value, default=False):
        if value is None:
            return default
        text = str(value).strip().lower()
        if text in ("1", "true", "yes", "on"):
            return True
        if text in ("0", "false", "no", "off"):
            return False
        return default

    def _is_xcore_backend(self) -> bool:
        robot = getattr(self, "robot", None)
        backend_name = str(getattr(robot, "backend_name", "")).strip().lower()
        return backend_name == "xcore"

    def _xcore_use_stream(self) -> bool:
        # xCore 稳定性优先：默认关闭 StreamExecutor，避免 joint_follow 路径崩溃。
        return self._parse_bool(os.environ.get("DEXBOT_XCORE_USE_STREAM", "0"), default=False)

    def _xcore_use_sdk_cartesian(self) -> bool:
        # xCore 笛卡尔稳定性优先：默认直接走 SDK MoveJ/MoveL，避免慢速 IK 搜索。
        return self._parse_bool(
            os.environ.get("DEXBOT_XCORE_USE_SDK_CARTESIAN", "1"), default=True
        )

    def clear_planned_trajectories(self):
        """清空已缓存的预规划轨迹。"""
        self._planned_trajectories.clear()

    def _sync_last_target_joints_after_sdk_joint_move(
        self, arm, fallback_target: np.ndarray
    ) -> None:
        """SDK move_to_joint_target 完成后用 UDP 反馈覆盖上层缓存。

        之前只 sleep(0.3) 再读一次，容易：
          1) UDP pump 还没把终点姿态写进缓存，读到的是运动中间态；
          2) 或读到 get_current_joints 内部"UDP 疑似过时→回退运动目标缓存"的值；
        → 下次 _process_joint_feedback 对新反馈与缓存比较，就会反复打印"已重同步"。

        现改为：绕过 get_current_joints 的防抖逻辑（直接 UDP/API 原始读数），
        并多次采样，直到两次采样差 < 0.3°（认为机器人真的已静止），或超时。
        """
        reader = getattr(self, "_read_joints_from_robot_state", None)
        if reader is None:
            reader = getattr(self, "_read_joints_from_api_state", None)

        synced: Optional[np.ndarray] = None
        prev: Optional[np.ndarray] = None
        stable_thresh_deg = 0.3
        deadline = time.time() + 1.0

        while time.time() < deadline:
            time.sleep(0.05)
            candidate = None
            if reader is not None:
                try:
                    candidate = reader(arm)
                except Exception:
                    candidate = None
            if candidate is None:
                candidate = self._read_joints_from_api_state(arm) \
                    if hasattr(self, "_read_joints_from_api_state") else None
            if candidate is None:
                continue

            if self._is_near_zero_joints(candidate):
                continue

            if prev is not None:
                drift_deg = float(np.max(np.abs(np.degrees(candidate - prev))))
                if drift_deg < stable_thresh_deg:
                    synced = candidate
                    break
            prev = candidate

        if synced is None and prev is not None:
            synced = prev

        if synced is not None:
            self._last_target_joints[arm] = np.array(synced, dtype=float)
        else:
            self._last_target_joints[arm] = np.array(fallback_target, dtype=float).copy()

        try:
            ac = self._get_arm_angle_computer()
            if ac is not None:
                self._last_psi[arm] = ac.compute_swivel_angle(self._last_target_joints[arm])
        except Exception:
            pass

    def execute_planned_trajectory(self, plan_key: str, stream_config=None) -> bool:
        """执行预先缓存的轨迹。"""
        if plan_key not in self._planned_trajectories:
            logger.error(f"未找到预规划轨迹: key={plan_key}")
            return False

        arm = self.arm_enum
        plan = self._planned_trajectories[plan_key]
        target = np.array(plan["target"], dtype=float)
        plan_mode = str(plan.get("mode", "stream")).strip().lower()

        t0 = time.time()
        logger.info(f"[阶段] 执行预规划轨迹 开始 key={plan_key}")
        if plan_mode == "direct_joint_target":
            speed = max(0.05, min(float(plan.get("speed", 0.2)), 1.0))
            accel = max(0.05, min(float(plan.get("accel", speed)), 1.0))
            ok = self.robot.move_to_joint_target(
                arm, list(target), speed=speed, accel=accel, block=True
            )
            if not ok:
                logger.error(f"预规划轨迹执行失败 key={plan_key}: SDK move_to_joint_target 失败")
                return False
            logger.info(
                f"预规划轨迹执行完成 key={plan_key}: mode=direct_joint_target, "
                f"speed={speed:.3f}, accel={accel:.3f}"
            )
        else:
            timed = plan.get("trajectory")
            if timed is None:
                logger.error(f"预规划轨迹缺少 trajectory: key={plan_key}")
                return False
            executor = StreamExecutor(self.robot, arm, config=stream_config)
            report = executor.execute(timed)
            logger.info(
                f"预规划轨迹执行完成 key={plan_key}: {report['points_sent']}点, "
                f"{report.get('actual_duration', 0):.2f}s"
            )
        self._last_target_joints[arm] = target
        try:
            ac = self._get_arm_angle_computer()
            if ac is not None:
                self._last_psi[arm] = ac.compute_swivel_angle(target)
        except Exception:
            pass
        time.sleep(0.3)
        logger.info(f"[阶段] 执行预规划轨迹 完成 key={plan_key}, 耗时 {time.time() - t0:.2f}s")
        return True

    def move_to_cartesian(
        self,
        position,
        orientation=None,
        label=None,
        position_only=False,
        ori_tolerance=None,
        linear=False,
        vel_scale=0.4,
        accel_scale=0.4,
        confirm=True,
        z_floor=None,
        x_floor=None,
        y_floor=None,
        stream_config=None,
        skip_validation=False,
        plan_only=False,
        plan_key=None,
        start_joints_override=None,
        input_is_flange=False,
    ) -> bool:
        """通用笛卡尔运动：IK → 插值 → 时间参数化 → 验证 → StreamExecutor

        执行阶段（便于阅读日志）:
          1. 解析输入位姿（含工具偏移换算）
          2. IK 求解目标关节角
          3. 工作空间与关节限位保护
          4. 插值 + S 曲线时间参数化
          5. 轨迹验证（可跳过）
          6. 确认并下发到 StreamExecutor

        参数:
            position: LbotPosition 或 (x, y, z) 元组/列表
            orientation: LbotEuler 或 (rx, ry, rz) 元组/列表，None 时默认 (0,0,0)
            label: 运动标签（用于日志）
            position_only: True 时只约束位置，姿态自由
            ori_tolerance: 姿态容差（度）。None=严格匹配；设置后当精确姿态不可达时，
                          逐步放宽姿态约束（例如 ori_tolerance=10 允许最多 ±10° 偏差）
            linear: True 时使用笛卡尔空间直线插值（保持姿态不变），
                   适用于下降/上升等需要走直线的场景
            vel_scale: 速度缩放 (0~1)
            accel_scale: 加速度缩放 (0~1)
            confirm: 是否需要用户确认（False 时自动执行）
            z_floor: 最低Z高度(m)。设置后，关节空间插值的中间点如果FK检测到
                    Z低于此值，会用笛卡尔IK修正该点，防止末端执行器下沉（抄底）
            x_floor: 最低X距离(m)。设置后，关节空间插值的中间点如果FK检测到
                    X低于此值，会用笛卡尔IK修正该点，防止末端执行器内缩（抄底）

        返回:
            True 成功, False 失败
        """
        arm = self.arm_enum
        t_move_start = time.time()
        logger.info("[阶段] move_to_cartesian 开始")

        # 解析位置
        if isinstance(position, LbotPosition):
            x, y, z = position.x, position.y, position.z
        else:
            x, y, z = float(position[0]), float(position[1]), float(position[2])

        # 解析姿态
        if orientation is None:
            rx, ry, rz = 0.0, 0.0, 0.0
        elif isinstance(orientation, LbotEuler):
            rx, ry, rz = orientation.x, orientation.y, orientation.z
        else:
            rx, ry, rz = (
                float(orientation[0]),
                float(orientation[1]),
                float(orientation[2]),
            )

        # 工具偏移：将抓取工作点位姿反算为 TCP 位姿（input_is_flange 时输入已是 flangeInBase，跳过）
        if ToolOffsetConfig.ENABLED and not input_is_flange:
            if position_only:
                current_rpy = None
                curr_pose = self.get_current_pose(arm)
                if curr_pose is not None:
                    current_rpy = (curr_pose[3], curr_pose[4], curr_pose[5])
                grasp_ori = resolve_grasp_orientation_hint(
                    position_only=True,
                    provided_rpy=(rx, ry, rz) if orientation is not None else None,
                    current_rpy=current_rpy,
                )
                (x, y, z), _ = self._grasp_to_tcp_pose((x, y, z), grasp_ori)
                logger.info(
                    "工具偏移后 TCP 目标(仅位置): "
                    f"({x:.4f}, {y:.4f}, {z:.4f}), "
                    f"使用姿态=({grasp_ori[0]:.4f}, {grasp_ori[1]:.4f}, {grasp_ori[2]:.4f})"
                )
            else:
                (x, y, z), (rx, ry, rz) = self._grasp_to_tcp_pose(
                    (x, y, z), (rx, ry, rz)
                )
                logger.info(
                    f"工具偏移后 TCP 目标: ({x:.4f}, {y:.4f}, {z:.4f}), "
                    f"姿态=({rx:.4f}, {ry:.4f}, {rz:.4f})"
                )

        if label is None:
            label = f"({x:.3f}, {y:.3f}, {z:.3f})m"
        logger.info(f"移动到 {label} {'[仅位置]' if position_only else ''}")

        if start_joints_override is not None:
            current = np.array(start_joints_override, dtype=float)
            logger.info("使用预规划 seed 关节角作为当前状态。")
        else:
            current = self.get_current_joints()
            if current is None:
                logger.error("无法获取当前关节角，拒绝执行笛卡尔运动（安全保护）")
                logger.info(f"[阶段] move_to_cartesian 失败(读取当前关节角), 总耗时 {time.time() - t_move_start:.2f}s")
                return False
        logger.info(f"当前关节角 (度): {np.degrees(current).round(1)}")

        # xCore 稳定模式下，默认直接使用 SDK 笛卡尔命令，避免 position_only IK 长时间搜索。
        if (
            self._is_xcore_backend()
            and not self._xcore_use_stream()
            and self._xcore_use_sdk_cartesian()
            and not plan_only
        ):
            t_direct = time.time()
            direct_speed = max(0.08, min(float(vel_scale), 1.0))
            direct_accel = max(0.08, min(float(accel_scale), 1.0))
            pose_before = self.get_current_pose(arm)

            if position_only:
                # 仅位置模式下，SDK 仍需要姿态；优先使用当前姿态保持连续。
                cur_pose = pose_before
                if cur_pose is None:
                    cur_pose = self.get_current_pose(arm)
                if cur_pose is not None:
                    rx_exec, ry_exec, rz_exec = (
                        float(cur_pose[3]),
                        float(cur_pose[4]),
                        float(cur_pose[5]),
                    )
                else:
                    rx_exec, ry_exec, rz_exec = float(rx), float(ry), float(rz)
            else:
                rx_exec, ry_exec, rz_exec = float(rx), float(ry), float(rz)

            logger.info(
                "[阶段] xCore快速笛卡尔执行 开始 "
                f"(linear={linear}, position_only={position_only}, "
                f"speed={direct_speed:.3f}, accel={direct_accel:.3f})"
            )
            pos_obj = LbotPosition(x=float(x), y=float(y), z=float(z))
            euler_obj = LbotEuler(x=rx_exec, y=ry_exec, z=rz_exec)

            # 优先使用 SDK 逆解 + MoveAbsJ（实测比 MoveJCommand 更稳）。
            ik_target = None
            if not linear:
                try:
                    ik_target = self.robot.compute_inverse_kinematics(
                        arm,
                        pos_obj,
                        euler_obj,
                        initial_joints=list(current),
                    )
                except Exception:
                    ik_target = None

            if ik_target is not None:
                delta_max_deg = float(np.max(np.abs(np.degrees(np.array(ik_target) - current))))
                logger.info(
                    f"xCore快速笛卡尔: 使用 IK+MoveAbsJ, 关节最大变化={delta_max_deg:.2f}°"
                )
                ok = self.robot.move_to_joint_target(
                    arm,
                    list(ik_target),
                    speed=direct_speed,
                    accel=direct_accel,
                    block=True,
                )
                cmd_name = "IK+MoveAbsJ"
            else:
                fb_error = self.robot.get_last_error()
                if position_only:
                    logger.warning(
                        "xCore快速笛卡尔: SDK IK 不可用，"
                        f"回退 WeightedIK(position_only), last_error={fb_error}"
                    )
                    fb_joints, fb_method = self._solve_position_only(x, y, z, current)
                else:
                    logger.warning(
                        "xCore快速笛卡尔: SDK IK 不可用，"
                        f"回退 WeightedIK(full), last_error={fb_error}"
                    )
                    fb_joints, fb_method = self._solve_full_ik(
                        x, y, z, rx_exec, ry_exec, rz_exec, current
                    )

                if fb_joints is not None:
                    fb_target = np.array(fb_joints, dtype=float)
                    delta_max_deg = float(
                        np.max(np.abs(np.degrees(fb_target - current)))
                    )
                    logger.info(
                        "xCore快速笛卡尔: 回退IK成功 "
                        f"({fb_method}), 关节最大变化={delta_max_deg:.2f}°"
                    )
                    ok = self.robot.move_to_joint_target(
                        arm,
                        list(fb_target),
                        speed=direct_speed,
                        accel=direct_accel,
                        block=True,
                    )
                    cmd_name = f"{fb_method}+MoveAbsJ"
                elif linear and not position_only:
                    logger.warning("xCore快速笛卡尔: 回退IK失败，尝试 MoveL")
                    ok = self.robot.linear_move_to_pose(
                        arm,
                        pos_obj,
                        euler_obj,
                        speed=direct_speed,
                        accel=direct_accel,
                        block=True,
                    )
                    cmd_name = "MoveL"
                else:
                    logger.error("xCore快速笛卡尔: 回退IK失败，终止本次运动")
                    return False

            if ok:
                pose_after = self.get_current_pose(arm)
                if pose_before is not None and pose_after is not None:
                    start_xyz = np.array(pose_before[:3], dtype=float)
                    end_xyz = np.array(pose_after[:3], dtype=float)
                    target_xyz = np.array([x, y, z], dtype=float)
                    cmd_dist = float(np.linalg.norm(target_xyz - start_xyz))
                    moved_dist = float(np.linalg.norm(end_xyz - start_xyz))
                    remain_dist = float(np.linalg.norm(target_xyz - end_xyz))

                    # 避免“命令被接受但未执行”时误报成功。
                    # 对明显非微小运动（>15mm）要求看到实际位姿变化。
                    if cmd_dist > 0.015 and (moved_dist < 0.003 or remain_dist > cmd_dist * 0.9):
                        logger.error(
                            "xCore笛卡尔命令疑似未执行: "
                            f"cmd_dist={cmd_dist*1000:.1f}mm, "
                            f"moved={moved_dist*1000:.1f}mm, "
                            f"remain={remain_dist*1000:.1f}mm"
                        )
                        return False

                synced = self.get_current_joints(arm)
                if synced is not None:
                    self._last_target_joints[arm] = np.array(synced, dtype=float)
                    try:
                        ac = self._get_arm_angle_computer()
                        if ac is not None:
                            self._last_psi[arm] = ac.compute_swivel_angle(
                                self._last_target_joints[arm]
                            )
                    except Exception:
                        pass
                logger.info(
                    f"[阶段] xCore快速笛卡尔执行 完成 ({cmd_name}), "
                    f"耗时 {time.time() - t_direct:.2f}s"
                )
                logger.info(f"[阶段] move_to_cartesian 完成, 总耗时 {time.time() - t_move_start:.2f}s")
                return True

            logger.warning("xCore快速笛卡尔执行失败，回退到 IK 轨迹流程")

        target_joints = None
        ik_method = None
        t_ik = time.time()
        logger.info("[阶段] IK求解 开始")

        if position_only:
            target_joints, ik_method = self._solve_position_only(x, y, z, current)
        elif ori_tolerance is not None:
            # ori_tolerance 可以是标量或 (rx_tol, ry_tol, rz_tol) 元组（度）
            if hasattr(ori_tolerance, "__len__"):
                max_tol = max(ori_tolerance)
            else:
                max_tol = float(ori_tolerance)
            if max_tol > 0:
                # 渐进放宽姿态容差模式
                target_joints, ik_method = self._solve_full_ik_relaxed(
                    x, y, z, rx, ry, rz, current, max_ori_tolerance_deg=ori_tolerance
                )
            else:
                target_joints, ik_method = self._solve_full_ik(
                    x, y, z, rx, ry, rz, current
                )
        else:
            target_joints, ik_method = self._solve_full_ik(x, y, z, rx, ry, rz, current)

        if target_joints is None:
            logger.error("IK 求解失败")
            logger.info(f"[阶段] IK求解 失败, 耗时 {time.time() - t_ik:.2f}s")
            logger.info(f"[阶段] move_to_cartesian 失败(IK), 总耗时 {time.time() - t_move_start:.2f}s")
            return False

        target = np.array(target_joints)
        logger.info(f"IK求解({ik_method}): 目标关节角(度): {np.degrees(target).round(1)}")
        logger.info(f"[阶段] IK求解 完成, 耗时 {time.time() - t_ik:.2f}s")

        # 逐关节工作空间检测（按电机真实工作范围）
        # 规则：检查“当前角度 + 需要转动角度”是否落在对应关节工作空间内
        t_workspace = time.time()
        logger.info("[阶段] 工作空间检查 开始")
        joint_workspace_limits_deg = [
            (-97, 173),   # J1
            (-200, 23.45),   # J2
            (-159.28, 154.11),  # J3
            (-16, 136.0),   # J4
            (-151.0, 161.0),  # J5
            (-94, 89.89),    # J6
            (-92.9, 88),    # J7
        ]

        current_deg = np.degrees(current)
        target_deg = np.degrees(target)
        delta_deg = target_deg - current_deg

        def _workspace_violations(candidate_deg: np.ndarray):
            violations = []
            for j, (lo_deg, hi_deg) in enumerate(joint_workspace_limits_deg):
                cmd_deg = float(candidate_deg[j])
                if cmd_deg < lo_deg or cmd_deg > hi_deg:
                    violations.append((j, cmd_deg, lo_deg, hi_deg))
            return violations

        violations = _workspace_violations(target_deg)
        if violations:
            logger.warning("检测到关节工作空间越界，启动保护流程")
            for j, cmd_deg, lo_deg, hi_deg in violations:
                logger.info(
                    f"越界关节: J{j+1}, 当前={current_deg[j]:.1f}°, "
                    f"需转动={delta_deg[j]:.1f}°, 目标={cmd_deg:.1f}°, "
                    f"允许范围=[{lo_deg:.1f}°, {hi_deg:.1f}°]"
                )

            if not skip_validation:
                # 用当前关节角作为强约束 seed 重新求解（需要多次 FK，较慢）
                logger.info("尝试重新求解...")
                fk_func = self.make_fk_func()
                ik_solver = WeightedIK(fk_func)
                target_pose = np.array([x, y, z, rx, ry, rz])
                t_retry = time.time()
                q_retry = ik_solver.solve(
                    target_pose, current,
                    max_iter=100, pos_tolerance=0.003,
                    ori_tolerance=np.radians(5.0),
                )
                logger.info(f"[阶段] 工作空间保护-重解IK 完成, 耗时 {time.time() - t_retry:.2f}s")
                if q_retry is not None:
                    retry_target = np.array(q_retry, dtype=float)
                    retry_target_deg = np.degrees(retry_target)
                    retry_delta_deg = retry_target_deg - current_deg
                    retry_violations = _workspace_violations(retry_target_deg)
                    if not retry_violations:
                        logger.info("重新求解成功: 所有关节均在工作空间内")
                        target = retry_target
                        ik_method = f"{ik_method}→retry"
                    else:
                        logger.info("重新求解后仍有关节越界")
                        for j, cmd_deg, lo_deg, hi_deg in retry_violations:
                            logger.info(
                                f"越界关节: J{j+1}, 当前={current_deg[j]:.1f}°, "
                                f"需转动={retry_delta_deg[j]:.1f}°, 目标={cmd_deg:.1f}°, "
                                f"允许范围=[{lo_deg:.1f}°, {hi_deg:.1f}°]"
                            )
                        logger.error("关节工作空间检查失败，拒绝执行")
                        logger.info(f"[阶段] 工作空间检查 失败, 耗时 {time.time() - t_workspace:.2f}s")
                        logger.info(f"[阶段] move_to_cartesian 失败(工作空间检查), 总耗时 {time.time() - t_move_start:.2f}s")
                        return False
                else:
                    logger.info("重新求解失败")
                    logger.error("关节工作空间检查失败，拒绝执行")
                    logger.info(f"[阶段] 工作空间检查 失败, 耗时 {time.time() - t_workspace:.2f}s")
                    logger.info(f"[阶段] move_to_cartesian 失败(工作空间检查), 总耗时 {time.time() - t_move_start:.2f}s")
                    return False
            else:
                # skip_validation 时不做 retry（太慢），直接拒绝执行
                logger.info("skip_validation 模式下不重解，直接拒绝执行")
                logger.error("关节工作空间检查失败，拒绝执行")
                logger.info(f"[阶段] 工作空间检查 失败, 耗时 {time.time() - t_workspace:.2f}s")
                logger.info(f"[阶段] move_to_cartesian 失败(工作空间检查), 总耗时 {time.time() - t_move_start:.2f}s")
                return False
        logger.info(f"[阶段] 工作空间检查 完成, 耗时 {time.time() - t_workspace:.2f}s")

        # 限位裁剪
        for j in range(NUM_JOINTS):
            lo, hi = JOINT_LIMITS_RAD[j]
            target[j] = np.clip(target[j], lo + 0.05, hi - 0.05)

        # FK 验证
        fk = self.robot.compute_forward_kinematics(arm, list(target))
        if fk:
            pos, euler = fk
            logger.info(
                f"FK验证: ({pos.x:.4f}, {pos.y:.4f}, {pos.z:.4f})m, "
                f"姿态=({np.degrees(euler.x):.1f}°, {np.degrees(euler.y):.1f}°, {np.degrees(euler.z):.1f}°)"
            )

        # 根据最大关节变化量自适应插值点数（每度 1 个点，最少 30）
        max_delta_deg = np.max(np.abs(np.degrees(target - current)))
        num_points = max(30, int(max_delta_deg / 2.0))

        # z_floor 不再自动启用，仅在调用方显式传入时生效
        # （网络 SDK 下逐点 FK 检测太慢，由调用方在抓取-放置阶段按需启用）

        # 插值 → 时间参数化 → 验证
        t_plan = time.time()
        logger.info("[阶段] 轨迹生成(插值+时间参数化) 开始")
        use_cartesian = linear and not position_only
        if use_cartesian:
            # 笛卡尔空间直线插值：保持姿态不变，走直线
            fk_func = self.make_fk_func()
            current_pose = fk_func(current)
            if current_pose is None:
                logger.info("无法获取当前位姿，回退到关节空间插值")
                use_cartesian = False
            else:
                current_pose = np.array(current_pose, dtype=float)
                target_pose = np.array([x, y, z, rx, ry, rz])
                # 笛卡尔插值点数按距离计算（每 5mm 一个点，最少 10）
                cart_dist = np.linalg.norm(target_pose[:3] - current_pose[:3])
                cart_num = max(10, int(cart_dist / 0.005) + 1)
                cart_ik = WeightedIK(fk_func)
                cart_interp = CartesianInterpolator(cart_ik, fk_func)

                # 生成臂型角平滑曲线，保持 J3 连续
                psi_profile = None
                try:
                    ac = self._get_arm_angle_computer()
                    if ac is not None:
                        from ..lbot_catch.arm_angle import ArmAnglePlanner
                        psi_start = ac.compute_swivel_angle(current)
                        psi_end = self._last_psi.get(arm, psi_start)  # 保持与上段连续
                        psi_profile = ArmAnglePlanner(ac).plan_smooth(
                            psi_start, psi_end, cart_num)
                except Exception:
                    pass

                # 检测姿态变化量，大姿态变化时用解耦插值
                from ..lbot_catch.math_utils import orientation_error_axis_angle
                ori_change = np.degrees(np.linalg.norm(
                    orientation_error_axis_angle(current_pose[3:], target_pose[3:])
                ))

                if ori_change > 30.0:
                    logger.info(
                        f"笛卡尔解耦插值: {cart_num} 个点, 距离={cart_dist * 1000:.0f}mm, "
                        f"姿态变化={ori_change:.1f}°..."
                    )
                    decoupled = DecoupledInterpolator(cart_ik, fk_func)
                    raw, ik_reports = decoupled.interpolate(
                        current_pose, target_pose, current,
                        position_points=cart_num, blend_ratio=0.15,
                    )
                else:
                    logger.info(
                        f"笛卡尔直线插值: {cart_num} 个点, 距离={cart_dist * 1000:.0f}mm..."
                    )
                    raw, ik_reports = cart_interp.interpolate(
                        current_pose,
                        target_pose,
                        current,
                        num_points=cart_num,
                        psi_profile=psi_profile,
                        use_fast=False,
                    )
                n_fail = sum(1 for r in ik_reports if not r.get("success", True))
                if n_fail > 0:
                    logger.warning(
                        f"笛卡尔插值: {n_fail}/{len(ik_reports)} 点IK失败（已插值修补）"
                    )

        if not use_cartesian:
            interp = JointSpaceInterpolator()
            raw = interp.interpolate(current, target, num_points=num_points)

        # z_floor / x_floor / y_floor 后处理：修正关节空间插值中的位置偏离
        if not use_cartesian and (
            z_floor is not None or x_floor is not None or y_floor is not None
        ):
            t_floor = time.time()
            raw = self._apply_floor_limits(
                raw, z_floor, x_floor, rx, ry, rz, y_floor=y_floor
            )
            logger.info(f"[阶段] floor限制修正 完成, 耗时 {time.time() - t_floor:.2f}s")

        if use_cartesian:
            logger.info(f"第一阶段插值点数(笛卡尔插值结果): {raw.num_points}")
        else:
            logger.info(f"第一阶段插值点数(关节角插值结果): {raw.num_points}")

        # S-curve 时间参数化
        # 关节空间线性插值的中间点不提供额外信息（全在直线上），
        # 如果没有 floor 修正，只传起点和终点给 S-curve，
        # 避免逐段零速度起止导致的"抽筋"
        if not use_cartesian and z_floor is None and x_floor is None and y_floor is None:
            # 无 floor 修正：只用起点和终点，S-curve 生成平滑轨迹
            two_point = Trajectory(mode=raw.mode)
            two_point.append(TrajectoryPoint(time=0.0, joints=current.copy()))
            two_point.append(TrajectoryPoint(time=1.0, joints=target.copy()))
            param = SCurveTimeParameterization(
                vel_scale=vel_scale, accel_scale=accel_scale
            )
            timed = param.apply(two_point)
        else:
            param = SCurveTimeParameterization(
                vel_scale=vel_scale, accel_scale=accel_scale
            )
            timed = param.apply(raw)
        logger.info(f"[阶段] 轨迹生成(插值+时间参数化) 完成, 耗时 {time.time() - t_plan:.2f}s")

        # 验证
        if not skip_validation:
            t_validate = time.time()
            logger.info("[阶段] 轨迹验证 开始")
            validator = TrajectoryValidator(
                singularity_detector=self._get_singularity_detector(),
                arm_angle_computer=self._get_arm_angle_computer(),
            )
            result = validator.validate(timed, check_singularity=False, check_arm_angle=True)
            logger.info(
                f"轨迹: {timed.num_points}点, {timed.total_time:.2f}s, {result.summary()}"
            )
            if not result.valid:
                logger.error("轨迹验证失败")
                logger.info(f"[阶段] 轨迹验证 失败, 耗时 {time.time() - t_validate:.2f}s")
                logger.info(f"[阶段] move_to_cartesian 失败(轨迹验证), 总耗时 {time.time() - t_move_start:.2f}s")
                return False
            logger.info(f"[阶段] 轨迹验证 完成, 耗时 {time.time() - t_validate:.2f}s")
        else:
            logger.info(f"轨迹: {timed.num_points}点, {timed.total_time:.2f}s (跳过验证)")

        if plan_only:
            key = plan_key if plan_key else label
            if self._is_xcore_backend() and not self._xcore_use_stream():
                direct_speed = max(0.05, min(float(vel_scale), 1.0))
                direct_accel = max(0.05, min(float(accel_scale), 1.0))
                self._planned_trajectories[key] = {
                    "mode": "direct_joint_target",
                    "target": target.copy(),
                    "label": label,
                    "speed": direct_speed,
                    "accel": direct_accel,
                }
            else:
                self._planned_trajectories[key] = {
                    "mode": "stream",
                    "trajectory": timed,
                    "target": target.copy(),
                    "label": label,
                }
            self._last_target_joints[arm] = target
            try:
                ac = self._get_arm_angle_computer()
                if ac is not None:
                    self._last_psi[arm] = ac.compute_swivel_angle(target)
            except Exception:
                pass
            logger.info(
                f"[阶段] 预规划缓存完成 key={key}: "
                f"{timed.num_points}点, {timed.total_time:.2f}s"
            )
            logger.info(f"[阶段] move_to_cartesian 预规划结束, 总耗时 {time.time() - t_move_start:.2f}s")
            return True

        # 确认
        if confirm and not self._auto_confirm:
            if not self._confirm_execution(timed, f"笛卡尔运动 → {label}"):
                print("已取消")
                logger.info(f"[阶段] move_to_cartesian 已取消, 总耗时 {time.time() - t_move_start:.2f}s")
                return False

        if self._is_xcore_backend() and not self._xcore_use_stream():
            t_execute = time.time()
            direct_speed = max(0.05, min(float(vel_scale), 1.0))
            direct_accel = max(0.05, min(float(accel_scale), 1.0))
            logger.info(
                "[阶段] 轨迹执行(直达关节目标) 开始 "
                f"(xCore稳定模式, speed={direct_speed:.3f}, accel={direct_accel:.3f})"
            )
            ok = self.robot.move_to_joint_target(
                arm,
                list(target),
                speed=direct_speed,
                accel=direct_accel,
                block=True,
            )
            if not ok:
                logger.error("直达关节目标执行失败: SDK move_to_joint_target 返回失败")
                return False
            logger.info(f"[阶段] 轨迹执行(直达关节目标) 完成, 耗时 {time.time() - t_execute:.2f}s")
            self._sync_last_target_joints_after_sdk_joint_move(arm, target)
            logger.info(f"[阶段] move_to_cartesian 完成, 总耗时 {time.time() - t_move_start:.2f}s")
            return True

        # 执行
        t_execute = time.time()
        logger.info("[阶段] 轨迹执行(StreamExecutor) 开始")
        logger.info("开始执行轨迹...")
        executor = StreamExecutor(self.robot, arm, config=stream_config)
        report = executor.execute(timed)
        logger.info(
            f"执行完成: {report['points_sent']}点, "
            f"{report.get('actual_duration', 0):.2f}s"
        )
        if report.get("points_sent", 0) <= 0:
            logger.error(f"轨迹下发失败: 没有成功发送任何轨迹点, errors={report.get('errors', [])}")
            return False
        if report.get("errors"):
            logger.warning(
                f"轨迹执行存在下发错误({len(report['errors'])}): "
                f"{report['errors'][:3]}"
            )
        logger.info(f"[阶段] 轨迹执行(StreamExecutor) 完成, 耗时 {time.time() - t_execute:.2f}s")

        # 记录目标关节角，供下次运动使用
        self._last_target_joints[arm] = target
        try:
            ac = self._get_arm_angle_computer()
            if ac is not None:
                self._last_psi[arm] = ac.compute_swivel_angle(target)
        except Exception:
            pass
        time.sleep(0.3)  # 等待 UDP 状态回调更新
        logger.info(f"[阶段] move_to_cartesian 完成, 总耗时 {time.time() - t_move_start:.2f}s")
        return True

    def move_joint_sequence(
        self,
        target_joint_sequence_deg,
        label=None,
        vel_scale=0.4,
        accel_scale=0.4,
        zone_mm=0,
    ) -> bool:
        arm = self.arm_enum
        seq = [np.radians(np.array(q_deg, dtype=float)) for q_deg in target_joint_sequence_deg]
        if not seq:
            print("空关节序列")
            return False

        from ..lbot_catch.config import JOINT_LIMITS_RAD as JL
        clipped = []
        for target in seq:
            q = target.copy()
            for j in range(len(q)):
                lo, hi = JL[j]
                q[j] = np.clip(q[j], lo + 0.02, hi - 0.02)
            clipped.append(q)

        if label is None:
            label = f"关节序列运动({len(clipped)}点)"
        print(f"\n--- {label} ---")

        if self._is_xcore_backend() and not self._xcore_use_stream():
            direct_speed = max(0.05, min(float(vel_scale), 1.0))
            direct_accel = max(0.05, min(float(accel_scale), 1.0))
            print(
                "[xCore稳定模式] 使用 SDK move_joint_sequence_target 连续执行 "
                f"(speed={direct_speed:.3f}, accel={direct_accel:.3f}, zone_mm={int(zone_mm)})"
            )
            success = self.robot.move_joint_sequence_target(
                arm,
                [list(q) for q in clipped],
                speed=direct_speed,
                accel=direct_accel,
                zone_mm=int(zone_mm),
                block=True,
            )
            if not success:
                print("SDK move_joint_sequence_target 执行失败")
                return False
            self._sync_last_target_joints_after_sdk_joint_move(arm, clipped[-1])
            return True

        print("当前后端不支持关节序列直达执行")
        return False

    # ----------------------------------------------------------
    # 6.1) 运动执行主接口（关节空间）
    # ----------------------------------------------------------

    def move_to_joints(
        self,
        target_joints_deg,
        label=None,
        vel_scale=0.4,
        accel_scale=0.4,
        confirm=True,
        skip_validation=False,
        stream_config=None,
    ) -> bool:
        """直接关节空间运动 — 不经过 IK，适用于回到已知关节构型

        执行阶段:
          1. 目标关节角限位裁剪
          2. 关节插值 + S 曲线时间参数化
          3. 轨迹验证（可跳过）
          4. 确认并执行

        参数:
            target_joints_deg: 目标关节角（度），长度 7 的列表/数组
            label: 运动标签（用于日志）
            vel_scale: 速度缩放 (0~1)
            accel_scale: 加速度缩放 (0~1)
            confirm: 是否需要用户确认
            skip_validation: 跳过奇异性/臂型角验证（小幅度低速运动可用）
            stream_config: 自定义 StreamConfig，None 使用默认

        返回:
            True 成功, False 失败
        """
        arm = self.arm_enum
        target = np.radians(np.array(target_joints_deg, dtype=float))

        # 限位裁剪（无论走哪条执行路径都先做）
        from ..lbot_catch.config import JOINT_LIMITS_RAD as JL
        for j in range(len(target)):
            lo, hi = JL[j]
            target[j] = np.clip(target[j], lo + 0.02, hi - 0.02)

        if label is None:
            label = f"关节运动 → {np.round(target_joints_deg, 1)}"
        print(f"\n--- {label} ---")

        # 预热/预运动：优先使用 SDK 原生 move_joint。
        # 这样即使本地状态缓存与真实机械臂位置不同，也能从真实当前位姿平滑起步。
        label_lower = str(label).lower()
        use_sdk_joint_move = (
            str(label).startswith("pre_motion")
            or ("prewarm" in label_lower)
            or ("safe_joint_warmup" in label_lower)
        )
        if use_sdk_joint_move and self.robot is not None:
            sdk_speed = max(0.05, min(float(vel_scale), 1.0))
            sdk_accel = max(0.05, min(float(accel_scale), 1.0))
            print(
                f"预热运动使用 SDK 原生 move_joint: "
                f"speed={sdk_speed:.3f} rad/s, accel={sdk_accel:.3f} rad/s²"
            )
            success = self.robot.move_to_joint_target(
                arm, list(target), speed=sdk_speed, accel=sdk_accel, block=True
            )
            if not success:
                print("SDK move_joint 执行失败")
                return False

            self._last_target_joints[arm] = target.copy()
            try:
                ac = self._get_arm_angle_computer()
                if ac is not None:
                    self._last_psi[arm] = ac.compute_swivel_angle(target)
            except Exception:
                pass
            time.sleep(0.2)
            print("SDK 预热完成")
            return True

        current = self.get_current_joints()
        if current is None:
            print("  无法获取当前关节角")
            return False
        print(f"当前关节角 (度): {np.degrees(current).round(1)}")
        print(f"目标关节角 (度): {np.round(target_joints_deg, 1)}")

        # xCore 稳定模式：关节指令直接下发到 SDK。
        # 不再套用 StreamExecutor 前的笛卡尔速度保护（该保护对 xCore 直达路径过于保守）。
        if self._is_xcore_backend() and not self._xcore_use_stream():
            direct_speed = max(0.08, min(float(vel_scale), 1.0))
            direct_accel = max(0.08, min(float(accel_scale), 1.0))
            print(
                "[xCore稳定模式] 关节直达执行 "
                f"(speed={direct_speed:.3f}, accel={direct_accel:.3f})"
            )
            success = self.robot.move_to_joint_target(
                arm,
                list(target),
                speed=direct_speed,
                accel=direct_accel,
                block=True,
            )
            if not success:
                print("SDK move_to_joint_target 执行失败")
                return False
            self._sync_last_target_joints_after_sdk_joint_move(arm, target)
            return True

        # 根据最大关节变化量自适应插值点数
        max_delta_deg = np.max(np.abs(np.degrees(target - current)))
        num_points = max(30, int(max_delta_deg / 2.0))
        print(f"最大关节变化: {max_delta_deg:.1f}°, 插值 {num_points} 点")

        # 插值
        interp = JointSpaceInterpolator()
        raw = interp.interpolate(current, target, num_points=num_points)

        # S-curve 时间参数化
        # 关节空间线性插值只需起点和终点，S-curve 内部按 50Hz 采样
        two_point = Trajectory(mode=raw.mode)
        two_point.append(TrajectoryPoint(time=0.0, joints=current.copy()))
        two_point.append(TrajectoryPoint(time=1.0, joints=target.copy()))
        param = SCurveTimeParameterization(
            vel_scale=vel_scale, accel_scale=accel_scale
        )
        timed = param.apply(two_point)

        # 笛卡尔速度保护（轻量级：仅 2 次 SDK FK，~500ms）
        # 关节空间插值在笛卡尔空间是弯曲路径，实际路径长度 ≈ 直线距离 × 1.5~3
        # S-curve 峰值速度 ≈ 平均速度 × 2，综合安全系数取 4
        MAX_CART_VEL = 0.08  # m/s，笛卡尔速度上限（保守值）
        SAFETY_FACTOR = 4.0  # 弯曲路径 + S-curve 峰值的综合安全系数
        fk_func = self.make_fk_func()
        if fk_func is not None:
            pose_start = fk_func(current)
            pose_end = fk_func(target)
            if pose_start is not None and pose_end is not None:
                cart_dist = np.linalg.norm(pose_end[:3] - pose_start[:3])
                if cart_dist > 0.005 and timed.total_time > 0.01:
                    est_peak_vel = (cart_dist / timed.total_time) * SAFETY_FACTOR
                    if est_peak_vel > MAX_CART_VEL:
                        ratio = MAX_CART_VEL / est_peak_vel
                        new_vel_scale = vel_scale * ratio
                        new_vel_scale = max(new_vel_scale, 0.02)
                        print(f"笛卡尔速度保护: Δ={cart_dist*100:.1f}cm, "
                              f"est_peak={est_peak_vel:.3f}m/s, "
                              f"vel_scale {vel_scale:.2f} → {new_vel_scale:.3f}")
                        vel_scale = new_vel_scale
                        param2 = SCurveTimeParameterization(
                            vel_scale=new_vel_scale, accel_scale=new_vel_scale
                        )
                        timed = param2.apply(two_point)

        # 验证
        if not skip_validation:
            validator = TrajectoryValidator(
                singularity_detector=self._get_singularity_detector(),
                arm_angle_computer=self._get_arm_angle_computer(),
            )
            result = validator.validate(timed, check_singularity=False, check_arm_angle=True)
            print(
                f"轨迹: {timed.num_points}点, {timed.total_time:.2f}s, {result.summary()}"
            )
            if not result.valid:
                print("轨迹验证失败")
                return False
        else:
            print(f"轨迹: {timed.num_points}点, {timed.total_time:.2f}s (跳过奇异性验证)")

        # 确认
        if confirm and not self._auto_confirm:
            if not self._confirm_execution(timed, label):
                print("已取消")
                return False

        if self._is_xcore_backend() and not self._xcore_use_stream():
            direct_speed = max(0.05, min(float(vel_scale), 1.0))
            direct_accel = max(0.05, min(float(accel_scale), 1.0))
            print(
                "[xCore稳定模式] 使用 SDK move_to_joint_target 直达执行 "
                f"(speed={direct_speed:.3f}, accel={direct_accel:.3f})"
            )
            success = self.robot.move_to_joint_target(
                arm,
                list(target),
                speed=direct_speed,
                accel=direct_accel,
                block=True,
            )
            if not success:
                print("SDK move_to_joint_target 执行失败")
                return False
            self._sync_last_target_joints_after_sdk_joint_move(arm, target)
            return True

        # 执行
        executor = StreamExecutor(self.robot, arm, config=stream_config)
        report = executor.execute(timed)
        print(
            f"执行完成: {report['points_sent']}点, "
            f"{report.get('actual_duration', 0):.2f}s"
        )
        if report.get("points_sent", 0) <= 0:
            print(f"轨迹下发失败: 没有成功发送任何轨迹点, errors={report.get('errors', [])}")
            return False
        if report.get("errors"):
            print(f"轨迹执行存在下发错误({len(report['errors'])}): {report['errors'][:3]}")

        self._last_target_joints[arm] = target
        try:
            ac = self._get_arm_angle_computer()
            if ac is not None:
                self._last_psi[arm] = ac.compute_swivel_angle(target)
        except Exception:
            pass
        time.sleep(0.3)  # 等待 UDP 状态回调更新
        return True

    # ----------------------------------------------------------
    # 7.2) 轨迹后处理（floor 限制修正）
