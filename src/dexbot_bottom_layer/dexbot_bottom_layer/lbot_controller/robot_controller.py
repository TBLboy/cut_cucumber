"""
lbot_planner/robot_controller.py - 机器人轨迹控制器

封装连接、状态读取、IK 求解、笛卡尔运动等功能，
供外部代码（测试脚本、应用程序）直接调用。

用法:
    from lbot_planner.robot_controller import RobotController

    ctrl = RobotController("192.168.10.21", arm="right")
    ctrl.connect()
    ctrl.move_to_cartesian((0.30, -0.10, -0.20))
    ctrl.move_to_cartesian((0.25, 0.10, -0.20), orientation=(rx, ry, rz))
    ctrl.disconnect()

作者: Bryntt
"""

import sys
import os
import io
import time
import contextlib
import subprocess
import logging
import numpy as np
import yaml
from typing import Optional, Tuple, Union, List

logger = logging.getLogger(__name__)
if not logger.handlers:
    logging.basicConfig(level=logging.INFO, format='[%(name)s] %(message)s')

from ..lbot_catch.arm_api.Python.lbot.lbot_robot import LbotRobot, LbotArm, LbotPosition, LbotEuler
from ..lbot_catch.arm_api.Python.lbot.lbot_api import api as lbot_api
from ..lbot_catch.config import NUM_JOINTS, JOINT_LIMITS_RAD, WorkspaceConfig, ToolOffsetConfig
from ..lbot_catch.weighted_ik import WeightedIK
from ..lbot_catch.trajectory_interpolator import JointSpaceInterpolator, CartesianInterpolator, DecoupledInterpolator, Trajectory, TrajectoryPoint
from ..lbot_catch.trajectory_validator import TrajectoryValidator
from ..lbot_catch.s_curve_time_parameterization import SCurveTimeParameterization
from ..lbot_catch.stream_executor import StreamExecutor
from ..lbot_catch.tool_offset_utils import (
    extract_tool_offset,
    get_tool_offset_candidate_paths,
    resolve_grasp_orientation_hint,
)


