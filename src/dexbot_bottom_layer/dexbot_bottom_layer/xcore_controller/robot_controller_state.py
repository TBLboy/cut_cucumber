"""robot_controller_state.py - RobotController 状态与连接相关 mixin。"""

import contextlib
import io
import logging
import os
import subprocess
import time
from typing import Any, Dict, List, Optional

import numpy as np
import yaml

from ..lbot_catch.arm_api.Python.lbot.lbot_api import api as lbot_api
from ..lbot_catch.arm_api.Python.lbot.lbot_robot import LbotArm, LbotRobot
from ..lbot_catch.config import NUM_JOINTS, ToolOffsetConfig
from ..lbot_catch.tool_offset_utils import (
    extract_tool_offset,
    get_tool_offset_candidate_paths,
)
from .hand_controller import HandController

logger = logging.getLogger(__name__)


class RobotControllerStateMixin:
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
        # 调高阈值：RT 段执行后 _last_target_joints 与实测的差是正常情况，
        # 5° 阈值会反复触发"已重同步/数据疑似过时"误报。
        # 现在 RT 段完成时由 controller_node 主动同步缓存，因此这里阈值放到 25°，
        # 仍能拦下真正的"启动占位 / 反馈卡死"异常。
        self._state_mismatch_threshold_deg = 25.0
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
        # 灵巧手 CAN 配置（PoC：L10 映射 L20lite）
        self._hand_can_interface = os.environ.get("DEXBOT_HAND_CAN_IFACE", "can0")
        self._hand_can_interface_type = os.environ.get(
            "DEXBOT_HAND_CAN_TYPE", "socketcan"
        )
        self._hand_model = os.environ.get("DEXBOT_HAND_MODEL", "l20lite")

        # 工具偏移：TCP → 抓取工作点（先尝试加载标定文件）
        self._load_tool_offset()
        self._T_tcp_grasp = self._build_T_tcp_grasp()
        self._T_grasp_tcp = np.linalg.inv(self._T_tcp_grasp)

    # ----------------------------------------------------------
    # 1) 状态同步与缓存保护
    # ----------------------------------------------------------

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
        if self.robot is None:
            return None
        if hasattr(self.robot, "supports_lbot_api_state"):
            try:
                if not self.robot.supports_lbot_api_state():
                    return None
            except Exception:
                return None
        if lbot_api is None or not hasattr(lbot_api, "get_current_state"):
            return None
        try:
            state = lbot_api.get_current_state()
        except Exception:
            return None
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

    # ----------------------------------------------------------
    # 2) 工具偏移与坐标变换
    # ----------------------------------------------------------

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

    @staticmethod
    def _normalize_coord_mode(coord_mode: str) -> str:
        # 保留接口兼容：当前不再做坐标系转换，统一透传 SDK 原生坐标。
        return str(coord_mode or "native").strip().lower()

    def _native_cartesian_mode(self) -> str:
        """返回底层后端原生笛卡尔坐标模式。"""
        return "native"

    def _convert_pose_output(
        self, pose_6d: np.ndarray, arm: LbotArm, coord_mode: str
    ) -> np.ndarray:
        _ = arm
        _ = coord_mode
        return np.array(pose_6d, dtype=float)

    # ----------------------------------------------------------
    # 3) 延迟初始化组件与标定配置加载
    # ----------------------------------------------------------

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

    # ----------------------------------------------------------
    # 4) 连接 / 断开 / 灵巧手控制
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
        self.init_hand(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))), "config", "O6_positions.yaml"))
        return True

    def init_hand(self, yaml_file: str = "L10_positions.yaml"):
        """初始化灵巧手控制器"""
        try:
            if self.hand is not None:
                try:
                    self.hand.close()
                except Exception:
                    pass
            self.hand = HandController(
                self.robot,
                hand_type=self.arm,
                yaml_file=yaml_file,
                can_interface=self._hand_can_interface,
                can_interface_type=self._hand_can_interface_type,
                hand_model=self._hand_model,
            )
        except Exception as e:
            print(f"⚠ 灵巧手初始化失败: {e}")
            self.hand = None

    def disconnect(self):
        """断开连接"""
        if self.hand is not None:
            try:
                self.hand.close()
            except Exception:
                pass
            self.hand = None
        if self.robot is not None:
            self.robot.disconnect()
            self.robot = None

    @property
    def is_connected(self) -> bool:
        """是否已连接"""
        return self.robot is not None and self.robot.is_connected()

    # ----------------------------------------------------------
    # 4.1) 灵巧手控制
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
        """直接设置灵巧手各手指位置（按当前模型维度）"""
        if self.hand is None:
            print("⚠ 灵巧手未初始化")
            return False
        return self.hand.set_position(positions)

    def hand_set_velocity(self, velocities: List[int]) -> bool:
        """直接设置灵巧手各手指速度（按当前模型维度）"""
        if self.hand is None:
            print("⚠ 灵巧手未初始化")
            return False
        return self.hand.set_velocity(velocities)

    def hand_set_effort(self, efforts: List[int]) -> bool:
        """直接设置灵巧手各手指力矩（按当前模型维度）"""
        if self.hand is None:
            print("⚠ 灵巧手未初始化")
            return False
        return self.hand.set_effort(efforts)

    def hand_get_snapshot(self) -> Optional[Dict[str, Any]]:
        """获取灵巧手快照信息。"""
        if self.hand is None:
            print("⚠ 灵巧手未初始化")
            return None
        return self.hand.get_snapshot()

    def hand_list_actions(self) -> List[str]:
        """列出灵巧手动作。"""
        if self.hand is None:
            return []
        return self.hand.list_actions()

    def calibrate_force_sensor(self) -> bool:
        """Calibrate xCore force/torque sensor zero via the active backend."""
        if self.robot is None or not self.is_connected:
            print("⚠ 机器人未连接，无法标定力矩传感器")
            return False
        if not hasattr(self.robot, "calibrate_force_sensor"):
            print("⚠ 当前后端不支持力矩传感器标定")
            return False
        ok = bool(self.robot.calibrate_force_sensor(True, 0))
        if not ok:
            last_error = ""
            if hasattr(self.robot, "get_last_error"):
                try:
                    last_error = str(self.robot.get_last_error() or "")
                except Exception:
                    last_error = ""
            print(f"⚠ 力矩传感器标定失败: {last_error}".rstrip())
        return ok

    # ----------------------------------------------------------
    # 5) 状态读取与 FK 接口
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

    def get_joint_readout_rad(self, arm: LbotArm = None) -> Optional[np.ndarray]:
        """读数专用：UDP/API 关节（弧度），**不**经过 :meth:`get_current_joints` 里的
        「UDP 疑似过时 → 回退运动目标缓存」逻辑。

        用于 ``/robot/get_state``、``/joint_states`` 广播等：真机被示教拖动或外部挪动后，
        若仍走 ``_process_joint_feedback``，会反复命中缓存导致 GUI Record 录到同一组关节。
        运动规划内部仍应使用 :meth:`get_current_joints` 以保持原有防抖语义。
        """
        if arm is None:
            arm = self.arm_enum
        if self.robot is None:
            return None
        readout = getattr(self.robot, "query_joint_positions_for_readout", None)
        if callable(readout):
            try:
                arr = readout()
                if arr is not None:
                    j = np.asarray(arr, dtype=float).reshape(-1)
                    if j.size == NUM_JOINTS:
                        return j.copy()
            except Exception:
                pass
        arr = self._read_joints_from_robot_state(arm)
        if arr is None:
            arr = self._read_joints_from_api_state(arm)
        if arr is None:
            return None
        j = np.asarray(arr, dtype=float).reshape(-1)
        if j.size != NUM_JOINTS:
            return None
        return j.copy()

    def get_pose_from_joints_fk(
        self,
        joints: Any,
        arm: LbotArm = None,
        coord_mode: str = None,
    ) -> Optional[np.ndarray]:
        """由关节角（rad）经 FK 得到法兰位姿 [x,y,z,rx,ry,rz]。

        与 :meth:`get_current_joints` 返回的关节严格对应，用于消除
        「关节来自缓存而笛卡尔来自另一路 SDK TCP」的不一致。
        """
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
        pose = np.array([pos.x, pos.y, pos.z, euler.x, euler.y, euler.z], dtype=float)
        return self._convert_pose_output(pose, arm, coord_mode)

    def get_current_pose(
        self, arm: LbotArm = None, coord_mode: str = None
    ) -> Optional[np.ndarray]:
        """获取当前末端位姿 [x,y,z,rx,ry,rz]。

        当前直接返回 SDK 原生坐标语义，不再进行额外坐标转换。
        参数 coord_mode 仅为兼容历史调用保留。
        """
        if arm is None:
            arm = self.arm_enum

        if self.robot is None:
            return None

        # 方式1: 高级接口
        result = self.robot.get_cartesian_pose(arm)
        if result is not None:
            pos, euler = result
            pose = np.array([pos.x, pos.y, pos.z, euler.x, euler.y, euler.z])
            return self._convert_pose_output(pose, arm, coord_mode)

        # 方式2: 用当前关节角做 FK
        joints = self.get_current_joints(arm)
        if joints is not None:
            fk = self.robot.compute_forward_kinematics(arm, list(joints))
            if fk is not None:
                pos, euler = fk
                pose = np.array([pos.x, pos.y, pos.z, euler.x, euler.y, euler.z])
                return self._convert_pose_output(pose, arm, coord_mode)
        return None

    def get_current_grasp_pose(
        self, arm: LbotArm = None, coord_mode: str = None
    ) -> Optional[np.ndarray]:
        """获取当前抓取工作点位姿 [x,y,z,rx,ry,rz]。

        当 ToolOffsetConfig.ENABLED 时返回工作点位姿，否则等同于 get_current_pose。
        """
        tcp_pose = self.get_current_pose(arm, coord_mode=coord_mode)
        if tcp_pose is None:
            return None
        if ToolOffsetConfig.ENABLED:
            return self._tcp_to_grasp_pose(tcp_pose)
        return tcp_pose

    def make_fk_func(self, arm: LbotArm = None, coord_mode: str = None):
        """创建正运动学函数（供 WeightedIK 使用）"""
        if arm is None:
            arm = self.arm_enum
        robot = self.robot

        def fk_func(joints_rad):
            result = robot.compute_forward_kinematics(arm, list(joints_rad))
            if result is None:
                return None
            pos, euler = result
            pose = np.array([pos.x, pos.y, pos.z, euler.x, euler.y, euler.z])
            return self._convert_pose_output(pose, arm, coord_mode)

        return fk_func

    def _check_ethernet(self, robot_ip: str):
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

            supports_lbot_api = True
            if self.robot is not None and hasattr(self.robot, "supports_lbot_api_state"):
                try:
                    supports_lbot_api = bool(self.robot.supports_lbot_api_state())
                except Exception:
                    supports_lbot_api = False

            can_use_lbot_api = (
                self.robot is not None
                and supports_lbot_api
                and lbot_api is not None
                and hasattr(lbot_api, "get_current_state")
            )
            if can_use_lbot_api:
                try:
                    state = lbot_api.get_current_state()
                except Exception:
                    state = None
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