class RobotController:
    """机器人轨迹控制器 — 封装连接、状态、IK、运动全流程"""

    def __init__(self, ip: str = "192.168.10.21", arm: str = "right"):
        """
        参数:
            ip: 机器人 IP 地址
            arm: "left" 或 "right"
        """
        self.ip = ip
        self.arm = arm  # "left" / "right"
        self.arm_enum = LbotArm.LEFT_ARM if arm == "left" else LbotArm.RIGHT_ARM
        self.robot: Optional[LbotRobot] = None
        self.hand: Optional["HandController"] = None
        self._state_available = False
        self._last_target_joints = {}  # {LbotArm: np.ndarray}
        self._auto_confirm = False  # 为 True 时跳过用户确认提示
        self._singularity_detector = None
        self._arm_angle_computer = None
        self._last_psi = {}  # {LbotArm: float} 上一段终点臂型角
        self._zero_state_epsilon_deg = 0.5
        self._state_mismatch_threshold_deg = 5.0
        self._external_sync_stability_deg = 1.0
        self._external_sync_sample_interval_s = 0.03
        self._external_sync_samples = 3
        # IK 平衡参数（可达率与响应速度折中）
        self._ik_grid_fast_iter = 40
        self._ik_grid_num_seeds = 6
        self._ik_grid_timeout_s = 6.0
        self._ik_pos_random_seeds = 8
        self._ik_nearby_radius_m = 0.10
        self._ik_nearby_num_shells = 8
        self._ik_nearby_timeout_full_s = 6.0
        self._ik_nearby_timeout_pos_s = 4.0
        self._ik_relaxed_extra_seeds = 6
        self._planned_trajectories = {}

        # 工具偏移：TCP → 抓取工作点（先尝试加载标定文件）
        self._load_tool_offset()
        self._T_tcp_grasp = self._build_T_tcp_grasp()
        self._T_grasp_tcp = np.linalg.inv(self._T_tcp_grasp)

    def _is_near_zero_joints(self, joints: np.ndarray) -> bool:
        """判断关节角是否接近全零（启动阶段常见的无效状态）。"""
        return np.max(np.abs(np.degrees(joints))) < self._zero_state_epsilon_deg

    def _read_joints_from_robot_state(self, arm: LbotArm) -> Optional[np.ndarray]:
        """从 SDK 高级状态回调读取关节角（弧度）。"""
        if self.robot is None:
            return None
        joints = self.robot.get_joint_positions(arm)
        if joints is None:
            return None
        return np.array(joints, dtype=float)

    def _read_joints_from_api_state(self, arm: LbotArm) -> Optional[np.ndarray]:
        """从底层 API 状态读取关节角（弧度）。"""
        state = lbot_api.get_current_state()
        if state is None:
            return None
        arm_state = state.left_arm if arm == LbotArm.LEFT_ARM else state.right_arm
        joints = [arm_state.joint_position[i] for i in range(NUM_JOINTS)]
        if any(j != 0.0 for j in joints):
            return np.array(joints, dtype=float)
        return None

    def _accept_external_reposition(
        self, arm: LbotArm, candidate: np.ndarray, source_label: str, reader
    ) -> bool:
        """检测并接受外部（例如网页 UI）手动运动后的真实关节状态。"""
        # 全零数据优先按占位处理，避免误将启动占位当作真实状态
        if self._is_near_zero_joints(candidate):
            return False

        samples = [candidate.copy()]
        for _ in range(self._external_sync_samples - 1):
            time.sleep(self._external_sync_sample_interval_s)
            nxt = reader(arm)
            if nxt is None or self._is_near_zero_joints(nxt):
                return False
            samples.append(nxt.copy())

        ref = samples[-1]
        max_jitter_deg = max(
            np.max(np.abs(np.degrees(s - ref))) for s in samples[:-1]
        ) if len(samples) > 1 else 0.0
        if max_jitter_deg > self._external_sync_stability_deg:
            return False

        if arm in self._last_target_joints:
            delta_deg = np.max(
                np.abs(np.degrees(ref - self._last_target_joints[arm]))
            )
            if delta_deg <= self._state_mismatch_threshold_deg:
                return False
            print(
                f"  [状态] 检测到外部手动运动（{source_label}稳定），"
                f"与缓存偏差 {delta_deg:.1f}°，已重同步"
            )

        self._last_target_joints[arm] = ref
        return True

    def _process_joint_feedback(
        self, arm: LbotArm, arr: np.ndarray, source_label: str, reader
    ) -> np.ndarray:
        """统一处理状态反馈与缓存的一致性。"""
        if self._is_near_zero_joints(arr):
            # 启动瞬间 SDK 可能返回全零占位数据：
            # - 若有更可信的非零缓存，优先用缓存避免首段跳变
            # - 若没有可用缓存（例如真实零位开机），接受全零并继续
            if arm in self._last_target_joints:
                last = self._last_target_joints[arm]
                if not self._is_near_zero_joints(last):
                    print("  [状态] 收到全零关节占位，使用上次运动目标缓存")
                    return last.copy()
            print("  [状态] 当前关节为零位，接受全零状态")
            self._last_target_joints[arm] = arr
            return arr

        if arm in self._last_target_joints:
            delta = np.max(np.abs(np.degrees(arr - self._last_target_joints[arm])))
            if delta > self._state_mismatch_threshold_deg:
                # 可能是过时反馈，也可能是外部手动挪动。先短时复采样确认。
                if self._accept_external_reposition(arm, arr, source_label, reader):
                    return self._last_target_joints[arm].copy()
                print(
                    f"  [状态] {source_label} 数据疑似过时（偏差 {delta:.1f}°），"
                    "使用运动目标缓存"
                )
                return self._last_target_joints[arm].copy()

        self._last_target_joints[arm] = arr
        return arr

    @staticmethod
    def _build_T_tcp_grasp():
        """构建 TCP → 抓取工作点的 4x4 固定变换矩阵"""
        T = np.eye(4)
        T[0, 3] = ToolOffsetConfig.X_OFFSET
        T[1, 3] = ToolOffsetConfig.Y_OFFSET
        T[2, 3] = ToolOffsetConfig.Z_OFFSET
        return T

    def _grasp_to_tcp_pose(self, position, orientation):
        """将抓取工作点位姿反算为 TCP 位姿。

        T_base_tcp = T_base_grasp @ inv(T_tcp_grasp)

        Args:
            position: (x, y, z) 抓取工作点位置（米）
            orientation: (rx, ry, rz) 抓取工作点姿态（弧度，XYZ 内旋）

        Returns:
            (tcp_pos, tcp_ori): 元组，各为 (x,y,z) 和 (rx,ry,rz)
        """
        from ..lbot_catch.math_utils import euler_to_rotmat, rotmat_to_quat, quat_to_euler

        T_base_grasp = np.eye(4)
        T_base_grasp[:3, :3] = euler_to_rotmat(orientation)
        T_base_grasp[:3, 3] = np.array(position)

        T_base_tcp = T_base_grasp @ self._T_grasp_tcp

        tcp_pos = tuple(T_base_tcp[:3, 3])
        tcp_ori = tuple(quat_to_euler(rotmat_to_quat(T_base_tcp[:3, :3])))
        return tcp_pos, tcp_ori

    def _tcp_to_grasp_pose(self, tcp_pose_6d):
        """将 TCP 位姿 [x,y,z,rx,ry,rz] 转换为抓取工作点位姿。

        T_base_grasp = T_base_tcp @ T_tcp_grasp

        Args:
            tcp_pose_6d: [x, y, z, rx, ry, rz]

        Returns:
            numpy array [x, y, z, rx, ry, rz] 抓取工作点位姿
        """
        from ..lbot_catch.math_utils import euler_to_rotmat, rotmat_to_quat, quat_to_euler

        T_base_tcp = np.eye(4)
        T_base_tcp[:3, :3] = euler_to_rotmat(tcp_pose_6d[3:6])
        T_base_tcp[:3, 3] = tcp_pose_6d[:3]

        T_base_grasp = T_base_tcp @ self._T_tcp_grasp

        grasp_pose = np.zeros(6)
        grasp_pose[:3] = T_base_grasp[:3, 3]
        grasp_pose[3:6] = quat_to_euler(rotmat_to_quat(T_base_grasp[:3, :3]))
        return grasp_pose

    def _get_singularity_detector(self):
        if self._singularity_detector is None:
            from ..lbot_catch.singularity import SingularityDetector
            fk_func = self.make_fk_func()
            if fk_func is not None:
                self._singularity_detector = SingularityDetector(fk_func)
        return self._singularity_detector

    def _get_arm_angle_computer(self):
        if self._arm_angle_computer is None:
            from ..lbot_catch.arm_angle import ArmAngleComputer
            from ..lbot_catch.config import ArmAngleConfig
            fk_func = self.make_fk_func()
            if fk_func is not None:
                self._load_arm_geometry()
                self._arm_angle_computer = ArmAngleComputer(fk_func)
        return self._arm_angle_computer

    def _load_arm_geometry(self):
        """从标定文件加载臂型角几何参数到 ArmAngleConfig"""
        from ..lbot_catch.config import ArmAngleConfig
        if ArmAngleConfig.CALIBRATED:
            return  # 已加载过
        yaml_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))), "config", "arm_geometry.yaml")
        if not os.path.exists(yaml_path):
            return
        try:
            with open(yaml_path, 'r') as f:
                data = yaml.safe_load(f)
            geo = data.get('arm_geometry', {})
            if geo.get('calibrated'):
                ArmAngleConfig.SHOULDER_POSITION = np.array(geo['shoulder_position'])
                ArmAngleConfig.UPPER_ARM_LENGTH = float(geo['upper_arm_length'])
                ArmAngleConfig.FOREARM_LENGTH = float(geo['forearm_length'])
                ArmAngleConfig.CALIBRATED = True
                print(f"✓ 臂型角几何参数已加载: 大臂={ArmAngleConfig.UPPER_ARM_LENGTH*1000:.1f}mm, "
                      f"前臂={ArmAngleConfig.FOREARM_LENGTH*1000:.1f}mm")
        except Exception as e:
            print(f"⚠ 加载臂型角标定文件失败: {e}")

    def _load_tool_offset(self):
        """从标定文件加载工具偏移参数到 ToolOffsetConfig"""
        candidates = get_tool_offset_candidate_paths(__file__)
        for yaml_path in candidates:
            if not os.path.exists(yaml_path):
                continue
            try:
                with open(yaml_path, 'r') as f:
                    data = yaml.safe_load(f)

                xyz = extract_tool_offset(data, arm=self.arm)
                if xyz is None:
                    continue

                ToolOffsetConfig.X_OFFSET = float(xyz[0])
                ToolOffsetConfig.Y_OFFSET = float(xyz[1])
                ToolOffsetConfig.Z_OFFSET = float(xyz[2])
                ToolOffsetConfig.ENABLED = True
                print(
                    f"✓ 工具偏移已加载[{self.arm}] ({yaml_path}): "
                    f"X={ToolOffsetConfig.X_OFFSET*1000:.1f}mm, "
                    f"Y={ToolOffsetConfig.Y_OFFSET*1000:.1f}mm, "
                    f"Z={ToolOffsetConfig.Z_OFFSET*1000:.1f}mm"
                )
                return
            except Exception as e:
                print(f"⚠ 加载工具偏移标定文件失败 ({yaml_path}): {e}")

    # -----------------------------------------------
    # 连接 / 断开
    # ----------------------------------------------------------

    def connect(self, timeout: float = 10.0) -> bool:
        """连接机器人，返回是否成功"""
        # 检查有线网络
        eth_ok, iface = self._check_ethernet(self.ip)
        if eth_ok:
            print(f"✓ 有线网卡 {iface} 已连接到机器人子网")
        else:
            print("⚠ 未检测到有线直连（UDP 状态数据不可用）")
            print("  将使用运动目标缓存作为关节状态回退")

        self.robot = LbotRobot(self.ip)

        # 连接（抑制状态回调超时警告）
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            success = self.robot.connect(timeout=timeout)
        for line in buf.getvalue().splitlines():
            if "警告" not in line:
                print(line)

        if not success:
            print(f"连接失败 {self.ip}: {self.robot.get_last_error()}")
            return False

        print(f"已连接到 {self.ip}")

        info = self.robot.get_controller_info()
        if info:
            print(f"控制器: {info}")

        # 检测状态数据
        self._detect_state()

        # 初始化灵巧手
        self.init_hand(yaml_file=os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))), "config", "L10_positions.yaml"))
        return True

    def init_hand(self, yaml_file: str = "L10_positions.yaml"):
        """初始化灵巧手控制器"""
        try:
            self.hand = HandController(
                self.robot, hand_type=self.arm, yaml_file=yaml_file
            )
        except Exception as e:
            print(f"⚠ 灵巧手初始化失败: {e}")
            self.hand = None

    def disconnect(self):
        """断开连接"""
        if self.robot is not None:
            self.robot.disconnect()
            self.robot = None
        self.hand = None

    @property
    def is_connected(self) -> bool:
        """是否已连接"""
        return self.robot is not None and self.robot.is_connected()

    # ----------------------------------------------------------
    # 灵巧手控制
    # ----------------------------------------------------------

    def hand_action(self, action_name: str) -> bool:
        """执行灵巧手预定义动作"""
        if self.hand is None:
            print(f"⚠ 灵巧手未初始化，跳过动作: {action_name}")
            return False
        return self.hand.execute_action(action_name)

    def hand_open(self) -> bool:
        """灵巧手张开"""
        return self.hand_action("张开")

    def hand_grasp(self, action: str = "抓取草莓2.0") -> bool:
        """灵巧手抓取"""
        return self.hand_action(action)

    def hand_ready(self) -> bool:
        """灵巧手准备抓握姿态"""
        return self.hand_action("准备抓握")

    def hand_set_position(self, positions: List[int]) -> bool:
        """直接设置灵巧手各手指位置 (10个值)"""
        if self.hand is None:
            print("⚠ 灵巧手未初始化")
            return False
        return self.hand.set_position(positions)

    # ----------------------------------------------------------
    # 状态读取
    # ----------------------------------------------------------

    def get_current_joints(self, arm: LbotArm = None) -> Optional[np.ndarray]:
        """获取当前关节角度（弧度）

        优先级:
          1. robot.get_joint_positions()（需要 UDP 状态回调）
          2. lbot_api.get_current_state()（同样依赖状态监控）
          3. 上次运动目标缓存（无状态数据时的 fallback）
        """
        if arm is None:
            arm = self.arm_enum

        # robot 为 None 时走缓存 fallback，避免空指针崩溃
        if self.robot is None:
            if arm in self._last_target_joints:
                print("  (robot 未连接，使用上次运动目标作为当前关节角)")
                return self._last_target_joints[arm].copy()
            return None

        # 方式1: 高级接口
        arr = self._read_joints_from_robot_state(arm)
        if arr is not None:
            return self._process_joint_feedback(
                arm, arr, source_label="UDP", reader=self._read_joints_from_robot_state
            )

        # 方式2: 底层 API
        arr = self._read_joints_from_api_state(arm)
        if arr is not None:
            return self._process_joint_feedback(
                arm, arr, source_label="API", reader=self._read_joints_from_api_state
            )

        # 方式3: 缓存 fallback
        if arm in self._last_target_joints:
            if self._state_available:
                print("  ⚠ 状态数据中断，使用上次运动目标作为当前关节角")
            else:
                print("  (无状态数据，使用上次运动目标作为当前关节角)")
            return self._last_target_joints[arm].copy()

        return None

    def get_pose_from_joints_fk(
        self, joints, arm: LbotArm = None
    ) -> Optional[np.ndarray]:
        """由关节角（rad）经 FK 得到法兰位姿，与 get_current_joints 输出严格一致。"""
        if arm is None:
            arm = self.arm_enum
        if self.robot is None or joints is None:
            return None
        j = np.array(joints, dtype=float).reshape(-1)
        if j.size != NUM_JOINTS:
            return None
        fk = self.robot.compute_forward_kinematics(arm, list(j.flat))
        if fk is None:
            return None
        pos, euler = fk
        return np.array([pos.x, pos.y, pos.z, euler.x, euler.y, euler.z])

    def get_current_pose(self, arm: LbotArm = None) -> Optional[np.ndarray]:
        """获取当前末端位姿 [x,y,z,rx,ry,rz]（TCP 法兰盘坐标系）"""
        if arm is None:
            arm = self.arm_enum

        if self.robot is None:
            return None

        # 方式1: 高级接口
        result = self.robot.get_cartesian_pose(arm)
        if result is not None:
            pos, euler = result
            return np.array([pos.x, pos.y, pos.z, euler.x, euler.y, euler.z])

        # 方式2: 用当前关节角做 FK
        joints = self.get_current_joints(arm)
        if joints is not None:
            fk = self.robot.compute_forward_kinematics(arm, list(joints))
            if fk is not None:
                pos, euler = fk
                return np.array([pos.x, pos.y, pos.z, euler.x, euler.y, euler.z])
        return None

    def get_current_grasp_pose(self, arm: LbotArm = None) -> Optional[np.ndarray]:
        """获取当前抓取工作点位姿 [x,y,z,rx,ry,rz]。

        当 ToolOffsetConfig.ENABLED 时返回工作点位姿，否则等同于 get_current_pose。
        """
        tcp_pose = self.get_current_pose(arm)
        if tcp_pose is None:
            return None
        if ToolOffsetConfig.ENABLED:
            return self._tcp_to_grasp_pose(tcp_pose)
        return tcp_pose

    def make_fk_func(self, arm: LbotArm = None):
        """创建正运动学函数（供 WeightedIK 使用）"""
        if arm is None:
            arm = self.arm_enum
        robot = self.robot

        def fk_func(joints_rad):
            result = robot.compute_forward_kinematics(arm, list(joints_rad))
            if result is None:
                return None
            pos, euler = result
            return np.array([pos.x, pos.y, pos.z, euler.x, euler.y, euler.z])

        return fk_func

    # ----------------------------------------------------------
    # IK 辅助
    # ----------------------------------------------------------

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
    # 笛卡尔运动（核心接口）
    # ----------------------------------------------------------

    def clear_planned_trajectories(self):
        """清空已缓存的预规划轨迹。"""
        self._planned_trajectories.clear()

    def execute_planned_trajectory(self, plan_key: str, stream_config=None) -> bool:
        """执行预先缓存的轨迹。"""
        if plan_key not in self._planned_trajectories:
            logger.error(f"未找到预规划轨迹: key={plan_key}")
            return False

        arm = self.arm_enum
        plan = self._planned_trajectories[plan_key]
        timed = plan["trajectory"]
        target = np.array(plan["target"], dtype=float)

        t0 = time.time()
        logger.info(f"[阶段] 执行预规划轨迹 开始 key={plan_key}")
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
    ) -> bool:
        """通用笛卡尔运动：IK → 插值 → 时间参数化 → 验证 → StreamExecutor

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

        # 工具偏移：将抓取工作点位姿反算为 TCP 位姿
        if ToolOffsetConfig.ENABLED:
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
            self._planned_trajectories[key] = {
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

    # ----------------------------------------------------------
    # 关节空间直接运动（无需 IK）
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

        # 执行
        executor = StreamExecutor(self.robot, arm, config=stream_config)
        report = executor.execute(timed)
        print(
            f"执行完成: {report['points_sent']}点, "
            f"{report.get('actual_duration', 0):.2f}s"
        )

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
    # z_floor / x_floor 后处理
    # ----------------------------------------------------------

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
    # IK 求解内部方法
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

    def reachability_check(
        self, targets, orientation=None, ori_tolerance=None, position_only=False
    ):
        """批量可达性预检查 — 在执行前测试所有目标点

        参数:
            targets: 目标点列表，每个元素为 (x,y,z) 或 LbotPosition
            orientation: 固定姿态 LbotEuler 或 (rx,ry,rz)，None=(0,0,0)
            ori_tolerance: 姿态容差（度），None=严格匹配
            position_only: True 时只检查位置可达性

        返回:
            dict: {
                'total': 总点数,
                'reachable': 可达点数,
                'unreachable': 不可达点数,
                'reachable_rate': 可达率 (0~1),
                'results': [(index, position, reachable, method), ...],
                'unreachable_indices': [不可达点的索引列表],
            }
        """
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

        current = self.get_current_joints()
        if current is None:
            current = np.zeros(NUM_JOINTS)

        fk_func = self.make_fk_func()
        ik_solver = WeightedIK(fk_func)

        results = []
        reachable_count = 0
        unreachable_indices = []

        print(f"\n=== 可达性预检查: {len(targets)} 个目标点 ===")
        if ori_tolerance is not None:
            if hasattr(ori_tolerance, "__len__") and len(ori_tolerance) == 3:
                tol_str = f"Rx±{ori_tolerance[0]:.0f}° Ry±{ori_tolerance[1]:.0f}° Rz±{ori_tolerance[2]:.0f}°"
            else:
                tol_str = f"±{ori_tolerance}°"
        else:
            tol_str = "严格匹配"
        print(f"姿态: ({rx:.3f}, {ry:.3f}, {rz:.3f}) rad, 容差: {tol_str}")

        for i, pos in enumerate(targets):
            if isinstance(pos, LbotPosition):
                x, y, z = pos.x, pos.y, pos.z
            else:
                x, y, z = float(pos[0]), float(pos[1]), float(pos[2])

            # 距离检查
            dist = np.sqrt(x * x + y * y + z * z)
            if dist > WorkspaceConfig.MAX_REACH:
                results.append(
                    (
                        i,
                        (x, y, z),
                        False,
                        f"超出臂展({dist * 1000:.0f}mm>{WorkspaceConfig.MAX_REACH * 1000:.0f}mm)",
                    )
                )
                unreachable_indices.append(i)
                continue

            reachable = False
            method = None

            if position_only:
                q = ik_solver.solve_position_only(
                    np.array([x, y, z]), current, pos_tolerance=0.003
                )
                if q is not None:
                    reachable = True
                    method = "position_only"
            else:
                target_pose = np.array([x, y, z, rx, ry, rz])
                # 精确求解
                q = ik_solver.solve(
                    target_pose,
                    current,
                    pos_tolerance=0.001,
                    ori_tolerance=np.radians(1.0),
                )
                if q is not None:
                    reachable = True
                    method = "exact"
                elif ori_tolerance is not None:
                    # 放宽姿态容差（支持标量或分轴 (rx°, ry°, rz°)）
                    if hasattr(ori_tolerance, "__len__") and len(ori_tolerance) == 3:
                        ori_tol_rad = np.radians(ori_tolerance)
                        label = f"relaxed(rx±{ori_tolerance[0]:.0f}°,ry±{ori_tolerance[1]:.0f}°,rz±{ori_tolerance[2]:.0f}°)"
                    else:
                        ori_tol_rad = np.radians(float(ori_tolerance))
                        label = f"relaxed(±{ori_tolerance:.0f}°)"
                    q = ik_solver.solve(
                        target_pose,
                        current,
                        pos_tolerance=0.001,
                        ori_tolerance=ori_tol_rad,
                    )
                    if q is not None:
                        reachable = True
                        method = label

            if reachable:
                reachable_count += 1
                # 用成功的关节角作为下一个点的 seed（连续轨迹更容易收敛）
                current = q
            else:
                unreachable_indices.append(i)

            results.append((i, (x, y, z), reachable, method))

        rate = reachable_count / len(targets) if targets else 0
        print(
            f"\n可达性结果: {reachable_count}/{len(targets)} ({rate * 100:.1f}%) 可达"
        )
        if unreachable_indices:
            print(
                f"不可达点索引: {unreachable_indices[:20]}"
                f"{'...' if len(unreachable_indices) > 20 else ''}"
            )

        return {
            "total": len(targets),
            "reachable": reachable_count,
            "unreachable": len(targets) - reachable_count,
            "reachable_rate": rate,
            "results": results,
            "unreachable_indices": unreachable_indices,
        }

    def find_reachable_placement(
        self,
        shape_offsets,
        orientation=None,
        search_region=None,
        z_fixed=None,
        grid_step=0.02,
        ori_tolerance=None,
        strategy="center_first",
        prep_z=None,
        refine=False,
        max_candidates: int = 5,
    ):
        """在 XY 平面四边形区域内搜索全部可达的形状放置位置

        算法：
          1. 在 search_region 定义的四边形内按 grid_step 生成候选中心点
          2. 对每个候选中心，将 shape_offsets 平移到该中心
          3. 逐个检查可达性，任何一个点不可达就立即中断（early exit）
          4. 收集前 max_candidates 个全部可达的候选，选可操作度最高的返回

        参数:
            shape_offsets: 形状点相对于中心的偏移列表，每个元素为 (dx, dy, dz)
                          例如心形 8 个点: [(0, 0.03, 0), (0.02, 0.02, 0), ...]
            orientation: 姿态，支持三种格式:
                         - 单个姿态 (rx, ry, rz) 或 LbotEuler — 所有点共用
                         - 姿态列表 [(rx,ry,rz), ...] — 每个点独立姿态（长度须等于 shape_offsets）
                         - None — 默认 (0,0,0)
            search_region: 搜索四边形，格式为 dict:
                          {'x_min': float, 'x_max': float,
                           'y_min': float, 'y_max': float}
                          默认: x=[0.20, 0.50], y=[-0.20, 0.20]
            z_fixed: 固定 Z 高度（米），None 时使用 shape_offsets 中的 dz
            grid_step: 网格步长（米），默认 20mm
            ori_tolerance: 姿态容差（度），None=严格匹配
            strategy: 搜索策略
                     "center_first" — 从区域中心向外螺旋搜索（优先找最中心的位置）
                     "grid" — 简单网格遍历
            prep_z: 预备点Z高度（米）。设置后，搜索阶段会同时为每个放置点
                    计算预备点（同XY、Z=prep_z）的关节角，确保预备点和放置点
                    的关节构型兼容。返回结果中包含 'prep_joints' 字段。
            max_candidates: 最多收集多少个可达候选再做可操作度比较，默认 5。
                           设为 1 则退化为原来的"找到第一个就返回"行为。

        返回:
            dict: {
                'found': bool,          # 是否找到
                'center': (cx, cy, cz), # 可达中心坐标
                'points': [(x,y,z),...], # 实际目标点坐标列表
                'joints': [q1, q2, ...], # 每个点对应的关节角解（放置点）
                'prep_joints': [q1, q2, ...],  # 每个点对应的预备点关节角解（仅当 prep_z 设置时）
                'tested': int,           # 测试过的候选中心数
            }
            找不到时 found=False, 其余字段为 None
        """
        n_shape = len(shape_offsets)

        # 解析姿态 — 支持单个或每个点独立
        if orientation is None:
            orientations = [(0.0, 0.0, 0.0)] * n_shape
        elif (
            isinstance(orientation, list)
            and len(orientation) == n_shape
            and not isinstance(orientation[0], (int, float))
        ):
            # 每个点独立姿态: [(rx,ry,rz), ...]
            orientations = [
                (float(o[0]), float(o[1]), float(o[2])) for o in orientation
            ]
        elif isinstance(orientation, LbotEuler):
            orientations = [(orientation.x, orientation.y, orientation.z)] * n_shape
        else:
            rx, ry, rz = (
                float(orientation[0]),
                float(orientation[1]),
                float(orientation[2]),
            )
            orientations = [(rx, ry, rz)] * n_shape

        # 搜索区域默认值
        if search_region is None:
            search_region = {
                "x_min": 0.10,
                "x_max": 0.40,
                "y_min": -0.30,
                "y_max": 0.30,
            }

        x_min = search_region["x_min"]
        x_max = search_region["x_max"]
        y_min = search_region["y_min"]
        y_max = search_region["y_max"]

        # 生成候选中心点
        xs = np.arange(x_min, x_max + grid_step * 0.5, grid_step)
        ys = np.arange(y_min, y_max + grid_step * 0.5, grid_step)

        # 预过滤：排除任何偏移点超出工作空间的候选中心（纯算术，瞬间完成）
        max_reach = WorkspaceConfig.MAX_REACH
        offsets_arr = np.array(shape_offsets, dtype=float)
        raw_candidates = [(x, y) for x in xs for y in ys]
        candidates = []
        for cx, cy in raw_candidates:
            pz_val = z_fixed if z_fixed is not None else 0.0
            pts = np.column_stack(
                [
                    offsets_arr[:, 0] + cx,
                    offsets_arr[:, 1] + cy,
                    np.full(len(offsets_arr), pz_val),
                ]
            )
            dists = np.linalg.norm(pts, axis=1)
            if np.all(dists <= max_reach):
                candidates.append((cx, cy))

        if strategy == "center_first":
            cx_mid = (x_min + x_max) / 2
            cy_mid = (y_min + y_max) / 2
            candidates.sort(key=lambda t: (t[0] - cx_mid) ** 2 + (t[1] - cy_mid) ** 2)

        # 获取当前关节角作为初始 seed
        current = self.get_current_joints()
        if current is None:
            current = np.zeros(NUM_JOINTS)

        fk_func = self.make_fk_func()

        n_points = len(shape_offsets)
        n_raw = len(raw_candidates)
        print(
            f"\n=== 搜索可达放置位置: {n_points} 个点, "
            f"{len(candidates)} 个候选中心（预过滤掉 {n_raw - len(candidates)} 个超限） ==="
        )
        print(
            f"搜索区域: x=[{x_min:.3f}, {x_max:.3f}], "
            f"y=[{y_min:.3f}, {y_max:.3f}], 步长={grid_step * 1000:.0f}mm"
        )
        # 打印姿态信息
        unique_oris = set(orientations)
        if len(unique_oris) == 1:
            o = orientations[0]
            print(f"统一姿态: ({o[0]:.3f}, {o[1]:.3f}, {o[2]:.3f}) rad")
        else:
            print(
                f"每点独立姿态: rz 范围 [{min(o[2] for o in orientations):.3f}, "
                f"{max(o[2] for o in orientations):.3f}] rad"
            )

        ori_tol_rad = np.radians(ori_tolerance) if ori_tolerance else np.radians(1.0)

        # --- 单线程顺序搜索（C 库 FK 非线程安全） ---
        try:
            from tqdm import tqdm

            _has_tqdm = True
        except ImportError:
            _has_tqdm = False

        # 跟踪最佳部分结果（用于失败诊断）
        best_partial = {"solved": 0, "center": None, "fail_idx": 0}

        ik_solver = WeightedIK(fk_func)
        print(f"单线程顺序搜索 + solve_fast + FK验证...")

        pbar = (
            tqdm(total=len(candidates), desc="搜索可达位置", unit="点", ncols=80)
            if _has_tqdm
            else None
        )

        found_result = None
        reachable_candidates = []  # 收集可达候选，选可操作度最高的
        for ci, (cx, cy) in enumerate(candidates):
            if pbar:
                pbar.update(1)

            # 已收集足够候选，提前退出
            if len(reachable_candidates) >= max_candidates:
                break

            joints_list = []
            prep_joints_list = []
            points_list = []
            seed = current.copy()
            all_ok = True

            for i, offset in enumerate(shape_offsets):
                dx, dy, dz = float(offset[0]), float(offset[1]), float(offset[2])
                px, py = cx + dx, cy + dy
                pz = z_fixed if z_fixed is not None else dz

                ori_i = orientations[i]
                target_pose = np.array([px, py, pz, ori_i[0], ori_i[1], ori_i[2]])
                q = ik_solver.solve_fast(
                    target_pose,
                    seed,
                    max_iter=80,
                    pos_tolerance=0.002,
                    ori_tolerance=ori_tol_rad,
                )
                if q is None:
                    if i > best_partial["solved"]:
                        best_partial["solved"] = i
                        best_partial["center"] = (cx, cy)
                        best_partial["fail_idx"] = i
                        best_partial["fail_point"] = (px, py, pz)
                    all_ok = False
                    break

                # FK 验证：确保 IK 解的实际位置偏差 < 3mm
                fk_pose = fk_func(q)
                if fk_pose is None:
                    all_ok = False
                    break
                fk_pos_err = np.sqrt(
                    (fk_pose[0] - px) ** 2
                    + (fk_pose[1] - py) ** 2
                    + (fk_pose[2] - pz) ** 2
                )
                if fk_pos_err > 0.003:  # 3mm
                    if i > best_partial["solved"]:
                        best_partial["solved"] = i
                        best_partial["center"] = (cx, cy)
                        best_partial["fail_idx"] = i
                        best_partial["fail_point"] = (px, py, pz)
                    all_ok = False
                    break

                # 预备点关节角：同XY、Z=prep_z，用放置点关节角作为seed
                if prep_z is not None:
                    prep_pose = np.array([px, py, prep_z, ori_i[0], ori_i[1], ori_i[2]])
                    q_prep = ik_solver.solve_fast(
                        prep_pose,
                        q,
                        max_iter=80,
                        pos_tolerance=0.002,
                        ori_tolerance=ori_tol_rad,
                    )
                    if q_prep is None:
                        all_ok = False
                        break
                    # FK 验证预备点
                    fk_prep = fk_func(q_prep)
                    if fk_prep is None:
                        all_ok = False
                        break
                    prep_err = np.sqrt(
                        (fk_prep[0] - px) ** 2
                        + (fk_prep[1] - py) ** 2
                        + (fk_prep[2] - prep_z) ** 2
                    )
                    if prep_err > 0.005:  # 5mm（预备点容差稍宽）
                        all_ok = False
                        break
                    prep_joints_list.append(q_prep.copy())

                joints_list.append(q.copy())
                points_list.append((px, py, pz))
                seed = q

            if all_ok and len(joints_list) == n_points:
                # 计算该候选的可操作度分数：取所有放置点关节解的最小可操作度
                manip_score = min(ik_solver.get_manipulability(q) for q in joints_list)
                candidate_result = {
                    "center": (cx, cy, z_fixed if z_fixed is not None else 0.0),
                    "points": points_list,
                    "joints": joints_list,
                    "prep_joints": prep_joints_list if prep_z is not None else None,
                    "tested": ci + 1,
                    "manipulability": manip_score,
                }
                reachable_candidates.append(candidate_result)
                print(
                    f"  候选 #{len(reachable_candidates)}: 中心=({cx:.3f}, {cy:.3f}), "
                    f"可操作度={manip_score:.4f}"
                )

        # 从收集到的可达候选中选可操作度最高的
        if reachable_candidates:
            found_result = max(reachable_candidates, key=lambda r: r["manipulability"])
            if len(reachable_candidates) > 1:
                print(
                    f"\n从 {len(reachable_candidates)} 个可达候选中选择可操作度最高的: "
                    f"中心=({found_result['center'][0]:.3f}, {found_result['center'][1]:.3f}), "
                    f"可操作度={found_result['manipulability']:.4f}"
                )

        if pbar:
            if found_result:
                remaining = len(candidates) - pbar.n
                if remaining > 0:
                    pbar.update(remaining)
            pbar.close()

        if found_result is not None:
            r = found_result
            print(
                f"✓ 找到可达位置! 中心=({r['center'][0]:.3f}, {r['center'][1]:.3f}), "
                f"测试了 {r['tested']} 个候选"
            )

            # --- IK 精细化：用 solve() 收紧每个点的位置精度 ---
            if refine:
                print(f"\n--- IK 精细化 (solve, pos_tol=0.5mm) ---")
                refined_joints = []
                refined_prep = []
                for i, (q_fast, (tx, ty, tz)) in enumerate(
                    zip(r["joints"], r["points"])
                ):
                    ori_i = orientations[i]
                    target_pose = np.array([tx, ty, tz, ori_i[0], ori_i[1], ori_i[2]])

                    # 精细化放置点
                    q_ref = ik_solver.solve(
                        target_pose,
                        q_fast,
                        pos_tolerance=0.0005,
                        ori_tolerance=ori_tol_rad,
                        max_iter=200,
                    )
                    if q_ref is not None:
                        # FK 验证精细化结果确实更好
                        fk_ref = fk_func(q_ref)
                        fk_fast = fk_func(q_fast)
                        if fk_ref is not None and fk_fast is not None:
                            err_ref = np.linalg.norm(fk_ref[:3] - target_pose[:3])
                            err_fast = np.linalg.norm(fk_fast[:3] - target_pose[:3])
                            if err_ref < err_fast:
                                refined_joints.append(q_ref)
                                print(
                                    f"  点{i:2d}: {err_fast * 1000:.2f}mm → {err_ref * 1000:.2f}mm ✓"
                                )
                            else:
                                refined_joints.append(q_fast)
                                print(
                                    f"  点{i:2d}: 保持原解 {err_fast * 1000:.2f}mm (精细化={err_ref * 1000:.2f}mm)"
                                )
                        else:
                            refined_joints.append(q_fast)
                            print(f"  点{i:2d}: FK失败，保持原解")
                    else:
                        refined_joints.append(q_fast)
                        print(f"  点{i:2d}: solve()未收敛，保持原解")

                    # 精细化预备点
                    if r.get("prep_joints") and i < len(r["prep_joints"]):
                        q_prep_fast = r["prep_joints"][i]
                        prep_pose = np.array(
                            [tx, ty, prep_z, ori_i[0], ori_i[1], ori_i[2]]
                        )
                        q_prep_ref = ik_solver.solve(
                            prep_pose,
                            q_prep_fast,
                            pos_tolerance=0.0005,
                            ori_tolerance=ori_tol_rad,
                            max_iter=200,
                        )
                        if q_prep_ref is not None:
                            fk_pr = fk_func(q_prep_ref)
                            fk_pf = fk_func(q_prep_fast)
                            if fk_pr is not None and fk_pf is not None:
                                err_pr = np.linalg.norm(fk_pr[:3] - prep_pose[:3])
                                err_pf = np.linalg.norm(fk_pf[:3] - prep_pose[:3])
                                if err_pr < err_pf:
                                    refined_prep.append(q_prep_ref)
                                else:
                                    refined_prep.append(q_prep_fast)
                            else:
                                refined_prep.append(q_prep_fast)
                        else:
                            refined_prep.append(q_prep_fast)

                r["joints"] = refined_joints
                if r.get("prep_joints"):
                    r["prep_joints"] = refined_prep
            else:
                print("\n--- 跳过 IK 精细化 (未启用 --ik-refine) ---")

            # FK 验证所有点的实际位置精度
            fk_points = []
            print(f"\n--- FK 验证放置点精度 ---")
            for i, (q, (tx, ty, tz)) in enumerate(zip(r["joints"], r["points"])):
                fk_result = self.robot.compute_forward_kinematics(
                    self.arm_enum, list(q)
                )
                if fk_result:
                    pos, _ = fk_result
                    ax, ay, az = pos.x, pos.y, pos.z
                    err_x = (ax - tx) * 1000
                    err_y = (ay - ty) * 1000
                    err = np.sqrt(err_x**2 + err_y**2)
                    fk_points.append((ax, ay, az))
                    print(
                        f"  点{i:2d}: 目标({tx:.4f},{ty:.4f}) FK({ax:.4f},{ay:.4f}) "
                        f"偏差=({err_x:+.1f},{err_y:+.1f})mm 总={err:.1f}mm"
                    )
                else:
                    fk_points.append((tx, ty, tz))
                    print(f"  点{i:2d}: FK失败，使用目标坐标")

            # 打印 FK 验证后的实际间距
            print(f"\n--- FK 验证后实际间距 ---")
            for i in range(len(fk_points)):
                j = (i + 1) % len(fk_points)
                d = (
                    np.sqrt(
                        (fk_points[i][0] - fk_points[j][0]) ** 2
                        + (fk_points[i][1] - fk_points[j][1]) ** 2
                    )
                    * 1000
                )
                print(f"  点{i}→点{j}: {d:.1f}mm")

            return {
                "found": True,
                "center": r["center"],
                "points": r["points"],
                "joints": r["joints"],
                "prep_joints": r.get("prep_joints"),
                "fk_points": fk_points,
                "tested": r["tested"],
                "manipulability": r.get("manipulability", 0.0),
            }

        # 诊断信息
        bp = best_partial
        print(
            f"\n✗ 在搜索区域内未找到全部可达的放置位置 "
            f"(共测试 {len(candidates)} 个候选)"
        )
        if bp["center"] is not None:
            print(
                f"  最佳候选: 中心=({bp['center'][0]:.3f}, {bp['center'][1]:.3f}), "
                f"成功 {bp['solved']}/{n_points} 个点, "
                f"第 {bp['fail_idx'] + 1} 个点失败"
            )
            if "fail_point" in bp:
                fp = bp["fail_point"]
                print(f"  失败点坐标: ({fp[0]:.3f}, {fp[1]:.3f}, {fp[2]:.3f})")
            print(
                f"  建议: 缩小心形(--heart-scale)、放宽容差(--ori-tolerance)、"
                f"调整搜索区域或Z高度"
            )
        return {
            "found": False,
            "center": None,
            "points": None,
            "joints": None,
            "tested": len(candidates),
            "best_partial": bp,
        }

    # ----------------------------------------------------------
    # 内部辅助
    # ----------------------------------------------------------

    @staticmethod
    def _check_ethernet(robot_ip: str):
        """检查有线网卡是否直连到机器人子网（UDP 状态数据需要 L2 直连）"""
        robot_subnet = ".".join(robot_ip.split(".")[:3])
        try:
            result = subprocess.run(
                ["ip", "addr", "show"], capture_output=True, text=True, timeout=5
            )
            lines = result.stdout.splitlines()
            for i, line in enumerate(lines):
                if f"inet {robot_subnet}." in line:
                    for j in range(i, -1, -1):
                        if lines[j][0].isdigit():
                            iface = lines[j].split(":")[1].strip()
                            if "UP" in lines[j] and "NO-CARRIER" not in lines[j]:
                                return True, iface
                            break
        except Exception:
            pass
        return False, None

    def _detect_state(self):
        """检测状态数据是否可用（最多等待 2 秒）"""
        print("检测状态数据...")
        arm_label = "左" if self.arm_enum == LbotArm.LEFT_ARM else "右"
        zero_hits = 0
        last_zero = None
        for _try in range(20):
            joints = self.robot.get_joint_positions(self.arm_enum)
            if joints is not None:
                arr = np.array(joints, dtype=float)
                if self._is_near_zero_joints(arr):
                    zero_hits += 1
                    last_zero = arr
                else:
                    self._state_available = True
                    self._last_target_joints[self.arm_enum] = arr
                    print(
                        f"✓ 状态数据可用，当前{arm_label}臂关节角 (度): "
                        f"{np.degrees(arr).round(1).tolist()}"
                    )
                    return

            state = lbot_api.get_current_state()
            if state is not None:
                arm_state = (
                    state.left_arm
                    if self.arm_enum == LbotArm.LEFT_ARM
                    else state.right_arm
                )
                js = [arm_state.joint_position[k] for k in range(NUM_JOINTS)]
                if any(j != 0.0 for j in js):
                    self._state_available = True
                    self._last_target_joints[self.arm_enum] = np.array(js, dtype=float)
                    print(
                        f"✓ 状态数据可用（底层API），{arm_label}臂关节角 (度): "
                        f"{np.degrees(js).round(1).tolist()}"
                    )
                    return
            time.sleep(0.1)

        # 若持续收到全零，谨慎接受，但明确提示风险
        if zero_hits >= 10 and last_zero is not None:
            self._state_available = True
            self._last_target_joints[self.arm_enum] = last_zero.copy()
            print(
                f"⚠ 检测到持续全零关节状态({zero_hits}次)，"
                "已按全零初始化；如机械臂实际不在零位，请先手动复位后再运动。"
            )
            return

        self._state_available = False
        print("✗ 状态数据不可用（回调未触发，可能缺少有线直连）")
        print("  连续运动将使用上一次运动目标作为起点")

    @staticmethod
    def make_heart_offsets(scale=0.18, num_points=12):
        """生成心形点的相对偏移 (dx, dy, 0) — 等弧长采样

        心形参数方程 (在 XY 平面):
          x(t) = 16 sin³(t)
          y(t) = 13 cos(t) - 5 cos(2t) - 2 cos(3t) - cos(4t)
        归一化后乘以 scale。心形直径 ≈ 2 * scale。
        使用弧长参数化确保点间距均匀。

        参数:
            scale: 心形大小（米），默认 0.18m → 直径约 36cm
            num_points: 心形点数，默认 12

        返回:
            list of (dx, dy, 0.0)
        """
        # 1) 密集采样心形曲线
        N_dense = 4000
        t_dense = np.linspace(0, 2 * np.pi, N_dense, endpoint=False)
        raw_xs = 16 * np.sin(t_dense) ** 3
        raw_ys = (
            13 * np.cos(t_dense)
            - 5 * np.cos(2 * t_dense)
            - 2 * np.cos(3 * t_dense)
            - np.cos(4 * t_dense)
        )

        # 2) 计算累积弧长
        dxs = np.diff(raw_xs)
        dys = np.diff(raw_ys)
        seg_lens = np.sqrt(dxs**2 + dys**2)
        arc = np.zeros(N_dense)
        arc[1:] = np.cumsum(seg_lens)
        total_len = arc[-1]

        # 3) 等弧长插值取 num_points 个点
        target_arcs = np.linspace(0, total_len, num_points, endpoint=False)
        offsets = []
        for s in target_arcs:
            idx = np.searchsorted(arc, s, side="right") - 1
            idx = max(0, min(idx, N_dense - 2))
            frac = (s - arc[idx]) / max(seg_lens[idx], 1e-12)
            rx = raw_xs[idx] + frac * (raw_xs[idx + 1] - raw_xs[idx])
            ry = raw_ys[idx] + frac * (raw_ys[idx + 1] - raw_ys[idx])
            # 机器人坐标系: X=前方(远离机体), Y=左右(正=左)
            # rz≈90°时草莓长轴沿Y, 心形上下也映射到Y轴
            # 尖端朝 Y- (右侧/远离身体/朝观众), 两瓣朝 Y+ (左侧/靠近身体)
            dx = rx / 17.0 * scale  # 心形左右 → X轴(前后)
            dy = ry / 17.0 * scale  # 心形上下 → Y轴, 尖端(raw_y=-17)→Y-
            offsets.append((dx, dy, 0.0))
        return offsets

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


# ===========================================================================
# HandController - 灵巧手控制器
# ===========================================================================


class HandController:
    """
    灵巧手控制器 - 支持预定义动作和直接控制

    通过 YAML 文件加载预定义的手部动作（如"抓取"、"张开"等），
    也支持直接设置各手指的位置、速度和力矩。
    """

    def __init__(
        self, robot_instance, hand_type="right", yaml_file="L10_positions.yaml"
    ):
        """
        初始化灵巧手控制器

        Args:
            robot_instance: LbotRobot 实例
            hand_type: "left" 或 "right"
            yaml_file: 预定义动作的 YAML 配置文件路径
        """
        self.robot = robot_instance
        self.hand_type = hand_type
        self.arm_type = LbotArm.LEFT_ARM if hand_type == "left" else LbotArm.RIGHT_ARM
        self.actions = {}

        # 加载预定义动作
        self.load_actions_from_yaml(yaml_file, hand_type)

    def load_actions_from_yaml(self, filepath, hand_type):
        """
        从 YAML 文件加载预定义手部动作

        支持两种 YAML 格式:
          格式1 (L10_positions.yaml):
            LEFT_HAND: / RIGHT_HAND:
              - ACTION_NAME: 张开
                POSITION: [255, 70, ...]
          格式2 (简单格式):
            动作名:
              left: [10个值]
              right: [10个值]
        """
        try:
            search_paths = [
                filepath,
                os.path.join("config", filepath),
                os.path.join(os.path.dirname(__file__), "..", "config", filepath),
            ]
            for path in search_paths:
                if os.path.exists(path):
                    with open(path, "r", encoding="utf-8") as f:
                        data = yaml.safe_load(f)
                    if data:
                        hand_key_map = {"left": "LEFT_HAND", "right": "RIGHT_HAND"}
                        hand_key = hand_key_map.get(
                            hand_type, hand_type.upper() + "_HAND"
                        )

                        if isinstance(data, list):
                            # 格式3: 顶层是列表 [{ACTION_NAME: ..., POSITION: [...]}, ...]
                            for action in data:
                                if isinstance(action, dict) and "ACTION_NAME" in action:
                                    name = action["ACTION_NAME"]
                                    pos = action.get("POSITION", [])
                                    self.actions[name] = [int(v) for v in pos]
                        elif hand_key in data and isinstance(data[hand_key], list):
                            # 格式1: LEFT_HAND / RIGHT_HAND → 动作列表
                            for action in data[hand_key]:
                                if isinstance(action, dict) and "ACTION_NAME" in action:
                                    name = action["ACTION_NAME"]
                                    pos = action.get("POSITION", [])
                                    self.actions[name] = [int(v) for v in pos]
                        else:
                            # 格式2: 顶层是动作名
                            for name, positions in data.items():
                                if (
                                    isinstance(positions, dict)
                                    and hand_type in positions
                                ):
                                    self.actions[name] = positions[hand_type]
                                elif isinstance(positions, list):
                                    self.actions[name] = positions

                        print(
                            f"[灵巧手] 已加载 {len(self.actions)} 个动作: {list(self.actions.keys())}"
                        )
                    return
            print(f"[灵巧手] 未找到配置文件: {filepath}")
        except Exception as e:
            print(f"[灵巧手] 加载动作失败: {e}")

    def list_actions(self):
        """列出所有可用动作名称"""
        return list(self.actions.keys())

    def execute_action(self, action_name):
        """执行预定义动作"""
        if action_name not in self.actions:
            print(f"[灵巧手] 未知动作: {action_name}")
            print(f"   可用动作: {list(self.actions.keys())}")
            return False
        try:
            positions = self.actions[action_name]
            return self.set_position(positions)
        except Exception as e:
            print(f"[灵巧手] 执行动作失败: {e}")
            return False

    def set_position(self, positions):
        """设置手指位置 (10个值的列表)"""
        try:
            return self.robot.l10_set_position(self.arm_type, list(positions))
        except Exception as e:
            print(f"[灵巧手] 设置位置失败: {e}")
            return False

    def set_velocity(self, velocities):
        """设置手指速度 (10个值的列表)"""
        try:
            return self.robot.l10_set_velocity(self.arm_type, list(velocities))
        except Exception as e:
            print(f"[灵巧手] 设置速度失败: {e}")
            return False

    def set_effort(self, efforts):
        """设置手指力矩 (10个值的列表)"""
        try:
            return self.robot.l10_set_effort(self.arm_type, list(efforts))
        except Exception as e:
            print(f"[灵巧手] 设置力矩失败: {e}")
            return False
