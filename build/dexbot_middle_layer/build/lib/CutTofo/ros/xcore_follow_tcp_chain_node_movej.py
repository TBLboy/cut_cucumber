#!/usr/bin/env python3
"""
执行节点（``xcore_follow_tcp_chain_node_movej``）：与 ``xcore_follow_tcp_chain_node_new`` 相同话题与参数，
区别为笛卡尔路点用 **``MoveJCommand``**（``move_to_pose_target``）代替 **``MoveLCommand``**（``linear_move_to_pose``）。

不经过 ``LbotRobot`` / ``XCoreSdkPythonRobot``：在本文件内嵌珞石 ``xCoreSDK_python`` NRT API（
``moveReset`` / ``moveAppend`` / ``moveStart`` / ``jointPos`` / ``MoveJCommand`` / ``MoveAbsJCommand`` 等）直连控制器。
默认与 ``xcore_monitor_node``（或链式入口别名）配套时：在基座系下对目标做**笛卡尔插值分路点**
（可用 ``cartesian_interp_enabled:=false`` 关闭插值，当前 TCP 与目标间**单段**直达）。
``use_linear_move_to_pose:=true``（默认）时每点优先 **``MoveJCommand`` 到路点**；否则为每点 **IK + ``MoveAbsJ``**。
``cartesian_primary_mode``（默认 ``auto_by_arm``）：左臂 ``movej_then_ik``，右臂 ``ik_only``（先 IK+关节，不回退 MoveJ）；可强制 ``movej_then_ik`` / ``ik_only``。
**不使用**阻抗 RT（与 ``xcore_cut_tofu_vertical`` 的 RT 直线不是同一路径）。

- 订阅 /follow/target_pose、/follow/safety_status、/follow/table_workspace、/follow/recovery_target
- 发布 /follow/current_tcp_pose（供 ``xcore_monitor_node`` / 链式入口别名使用）
- 发布 ``segment_done_topic``（默认 ``/follow/segment_done``，``std_msgs/String``）：每处理完一条
  ``target_pose`` 发 ``{seq}:OK|FAIL|SKIP_*``，供 ``xcore_monitor_handle_sequence_node`` 等等待段结束。
- 可选订阅 ``execute_sequence_topic``（默认 ``/follow/execute_sequence``，``std_msgs/String`` JSON）：
  在跟随进程内连续执行多航点，段间仅 ``sequence_inter_waypoint_sleep_sec``，不触发 ``min_move_interval_sec``；
  整段结束发一次 ``segment_done``。批量序列默认跳过 idle 后关节收敛等待（``sequence_skip_joint_converge_wait``）。
  ``target_pose``（含抓握后 TCP±Y）与 ``move_abs_joints_rad`` 默认同样跳过（``target_pose_skip_joint_converge_wait``、
  ``move_abs_joints_skip_joint_converge_wait``）。
- **豆腐任务阶段二**：关节 5 脱困角（``escape_joint5_rad_topic``）、七关节绝对位姿（``move_abs_joints_rad_topic``，
  ``std_msgs/String`` 逗号分隔 7 个弧度）、避障盒（``obstacle_box_topic``）及
  豆腐 TCP 目标与安全门指令，由 **``xcore_monitor_handle_sequence_node``** 在收到
  ``cut_tofu_object_recognition_node`` 经 JSON 下发的整包后**转发**至本节点；本节点不区分来源，仅执行。
- 可选订阅 ``hand_o6_command_topic``（``std_msgs/String``，6 个 0–100 角度逗号分隔）：经 linkerbot **O6** CAN
  调 ``angle.set_angles``；每命令结束同样发 ``segment_done``（需 ``hand_o6_enable:=true``）。
  O6 命令**不**套用机械臂 ``min_move_interval_sec``（五步结束后可立即抓握；仍受 ``_busy``/安全门约束）。
- ``movej_post_tcp_position_verify_enable``（默认 false）：为 true 时 MoveJ 成功后再做 TCP 到位距离校验，否则完全信任 SDK。

当 ``align_orientation:=true``（默认）且目标 Pose 四元数非单位时，即使 ``position_only`` 为 true
也会按目标姿态做 IK（用于抓取姿态等）。
``staged_pos_then_orient_enable``（默认 true）：仅当**当前 TCP 姿态与目标姿态夹角** ≥
``staged_min_orient_delta_rad`` 时启用（escape 后去豆腐）；阶段一刀把 ``q_fix`` 与当前姿态几乎一致，不会走三阶段。
三阶段为：路径前段仅位置 → **当前 TCP** 一次 IK+关节 对准终点姿态 → 从当前位姿插值至终端（转姿不绑路径中点）。
"""

from __future__ import annotations

import json
import math
import os
import threading
import time
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple

import numpy as np
import rclpy
from dexbot_interfaces_mid.msg import ObstacleBox, TableWorkspace
from geometry_msgs.msg import PoseStamped
from rclpy.node import Node
from rclpy.qos import DurabilityPolicy, HistoryPolicy, QoSProfile, ReliabilityPolicy
from scipy.spatial.transform import Rotation as R
from std_msgs.msg import Float64, String

import importlib
import subprocess
import sys
from datetime import timedelta

from dexbot_bottom_layer.lbot_catch.arm_api.Python.lbot.lbot_api import (
    LbotArm,
    LbotEuler,
    LbotPosition,
)

# --- 以下为从 xcore_sdk_python_robot 内联的 NRT 客户端（路径按本文件解析；symlink-install 时 __file__ 在 build/）---
_FOLLOW_NODE_DIR = os.path.dirname(os.path.abspath(__file__))


def _follow_dir_as_source(node_dir: str) -> str:
    """colcon symlink-install 时把 ``.../build/dexbot_middle_layer/...`` 映射到 ``.../src/...``。"""
    norm = os.path.normpath(node_dir)
    sep = os.sep
    needle = f"{sep}build{sep}dexbot_middle_layer{sep}"
    repl = f"{sep}src{sep}dexbot_middle_layer{sep}"
    if needle in norm:
        return norm.replace(needle, repl, 1)
    return norm


def _bottom_layer_root_from_follow_node() -> str:
    src_ros = _follow_dir_as_source(_FOLLOW_NODE_DIR)
    return os.path.abspath(
        os.path.join(src_ros, "../../../dexbot_bottom_layer/dexbot_bottom_layer")
    )


def _resolve_bundled_xcore_sdk_root() -> str:
    return os.path.join(
        _bottom_layer_root_from_follow_node(), "xcoresdk_python-v0.5.1.ar_12"
    )


def resolve_linkerbot_sdk_src(
    xcore_sdk_root: str = "", linkerbot_sdk_src_param: str = ""
) -> str:
    """解析 linkerbot ``src`` 目录；优先参数/环境变量，再与 ``xcore_sdk_root`` 同级的 bottom_layer。"""
    candidates: List[str] = []
    for raw in (
        linkerbot_sdk_src_param.strip(),
        os.environ.get("DEXBOT_LINKERBOT_SDK_SRC", "").strip(),
    ):
        if raw:
            candidates.append(os.path.abspath(raw))
    xc = xcore_sdk_root.strip()
    if xc:
        bl = os.path.dirname(os.path.normpath(xc))
        candidates.append(
            os.path.join(bl, "linkerbot-python-sdk", "src")
        )
    candidates.append(
        os.path.join(
            _bottom_layer_root_from_follow_node(), "linkerbot-python-sdk", "src"
        )
    )
    for path in candidates:
        if os.path.isdir(path):
            return os.path.abspath(path)
    return os.path.abspath(candidates[-1])


_BUNDLED_XCORE_SDK_ROOT = os.path.abspath(_resolve_bundled_xcore_sdk_root())
DEFAULT_XCORE_SDK_ROOT = _BUNDLED_XCORE_SDK_ROOT
LEGACY_XCORE_SDK_ROOT = _BUNDLED_XCORE_SDK_ROOT

_LINKERBOT_SDK_SRC = resolve_linkerbot_sdk_src()

_FOLLOW_TCP_POSE_QOS = QoSProfile(
    reliability=ReliabilityPolicy.RELIABLE,
    durability=DurabilityPolicy.VOLATILE,
    history=HistoryPolicy.KEEP_LAST,
    depth=10,
)

# MoveJ 后 TCP 到位校验用 max(k*tol, 15mm)；与浮点舍入比邻时易误触发（如 0.0481>0.0480），加极小余量。
_TCP_VERIFY_SLACK_M = 2.5e-4

_CARTESIAN_PRIMARY_MODES = frozenset(
    {"movej_then_ik", "ik_only", "auto_by_arm"}
)


def _ensure_linkerbot_sdk_on_path(sdk_src: Optional[str] = None) -> str:
    path = os.path.abspath((sdk_src or _LINKERBOT_SDK_SRC).strip())
    if not os.path.isdir(path):
        return path
    if path not in sys.path:
        sys.path.insert(0, path)
    return path


class _CompatArmState:
    """Compatibility arm-state object for get_state()."""

    def __init__(self, joints: List[float], position: LbotPosition, euler: LbotEuler):
        self.joint_position = list(joints)
        self.end_effector_position = position
        self.euler = euler

    def get_joints_list(self) -> List[float]:
        return list(self.joint_position)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "joints": list(self.joint_position),
            "position": self.end_effector_position.to_dict(),
            "euler": self.euler.to_dict(),
        }


class _CompatFullState:
    """Compatibility full-state object for get_state()."""

    def __init__(
        self,
        left_arm: _CompatArmState,
        right_arm: _CompatArmState,
        timestamp: int,
    ):
        self.left_arm = left_arm
        self.right_arm = right_arm
        self.timestamp = timestamp

    def to_dict(self) -> Dict[str, Any]:
        return {
            "left_arm": self.left_arm.to_dict(),
            "right_arm": self.right_arm.to_dict(),
            "timestamp": self.timestamp,
        }

class _XCoreNrtDirect:
    """珞石 xCore NRT 直连（本文件内嵌）；不经过 LbotRobot / xcore_sdk_python_robot 模块。"""

    backend_name = "xcore"

    def __init__(self, tcp_host: str = "127.0.0.1"):
        self.tcp_host = tcp_host
        self._connected = False
        self._last_error = ""

        self._xcore = None
        self._robot = None
        self._model = None
        self._toolset = None
        self._joint_count = 0
        self._robot_class_name = ""
        self._controller_info_cache: Optional[Dict[str, str]] = None
        self._base_frame: Optional[List[float]] = None

        self._state_lock = threading.Lock()
        self._last_joints: Optional[List[float]] = None
        self._last_pose: Optional[Tuple[LbotPosition, LbotEuler]] = None
        self._last_state_ts = 0.0

        self._state_callbacks = []
        self._error_callbacks = []
        self._event_watchers: Dict[int, Callable[[Dict[str, Any]], None]] = {}

        self._follow_controller = None
        self._follow_active = False
        self._follow_scale = 1.5
        self._follow_last_ts = 0.0
        self._motion_wait_timeout_sec = 60.0
        self._joint_converge_timeout_sec = 25.0
        self._default_joint_converge_tol_deg = 2.5
        self._joint_converge_tol_override: Optional[float] = None
        self._joint_converge_skip_override = False
        self._last_motion_wait_mode = ""
        self._last_joint_converge_err_deg: Optional[float] = None
        self._last_joint_converge_tol_deg: Optional[float] = None
        self._last_move_timing_line: Optional[str] = None

        self._follow_available = True
        self._rt_follow_enabled = self._parse_bool(
            os.environ.get("DEXBOT_XCORE_RT_FOLLOW", "0"), default=False
        )
        self._fallback_follow_last_ts = 0.0
        self._fallback_follow_min_interval_s = 0.04

        self._mode_rt = False
        self._state_streaming = False
        self._state_stream_interval_ms = 8

        self._tool_frames: Dict[str, Tuple[LbotPosition, LbotEuler]] = {}
        self._work_frames: Dict[str, Tuple[LbotPosition, LbotEuler]] = {}
        self._current_tool_name = "tool0"
        self._current_work_name = "wobj0"

        self._sdk_root = os.environ.get("DEXBOT_XCORE_SDK_ROOT", DEFAULT_XCORE_SDK_ROOT)
        self._local_ip = os.environ.get("DEXBOT_XCORE_LOCAL_IP", "").strip()
        self._robot_class_pref = os.environ.get("DEXBOT_XCORE_ROBOT_CLASS", "").strip()

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def connect(self, timeout: float = 10.0) -> bool:
        if self._connected:
            return True

        try:
            self._xcore = self._import_xcore()
            self._local_ip = self._local_ip or self._detect_local_ip(self.tcp_host)
            self._robot = self._create_robot_instance()
            self._model = self._robot.model()
            if not self._is_rt_follow_robot_compatible():
                self._rt_follow_enabled = False

            self._prepare_nrt_mode()
            self._toolset = self._sync_toolset_from_robot(quiet=True) or self._xcore.Toolset()
            self._sync_base_frame_from_robot(quiet=True)
            self._seed_named_frames()
            self._start_state_stream(interval_ms=self._state_stream_interval_ms)

            t0 = time.time()
            got_state = False
            while time.time() - t0 < timeout:
                joints = self._query_joint_positions()
                pose = self._query_cartesian_pose()
                if joints is not None and pose is not None:
                    self._update_cache(joints, pose)
                    got_state = True
                    break
                time.sleep(0.05)

            if not got_state:
                self._set_last_error("未在超时时间内读取到 xCore 状态")
                return False

            self._connected = True
            return True
        except Exception as e:
            self._set_last_error(str(e))
            self.disconnect()
            return False

    def disconnect(self):
        self._stop_follow()
        self._stop_state_stream()
        self._clear_all_event_watchers()

        if self._robot is not None:
            # Restore the controller to the default tool/work frame before Phase1 exits.
            # Phase1 switches the robot to cut_tofo_tcp for grasp-follow motions; if that
            # frame leaks into Phase3, the first RT path can twitch as the controller
            # interprets Cartesian poses in the wrong tool frame.
            try:
                if self.set_toolset_by_name("tool0", "wobj0"):
                    print("[Phase1 cleanup] restored toolset tool0/wobj0", flush=True)
            except Exception:
                pass
            # Leave the controller in a clean non-RT state before the Phase1
            # process dies.  Phase2 creates a fresh SDK connection immediately
            # afterwards; if Phase1 exits while xCore is still in RT/follow or
            # moving state, the next RT cut can inherit stale controller state.
            try:
                ec = {}
                self._robot.stop(ec)
            except Exception:
                pass
            try:
                self._wait_motion_done(timeout=3.0)
            except Exception:
                pass
            try:
                ec = {}
                self._robot.setMotionControlMode(
                    self._xcore.MotionControlMode.NrtCommandMode, ec
                )
            except Exception:
                pass
            try:
                ec = {}
                self._robot.disconnectFromRobot(ec)
            except Exception:
                pass

        self._robot = None
        self._model = None
        self._toolset = None
        self._base_frame = None
        self._controller_info_cache = None
        self._tool_frames.clear()
        self._work_frames.clear()
        self._event_watchers.clear()
        self._current_tool_name = "tool0"
        self._current_work_name = "wobj0"
        self._connected = False

    def supports_lbot_api_state(self) -> bool:
        return False

    def get_controller_info(self) -> Optional[Dict[str, str]]:
        if self._robot is None:
            self._set_last_error("机器人未连接")
            return None

        try:
            ec = {}
            info = self._robot.robotInfo(ec)
            self._raise_if_ec(ec, "robotInfo")
            result = {
                "robot_model": str(getattr(info, "type", "xCoreRobot")),
                "controller_version": str(getattr(info, "version", "Unknown")),
                "sdk_version": str(self._xcore.BaseRobot.sdkVersion()),
                "robot_class": str(self._robot_class_name or type(self._robot).__name__),
            }
            self._controller_info_cache = dict(result)
            return result
        except Exception as e:
            self._set_last_error(str(e))
            return self._controller_info_cache

    def add_state_callback(self, callback):
        if callback not in self._state_callbacks:
            self._state_callbacks.append(callback)

    def remove_state_callback(self, callback):
        if callback in self._state_callbacks:
            self._state_callbacks.remove(callback)

    def add_error_callback(self, callback):
        if callback not in self._error_callbacks:
            self._error_callbacks.append(callback)

    def remove_error_callback(self, callback):
        if callback in self._error_callbacks:
            self._error_callbacks.remove(callback)

    def get_state(self) -> Optional[_CompatFullState]:
        if not self._connected:
            return None

        joints = self.get_joint_positions(LbotArm.RIGHT_ARM)
        pose = self.get_cartesian_pose(LbotArm.RIGHT_ARM)
        if joints is None or pose is None:
            return None
        pos, euler = pose
        arm_state = _CompatArmState(joints, pos, euler)
        # xCore 单臂：兼容双臂字段，左右臂都回填同一状态
        now_ns = int(time.time() * 1e9)
        return _CompatFullState(arm_state, arm_state, now_ns)

    def get_state_dict(self) -> Optional[Dict[str, Any]]:
        state = self.get_state()
        if state is None:
            return None
        return state.to_dict()

    def get_joint_positions(self, arm: LbotArm) -> Optional[List[float]]:
        del arm
        if not self._connected:
            return None

        joints = self._query_joint_positions()
        if joints is None:
            with self._state_lock:
                return None if self._last_joints is None else list(self._last_joints)

        with self._state_lock:
            self._last_joints = list(joints)
            self._last_state_ts = time.time()
        return joints

    def get_cartesian_pose(self, arm: LbotArm) -> Optional[Tuple[LbotPosition, LbotEuler]]:
        del arm
        if not self._connected:
            return None

        pose = self._query_cartesian_pose()
        if pose is None:
            with self._state_lock:
                return self._last_pose

        joints = self._query_joint_positions()
        if joints is not None:
            self._update_cache(joints, pose)
        return pose

    def get_cartesian_pose_dict(self, arm: LbotArm) -> Optional[Dict[str, Any]]:
        pose = self.get_cartesian_pose(arm)
        if pose is None:
            return None
        position, euler = pose
        return {"position": position.to_dict(), "euler": euler.to_dict()}

    def move_to_joint_target(
        self,
        arm: LbotArm,
        target_joints: List[float],
        speed: float = 0.5,
        accel: float = 0.1,
        block: bool = True,
    ) -> bool:
        del arm, accel
        if not self._connected:
            self._set_last_error("机器人未连接")
            return False

        try:
            t_block0 = time.time()
            self._stop_follow()
            self._prepare_nrt_mode()
            joints = self._normalize_joints(target_joints)
            speed_ratio = self._clamp(self._speed_to_ratio(speed), 0.02, 1.0)
            sdk_speed = self._ratio_to_absj_speed(speed_ratio)

            # zone=-1 使用 SDK 默认转弯区；0 可能与官方示例不一致
            cmd = self._xcore.MoveAbsJCommand(joints, sdk_speed, -1)
            try:
                cmd.jointSpeed = speed_ratio
            except Exception:
                pass

            ec = {}
            self._robot.moveReset(ec)
            self._raise_if_ec(ec, "moveReset")

            cmd_id = self._xcore.PyString()
            self._robot.moveAppend([cmd], cmd_id, ec)
            self._raise_if_ec(ec, "moveAppend(MoveAbsJ)")

            self._robot.moveStart(ec)
            self._raise_if_ec(ec, "moveStart")
            t_after_sdk = time.time()

            motion_ok = True
            converge_ok: Optional[bool] = None
            if block:
                motion_ok = bool(
                    self._wait_motion_done(
                        timeout=float(self._motion_wait_timeout_sec)
                    )
                )
            t_after_motion = time.time()
            if block and not motion_ok:
                self._set_last_error("等待关节运动完成超时")
                self._log_move_block_timing(
                    "MoveAbsJ",
                    t_block0=t_block0,
                    t_after_sdk=t_after_sdk,
                    t_after_motion=t_after_motion,
                    t_end=t_after_motion,
                    motion_ok=False,
                    converge_ok=None,
                    speed_ratio=speed_ratio,
                )
                return False

            # operationState=idle 时 UDP 关节往往尚未收敛；再等反馈与指令一致
            converge_ok = True
            if block and not self._joint_converge_skip_override:
                conv_tol_deg = self._resolve_joint_converge_tol_deg()
                converge_ok = bool(
                    self._wait_joint_feedback_match(
                        joints,
                        timeout_sec=float(
                            os.environ.get(
                                "DEXBOT_XCORE_JOINT_CONVERGE_TIMEOUT",
                                str(self._joint_converge_timeout_sec),
                            )
                        ),
                        tol_deg=conv_tol_deg,
                    )
                )
            elif block and self._joint_converge_skip_override:
                self._last_joint_converge_tol_deg = None
                self._last_joint_converge_err_deg = None
            t_end = time.time()
            if block:
                self._log_move_block_timing(
                    "MoveAbsJ",
                    t_block0=t_block0,
                    t_after_sdk=t_after_sdk,
                    t_after_motion=t_after_motion,
                    t_end=t_end,
                    motion_ok=motion_ok,
                    converge_ok=converge_ok,
                    speed_ratio=speed_ratio,
                )
            else:
                self._last_move_timing_line = (
                    f"MoveAbsJ timing: block=False spd_ratio={speed_ratio:.3f} "
                    f"sdk_cmd={max(0.0, t_after_sdk - t_block0):.3f}s "
                    f"total={max(0.0, t_end - t_block0):.3f}s"
                )
            if block and converge_ok is False:
                self._set_last_error(
                    "控制器已 idle 但关节反馈与目标偏差仍大："
                    "可能被安全策略/奇异限制拦截，或目标不可达；"
                    "可调大 DEXBOT_XCORE_JOINT_CONVERGE_TIMEOUT / TOL_DEG 或检查示教点。"
                )
                return False

            pose = self._query_cartesian_pose()
            act = self._query_joint_positions()
            if act is not None and pose is not None:
                self._update_cache(list(act[: len(joints)]), pose)
            elif pose is not None:
                self._update_cache(joints, pose)
            return True
        except Exception as e:
            self._set_last_error(str(e))
            self._notify_error(-1, str(e))
            return False

    def move_to_pose_target(
        self,
        arm: LbotArm,
        position: LbotPosition,
        euler: LbotEuler,
        speed: float = 0.5,
        accel: float = 0.1,
        block: bool = True,
    ) -> bool:
        del arm, accel
        if not self._connected:
            self._set_last_error("机器人未连接")
            return False

        try:
            t_block0 = time.time()
            self._stop_follow()
            self._prepare_nrt_mode()

            target_flan = [
                float(position.x),
                float(position.y),
                float(position.z),
                float(euler.x),
                float(euler.y),
                float(euler.z),
            ]
            target = self._flange_to_end_pose(target_flan)
            cmd = self._xcore.MoveJCommand(
                target, self._cartesian_speed_to_mm(speed), -1
            )

            ec = {}
            self._robot.moveReset(ec)
            self._raise_if_ec(ec, "moveReset")

            cmd_id = self._xcore.PyString()
            self._robot.moveAppend([cmd], cmd_id, ec)
            self._raise_if_ec(ec, "moveAppend(MoveJ)")

            self._robot.moveStart(ec)
            self._raise_if_ec(ec, "moveStart")
            t_after_sdk = time.time()

            motion_ok = True
            if block:
                motion_ok = bool(
                    self._wait_motion_done(
                        timeout=float(self._motion_wait_timeout_sec)
                    )
                )
            t_after_motion = time.time()
            if block:
                self._log_move_block_timing(
                    "MoveJ",
                    t_block0=t_block0,
                    t_after_sdk=t_after_sdk,
                    t_after_motion=t_after_motion,
                    t_end=t_after_motion,
                    motion_ok=motion_ok,
                    converge_ok=None,
                    speed_ratio=self._clamp(self._speed_to_ratio(speed), 0.02, 1.0),
                )
            if block and not motion_ok:
                inner = (self._last_error or "").strip()
                self._set_last_error(
                    "等待 MoveJ 完成超时"
                    + (f" ({inner})" if inner else "")
                )
                return False
            pose = self._query_cartesian_pose()
            act = self._query_joint_positions()
            if act is not None and pose is not None:
                self._update_cache(list(act[: self._joint_count]), pose)
            elif pose is not None and self._last_joints is not None:
                lj = self._last_joints
                if len(lj) >= self._joint_count:
                    self._update_cache(list(lj[: self._joint_count]), pose)
            return True
        except Exception as e:
            self._set_last_error(str(e))
            self._notify_error(-1, str(e))
            return False

    def linear_move_to_pose(
        self,
        arm: LbotArm,
        position: LbotPosition,
        euler: LbotEuler,
        speed: float = 0.5,
        accel: float = 0.1,
        block: bool = True,
    ) -> bool:
        del arm, accel
        if not self._connected:
            self._set_last_error("机器人未连接")
            return False

        try:
            self._stop_follow()
            self._prepare_nrt_mode()

            target_flan = [
                float(position.x),
                float(position.y),
                float(position.z),
                float(euler.x),
                float(euler.y),
                float(euler.z),
            ]
            target = self._flange_to_end_pose(target_flan)
            cmd = self._xcore.MoveLCommand(
                target, self._cartesian_speed_to_mm(speed), -1
            )

            ec = {}
            self._robot.moveReset(ec)
            self._raise_if_ec(ec, "moveReset")

            cmd_id = self._xcore.PyString()
            self._robot.moveAppend([cmd], cmd_id, ec)
            self._raise_if_ec(ec, "moveAppend(MoveL)")

            self._robot.moveStart(ec)
            self._raise_if_ec(ec, "moveStart")

            if block and not self._wait_motion_done(
                timeout=float(self._motion_wait_timeout_sec)
            ):
                self._set_last_error("等待 MoveL 完成超时")
                return False
            pose = self._query_cartesian_pose()
            act = self._query_joint_positions()
            if act is not None and pose is not None:
                self._update_cache(list(act[: self._joint_count]), pose)
            elif pose is not None and self._last_joints is not None:
                lj = self._last_joints
                if len(lj) >= self._joint_count:
                    self._update_cache(list(lj[: self._joint_count]), pose)
            return True
        except Exception as e:
            self._set_last_error(str(e))
            self._notify_error(-1, str(e))
            return False

    def configure_motion_timeouts(
        self,
        *,
        motion_wait_sec: float,
        joint_converge_sec: float,
        joint_converge_tol_deg: float = 2.5,
    ) -> None:
        self._motion_wait_timeout_sec = max(0.5, float(motion_wait_sec))
        self._joint_converge_timeout_sec = max(0.5, float(joint_converge_sec))
        self._default_joint_converge_tol_deg = max(
            0.5, float(joint_converge_tol_deg)
        )

    def set_joint_converge_tol_override(self, tol_deg: Optional[float]) -> None:
        """临时覆盖关节收敛容差（度）；``None`` 恢复默认/环境变量。"""
        if tol_deg is None:
            self._joint_converge_tol_override = None
        else:
            self._joint_converge_tol_override = max(0.5, float(tol_deg))

    def set_joint_converge_skip_override(self, skip: bool) -> None:
        """为 true 时跳过 idle 后的 ``_wait_joint_feedback_match``（仅信 motion_wait）。"""
        self._joint_converge_skip_override = bool(skip)

    def _resolve_joint_converge_tol_deg(self) -> float:
        if self._joint_converge_tol_override is not None:
            return float(self._joint_converge_tol_override)
        env = os.environ.get("DEXBOT_XCORE_JOINT_CONVERGE_TOL_DEG", "").strip()
        if env:
            return max(0.5, float(env))
        return float(self._default_joint_converge_tol_deg)

    def pop_move_timing_line(self) -> Optional[str]:
        """``move_to_joint_target`` / ``move_to_pose_target`` 结束后由节点 ``_trace`` 读出。"""
        line = self._last_move_timing_line
        self._last_move_timing_line = None
        return line

    def _log_move_block_timing(
        self,
        kind: str,
        *,
        t_block0: float,
        t_after_sdk: float,
        t_after_motion: float,
        t_end: float,
        motion_ok: bool,
        converge_ok: Optional[bool] = None,
        speed_ratio: Optional[float] = None,
    ) -> None:
        sdk_s = max(0.0, t_after_sdk - t_block0)
        motion_s = max(0.0, t_after_motion - t_after_sdk)
        conv_s = max(0.0, t_end - t_after_motion)
        total_s = max(0.0, t_end - t_block0)
        mode = self._last_motion_wait_mode or "?"
        err_d = self._last_joint_converge_err_deg
        err_s = f"{err_d:.2f}deg" if err_d is not None else "n/a"
        tol_d = self._last_joint_converge_tol_deg
        tol_s = f" conv_tol={tol_d:.1f}deg" if tol_d is not None else ""
        spd_s = (
            f" spd_ratio={float(speed_ratio):.3f}"
            if speed_ratio is not None
            else ""
        )
        if self._joint_converge_skip_override and conv_s < 0.001:
            conv_tag = "skipped"
        elif converge_ok is None:
            conv_tag = "n/a"
        else:
            conv_tag = f"ok={converge_ok}"
        self._last_move_timing_line = (
            f"{kind} timing:{spd_s}{tol_s} sdk_cmd={sdk_s:.3f}s "
            f"motion_wait={motion_s:.3f}s mode={mode} "
            f"joint_converge={conv_s:.3f}s {conv_tag} err={err_s} "
            f"total={total_s:.3f}s motion_ok={motion_ok}"
        )

    def joint_follow(self, arm: LbotArm, joints: List[float], follow: bool = True) -> bool:
        del arm
        if not self._connected:
            self._set_last_error("机器人未连接")
            return False

        target = self._normalize_joints(joints)

        # 首选实时 FollowPosition，失败时降级为非实时短指令。
        if self._rt_follow_enabled and self._follow_available:
            try:
                self._prepare_follow_mode()
                if self._follow_controller is None:
                    self._start_follow(target, follow=follow)
                else:
                    scale = 1.8 if follow else 0.8
                    if abs(scale - self._follow_scale) > 1e-6:
                        self._follow_controller.setScale(scale)
                        self._follow_scale = scale
                    if not self._follow_active:
                        self._start_follow(target, follow=follow)
                    else:
                        self._follow_controller.update(target)
                self._follow_last_ts = time.time()
                with self._state_lock:
                    self._last_joints = list(target)
                return True
            except Exception as e:
                self._follow_available = False
                self._set_last_error(f"FollowPosition 不可用，降级到 NRT: {e}")

        # 降级路径：短非阻塞 MoveAbsJ
        try:
            self._prepare_nrt_mode()
            now = time.time()
            if now - self._fallback_follow_last_ts < self._fallback_follow_min_interval_s:
                with self._state_lock:
                    self._last_joints = list(target)
                return True

            follow_ratio = 0.15 if follow else 0.08
            cmd = self._xcore.MoveAbsJCommand(
                target, self._ratio_to_absj_speed(follow_ratio), -1
            )
            try:
                cmd.jointSpeed = follow_ratio
            except Exception:
                pass
            ec = {}
            self._robot.moveReset(ec)
            self._raise_if_ec(ec, "moveReset(fallback follow)")
            cmd_id = self._xcore.PyString()
            self._robot.moveAppend([cmd], cmd_id, ec)
            self._raise_if_ec(ec, "moveAppend(fallback follow)")
            self._robot.moveStart(ec)
            self._raise_if_ec(ec, "moveStart(fallback follow)")
            self._fallback_follow_last_ts = now
            with self._state_lock:
                self._last_joints = list(target)
            return True
        except Exception as e:
            self._set_last_error(str(e))
            self._notify_error(-1, str(e))
            return False

    def l6_set_position(self, arm: LbotArm, position: List[int]) -> bool:
        del arm, position
        self._set_last_error("xCore 后端不支持机械臂侧 l6_set_position")
        return False

    def l6_set_velocity(self, arm: LbotArm, velocity: List[int]) -> bool:
        del arm, velocity
        self._set_last_error("xCore 后端不支持机械臂侧 l6_set_velocity")
        return False

    def l6_set_effort(self, arm: LbotArm, effort: List[int]) -> bool:
        del arm, effort
        self._set_last_error("xCore 后端不支持机械臂侧 l6_set_effort")
        return False

    def l10_set_position(self, arm: LbotArm, position: List[int]) -> bool:
        del arm, position
        self._set_last_error("xCore 后端不支持机械臂侧 l10_set_position")
        return False

    def l10_set_velocity(self, arm: LbotArm, velocity: List[int]) -> bool:
        del arm, velocity
        self._set_last_error("xCore 后端不支持机械臂侧 l10_set_velocity")
        return False

    def l10_set_effort(self, arm: LbotArm, effort: List[int]) -> bool:
        del arm, effort
        self._set_last_error("xCore 后端不支持机械臂侧 l10_set_effort")
        return False

    def compute_forward_kinematics(
        self, arm: LbotArm, joints: List[float]
    ) -> Optional[Tuple[LbotPosition, LbotEuler]]:
        del arm
        if not self._connected:
            self._set_last_error("机器人未连接")
            return None
        try:
            js = self._normalize_joints(joints)
            ec = {}
            cart = self._model.calcFk(js, self._toolset, ec)
            self._raise_if_ec(ec, "calcFk")

            # calcFk 基于 toolset 语义返回 endInRef；为与 posture(flangeInBase)
            # 及上层 RobotController 语义一致，这里统一转换回 flangeInBase。
            end_pose = [
                float(cart.trans[0]),
                float(cart.trans[1]),
                float(cart.trans[2]),
                float(cart.rpy[0]),
                float(cart.rpy[1]),
                float(cart.rpy[2]),
            ]
            flange_pose = self._end_to_flange_pose(end_pose)
            pos = LbotPosition(
                x=float(flange_pose[0]),
                y=float(flange_pose[1]),
                z=float(flange_pose[2]),
            )
            euler = LbotEuler(
                x=float(flange_pose[3]),
                y=float(flange_pose[4]),
                z=float(flange_pose[5]),
            )
            return pos, euler
        except Exception as e:
            self._set_last_error(str(e))
            return None

    def _calc_ik_from_end_pose6(self, end_pose_6: List[float]) -> Optional[List[float]]:
        """endInRef 6D → 关节角；失败时尝试 calcIk_SearchElbow 遍历臂角。"""
        if self._model is None or self._toolset is None:
            return None
        target = self._xcore.CartesianPosition([float(v) for v in end_pose_6[:6]])
        ec: Dict[str, Any] = {}
        try:
            joints = self._model.calcIk(target, self._toolset, ec)
            if not self._ec_has_error(ec):
                return self._normalize_joints(joints)
        except Exception as e:
            self._set_last_error(str(e))
        search = getattr(self._model, "calcIk_SearchElbow", None)
        if not callable(search):
            if self._ec_has_error(ec):
                self._set_last_error(f"calcIk 失败: {self._format_ec(ec)}")
            return None
        ec2: Dict[str, Any] = {}
        try:
            joints = search(target, self._toolset, 0.05, ec2)
            if not self._ec_has_error(ec2):
                return self._normalize_joints(joints)
            self._set_last_error(
                f"calcIk/SearchElbow 失败: {self._format_ec(ec2) or self._format_ec(ec)}"
            )
            return None
        except Exception as e:
            self._set_last_error(str(e))
            return None

    def compute_inverse_kinematics(
        self,
        arm: LbotArm,
        position: LbotPosition,
        euler: LbotEuler,
        initial_joints: List[float] = None,
    ) -> Optional[List[float]]:
        del arm, initial_joints
        if not self._connected:
            self._set_last_error("机器人未连接")
            return None

        try:
            target_flan = [
                float(position.x),
                float(position.y),
                float(position.z),
                float(euler.x),
                float(euler.y),
                float(euler.z),
            ]
            target_end = self._flange_to_end_pose(target_flan)
            return self._calc_ik_from_end_pose6(target_end)
        except Exception as e:
            self._set_last_error(str(e))
            return None

    def set_tool_frame(self, arm: LbotArm, name: str, position: LbotPosition, euler: LbotEuler) -> bool:
        del arm
        if not self._connected or self._robot is None:
            self._set_last_error("机器人未连接")
            return False

        frame_name = self._normalize_frame_name(name)
        if not frame_name:
            self._set_last_error("工具坐标系名称为空")
            return False

        self._tool_frames[frame_name] = (
            self._copy_position(position),
            self._copy_euler(euler),
        )
        if frame_name == self._current_tool_name:
            return self._apply_selected_frames("set_tool_frame")
        return True

    def get_tool_frame(self, arm: LbotArm, name: str) -> Optional[Tuple[LbotPosition, LbotEuler]]:
        del arm
        frame_name = self._normalize_frame_name(name)
        if not frame_name:
            return None
        frame = self._tool_frames.get(frame_name)
        if frame is None:
            return None
        pos, euler = frame
        return self._copy_position(pos), self._copy_euler(euler)

    def get_current_tool_frame(self, arm: LbotArm) -> Optional[Tuple[str, LbotPosition, LbotEuler]]:
        del arm
        self._ensure_current_frames_cached()
        frame = self._tool_frames.get(self._current_tool_name)
        if frame is None:
            return None
        pos, euler = frame
        return self._current_tool_name, self._copy_position(pos), self._copy_euler(euler)

    def change_tool_frame(self, arm: LbotArm, name: str) -> bool:
        del arm
        if not self._connected or self._robot is None:
            self._set_last_error("机器人未连接")
            return False

        frame_name = self._normalize_frame_name(name)
        if not frame_name:
            self._set_last_error("工具坐标系名称为空")
            return False

        # Prefer native name switching first to preserve controller behavior.
        native_toolset = self._try_set_toolset_by_names(frame_name, self._current_work_name)
        if native_toolset is not None:
            self._current_tool_name = frame_name
            self._toolset = native_toolset
            self._tool_frames[frame_name] = self._frame_to_pose(native_toolset.end)
            self._work_frames[self._current_work_name] = self._frame_to_pose(native_toolset.ref)
            return True

        if frame_name not in self._tool_frames:
            self._set_last_error(f"工具坐标系不存在: {frame_name}")
            return False

        self._current_tool_name = frame_name
        return self._apply_selected_frames("change_tool_frame")

    def delete_tool_frame(self, arm: LbotArm, name: str) -> bool:
        del arm
        frame_name = self._normalize_frame_name(name)
        if not frame_name:
            return False
        if frame_name == self._current_tool_name:
            self._set_last_error("不能删除当前正在使用的工具坐标系")
            return False
        if frame_name not in self._tool_frames:
            return False
        self._tool_frames.pop(frame_name, None)
        return True

    def get_all_tool_frames(self, arm: LbotArm) -> Optional[List[str]]:
        del arm
        self._ensure_current_frames_cached()
        names = sorted(self._tool_frames.keys())
        if self._current_tool_name in names:
            names.remove(self._current_tool_name)
            names.insert(0, self._current_tool_name)
        return names

    def set_work_frame(self, arm: LbotArm, name: str, position: LbotPosition, euler: LbotEuler) -> bool:
        del arm
        if not self._connected or self._robot is None:
            self._set_last_error("机器人未连接")
            return False

        frame_name = self._normalize_frame_name(name)
        if not frame_name:
            self._set_last_error("工件坐标系名称为空")
            return False

        self._work_frames[frame_name] = (
            self._copy_position(position),
            self._copy_euler(euler),
        )
        if frame_name == self._current_work_name:
            return self._apply_selected_frames("set_work_frame")
        return True

    def get_work_frame(self, arm: LbotArm, name: str) -> Optional[Tuple[LbotPosition, LbotEuler]]:
        del arm
        frame_name = self._normalize_frame_name(name)
        if not frame_name:
            return None
        frame = self._work_frames.get(frame_name)
        if frame is None:
            return None
        pos, euler = frame
        return self._copy_position(pos), self._copy_euler(euler)

    def change_work_frame(self, arm: LbotArm, name: str) -> bool:
        del arm
        if not self._connected or self._robot is None:
            self._set_last_error("机器人未连接")
            return False

        frame_name = self._normalize_frame_name(name)
        if not frame_name:
            self._set_last_error("工件坐标系名称为空")
            return False

        native_toolset = self._try_set_toolset_by_names(self._current_tool_name, frame_name)
        if native_toolset is not None:
            self._current_work_name = frame_name
            self._toolset = native_toolset
            self._tool_frames[self._current_tool_name] = self._frame_to_pose(native_toolset.end)
            self._work_frames[frame_name] = self._frame_to_pose(native_toolset.ref)
            return True

        if frame_name not in self._work_frames:
            self._set_last_error(f"工件坐标系不存在: {frame_name}")
            return False

        self._current_work_name = frame_name
        return self._apply_selected_frames("change_work_frame")

    def delete_work_frame(self, arm: LbotArm, name: str) -> bool:
        del arm
        frame_name = self._normalize_frame_name(name)
        if not frame_name:
            return False
        if frame_name == self._current_work_name:
            self._set_last_error("不能删除当前正在使用的工件坐标系")
            return False
        if frame_name not in self._work_frames:
            return False
        self._work_frames.pop(frame_name, None)
        return True

    def get_all_work_frames(self, arm: LbotArm) -> Optional[List[str]]:
        del arm
        self._ensure_current_frames_cached()
        names = sorted(self._work_frames.keys())
        if self._current_work_name in names:
            names.remove(self._current_work_name)
            names.insert(0, self._current_work_name)
        return names

    def get_toolset_config(self) -> Optional[Dict[str, Any]]:
        if not self._connected or self._robot is None:
            return None
        toolset = self._sync_toolset_from_robot() or self._toolset
        if toolset is None:
            return None
        end_pos, end_euler = self._frame_to_pose(toolset.end)
        ref_pos, ref_euler = self._frame_to_pose(toolset.ref)
        load = getattr(toolset, "load", None)
        return {
            "tool_name": self._current_tool_name,
            "wobj_name": self._current_work_name,
            "end": {
                "position": end_pos.to_dict(),
                "euler": end_euler.to_dict(),
            },
            "ref": {
                "position": ref_pos.to_dict(),
                "euler": ref_euler.to_dict(),
            },
            "load": self._load_to_dict(load),
        }

    def set_toolset_config(self, config: Dict[str, Any]) -> bool:
        if not self._connected or self._robot is None:
            self._set_last_error("机器人未连接")
            return False
        if not isinstance(config, dict):
            self._set_last_error("set_toolset_config 需要 dict 参数")
            return False

        self._ensure_current_frames_cached()
        tool_pose = self._tool_frames.get(self._current_tool_name)
        work_pose = self._work_frames.get(self._current_work_name)
        if tool_pose is None or work_pose is None:
            self._set_last_error("当前工具工件坐标系不可用")
            return False

        parsed_tool = self._parse_pose_spec(config.get("tool") or config.get("end"))
        parsed_work = self._parse_pose_spec(config.get("wobj") or config.get("work") or config.get("ref"))
        if parsed_tool is not None:
            tool_pose = parsed_tool
        if parsed_work is not None:
            work_pose = parsed_work

        toolset = self._build_toolset(tool_pose, work_pose)
        load_cfg = config.get("load")
        if isinstance(load_cfg, dict):
            self._apply_load_to_toolset(toolset, load_cfg)

        if not self._apply_toolset(toolset, "set_toolset_config"):
            return False
        self._tool_frames[self._current_tool_name] = tool_pose
        self._work_frames[self._current_work_name] = work_pose
        return True

    def set_toolset_by_name(self, tool_name: str, wobj_name: str) -> bool:
        if not self._connected or self._robot is None:
            self._set_last_error("机器人未连接")
            return False
        tool_name = self._normalize_frame_name(tool_name)
        wobj_name = self._normalize_frame_name(wobj_name)
        if not tool_name or not wobj_name:
            self._set_last_error("tool_name/wobj_name 不能为空")
            return False

        toolset = self._try_set_toolset_by_names(tool_name, wobj_name, quiet=False)
        if toolset is None:
            return False

        self._current_tool_name = tool_name
        self._current_work_name = wobj_name
        self._toolset = toolset
        self._tool_frames[tool_name] = self._frame_to_pose(toolset.end)
        self._work_frames[wobj_name] = self._frame_to_pose(toolset.ref)
        return True

    def get_base_frame(self) -> Optional[Tuple[LbotPosition, LbotEuler]]:
        frame = self._sync_base_frame_from_robot()
        if frame is None:
            frame = self._base_frame
        if frame is None:
            return None
        return self._array6_to_pose(frame)

    def set_base_frame(self, position: LbotPosition, euler: LbotEuler) -> bool:
        if not self._connected or self._robot is None:
            self._set_last_error("机器人未连接")
            return False
        try:
            frame = self._pose_to_frame(position, euler)
            ec = {}
            self._robot.setBaseFrame(frame, ec)
            self._raise_if_ec(ec, "setBaseFrame")
            self._base_frame = [
                float(position.x),
                float(position.y),
                float(position.z),
                float(euler.x),
                float(euler.y),
                float(euler.z),
            ]
            return True
        except Exception as e:
            self._set_last_error(str(e))
            return False

    def clear_servo_alarm(self) -> bool:
        if not self._connected or self._robot is None:
            self._set_last_error("机器人未连接")
            return False
        try:
            ec = {}
            self._robot.clearServoAlarm(ec)
            self._raise_if_ec(ec, "clearServoAlarm")
            return True
        except Exception as e:
            self._set_last_error(str(e))
            return False

    def set_default_speed(self, speed_mm: float) -> bool:
        if not self._connected or self._robot is None:
            self._set_last_error("机器人未连接")
            return False
        try:
            ec = {}
            self._robot.setDefaultSpeed(float(speed_mm), ec)
            self._raise_if_ec(ec, "setDefaultSpeed")
            return True
        except Exception as e:
            self._set_last_error(str(e))
            return False

    def set_default_zone(self, zone_mm: int) -> bool:
        if not self._connected or self._robot is None:
            self._set_last_error("机器人未连接")
            return False
        try:
            ec = {}
            self._robot.setDefaultZone(int(zone_mm), ec)
            self._raise_if_ec(ec, "setDefaultZone")
            return True
        except Exception as e:
            self._set_last_error(str(e))
            return False

    def get_acceleration(self) -> Optional[Tuple[float, float]]:
        if not self._connected or self._robot is None:
            return None
        try:
            acc = self._xcore.PyTypeDouble()
            jerk = self._xcore.PyTypeDouble()
            ec = {}
            self._robot.getAcceleration(acc, jerk, ec)
            self._raise_if_ec(ec, "getAcceleration")
            return float(acc.content()), float(jerk.content())
        except Exception as e:
            self._set_last_error(str(e))
            return None

    def adjust_acceleration(self, acc: float, jerk: float) -> bool:
        if not self._connected or self._robot is None:
            self._set_last_error("机器人未连接")
            return False
        try:
            ec = {}
            self._robot.adjustAcceleration(float(acc), float(jerk), ec)
            self._raise_if_ec(ec, "adjustAcceleration")
            return True
        except Exception as e:
            self._set_last_error(str(e))
            return False

    def query_controller_log(
        self,
        count: int = 10,
        levels: Optional[Sequence[Any]] = None,
    ) -> Optional[List[Dict[str, Any]]]:
        if not self._connected or self._robot is None:
            self._set_last_error("机器人未连接")
            return None
        try:
            ec = {}
            log_levels = self._resolve_log_levels(levels)
            logs = self._robot.queryControllerLog(int(count), log_levels, ec)
            self._raise_if_ec(ec, "queryControllerLog")
            result: List[Dict[str, Any]] = []
            for item in logs:
                result.append(
                    {
                        "id": int(getattr(item, "id", -1)),
                        "timestamp": str(getattr(item, "timestamp", "")),
                        "content": str(getattr(item, "content", "")),
                        "repair": str(getattr(item, "repair", "")),
                    }
                )
            return result
        except Exception as e:
            self._set_last_error(str(e))
            return None

    def query_event_info(self, event_type: Any) -> Optional[Dict[str, Any]]:
        if not self._connected or self._robot is None:
            self._set_last_error("机器人未连接")
            return None
        try:
            event = self._resolve_event_type(event_type)
            ec = {}
            info = self._robot.queryEventInfo(event, ec)
            self._raise_if_ec(ec, "queryEventInfo")
            if isinstance(info, dict):
                return info
            return {"value": info}
        except Exception as e:
            self._set_last_error(str(e))
            return None

    def set_event_watcher(self, event_type: Any, callback: Callable[[Dict[str, Any]], None]) -> bool:
        if not self._connected or self._robot is None:
            self._set_last_error("机器人未连接")
            return False
        if not callable(callback):
            self._set_last_error("callback 不可调用")
            return False
        try:
            event = self._resolve_event_type(event_type)
            event_key = int(getattr(event, "value", event))

            def _wrapped(payload: Dict[str, Any]):
                data = payload if isinstance(payload, dict) else {"value": payload}
                callback(data)

            ec = {}
            self._robot.setEventWatcher(event, _wrapped, ec)
            self._raise_if_ec(ec, "setEventWatcher")
            self._event_watchers[event_key] = callback
            return True
        except Exception as e:
            self._set_last_error(str(e))
            return False

    def clear_event_watcher(self, event_type: Any) -> bool:
        if not self._connected or self._robot is None:
            self._set_last_error("机器人未连接")
            return False
        try:
            event = self._resolve_event_type(event_type)
            event_key = int(getattr(event, "value", event))
            ec = {}
            self._robot.setNoneEventWatcher(event, ec)
            self._raise_if_ec(ec, "setNoneEventWatcher")
            self._event_watchers.pop(event_key, None)
            return True
        except Exception as e:
            self._set_last_error(str(e))
            return False

    def enable_collision_detection(
        self,
        sensitivity: Optional[Sequence[float]] = None,
        fallback: float = 0.01,
        behaviour: Any = None,
    ) -> bool:
        if not self._connected or self._robot is None:
            self._set_last_error("机器人未连接")
            return False
        try:
            values = self._normalize_collision_sensitivity(sensitivity)
            ec = {}
            try:
                stop_level = self._resolve_stop_level(behaviour)
                self._robot.enableCollisionDetection(values, stop_level, float(fallback), ec)
            except TypeError:
                ec = {}
                self._robot.enableCollisionDetection(values, float(fallback), ec)
            self._raise_if_ec(ec, "enableCollisionDetection")
            return True
        except Exception as e:
            self._set_last_error(str(e))
            return False

    def disable_collision_detection(self) -> bool:
        if not self._connected or self._robot is None:
            self._set_last_error("机器人未连接")
            return False
        try:
            ec = {}
            self._robot.disableCollisionDetection(ec)
            self._raise_if_ec(ec, "disableCollisionDetection")
            return True
        except Exception as e:
            self._set_last_error(str(e))
            return False

    def set_avoid_singularity(
        self,
        enable: bool = True,
        method: Any = None,
        threshold: float = 0.02,
    ) -> bool:
        if not self._connected or self._robot is None:
            self._set_last_error("机器人未连接")
            return False
        try:
            avoid_method = self._resolve_avoid_method(method)
            ec = {}
            self._robot.setAvoidSingularity(avoid_method, bool(enable), float(threshold), ec)
            self._raise_if_ec(ec, "setAvoidSingularity")
            return True
        except Exception as e:
            self._set_last_error(str(e))
            return False

    def get_avoid_singularity(self, method: Any = None) -> Optional[bool]:
        if not self._connected or self._robot is None:
            self._set_last_error("机器人未连接")
            return None
        try:
            avoid_method = self._resolve_avoid_method(method)
            ec = {}
            enabled = self._robot.getAvoidSingularity(avoid_method, ec)
            self._raise_if_ec(ec, "getAvoidSingularity")
            return bool(enabled)
        except Exception as e:
            self._set_last_error(str(e))
            return None

    def get_rt_motion_controller(self):
        return getattr(self._xcore, "motioncontrolRT", None) if self._xcore is not None else None

    def calibrate_frame(
        self,
        frame_type: Any,
        points: Sequence[Sequence[float]],
        is_held: bool = True,
        base_aux: Optional[Sequence[float]] = None,
    ) -> Optional[Dict[str, Any]]:
        if not self._connected or self._robot is None:
            self._set_last_error("机器人未连接")
            return None
        try:
            ftype = self._resolve_frame_type(frame_type)
            samples = [self._normalize_joints(list(item)) for item in points]
            if len(samples) == 0:
                self._set_last_error("calibrate_frame 需要至少一个样本点")
                return None
            aux = [0.0, 0.0, 0.0] if base_aux is None else [float(v) for v in base_aux[:3]]
            if len(aux) < 3:
                aux = aux + [0.0] * (3 - len(aux))

            ec = {}
            result = self._robot.calibrateFrame(ftype, samples, bool(is_held), ec, aux)
            self._raise_if_ec(ec, "calibrateFrame")
            pos, euler = self._frame_to_pose(result.frame)
            return {
                "frame": {
                    "position": pos.to_dict(),
                    "euler": euler.to_dict(),
                },
                "errors": [float(v) for v in getattr(result, "errors", [])],
            }
        except Exception as e:
            self._set_last_error(str(e))
            return None

    def set_zero(self, arm: LbotArm) -> bool:
        del arm
        self._set_last_error("xCore SDK 未提供 set_zero 对应接口")
        return False

    def enable_arm(self, arm: LbotArm, enable: bool = True) -> bool:
        del arm
        if not self._connected or self._robot is None:
            self._set_last_error("机器人未连接")
            return False
        try:
            ec = {}
            if enable:
                self._ensure_power_ready()
                self._robot.setOperateMode(self._xcore.OperateMode.automatic, ec)
                self._raise_if_ec(ec, "setOperateMode(automatic)")
                ec = {}
                self._robot.setPowerState(True, ec)
                self._raise_if_ec(ec, "setPowerState(on)")
            else:
                self._robot.setPowerState(False, ec)
                self._raise_if_ec(ec, "setPowerState(off)")
            return True
        except Exception as e:
            self._set_last_error(str(e))
            return False

    def emergency_stop(self, arm: LbotArm, enable: bool = True) -> bool:
        del arm
        if not self._connected or self._robot is None:
            self._set_last_error("机器人未连接")
            return False
        try:
            if enable:
                ec = {}
                try:
                    self._robot.stop(ec)
                    self._raise_if_ec(ec, "stop")
                except Exception:
                    pass
                ec = {}
                self._robot.setPowerState(False, ec)
                self._raise_if_ec(ec, "setPowerState(off)")
            else:
                ec = {}
                self._robot.recoverState(1, ec)
                self._raise_if_ec(ec, "recoverState")
            return True
        except Exception as e:
            self._set_last_error(str(e))
            return False

    def clear_errors(self) -> bool:
        if not self._connected:
            return False
        try:
            ec = {}
            self._robot.clearServoAlarm(ec)
            self._raise_if_ec(ec, "clearServoAlarm")
            ec = {}
            self._robot.recoverState(1, ec)
            self._raise_if_ec(ec, "recoverState")
            return True
        except Exception as e:
            self._set_last_error(str(e))
            return False

    def get_last_error(self) -> str:
        return self._last_error

    def wait_for_motion_completion(self, timeout: Optional[float] = None) -> bool:
        t = (
            float(self._motion_wait_timeout_sec)
            if timeout is None
            else float(timeout)
        )
        return self._wait_motion_done(timeout=t)

    def save_state_to_file(self, filename: str):
        state = self.get_state_dict()
        if state is None:
            return
        import json

        with open(filename, "w", encoding="utf-8") as f:
            json.dump(state, f, indent=2, ensure_ascii=False)

    def __enter__(self):
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        del exc_type, exc_val, exc_tb
        self.disconnect()

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _clamp(value: float, lo: float, hi: float) -> float:
        return max(lo, min(hi, value))

    @staticmethod
    def _parse_bool(value: Any, default: bool = False) -> bool:
        if value is None:
            return default
        text = str(value).strip().lower()
        if text in ("1", "true", "yes", "on"):
            return True
        if text in ("0", "false", "no", "off"):
            return False
        return default

    def _is_rt_follow_robot_compatible(self) -> bool:
        try:
            info = self.get_controller_info() or {}
            model = str(info.get("robot_model", "")).lower()
            # FollowPosition 在 xMate 机型上更稳定；AR 等机型默认禁用
            return "xmate" in model
        except Exception:
            return False

    def _speed_to_ratio(self, speed: float) -> float:
        # 兼容旧接口: 常见输入是 [0,1]，有时会传 rad/s
        if speed <= 1.5:
            return float(speed)
        return float(speed) / 3.0

    def _ratio_to_absj_speed(self, ratio: float) -> float:
        # xCore 官方示例中 MoveAbsJ 常以 1000 作为满速。
        # 这里把归一化速度映射到 [20, 1000]，即使 jointSpeed 未生效，
        # 也能通过构造参数把速度传入控制器。
        return float(self._clamp(ratio, 0.02, 1.0) * 1000.0)

    def _cartesian_speed_to_mm(self, speed: float) -> float:
        # 旧接口 speed 常用 m/s 缩放值，转成 xCore 的 mm/s
        if speed <= 2.0:
            mm = speed * 1000.0
        else:
            mm = speed * 100.0
        return float(self._clamp(mm, 50.0, 2000.0))

    @staticmethod
    def _normalize_frame_name(name: str) -> str:
        if name is None:
            return ""
        return str(name).strip()

    @staticmethod
    def _copy_position(position: LbotPosition) -> LbotPosition:
        return LbotPosition(x=float(position.x), y=float(position.y), z=float(position.z))

    @staticmethod
    def _copy_euler(euler: LbotEuler) -> LbotEuler:
        return LbotEuler(x=float(euler.x), y=float(euler.y), z=float(euler.z))

    @staticmethod
    def _array6_to_pose(values: Sequence[float]) -> Tuple[LbotPosition, LbotEuler]:
        arr = [float(v) for v in values[:6]]
        if len(arr) < 6:
            arr.extend([0.0] * (6 - len(arr)))
        return (
            LbotPosition(x=arr[0], y=arr[1], z=arr[2]),
            LbotEuler(x=arr[3], y=arr[4], z=arr[5]),
        )

    def _frame_to_pose(self, frame: Any) -> Tuple[LbotPosition, LbotEuler]:
        trans = getattr(frame, "trans", None)
        rpy = getattr(frame, "rpy", None)
        if trans is not None and rpy is not None:
            return self._array6_to_pose(
                [float(trans[0]), float(trans[1]), float(trans[2]), float(rpy[0]), float(rpy[1]), float(rpy[2])]
            )
        return self._array6_to_pose(frame)

    def _pose_to_frame(self, position: LbotPosition, euler: LbotEuler):
        return self._xcore.Frame(
            [
                float(position.x),
                float(position.y),
                float(position.z),
                float(euler.x),
                float(euler.y),
                float(euler.z),
            ]
        )

    def _load_to_dict(self, load: Any) -> Dict[str, Any]:
        if load is None:
            return {}
        result: Dict[str, Any] = {}
        try:
            result["mass"] = float(getattr(load, "mass", 0.0))
        except Exception:
            pass
        try:
            result["cog"] = [float(v) for v in getattr(load, "cog", [])]
        except Exception:
            pass
        try:
            result["inertia"] = [float(v) for v in getattr(load, "inertia", [])]
        except Exception:
            pass
        return result

    def _apply_load_to_toolset(self, toolset: Any, load_cfg: Dict[str, Any]):
        load_obj = getattr(toolset, "load", None)
        if load_obj is None:
            return
        try:
            if "mass" in load_cfg:
                load_obj.mass = float(load_cfg["mass"])
        except Exception:
            pass
        try:
            if "cog" in load_cfg:
                cog = [float(v) for v in list(load_cfg["cog"])[:3]]
                if len(cog) < 3:
                    cog.extend([0.0] * (3 - len(cog)))
                load_obj.cog = cog
        except Exception:
            pass
        try:
            if "inertia" in load_cfg:
                inertia = [float(v) for v in list(load_cfg["inertia"])[:6]]
                if len(inertia) < 6:
                    inertia.extend([0.0] * (6 - len(inertia)))
                load_obj.inertia = inertia
        except Exception:
            pass

    def _build_toolset(
        self,
        tool_pose: Tuple[LbotPosition, LbotEuler],
        work_pose: Tuple[LbotPosition, LbotEuler],
    ):
        toolset = self._xcore.Toolset()
        try:
            if self._toolset is not None and hasattr(self._toolset, "load"):
                toolset.load = self._toolset.load
        except Exception:
            pass
        toolset.end = self._pose_to_frame(tool_pose[0], tool_pose[1])
        toolset.ref = self._pose_to_frame(work_pose[0], work_pose[1])
        return toolset

    def _apply_toolset(self, toolset: Any, action: str) -> bool:
        if self._robot is None:
            return False
        try:
            ec = {}
            self._robot.setToolset(toolset, ec)
            self._raise_if_ec(ec, action)
            self._toolset = toolset
            self._ensure_current_frames_cached()
            self._tool_frames[self._current_tool_name] = self._frame_to_pose(toolset.end)
            self._work_frames[self._current_work_name] = self._frame_to_pose(toolset.ref)
            return True
        except Exception as e:
            self._set_last_error(str(e))
            return False

    def _apply_selected_frames(self, action: str) -> bool:
        self._ensure_current_frames_cached()
        tool_pose = self._tool_frames.get(self._current_tool_name)
        work_pose = self._work_frames.get(self._current_work_name)
        if tool_pose is None or work_pose is None:
            self._set_last_error("当前工具/工件坐标系不存在")
            return False
        toolset = self._build_toolset(tool_pose, work_pose)
        return self._apply_toolset(toolset, action)

    def _ensure_current_frames_cached(self):
        if self._toolset is None and self._robot is not None:
            self._toolset = self._sync_toolset_from_robot(quiet=True)
        if self._toolset is None:
            return
        self._tool_frames.setdefault(self._current_tool_name, self._frame_to_pose(self._toolset.end))
        self._work_frames.setdefault(self._current_work_name, self._frame_to_pose(self._toolset.ref))

    def _try_set_toolset_by_names(
        self, tool_name: str, wobj_name: str, quiet: bool = True
    ):
        if self._robot is None:
            return None
        try:
            ec = {}
            toolset = self._robot.setToolset(tool_name, wobj_name, ec)
            self._raise_if_ec(ec, f"setToolset({tool_name}, {wobj_name})")
            return toolset
        except Exception as e:
            if not quiet:
                self._set_last_error(str(e))
            return None

    def _parse_pose_spec(self, spec: Any) -> Optional[Tuple[LbotPosition, LbotEuler]]:
        if spec is None:
            return None
        if isinstance(spec, (list, tuple)):
            if len(spec) >= 6:
                return self._array6_to_pose(spec)
            if len(spec) == 2 and isinstance(spec[0], LbotPosition) and isinstance(spec[1], LbotEuler):
                return self._copy_position(spec[0]), self._copy_euler(spec[1])
        if isinstance(spec, dict):
            if "position" in spec and "euler" in spec:
                pos_raw = spec.get("position", {})
                euler_raw = spec.get("euler", {})
                try:
                    return (
                        LbotPosition(
                            x=float(pos_raw.get("x", 0.0)),
                            y=float(pos_raw.get("y", 0.0)),
                            z=float(pos_raw.get("z", 0.0)),
                        ),
                        LbotEuler(
                            x=float(euler_raw.get("x", 0.0)),
                            y=float(euler_raw.get("y", 0.0)),
                            z=float(euler_raw.get("z", 0.0)),
                        ),
                    )
                except Exception:
                    return None
            keys = ("x", "y", "z", "rx", "ry", "rz")
            if all(k in spec for k in keys):
                return self._array6_to_pose(
                    [spec["x"], spec["y"], spec["z"], spec["rx"], spec["ry"], spec["rz"]]
                )
        return None

    def _resolve_enum_value(self, enum_cls: Any, value: Any, default_name: str):
        if value is None:
            return getattr(enum_cls, default_name)
        if isinstance(value, str):
            text = value.strip()
            if hasattr(enum_cls, text):
                return getattr(enum_cls, text)
            return enum_cls(int(text))
        if isinstance(value, int):
            return enum_cls(int(value))
        return value

    def _resolve_event_type(self, event_type: Any):
        return self._resolve_enum_value(self._xcore.Event, event_type, "safety")

    def _resolve_stop_level(self, stop_level: Any):
        return self._resolve_enum_value(self._xcore.StopLevel, stop_level, "stop1")

    def _resolve_avoid_method(self, method: Any):
        return self._resolve_enum_value(self._xcore.AvoidSingularityMethod, method, "lockAxis4")

    def _resolve_frame_type(self, frame_type: Any):
        return self._resolve_enum_value(self._xcore.FrameType, frame_type, "tool")

    def _resolve_log_levels(self, levels: Optional[Sequence[Any]]) -> set:
        if levels is None:
            return set()
        if not isinstance(levels, (list, tuple, set)):
            levels = [levels]
        resolved = set()
        for item in levels:
            resolved.add(self._resolve_enum_value(self._xcore.LogInfoLevel, item, "info"))
        return resolved

    def _normalize_collision_sensitivity(
        self, sensitivity: Optional[Sequence[float]]
    ) -> List[float]:
        expected = self._joint_count if self._joint_count > 0 else 6
        if sensitivity is None:
            values = [1.0] * expected
        else:
            values = [float(v) for v in list(sensitivity)]
            if len(values) < expected:
                values.extend([values[-1] if values else 1.0] * (expected - len(values)))
            values = values[:expected]
        return [self._clamp(v, 0.01, 2.0) for v in values]

    def _clear_all_event_watchers(self):
        if self._robot is None or self._xcore is None:
            self._event_watchers.clear()
            return
        for key in list(self._event_watchers.keys()):
            try:
                ec = {}
                self._robot.setNoneEventWatcher(self._xcore.Event(int(key)), ec)
            except Exception:
                pass
        self._event_watchers.clear()

    def _sync_toolset_from_robot(self, quiet: bool = False):
        if self._robot is None:
            return None
        try:
            ec = {}
            toolset = self._robot.toolset(ec)
            self._raise_if_ec(ec, "toolset")
            self._toolset = toolset
            return toolset
        except Exception as e:
            if not quiet:
                self._set_last_error(str(e))
            return None

    def _sync_base_frame_from_robot(self, quiet: bool = False) -> Optional[List[float]]:
        if self._robot is None:
            return None
        try:
            ec = {}
            base_frame = self._robot.baseFrame(ec)
            self._raise_if_ec(ec, "baseFrame")
            self._base_frame = [float(v) for v in base_frame[:6]]
            if len(self._base_frame) < 6:
                self._base_frame.extend([0.0] * (6 - len(self._base_frame)))
            return list(self._base_frame)
        except Exception as e:
            if not quiet:
                self._set_last_error(str(e))
            return self._base_frame

    @staticmethod
    def _pose_almost_equal(
        lhs: Tuple[LbotPosition, LbotEuler],
        rhs: Tuple[LbotPosition, LbotEuler],
        tol: float = 1e-9,
    ) -> bool:
        l_pos, l_euler = lhs
        r_pos, r_euler = rhs
        values = (
            abs(float(l_pos.x) - float(r_pos.x)),
            abs(float(l_pos.y) - float(r_pos.y)),
            abs(float(l_pos.z) - float(r_pos.z)),
            abs(float(l_euler.x) - float(r_euler.x)),
            abs(float(l_euler.y) - float(r_euler.y)),
            abs(float(l_euler.z) - float(r_euler.z)),
        )
        return max(values) <= tol

    def _find_matching_frame_name(
        self,
        frame_map: Dict[str, Tuple[LbotPosition, LbotEuler]],
        target: Tuple[LbotPosition, LbotEuler],
    ) -> Optional[str]:
        for name, pose in frame_map.items():
            try:
                if self._pose_almost_equal(pose, target):
                    return name
            except Exception:
                continue
        return None

    def _query_named_frames_from_robot(self, for_tool: bool) -> Dict[str, Tuple[LbotPosition, LbotEuler]]:
        if self._robot is None:
            return {}
        try:
            ec = {}
            infos = self._robot.toolsInfo(ec) if for_tool else self._robot.wobjsInfo(ec)
            self._raise_if_ec(ec, "toolsInfo" if for_tool else "wobjsInfo")
        except Exception:
            return {}

        result: Dict[str, Tuple[LbotPosition, LbotEuler]] = {}
        for item in infos:
            name = self._normalize_frame_name(getattr(item, "name", ""))
            if not name:
                continue
            try:
                pose = self._frame_to_pose(getattr(item, "pos"))
            except Exception:
                continue
            result[name] = pose
        return result

    def _seed_named_frames(self):
        zero_pose = self._array6_to_pose([0.0, 0.0, 0.0, 0.0, 0.0, 0.0])
        self._ensure_current_frames_cached()

        tool_frames = self._query_named_frames_from_robot(for_tool=True)
        work_frames = self._query_named_frames_from_robot(for_tool=False)
        if tool_frames:
            self._tool_frames.update(tool_frames)
        if work_frames:
            self._work_frames.update(work_frames)

        if self._toolset is None:
            self._tool_frames.setdefault(self._current_tool_name, zero_pose)
            self._work_frames.setdefault(self._current_work_name, zero_pose)
            return

        current_tool_pose = self._frame_to_pose(self._toolset.end)
        current_work_pose = self._frame_to_pose(self._toolset.ref)

        matched_tool = self._find_matching_frame_name(self._tool_frames, current_tool_pose)
        matched_work = self._find_matching_frame_name(self._work_frames, current_work_pose)
        if matched_tool:
            self._current_tool_name = matched_tool
        if matched_work:
            self._current_work_name = matched_work

        self._tool_frames[self._current_tool_name] = current_tool_pose
        self._work_frames[self._current_work_name] = current_work_pose

    def _set_last_error(self, message: str):
        self._last_error = message

    def _notify_error(self, code: int, message: str):
        for cb in list(self._error_callbacks):
            try:
                cb(code, message)
            except Exception:
                pass

    def _normalize_joints(self, joints: List[float]) -> List[float]:
        values = [float(v) for v in joints]
        if self._joint_count <= 0:
            return values
        if len(values) < self._joint_count:
            values = values + [0.0] * (self._joint_count - len(values))
        return values[: self._joint_count]

    @staticmethod
    def _ec_has_error(ec: Dict[str, Any]) -> bool:
        if not ec:
            return False
        code = ec.get("ec", ec.get("value", ec.get("code")))
        if isinstance(code, int) and code != 0:
            return True
        msg = str(ec.get("message", "")).strip().lower()
        if not msg:
            return False
        if "success" in msg or "成功" in msg or msg in ("ok", "0"):
            return False
        if any(x in msg for x in ("error", "fail", "失败", "异常", "超时")):
            return True
        return False

    @staticmethod
    def _format_ec(ec: Dict[str, Any]) -> str:
        if not ec:
            return ""
        code = ec.get("ec", ec.get("value", ec.get("code", "")))
        msg = ec.get("message", "")
        if code == "" and msg == "":
            return str(ec)
        return f"{msg} (code={code})".strip()

    def _raise_if_ec(self, ec: Dict[str, Any], action: str):
        if self._ec_has_error(ec):
            raise RuntimeError(f"{action} 失败: {self._format_ec(ec)}")

    def _resolve_sdk_root(self) -> str:
        candidates: List[str] = []
        seen = set()

        def _add(path_value: str):
            if not path_value:
                return
            path = os.path.abspath(path_value)
            if path in seen:
                return
            seen.add(path)
            candidates.append(path)

        # 优先包内并列目录（不依赖进程 cwd）
        _add(_BUNDLED_XCORE_SDK_ROOT)
        _add(self._sdk_root)
        _add(DEFAULT_XCORE_SDK_ROOT)
        _add(LEGACY_XCORE_SDK_ROOT)
        _add(
            os.path.join(
                os.path.dirname(__file__),
                "../../../../../../../../xcoresdk_python-v0.5.1.ar_12",
            )
        )

        for root in candidates:
            linux_dir = os.path.join(root, "Release", "linux")
            if os.path.isdir(linux_dir):
                return root

        tested = ", ".join(candidates) if candidates else "(empty)"
        raise RuntimeError(
            "xCore SDK 路径不存在，已尝试: "
            f"{tested}"
        )

    def _import_xcore(self):
        sdk_root = self._resolve_sdk_root()
        self._sdk_root = sdk_root
        linux_dir = os.path.join(sdk_root, "Release", "linux")

        if linux_dir not in sys.path:
            sys.path.insert(0, linux_dir)

        mod = importlib.import_module("xCoreSDK_python")
        if not hasattr(mod, "xMateErProRobot"):
            pyver = f"{sys.version_info.major}.{sys.version_info.minor}"
            raise RuntimeError(
                "xCoreSDK_python 未正确加载。"
                f"当前 Python={pyver}，该 SDK 需要 Python 3.10，"
                "并且要在 ROS 环境下运行。"
            )
        return mod

    def _candidate_robot_classes(self) -> List[str]:
        defaults = ["xMateErProRobot", "xMateRobot", "xMateCr5Robot"]
        pref = (self._robot_class_pref or "").strip()
        if not pref or pref.lower() == "auto":
            return defaults

        classes = [pref]
        for item in defaults:
            if item != pref:
                classes.append(item)
        return classes

    def _ensure_power_ready(self):
        if self._robot is None:
            return
        ec = {}
        try:
            pstate = self._robot.powerState(ec)
            self._raise_if_ec(ec, "powerState")
        except Exception:
            return

        if pstate == self._xcore.PowerState.estop:
            ec = {}
            self._robot.recoverState(1, ec)
            self._raise_if_ec(ec, "recoverState(estop)")
        elif pstate == self._xcore.PowerState.gstop:
            raise RuntimeError("安全门状态未恢复(gstop)，请先在控制器/HMI恢复")

    def _create_robot_instance(self):
        errors = []
        for cls_name in self._candidate_robot_classes():
            cls = getattr(self._xcore, cls_name, None)
            if cls is None:
                errors.append(f"{cls_name}: SDK 中不存在该类")
                continue
            try:
                if self._local_ip:
                    robot = cls(self.tcp_host, self._local_ip)
                else:
                    robot = cls(self.tcp_host)

                # 某些机型/版本需要显式 connectToRobot
                if hasattr(robot, "connectToRobot"):
                    try:
                        ec = {}
                        robot.connectToRobot(ec)
                        if self._ec_has_error(ec):
                            raise RuntimeError(self._format_ec(ec))
                    except TypeError:
                        # 构造函数已连接时可能无此重载
                        pass

                ec = {}
                joints = robot.jointPos(ec)
                if self._ec_has_error(ec):
                    raise RuntimeError(self._format_ec(ec))
                if joints is None or len(joints) == 0:
                    raise RuntimeError("无法读取关节状态")

                self._joint_count = len(joints)
                self._robot_class_name = cls_name
                return robot
            except Exception as e:
                errors.append(f"{cls_name}: {e}")

        raise RuntimeError(
            "无法连接 xCore 机器人。尝试结果: " + "; ".join(errors)
        )

    def _prepare_nrt_mode(self):
        if self._robot is None:
            return
        self._ensure_power_ready()
        ec = {}
        self._robot.setOperateMode(self._xcore.OperateMode.automatic, ec)
        self._raise_if_ec(ec, "setOperateMode(automatic)")
        self._robot.setPowerState(True, ec)
        self._raise_if_ec(ec, "setPowerState(on)")
        self._robot.setMotionControlMode(self._xcore.MotionControlMode.NrtCommandMode, ec)
        self._raise_if_ec(ec, "setMotionControlMode(NrtCommandMode)")
        self._mode_rt = False

    def _prepare_follow_mode(self):
        if self._robot is None:
            raise RuntimeError("机器人未连接")

        if self._follow_controller is not None:
            return

        self._ensure_power_ready()
        ec = {}
        # RT 丢包阈值建议在切 RT 前设置
        try:
            self._robot.setRtNetworkTolerance(20, ec)
            self._raise_if_ec(ec, "setRtNetworkTolerance")
        except Exception:
            ec = {}

        self._robot.setOperateMode(self._xcore.OperateMode.automatic, ec)
        self._raise_if_ec(ec, "setOperateMode(automatic)")
        self._robot.setPowerState(True, ec)
        self._raise_if_ec(ec, "setPowerState(on)")
        self._robot.setMotionControlMode(self._xcore.MotionControlMode.RtCommandMode, ec)
        self._raise_if_ec(ec, "setMotionControlMode(RtCommandMode)")
        self._mode_rt = True

        # FollowPosition 依赖高频状态流
        self._stop_state_stream()
        self._start_state_stream(interval_ms=1)

        follow_cls_name = f"FollowPosition_{self._joint_count}"
        follow_cls = getattr(self._xcore.planner, follow_cls_name, None)
        if follow_cls is None:
            raise RuntimeError(f"SDK 未提供 {follow_cls_name}")

        self._follow_controller = follow_cls(self._robot, self._model)
        self._follow_controller.setScale(self._follow_scale)

    def _start_follow(self, joints: List[float], follow: bool):
        if self._follow_controller is None:
            raise RuntimeError("Follow 控制器未初始化")
        scale = 1.8 if follow else 0.8
        self._follow_controller.setScale(scale)
        self._follow_scale = scale
        self._follow_controller.start(joints)
        self._follow_active = True

    def _stop_follow(self):
        if self._follow_controller is None:
            self._follow_active = False
            return
        try:
            self._follow_controller.stop()
        except Exception:
            pass
        self._follow_active = False
        self._follow_controller = None

    def _wait_motion_done(self, timeout: float = 30.0) -> bool:
        """等待 moveStart 后单次运动结束。

        moveStart 后首轮 ``operationState`` 常为 idle，若立刻把 idle 当「已完成」会误判。
        先尽量观测到非 idle，再回到 idle；若固件始终 idle，则用关节位移+稳定判断。
        """
        self._last_motion_wait_mode = ""
        if self._robot is None:
            self._last_motion_wait_mode = "no_robot"
            return False
        idle_states = (
            self._xcore.OperationState.idle,
            self._xcore.OperationState.unknown,
        )
        t_abs0 = time.time()
        time.sleep(0.08)

        def _read_state() -> Tuple[Optional[Any], Optional[str]]:
            ec: Dict[str, Any] = {}
            st = self._robot.operationState(ec)
            if self._ec_has_error(ec):
                return None, self._format_ec(ec)
            return st, None

        t0 = time.time()
        start_wait_end = t0 + min(3.0, max(0.5, float(timeout) * 0.06))

        saw_non_idle = False
        while time.time() < start_wait_end:
            try:
                st, err = _read_state()
                if err is not None:
                    self._set_last_error(err)
                    self._last_motion_wait_mode = "op_state_error"
                    return False
                if st is not None and st not in idle_states:
                    saw_non_idle = True
                    break
            except Exception as e:
                self._set_last_error(str(e))
                self._last_motion_wait_mode = "op_state_error"
                return False
            time.sleep(0.02)

        if saw_non_idle:
            while time.time() - t_abs0 < float(timeout):
                try:
                    st, err = _read_state()
                    if err is not None:
                        self._set_last_error(err)
                        self._last_motion_wait_mode = "op_state_error"
                        return False
                    if st is not None and st in idle_states:
                        self._last_motion_wait_mode = "op_idle"
                        return True
                except Exception as e:
                    self._set_last_error(str(e))
                    self._last_motion_wait_mode = "op_state_error"
                    return False
                time.sleep(0.05)
            self._last_motion_wait_mode = "op_idle_timeout"
            return False

        n = int(self._joint_count) if self._joint_count > 0 else 0
        j0 = self._query_joint_positions()
        if j0 is None or (n > 0 and len(j0) < n):
            self._set_last_error(
                "等待运动结束失败：operationState 始终为 idle/unknown，且无法读取足够关节反馈。"
            )
            self._last_motion_wait_mode = "joint_fb_missing"
            return False
        if n <= 0:
            n = min(len(j0), 7)
        j0 = [float(x) for x in j0[:n]]
        dev_thresh = 0.02
        ever_moved = False
        stable_cnt = 0
        prev_j: Optional[List[float]] = None
        while time.time() - t_abs0 < float(timeout):
            try:
                _, err = _read_state()
                if err is not None:
                    self._set_last_error(err)
                    self._last_motion_wait_mode = "joint_poll_error"
                    return False
            except Exception as e:
                self._set_last_error(str(e))
                self._last_motion_wait_mode = "joint_poll_error"
                return False
            j = self._query_joint_positions()
            if j is not None and len(j) >= n:
                jn = [float(x) for x in j[:n]]
                dev0 = max(abs(jn[i] - j0[i]) for i in range(n))
                if dev0 >= dev_thresh:
                    ever_moved = True
                if prev_j is not None:
                    delta = max(abs(jn[i] - prev_j[i]) for i in range(n))
                    if delta < 0.005:
                        stable_cnt += 1
                    else:
                        stable_cnt = 0
                prev_j = jn
            if ever_moved and stable_cnt >= 6:
                self._last_motion_wait_mode = "joint_stable"
                return True
            time.sleep(0.05)
        self._set_last_error(
            "等待运动结束超时：operationState 未离开 idle，"
            f"且关节相对初始未超过 {dev_thresh:.3f} rad 或未稳定。"
        )
        self._last_motion_wait_mode = "joint_stable_timeout"
        return False

    def _wait_joint_feedback_match(
        self,
        commanded: List[float],
        timeout_sec: float = 25.0,
        tol_deg: float = 2.5,
    ) -> bool:
        """控制器 idle 后等待关节反馈接近指令（idle ≠ 已到位）。"""
        self._last_joint_converge_err_deg = None
        self._last_joint_converge_tol_deg = float(tol_deg)
        if self._robot is None:
            return False
        tol = math.radians(float(tol_deg))
        n = len(commanded)
        t0 = time.time()
        max_err_rad = 0.0
        while time.time() - t0 < float(timeout_sec):
            act = self._query_joint_positions()
            if act is not None and len(act) >= n:
                err = max(
                    abs(float(act[i]) - float(commanded[i])) for i in range(n)
                )
                max_err_rad = max(max_err_rad, float(err))
                if err <= tol:
                    self._last_joint_converge_err_deg = float(
                        math.degrees(float(err))
                    )
                    return True
            time.sleep(0.05)
        self._last_joint_converge_err_deg = float(math.degrees(max_err_rad))
        return False

    def _start_state_stream(self, interval_ms: int):
        if self._robot is None:
            return
        if self._state_streaming:
            return
        try:
            self._state_stream_interval_ms = int(interval_ms)
            self._robot.startReceiveRobotState(
                timedelta(milliseconds=interval_ms),
                [
                    self._xcore.RtSupportedFields.jointPos_m,
                    self._xcore.RtSupportedFields.tcpPose_m,
                    self._xcore.RtSupportedFields.tcpPoseAbc_m,
                ],
            )
            self._state_streaming = True
            # 清理残留队列，避免读到过时数据
            try:
                while self._robot.updateRobotState(timedelta(milliseconds=0)):
                    pass
            except Exception:
                pass
        except Exception:
            # 状态流失败不阻断主功能，转为同步查询
            self._state_streaming = False

    def _stop_state_stream(self):
        if self._robot is None or not self._state_streaming:
            return
        try:
            self._robot.stopReceiveRobotState()
        except Exception:
            pass
        self._state_streaming = False

    def _query_joint_positions(self) -> Optional[List[float]]:
        if self._robot is None:
            return None
        try:
            if self._state_streaming:
                try:
                    self._robot.updateRobotState(timedelta(milliseconds=0))
                    joint_buffer = self._xcore.PyTypeVectorDouble()
                    self._robot.getStateData(
                        self._xcore.RtSupportedFields.jointPos_m,
                        joint_buffer,
                        int(self._joint_count),
                    )
                    values = [float(v) for v in joint_buffer.content()[: self._joint_count]]
                    if len(values) == self._joint_count:
                        return values
                except Exception:
                    pass

            ec = {}
            joints = self._robot.jointPos(ec)
            if self._ec_has_error(ec):
                raise RuntimeError(self._format_ec(ec))
            values = [float(v) for v in joints[: self._joint_count]]
            return values
        except Exception as e:
            self._set_last_error(str(e))
            return None

    def _query_cartesian_pose(self) -> Optional[Tuple[LbotPosition, LbotEuler]]:
        if self._robot is None:
            return None
        try:
            ec = {}
            frame = self._robot.posture(self._xcore.CoordinateType.flangeInBase, ec)
            if self._ec_has_error(ec):
                raise RuntimeError(self._format_ec(ec))
            pos = LbotPosition(x=float(frame[0]), y=float(frame[1]), z=float(frame[2]))
            euler = LbotEuler(x=float(frame[3]), y=float(frame[4]), z=float(frame[5]))
            return pos, euler
        except Exception as e:
            self._set_last_error(str(e))
            return None

    def _flange_to_end_pose(self, flange_pose_6: List[float]) -> List[float]:
        """将 flangeInBase 6D 位姿转换为 endInRef 6D 位姿。失败时回退原值。"""
        try:
            if self._robot is None or self._toolset is None:
                return list(flange_pose_6)
            util = getattr(self._xcore, "utility", None)
            if util is None or not hasattr(util, "FlanInBaseToEndInRef"):
                return list(flange_pose_6)

            ec = {}
            base_in_world = self._robot.baseFrame(ec)
            self._raise_if_ec(ec, "baseFrame")
            converted = util.FlanInBaseToEndInRef(
                base_in_world, self._toolset, list(flange_pose_6)
            )
            return [float(v) for v in converted[:6]]
        except Exception:
            return list(flange_pose_6)

    def _end_to_flange_pose(self, end_pose_6: List[float]) -> List[float]:
        """将 endInRef 6D 位姿转换为 flangeInBase 6D 位姿。失败时回退原值。"""
        try:
            if self._robot is None or self._toolset is None:
                return list(end_pose_6)
            util = getattr(self._xcore, "utility", None)
            if util is None or not hasattr(util, "EndInRefToFlanInBase"):
                return list(end_pose_6)

            ec = {}
            base_in_world = self._robot.baseFrame(ec)
            self._raise_if_ec(ec, "baseFrame")
            converted = util.EndInRefToFlanInBase(
                base_in_world, self._toolset, list(end_pose_6)
            )
            return [float(v) for v in converted[:6]]
        except Exception:
            return list(end_pose_6)

    def tcp_goal_base_to_flange_pose(
        self,
        px: float,
        py: float,
        pz: float,
        qx: float,
        qy: float,
        qz: float,
        qw: float,
    ) -> Optional[Tuple[LbotPosition, LbotEuler]]:
        """将基座系下 TCP（末端）位姿转为 flangeInBase。

        使用 ``T_base_flange = T_base_tcp @ inv(T_flange_tcp)``，其中 ``T_flange_tcp``
        来自当前 ``toolset.end``，与工件 ``ref`` 无关。避免把「基座系 TCP」误当作
        ``EndInRefToFlanInBase`` 所需的「参考系下 end」导致法兰位姿发散。
        """
        if not self._connected or self._robot is None or self._xcore is None:
            return None
        if self._toolset is None:
            return None
        try:
            util = getattr(self._xcore, "utility", None)
            if util is None or not hasattr(util, "postureToTransArray"):
                return None
            rxe, rye, rze = util.quaternionToEuler(
                float(qw), float(qx), float(qy), float(qz)
            )
            tcp6 = [
                float(px),
                float(py),
                float(pz),
                float(rxe),
                float(rye),
                float(rze),
            ]
            arr_bt = util.postureToTransArray(tcp6)
            mat_bt = np.asarray(list(arr_bt), dtype=np.float64).reshape(4, 4)

            end = self._toolset.end
            ft6 = [
                float(end.trans[0]),
                float(end.trans[1]),
                float(end.trans[2]),
                float(end.rpy[0]),
                float(end.rpy[1]),
                float(end.rpy[2]),
            ]
            arr_ft = util.postureToTransArray(ft6)
            mat_ft = np.asarray(list(arr_ft), dtype=np.float64).reshape(4, 4)

            mat_bf = mat_bt @ np.linalg.inv(mat_ft)
            arr16 = util.transMatrixToArray_all(mat_bf)
            fl6 = util.transArrayToPosture(arr16)
            if len(fl6) < 6:
                return None
            return (
                LbotPosition(x=float(fl6[0]), y=float(fl6[1]), z=float(fl6[2])),
                LbotEuler(x=float(fl6[3]), y=float(fl6[4]), z=float(fl6[5])),
            )
        except Exception:
            return None

    def _flange_pose_to_tcp6_list(
        self,
        fx: float,
        fy: float,
        fz: float,
        erx: float,
        ery: float,
        erz: float,
    ) -> Optional[List[float]]:
        """法兰基座 6D → TCP 基座 6D (x,y,z,rx,ry,rz)，供 xyz 与姿态发布复用。"""
        if not self._connected or self._toolset is None or self._xcore is None:
            return None
        try:
            util = getattr(self._xcore, "utility", None)
            if util is None or not hasattr(util, "postureToTransArray"):
                return None
            fl6 = [
                float(fx),
                float(fy),
                float(fz),
                float(erx),
                float(ery),
                float(erz),
            ]
            arr_bf = util.postureToTransArray(fl6)
            mat_bf = np.asarray(list(arr_bf), dtype=np.float64).reshape(4, 4)
            end = self._toolset.end
            ft6 = [
                float(end.trans[0]),
                float(end.trans[1]),
                float(end.trans[2]),
                float(end.rpy[0]),
                float(end.rpy[1]),
                float(end.rpy[2]),
            ]
            arr_ft = util.postureToTransArray(ft6)
            mat_ft = np.asarray(list(arr_ft), dtype=np.float64).reshape(4, 4)
            mat_bt = mat_bf @ mat_ft
            arr16 = util.transMatrixToArray_all(mat_bt)
            tcp6 = util.transArrayToPosture(arr16)
            if len(tcp6) < 6:
                return None
            return [float(tcp6[i]) for i in range(6)]
        except Exception:
            return None

    def flange_pose_to_tcp_base_xyz(
        self,
        fx: float,
        fy: float,
        fz: float,
        erx: float,
        ery: float,
        erz: float,
    ) -> Optional[np.ndarray]:
        """法兰在基座系 6D 位姿 → TCP 在基座系 xyz（``tcp_goal_base_to_flange_pose`` 的逆）。"""
        tcp6 = self._flange_pose_to_tcp6_list(fx, fy, fz, erx, ery, erz)
        if tcp6 is None:
            return None
        return np.array([tcp6[0], tcp6[1], tcp6[2]], dtype=np.float64)

    def flange_pose_to_tcp_base_pose(
        self,
        fx: float,
        fy: float,
        fz: float,
        erx: float,
        ery: float,
        erz: float,
    ) -> Optional[Tuple[LbotPosition, LbotEuler]]:
        """法兰在基座系 6D → TCP 在基座系位置 + 欧拉（与 ``/follow/current_tcp_pose`` 语义一致）。"""
        tcp6 = self._flange_pose_to_tcp6_list(fx, fy, fz, erx, ery, erz)
        if tcp6 is None:
            return None
        return (
            LbotPosition(x=tcp6[0], y=tcp6[1], z=tcp6[2]),
            LbotEuler(x=tcp6[3], y=tcp6[4], z=tcp6[5]),
        )

    def _update_cache(self, joints: List[float], pose: Tuple[LbotPosition, LbotEuler]):
        with self._state_lock:
            self._last_joints = list(joints)
            self._last_pose = pose
            self._last_state_ts = time.time()
        pos, euler = pose
        arm_state = _CompatArmState(list(joints), pos, euler)
        full_state = _CompatFullState(arm_state, arm_state, int(time.time() * 1e9))
        for cb in list(self._state_callbacks):
            try:
                cb(full_state)
            except Exception:
                pass

    @staticmethod
    def _detect_local_ip(remote_ip: str) -> str:
        try:
            result = subprocess.run(
                ["ip", "route", "get", remote_ip],
                capture_output=True,
                text=True,
                timeout=2,
                check=False,
            )
            if result.returncode == 0:
                tokens = result.stdout.strip().split()
                for i, token in enumerate(tokens):
                    if token == "src" and i + 1 < len(tokens):
                        return tokens[i + 1]
        except Exception:
            pass
        return ""
def _as_bool(v) -> bool:
    if isinstance(v, bool):
        return v
    if isinstance(v, (int, float)):
        return v != 0
    s = str(v).strip().lower()
    return s in ("1", "true", "yes", "on")


def _arm_from_param(arm_type: str) -> LbotArm:
    s = (arm_type or "").strip().lower()
    if s in ("right", "r", "1"):
        return LbotArm.RIGHT_ARM
    return LbotArm.LEFT_ARM


class ObjectFollowTcpNode(Node):
    """设置 TCP 工具系后，订阅目标点并用内嵌 xCore NRT SDK（IK + MoveJ / MoveAbsJ）跟随。"""

    def __init__(self):
        super().__init__("xcore_follow_tcp_chain_node_movej")

        self.declare_parameter("robot_ip", "192.168.10.21")
        self.declare_parameter("arm_type", "right")
        self.declare_parameter("robot_type", "xcore")
        self.declare_parameter(
            "xcore_sdk_root",
            "/home/a/Desktop/dexbot_ros2_ws/src/dexbot_bottom_layer/dexbot_bottom_layer"
            "/xcoresdk_python-v0.5.1.ar_12",
        )
        self.declare_parameter("xcore_local_ip", "")
        self.declare_parameter("xcore_robot_class", "")
        self.declare_parameter("target_topic", "/follow/target_pose")
        self.declare_parameter("safety_topic", "/follow/safety_status")
        self.declare_parameter("current_tcp_pose_topic", "/follow/current_tcp_pose")
        self.declare_parameter("segment_done_topic", "/follow/segment_done")
        self.declare_parameter("publish_segment_done", True)
        self.declare_parameter("hand_o6_enable", False)
        self.declare_parameter("hand_o6_command_topic", "/follow/hand_o6_deg")
        self.declare_parameter("hand_can_interface", "can0")
        self.declare_parameter("hand_can_interface_type", "socketcan")
        self.declare_parameter("hand_o6_side", "left")
        self.declare_parameter("hand_o6_settle_sec", 0.45)
        self.declare_parameter("tool_frame_name", "cut_tofo_tcp")
        self.declare_parameter("tool_offset_x", 0.025)
        self.declare_parameter("tool_offset_y", 0.0)
        self.declare_parameter("tool_offset_z", 0.08)
        self.declare_parameter("tool_offset_roll", 0.0)
        self.declare_parameter("tool_offset_pitch", 0.0)
        self.declare_parameter("tool_offset_yaw", 0.0)
        self.declare_parameter("use_tool_offset_yaml", False)
        self.declare_parameter("align_orientation", True)
        self.declare_parameter("position_only", True)
        self.declare_parameter("vel_scale", 0.15)
        self.declare_parameter("accel_scale", 0.15)
        self.declare_parameter("min_move_interval_sec", 1.5)
        self.declare_parameter(
            "sdk_motion_wait_timeout_sec",
            60.0,
        )
        self.declare_parameter(
            "sdk_joint_converge_timeout_sec",
            25.0,
        )
        self.declare_parameter("sdk_joint_converge_tol_deg", 2.5)
        self.declare_parameter(
            "sequence_joint_converge_tol_deg",
            4.0,
        )
        self.declare_parameter(
            "sequence_joint_converge_tol_deg_left",
            0.0,
        )
        self.declare_parameter(
            "sequence_joint_converge_tol_deg_right",
            0.0,
        )
        self.declare_parameter(
            "sequence_skip_joint_converge_wait",
            True,
        )
        self.declare_parameter(
            "target_pose_skip_joint_converge_wait",
            True,
        )
        self.declare_parameter(
            "move_abs_joints_skip_joint_converge_wait",
            True,
        )
        self.declare_parameter("linkerbot_sdk_src", "")
        self.declare_parameter(
            "execute_sequence_topic",
            "/follow/execute_sequence",
        )
        self.declare_parameter("sequence_inter_waypoint_sleep_sec", 0.05)
        self.declare_parameter("tcp_pose_pub_rate_hz", 10.0)
        self.declare_parameter("sdk_joint_move_block", True)
        self.declare_parameter("sdk_ik_pos_tol_m", 0.005)
        self.declare_parameter(
            "sdk_ik_pos_tol_waypoint_m",
            0.012,
        )
        # MoveJ 返回 True 后是否再用 TCP 距离二次校验；关则完全信任 SDK（易假成功，仅用于排查）。
        self.declare_parameter("movej_post_tcp_position_verify_enable", False)
        self.declare_parameter("interp_ik_fallback_direct", True)
        self.declare_parameter("hold_skip_log_period_sec", 3.0)
        self.declare_parameter("table_workspace_topic", "/follow/table_workspace")
        self.declare_parameter("cartesian_interp_steps", 12)
        self.declare_parameter("cartesian_interp_step_length_m", 0.1)
        self.declare_parameter("cartesian_interp_max_steps", 48)
        self.declare_parameter(
            "cartesian_interp_enabled",
            True,
        )
        self.declare_parameter("use_linear_move_to_pose", True)
        self.declare_parameter(
            "cartesian_primary_mode",
            "auto_by_arm",
        )
        self.declare_parameter(
            "post_orient_tcp_pos_trim_enabled",
            True,
        )
        self.declare_parameter(
            "post_orient_tcp_pos_trim_trigger_m",
            0.0015,
        )
        self.declare_parameter("exec_trace_log", True)
        self.declare_parameter("interp_table_clearance_m", 0.05)
        # 以 X 为主、ΔY/ΔZ 很小时的笛卡尔插值：在路径上叠加 wy += amp*sin(πt)（t∈(0,1]，端点为 0），
        # 便于刀把接近第 2 步「边沿基座 Y 起伏边保持目标姿态」；其它运动因不满足启发式不会启用。
        self.declare_parameter("interp_y_sin_bump_m", 0.04)
        # 握刀/豆腐等：先只走路径前段（仅位置）→ 在当前 TCP 一次 IK+关节对齐终点姿态 → 从当前位姿插值至终端（见 _execute_staged_position_then_orient_path）
        self.declare_parameter("staged_pos_then_orient_enable", True)
        self.declare_parameter(
            "staged_position_fraction",
            0.5,
        )
        self.declare_parameter(
            "staged_min_orient_delta_rad",
            0.25,
        )
        self.declare_parameter(
            "staged_midpoint_orient_tol_rad",
            0.12,
        )
        self.declare_parameter(
            "staged_orient_slerp_step_rad",
            0.35,
        )
        self.declare_parameter(
            "movej_skip_pure_rotation_rad",
            0.08,
        )
        self.declare_parameter(
            "ik_orient_tol_rad",
            0.40,
        )
        self.declare_parameter(
            "staged_orient_wrist_descent_enable",
            True,
        )
        self.declare_parameter(
            "staged_orient_wrist_joint_indices",
            [3, 4, 5, 6],
        )
        # 分阶段③ 位置 Z→X→Y 与插值后段：默认 IK+MoveAbsJ（不用 MoveJ，避免 J7 限位 operationState 卡 idle）
        self.declare_parameter("staged_post_use_joint_ik", True)
        # 分阶段③ 直线插值，不叠加 interp_y_sin_bump（避免 Y 方向人为拱起）
        self.declare_parameter("staged_post_disable_y_bump", True)
        # 分阶段③ 每段直线位移（米）；大于全局 cartesian_interp_step_length_m 则路点更少、每步走得更远
        self.declare_parameter("staged_post_interp_step_length_m", 0.12)
        # 分阶段③ 姿态对齐后直达终端（不插值）；默认 true
        self.declare_parameter("staged_post_direct_to_goal", True)
        self.declare_parameter("tail_approach_enabled", False)
        self.declare_parameter("tail_joint_preset_enabled", False)
        self.declare_parameter("tail_offset_y_before_m", 0.15)
        self.declare_parameter("tail_offset_z_up_m", 0.15)
        self.declare_parameter("tail_step_y_forward_m", 0.25)
        self.declare_parameter("tail_step_z_down_m", 0.15)
        self.declare_parameter("tail_joint_preset_index0", 4)
        self.declare_parameter("tail_joint_preset_rad", float(np.pi))
        self.declare_parameter("tail_early_arrive_eps_m", 0.08)
        self.declare_parameter("tail_pre_min_steps", 2)
        # 当前 TCP 与目标位置足够近时跳过尾迹（避免 app3 侧向/抬高 再落点 与短程 IK 冲突）
        self.declare_parameter("tail_approach_skip_if_tcp_goal_within_m", 0.30)
        # 尾迹预段：先仅沿基座 Y 移到 app3.y（柄心 y − tail_offset_y_before_m），再直线到 app2，最后仍走 app2→app1→end
        self.declare_parameter("tail_staged_pre_approach_enabled", False)
        self.declare_parameter("tail_staged_y_interp_steps", 6)
        self.declare_parameter("tail_staged_xy_interp_steps", 8)
        self.declare_parameter("recovery_target_topic", "/follow/recovery_target")
        self.declare_parameter("recovery_follow_enabled", True)
        self.declare_parameter("recovery_vel_scale", 0.15)
        self.declare_parameter("recovery_interp_steps", 10)
        self.declare_parameter("recovery_path_vel_scale", 0.192)
        self.declare_parameter("obstacle_box_topic", "/follow/obstacle_box")
        self.declare_parameter("escape_joint5_rad_topic", "/follow/escape_joint5_rad")
        self.declare_parameter(
            "move_abs_joints_rad_topic", "/follow/move_abs_joints_rad"
        )
        self.declare_parameter("zero_escape_preset_enabled", True)
        self.declare_parameter("zero_joint_tol_rad", 0.08)
        self.declare_parameter("escape_joint2_rad", 0.5)
        self.declare_parameter("escape_joint4_rad", -0.7)
        self.declare_parameter("escape_preset_vel_scale", 0.5)

        self._robot_ip = str(self.get_parameter("robot_ip").value).strip()
        self._arm_type = str(self.get_parameter("arm_type").value).strip().lower()
        self._robot_type = str(self.get_parameter("robot_type").value).strip().lower()
        self._xcore_sdk_root = str(self.get_parameter("xcore_sdk_root").value).strip()
        self._xcore_local_ip = str(self.get_parameter("xcore_local_ip").value).strip()
        self._xcore_robot_class = str(
            self.get_parameter("xcore_robot_class").value
        ).strip()
        self._target_topic = str(self.get_parameter("target_topic").value).strip()
        self._safety_topic = str(self.get_parameter("safety_topic").value).strip()
        self._current_tcp_pose_topic = str(
            self.get_parameter("current_tcp_pose_topic").value
        ).strip()
        self._segment_done_topic = str(
            self.get_parameter("segment_done_topic").value
        ).strip()
        self._publish_segment_done = _as_bool(
            self.get_parameter("publish_segment_done").value
        )
        self._hand_o6_enable = _as_bool(self.get_parameter("hand_o6_enable").value)
        self._hand_o6_command_topic = str(
            self.get_parameter("hand_o6_command_topic").value
        ).strip()
        self._hand_can_if = str(self.get_parameter("hand_can_interface").value).strip()
        self._hand_can_if_type = str(
            self.get_parameter("hand_can_interface_type").value
        ).strip()
        self._hand_o6_side = str(self.get_parameter("hand_o6_side").value).strip().lower()
        self._hand_o6_settle_sec = max(
            0.0, float(self.get_parameter("hand_o6_settle_sec").value)
        )
        self._tool_name = str(self.get_parameter("tool_frame_name").value).strip()
        self._tx = float(self.get_parameter("tool_offset_x").value)
        self._ty = float(self.get_parameter("tool_offset_y").value)
        self._tz = float(self.get_parameter("tool_offset_z").value)
        self._tr = float(self.get_parameter("tool_offset_roll").value)
        self._tp = float(self.get_parameter("tool_offset_pitch").value)
        self._tw = float(self.get_parameter("tool_offset_yaw").value)
        if _as_bool(self.get_parameter("use_tool_offset_yaml").value):
            self.get_logger().warn(
                "use_tool_offset_yaml 已声明但本节点不再使用 RobotController；"
                "该参数被忽略（仅用 SDK set_tool_frame 偏移）。"
            )
        self._align_orientation = _as_bool(
            self.get_parameter("align_orientation").value
        )
        self._position_only = _as_bool(self.get_parameter("position_only").value)
        self._vel_scale = float(self.get_parameter("vel_scale").value)
        self._accel_scale = float(self.get_parameter("accel_scale").value)
        self._min_interval = max(
            0.2, float(self.get_parameter("min_move_interval_sec").value)
        )
        self._sdk_motion_wait_timeout = max(
            0.5, float(self.get_parameter("sdk_motion_wait_timeout_sec").value)
        )
        self._sdk_joint_converge_timeout = max(
            0.5, float(self.get_parameter("sdk_joint_converge_timeout_sec").value)
        )
        self._sdk_joint_converge_tol_deg = max(
            0.5, float(self.get_parameter("sdk_joint_converge_tol_deg").value)
        )
        self._sequence_joint_converge_tol_deg = max(
            0.5,
            float(self.get_parameter("sequence_joint_converge_tol_deg").value),
        )
        self._sequence_joint_converge_tol_deg_left = float(
            self.get_parameter("sequence_joint_converge_tol_deg_left").value
        )
        self._sequence_joint_converge_tol_deg_right = float(
            self.get_parameter("sequence_joint_converge_tol_deg_right").value
        )
        self._sequence_skip_joint_converge = _as_bool(
            self.get_parameter("sequence_skip_joint_converge_wait").value
        )
        self._target_pose_skip_joint_converge = _as_bool(
            self.get_parameter("target_pose_skip_joint_converge_wait").value
        )
        self._move_abs_joints_skip_joint_converge = _as_bool(
            self.get_parameter("move_abs_joints_skip_joint_converge_wait").value
        )
        self._linkerbot_sdk_src_param = str(
            self.get_parameter("linkerbot_sdk_src").value
        ).strip()
        self._execute_sequence_topic = str(
            self.get_parameter("execute_sequence_topic").value
        ).strip()
        self._sequence_inter_sleep = max(
            0.0,
            float(self.get_parameter("sequence_inter_waypoint_sleep_sec").value),
        )
        self._sdk_block = _as_bool(self.get_parameter("sdk_joint_move_block").value)
        self._ik_pos_tol = max(1e-4, float(self.get_parameter("sdk_ik_pos_tol_m").value))
        self._ik_waypoint_tol = max(
            self._ik_pos_tol,
            float(self.get_parameter("sdk_ik_pos_tol_waypoint_m").value),
        )
        self._interp_fallback_direct = _as_bool(
            self.get_parameter("interp_ik_fallback_direct").value
        )
        self._movej_tcp_verify = _as_bool(
            self.get_parameter("movej_post_tcp_position_verify_enable").value
        )
        self._hold_skip_log_period = max(
            0.5, float(self.get_parameter("hold_skip_log_period_sec").value)
        )
        self._last_hold_skip_log_t = 0.0
        self._last_min_interval_skip_log_t = 0.0
        self._last_busy_skip_log_t = 0.0
        self._table_ws_topic = str(
            self.get_parameter("table_workspace_topic").value
        ).strip()
        self._interp_steps = max(
            2, min(24, int(self.get_parameter("cartesian_interp_steps").value))
        )
        self._interp_step_len = float(
            self.get_parameter("cartesian_interp_step_length_m").value
        )
        self._interp_max_steps = max(
            2, int(self.get_parameter("cartesian_interp_max_steps").value)
        )
        self._cartesian_interp_enabled = _as_bool(
            self.get_parameter("cartesian_interp_enabled").value
        )
        self._post_orient_trim_enabled = _as_bool(
            self.get_parameter("post_orient_tcp_pos_trim_enabled").value
        )
        self._post_orient_trim_trigger_m = max(
            0.0,
            float(self.get_parameter("post_orient_tcp_pos_trim_trigger_m").value),
        )
        self._interp_table_clearance_m = max(
            0.0, float(self.get_parameter("interp_table_clearance_m").value)
        )
        self._interp_y_sin_bump_m = max(
            0.0, float(self.get_parameter("interp_y_sin_bump_m").value)
        )
        self._staged_pos_then_orient_enable = _as_bool(
            self.get_parameter("staged_pos_then_orient_enable").value
        )
        self._staged_position_fraction = min(
            0.95,
            max(0.05, float(self.get_parameter("staged_position_fraction").value)),
        )
        self._staged_min_orient_delta_rad = max(
            0.05, float(self.get_parameter("staged_min_orient_delta_rad").value)
        )
        self._staged_midpoint_orient_tol_rad = max(
            0.03,
            float(self.get_parameter("staged_midpoint_orient_tol_rad").value),
        )
        self._staged_orient_slerp_step_rad = max(
            0.12, float(self.get_parameter("staged_orient_slerp_step_rad").value)
        )
        self._movej_skip_pure_rotation_rad = max(
            0.03, float(self.get_parameter("movej_skip_pure_rotation_rad").value)
        )
        self._ik_orient_tol_rad = max(
            0.08, float(self.get_parameter("ik_orient_tol_rad").value)
        )
        self._staged_orient_wrist_descent = _as_bool(
            self.get_parameter("staged_orient_wrist_descent_enable").value
        )
        _wrist_idx = self.get_parameter("staged_orient_wrist_joint_indices").value
        try:
            self._staged_wrist_joint_indices = [
                max(0, min(6, int(i))) for i in list(_wrist_idx)
            ]
        except Exception:
            self._staged_wrist_joint_indices = [4, 5, 6]
        if not self._staged_wrist_joint_indices:
            self._staged_wrist_joint_indices = [4, 5, 6]
        self._staged_post_use_joint_ik = _as_bool(
            self.get_parameter("staged_post_use_joint_ik").value
        )
        self._staged_post_disable_y_bump = _as_bool(
            self.get_parameter("staged_post_disable_y_bump").value
        )
        self._staged_post_interp_step_len = max(
            0.0, float(self.get_parameter("staged_post_interp_step_length_m").value)
        )
        self._staged_post_direct_to_goal = _as_bool(
            self.get_parameter("staged_post_direct_to_goal").value
        )
        self._tail_approach_enabled = _as_bool(
            self.get_parameter("tail_approach_enabled").value
        )
        self._tail_joint_preset_enabled = _as_bool(
            self.get_parameter("tail_joint_preset_enabled").value
        )
        self._tail_off_y = float(self.get_parameter("tail_offset_y_before_m").value)
        self._tail_off_zu = float(self.get_parameter("tail_offset_z_up_m").value)
        self._tail_dy = float(self.get_parameter("tail_step_y_forward_m").value)
        self._tail_dz = float(self.get_parameter("tail_step_z_down_m").value)
        self._tail_preset_i = max(
            0, min(6, int(self.get_parameter("tail_joint_preset_index0").value))
        )
        self._tail_preset_rad = float(self.get_parameter("tail_joint_preset_rad").value)
        self._tail_early_eps = max(0.02, float(self.get_parameter("tail_early_arrive_eps_m").value))
        self._tail_pre_min = max(1, int(self.get_parameter("tail_pre_min_steps").value))
        self._tail_skip_if_goal_within = max(
            0.0,
            float(
                self.get_parameter("tail_approach_skip_if_tcp_goal_within_m").value
            ),
        )
        self._tail_staged_pre = _as_bool(
            self.get_parameter("tail_staged_pre_approach_enabled").value
        )
        self._tail_staged_y_n = max(
            1, min(24, int(self.get_parameter("tail_staged_y_interp_steps").value))
        )
        self._tail_staged_xy_n = max(
            1, min(24, int(self.get_parameter("tail_staged_xy_interp_steps").value))
        )
        self._recovery_topic = str(
            self.get_parameter("recovery_target_topic").value
        ).strip()
        self._recovery_follow_enabled = _as_bool(
            self.get_parameter("recovery_follow_enabled").value
        )
        self._recovery_vel_scale = float(
            np.clip(float(self.get_parameter("recovery_vel_scale").value), 0.05, 1.0)
        )
        self._recovery_interp_steps = max(
            2, min(20, int(self.get_parameter("recovery_interp_steps").value))
        )
        self._recovery_path_vel_scale = float(
            np.clip(float(self.get_parameter("recovery_path_vel_scale").value), 0.05, 1.0)
        )
        self._obstacle_box_topic = str(
            self.get_parameter("obstacle_box_topic").value
        ).strip()
        self._escape_joint5_topic = str(
            self.get_parameter("escape_joint5_rad_topic").value
        ).strip()
        self._move_abs_joints_topic = str(
            self.get_parameter("move_abs_joints_rad_topic").value
        ).strip()
        self._zero_escape_preset_enabled = _as_bool(
            self.get_parameter("zero_escape_preset_enabled").value
        )
        self._zero_joint_tol = max(
            1e-4, float(self.get_parameter("zero_joint_tol_rad").value)
        )
        self._escape_j2_rad = float(self.get_parameter("escape_joint2_rad").value)
        self._escape_j4_rad = float(self.get_parameter("escape_joint4_rad").value)
        self._escape_preset_vel_scale = float(
            np.clip(float(self.get_parameter("escape_preset_vel_scale").value), 0.05, 1.0)
        )
        self._use_linear_move_to_pose = _as_bool(
            self.get_parameter("use_linear_move_to_pose").value
        )
        _cpm_raw = str(self.get_parameter("cartesian_primary_mode").value).strip().lower()
        if _cpm_raw not in _CARTESIAN_PRIMARY_MODES:
            self.get_logger().warn(
                f"cartesian_primary_mode={_cpm_raw!r} 无效，使用 movej_then_ik；"
                f"可选: {', '.join(sorted(_CARTESIAN_PRIMARY_MODES))}"
            )
            _cpm_raw = "movej_then_ik"
        self._cartesian_primary_mode = _cpm_raw
        self._exec_trace = _as_bool(self.get_parameter("exec_trace_log").value)

        self._table_valid = False
        self._table_surface_z: float = 0.0
        self._table_x_min = self._table_x_max = 0.0
        self._table_y_min = self._table_y_max = 0.0

        self._obs_lock = threading.Lock()
        self._obs_valid = False
        self._obs_xmin = self._obs_xmax = 0.0
        self._obs_ymin = self._obs_ymax = 0.0
        self._obs_zmin = self._obs_zmax = 0.0

        self._lock = threading.Lock()
        self._busy = False
        self._last_move_t = 0.0
        self._segment_done_seq = 0
        self._o6_hand: Any = None
        self._o6_cmd_serial = threading.Lock()
        self._robot: Optional[_XCoreNrtDirect] = None
        self._arm: LbotArm = LbotArm.RIGHT_ARM
        # 与 xcore_monitor_node 默认一致；勿填 OK，否则首条 /follow/safety_status 为 HOLD 时会误报「OK -> HOLD」
        self._safety_status = "HOLD"

        rt = self._robot_type
        if rt != "xcore":
            self.get_logger().error(
                "xcore_follow_tcp_chain_node_movej 仅支持珞石 xCore NRT 直连（robot_type:=xcore）；"
                f"当前 robot_type={rt!r}。若需 lbot_api 后端请使用 xcore_follow_tcp_chain_node。"
            )
            raise RuntimeError("unsupported robot_type")

        os.environ["DEXBOT_ARM_BACKEND"] = "xcore"
        if self._xcore_sdk_root:
            os.environ["DEXBOT_XCORE_SDK_ROOT"] = self._xcore_sdk_root
        if self._xcore_local_ip:
            os.environ["DEXBOT_XCORE_LOCAL_IP"] = self._xcore_local_ip
        if self._xcore_robot_class:
            os.environ["DEXBOT_XCORE_ROBOT_CLASS"] = self._xcore_robot_class

        self._arm = _arm_from_param(self._arm_type)
        self._robot = _XCoreNrtDirect(self._robot_ip)
        self.get_logger().info(
            f"连接机器人 {self._robot_ip} arm={self._arm_type}：xCoreSDK_python NRT 直连（本文件内嵌）…"
        )
        if not self._robot.connect():
            self.get_logger().error(
                f"连接失败: {self._robot.get_last_error()}"
            )
            raise RuntimeError("robot connect failed")
        self._robot.configure_motion_timeouts(
            motion_wait_sec=self._sdk_motion_wait_timeout,
            joint_converge_sec=self._sdk_joint_converge_timeout,
            joint_converge_tol_deg=self._sdk_joint_converge_tol_deg,
        )
        global _LINKERBOT_SDK_SRC
        _xc_root = self._xcore_sdk_root or DEFAULT_XCORE_SDK_ROOT
        _LINKERBOT_SDK_SRC = resolve_linkerbot_sdk_src(
            _xc_root, self._linkerbot_sdk_src_param
        )
        if self._hand_o6_enable:
            self.get_logger().info(
                f"linkerbot SDK 路径={_LINKERBOT_SDK_SRC} "
                f"exists={os.path.isdir(_LINKERBOT_SDK_SRC)}"
            )
        _xcore_default = DEFAULT_XCORE_SDK_ROOT
        self.get_logger().info(
            f"xcore 默认 SDK 路径={_xcore_default} exists={os.path.isdir(_xcore_default)}；"
            f"参数 xcore_sdk_root={self._xcore_sdk_root or '(空→用默认)'}"
        )
        if self._exec_trace:
            self.get_logger().info(
                "MoveAbsJ/MoveJ 分段耗时 trace 已启用：每条 joint 步完成后输出 "
                "sdk_cmd / motion_wait / joint_converge"
            )
        self.get_logger().info(
            f"机器人已连接 backend={getattr(self._robot, 'backend_name', 'xcore')}"
        )

        if not self._apply_tool_frame():
            self.get_logger().error("设置工具坐标系失败，后续运动可能不符合预期")

        self.create_subscription(PoseStamped, self._target_topic, self._target_cb, 10)
        if self._execute_sequence_topic:
            self.create_subscription(
                String,
                self._execute_sequence_topic,
                self._execute_sequence_cb,
                10,
            )
        self.create_subscription(String, self._safety_topic, self._safety_cb, 10)
        self.create_subscription(
            TableWorkspace, self._table_ws_topic, self._table_workspace_cb, 10
        )
        self.create_subscription(
            PoseStamped, self._recovery_topic, self._recovery_cb, 10
        )
        if self._obstacle_box_topic:
            self.create_subscription(
                ObstacleBox, self._obstacle_box_topic, self._obstacle_box_cb, 10
            )
        if self._escape_joint5_topic:
            self.create_subscription(
                Float64, self._escape_joint5_topic, self._escape_joint5_cb, 10
            )
        if self._move_abs_joints_topic:
            self.create_subscription(
                String, self._move_abs_joints_topic, self._move_abs_joints_cb, 10
            )
        self._tcp_pose_pub = self.create_publisher(
            PoseStamped, self._current_tcp_pose_topic, _FOLLOW_TCP_POSE_QOS
        )
        self._segment_done_pub = self.create_publisher(
            String, self._segment_done_topic, 10
        )
        if self._hand_o6_enable:
            self.create_subscription(
                String, self._hand_o6_command_topic, self._hand_o6_command_cb, 10
            )
        tcp_pub_rate_hz = max(1.0, float(self.get_parameter("tcp_pose_pub_rate_hz").value))
        self.create_timer(1.0 / tcp_pub_rate_hz, self._publish_current_tcp_pose)
        self._publish_current_tcp_pose()
        _interp_desc = (
            "关(单段直达)"
            if not self._cartesian_interp_enabled
            else (
                f"步长≤{self._interp_step_len:.4f} m"
                if self._interp_step_len > 0
                else f"均分{self._interp_steps}段"
            )
        )
        self.get_logger().info(
            f"xcore_follow_tcp_chain_node_movej：与 xcore_monitor_node 对齐 "
            f"target={self._target_topic}, safety={self._safety_topic}, "
            f"table_workspace={self._table_ws_topic}, recovery={self._recovery_topic}；"
            f"发布 current_tcp={self._current_tcp_pose_topic}；"
            f"segment_done={self._segment_done_topic} (enable={self._publish_segment_done})；"
            f"execute_sequence={self._execute_sequence_topic or '(关)'} "
            f"(inter_sleep={self._sequence_inter_sleep:.3f}s)；"
            f"hand_o6={self._hand_o6_command_topic} (enable={self._hand_o6_enable})；"
            f"TCP 工具系={self._tool_name}，偏移(m/rad)=("
            f"{self._tx}, {self._ty}, {self._tz}, {self._tr}, {self._tp}, {self._tw})；"
            f"笛卡尔插值={_interp_desc}, interp_on={self._cartesian_interp_enabled}, "
            f"max_steps={self._interp_max_steps}, "
            f"interp_y_sin_bump_m={self._interp_y_sin_bump_m:.4f}, "
            f"桌面净空={self._interp_table_clearance_m:.3f} m, "
            f"align_orientation={self._align_orientation}, position_only={self._position_only}, "
            f"staged_pos_then_orient={self._staged_pos_then_orient_enable}"
            f"(frac={self._staged_position_fraction:.2f}, "
            f"min_orient_delta={self._staged_min_orient_delta_rad:.2f}rad), "
            f"use_linear_move_to_pose={self._use_linear_move_to_pose}, "
            f"cartesian_primary_mode={self._cartesian_primary_mode}"
            f"(prefer_joint_ik={self._cartesian_primary_prefer_joint_ik()}), "
            f"exec_trace_log={self._exec_trace}, "
            f"post_orient_tcp_trim={self._post_orient_trim_enabled}"
            f"(>{self._post_orient_trim_trigger_m:.4f}m)；"
            f"movej_post_tcp_verify={self._movej_tcp_verify}; "
            f"sdk_motion_wait_timeout={self._sdk_motion_wait_timeout:.1f}s, "
            f"sdk_joint_converge_timeout={self._sdk_joint_converge_timeout:.1f}s, "
            f"sdk_joint_converge_tol={self._sdk_joint_converge_tol_deg:.1f}deg, "
            f"sequence_joint_converge_tol={self._sequence_joint_converge_tol_deg:.1f}deg "
            f"(L={self._sequence_joint_converge_tol_deg_left:.1f} R={self._sequence_joint_converge_tol_deg_right:.1f}, ≤0 用默认), "
            f"sequence_skip_joint_converge={self._sequence_skip_joint_converge}, "
            f"target_pose_skip_joint_converge={self._target_pose_skip_joint_converge}, "
            f"move_abs_joints_skip_joint_converge={self._move_abs_joints_skip_joint_converge}"
        )

    def _joint_converge_skip_enter(self, skip: bool) -> None:
        if skip and self._robot is not None:
            self._robot.set_joint_converge_skip_override(True)

    def _joint_converge_skip_exit(self) -> None:
        if self._robot is not None:
            self._robot.set_joint_converge_tol_override(None)
            self._robot.set_joint_converge_skip_override(False)

    def _sequence_joint_converge_tol_for_arm(self) -> float:
        """``execute_sequence`` 专用关节收敛容差（度）；左右可分别设，≤0 用 ``sequence_joint_converge_tol_deg``。"""
        if self._arm_type in ("left", "l", "0"):
            arm_tol = float(self._sequence_joint_converge_tol_deg_left)
        else:
            arm_tol = float(self._sequence_joint_converge_tol_deg_right)
        if arm_tol > 0.0:
            return max(0.5, arm_tol)
        return float(self._sequence_joint_converge_tol_deg)

    def _cartesian_primary_prefer_joint_ik(self) -> bool:
        """是否对笛卡尔路点默认先 IK+MoveAbsJ（不先 MoveJ、失败也不回退 MoveJ）。"""
        mode = self._cartesian_primary_mode
        if mode == "ik_only":
            return True
        if mode == "movej_then_ik":
            return False
        # auto_by_arm：右臂奇异区与 MoveJ idle 更常见，默认 IK 优先
        return self._arm_type in ("right", "r", "1")

    def _joint_speed_accel(self) -> Tuple[float, float]:
        """由 vel_scale/accel_scale 映射到 SDK 关节速度/加速度 (rad/s, rad/s²)。"""
        spd = 0.15 + self._vel_scale * 4.0
        acc = 0.1 + self._accel_scale * 3.0
        spd = float(np.clip(spd, 0.05, 8.0))
        acc = float(np.clip(acc, 0.05, 8.0))
        return spd, acc

    def _trace(self, msg: str) -> None:
        if self._exec_trace:
            self.get_logger().info(f"[exec_trace] {msg}")

    def _trace_robot_move_timing(self) -> None:
        """读出内嵌 SDK 层最近一次 move 阻塞的分段耗时（需 ``exec_trace_log``）。"""
        if not self._exec_trace or self._robot is None:
            return
        line = self._robot.pop_move_timing_line()
        if line:
            self._trace(line)

    def _euler_xyz_for_linear_move(
        self, qx: float, qy: float, qz: float, qw: float
    ) -> Tuple[float, float, float]:
        if self._use_full_orientation_ik(qx, qy, qz, qw):
            rpy = R.from_quat([qx, qy, qz, qw]).as_euler("xyz")
            return float(rpy[0]), float(rpy[1]), float(rpy[2])
        pose = self._robot.get_cartesian_pose(self._arm)
        if pose is None:
            return 0.0, 0.0, 0.0
        _p, eu = pose
        return float(eu.x), float(eu.y), float(eu.z)

    def _tcp_goal_to_flange_goal_for_move(
        self,
        wx: float,
        wy: float,
        wz: float,
        qx: float,
        qy: float,
        qz: float,
        qw: float,
    ) -> Optional[Tuple[LbotPosition, LbotEuler]]:
        fn = getattr(self._robot, "tcp_goal_base_to_flange_pose", None)
        if not callable(fn):
            return None
        try:
            return fn(wx, wy, wz, qx, qy, qz, qw)
        except Exception:
            return None

    def _tcp_pose_str_short(self) -> str:
        if self._robot is None:
            return "(无机器人)"
        pose = self._robot.get_cartesian_pose(self._arm)
        if pose is None:
            return "(TCP=None)"
        p, eu = pose
        conv = getattr(self._robot, "flange_pose_to_tcp_base_pose", None)
        if callable(conv):
            tcp_pe = conv(
                float(p.x),
                float(p.y),
                float(p.z),
                float(eu.x),
                float(eu.y),
                float(eu.z),
            )
            if tcp_pe is not None:
                p, eu = tcp_pe
        return (
            f"tcp=({float(p.x):.4f},{float(p.y):.4f},{float(p.z):.4f}) "
            f"rpy_deg=({float(np.degrees(float(eu.x))):.1f},"
            f"{float(np.degrees(float(eu.y))):.1f},{float(np.degrees(float(eu.z))):.1f})"
        )

    def _tcp_position_error_to_goal_m(
        self, wx: float, wy: float, wz: float
    ) -> Optional[float]:
        """当前反馈 TCP 与目标路点 ``(wx,wy,wz)``（基座系 TCP）的距离 (m)。

        ``get_cartesian_pose`` 来自 SDK ``flangeInBase``；路点为 TCP，须先
        ``flange_pose_to_tcp_base_xyz`` 再比距离，否则会恒定差约工具杆长量级。
        """
        if self._robot is None:
            return None
        pose = self._robot.get_cartesian_pose(self._arm)
        if pose is None:
            return None
        p, eu = pose
        conv = getattr(self._robot, "flange_pose_to_tcp_base_xyz", None)
        if callable(conv):
            tcp_xyz = conv(
                float(p.x),
                float(p.y),
                float(p.z),
                float(eu.x),
                float(eu.y),
                float(eu.z),
            )
            if tcp_xyz is not None:
                return float(
                    np.sqrt(
                        (float(tcp_xyz[0]) - float(wx)) ** 2
                        + (float(tcp_xyz[1]) - float(wy)) ** 2
                        + (float(tcp_xyz[2]) - float(wz)) ** 2
                    )
                )
        return float(
            np.sqrt(
                (float(p.x) - float(wx)) ** 2
                + (float(p.y) - float(wy)) ** 2
                + (float(p.z) - float(wz)) ** 2
            )
        )

    def _use_full_orientation_ik(
        self, qx: float, qy: float, qz: float, qw: float
    ) -> bool:
        """非 position_only，或 align_orientation 且目标四元数偏离单位时，用带姿态的 IK。"""
        if not self._position_only:
            return True
        if not self._align_orientation:
            return False
        return (qx * qx + qy * qy + qz * qz > 1e-10) or abs(float(qw) - 1.0) > 1e-3

    def _tcp_quat_xyzw_now(self) -> Optional[np.ndarray]:
        """当前 TCP 在基座系四元数 xyzw（与发布 current_tcp_pose 一致）。"""
        if self._robot is None:
            return None
        try:
            pose = self._robot.get_cartesian_pose(self._arm)
            if pose is None:
                return None
            pos, euler = pose
            conv = getattr(self._robot, "flange_pose_to_tcp_base_pose", None)
            if callable(conv):
                tcp_pe = conv(
                    float(pos.x),
                    float(pos.y),
                    float(pos.z),
                    float(euler.x),
                    float(euler.y),
                    float(euler.z),
                )
                if tcp_pe is not None:
                    pos, euler = tcp_pe
            q = R.from_euler(
                "xyz",
                [float(euler.x), float(euler.y), float(euler.z)],
            ).as_quat()
            return np.array([float(q[0]), float(q[1]), float(q[2]), float(q[3])])
        except Exception:
            return None

    def _goal_orientation_delta_rad(
        self, qx: float, qy: float, qz: float, qw: float
    ) -> Optional[float]:
        """当前 TCP 姿态与目标四元数之间的旋转角（弧度）。"""
        q_cur = self._tcp_quat_xyzw_now()
        if q_cur is None:
            return None
        try:
            r_delta = R.from_quat(q_cur).inv() * R.from_quat(
                [float(qx), float(qy), float(qz), float(qw)]
            )
            return float(r_delta.magnitude())
        except Exception:
            return None

    def _should_use_staged_pos_then_orient(
        self, qx: float, qy: float, qz: float, qw: float
    ) -> bool:
        """阶段二 escape 后姿态差大时用；阶段一 q_fix≈当前姿态时不启用。"""
        if not self._staged_pos_then_orient_enable:
            return False
        if not self._use_full_orientation_ik(qx, qy, qz, qw):
            return False
        d_rad = self._goal_orientation_delta_rad(qx, qy, qz, qw)
        if d_rad is None:
            return False
        use = d_rad >= self._staged_min_orient_delta_rad
        if use:
            self.get_logger().info(
                f"启用分阶段笛卡尔：当前 TCP 与目标姿态夹角 {d_rad:.3f} rad "
                f"(≥ {self._staged_min_orient_delta_rad:.3f})"
            )
        return use

    def _raw_joint_positions(self) -> Optional[List[float]]:
        """SDK 原始关节角；无效时返回 None（勿与全零姿态混淆）。"""
        if self._robot is None:
            return None
        js = self._robot.get_joint_positions(self._arm)
        if js is None or len(js) < 7:
            return None
        return [float(x) for x in js[:7]]

    def _current_joints(self) -> List[float]:
        r = self._raw_joint_positions()
        if r is None:
            return [0.0] * 7
        return r

    def _joints_all_near_zero(self, js: List[float]) -> bool:
        if len(js) < 7:
            return False
        return all(abs(float(js[i])) < self._zero_joint_tol for i in range(7))

    def _ensure_zero_escape_preset(self) -> None:
        """七关节均在零附近时，先动关节2再动关节4，避免奇异初值导致 IK 无解。"""
        if not self._zero_escape_preset_enabled or self._robot is None:
            return
        js = self._raw_joint_positions()
        if js is None:
            self.get_logger().warn(
                "全零预置跳过：未读到有效关节角（get_joint_positions 无效），"
                "无法判断是否近零；IK 仍用当前初值"
            )
            return
        if not self._joints_all_near_zero(js):
            mx = max(abs(float(x)) for x in js[:7])
            self.get_logger().debug(
                f"全零预置跳过：|q|max={mx:.4f} rad ≥ 容差 {self._zero_joint_tol:.4f}"
            )
            return
        spd0, acc0 = self._joint_speed_accel()
        s = max(0.05, float(self._escape_preset_vel_scale))
        spd = spd0 * s
        acc = acc0 * s
        q1 = [float(x) for x in js[:7]]
        q1[1] = float(self._escape_j2_rad)
        self.get_logger().info(
            f"七关节近零：预置关节2={self._escape_j2_rad:.3f} rad（再置关节4）…"
        )
        if not self._robot.move_to_joint_target(
            self._arm, q1, speed=spd, accel=acc, block=self._sdk_block
        ):
            self.get_logger().warn(
                f"预置关节2 失败: {self._robot.get_last_error()}"
            )
            return
        js2 = self._current_joints()
        q2 = [float(x) for x in js2[:7]]
        q2[3] = float(self._escape_j4_rad)
        if not self._robot.move_to_joint_target(
            self._arm, q2, speed=spd, accel=acc, block=self._sdk_block
        ):
            self.get_logger().warn(
                f"预置关节4 失败: {self._robot.get_last_error()}"
            )
            return
        self.get_logger().info(
            f"预置完成：关节4={self._escape_j4_rad:.3f} rad，继续 IK/跟随"
        )

    def _recovery_cb(self, msg: PoseStamped):
        """HOLD 下沿笛卡尔插值走向监控下发的脱困位姿，走出禁入环后再由主目标继续。"""
        if not self._recovery_follow_enabled or self._robot is None:
            return
        if self._safety_status == "STOP":
            return
        if self._safety_status != "HOLD":
            return
        with self._lock:
            if self._busy:
                return
            self._busy = True
        try:
            px = float(msg.pose.position.x)
            py = float(msg.pose.position.y)
            pz = float(msg.pose.position.z)
            px, py, pz = self._clip_goal_for_obstacle(px, py, pz)
            qx = float(msg.pose.orientation.x)
            qy = float(msg.pose.orientation.y)
            qz = float(msg.pose.orientation.z)
            qw = float(msg.pose.orientation.w)
            ok = self._execute_cartesian_path(
                px,
                py,
                pz,
                qx,
                qy,
                qz,
                qw,
                speed_scale=self._recovery_path_vel_scale,
                interp_steps_override=self._recovery_interp_steps,
                use_tail_approach=False,
            )
            if not ok and self._interp_fallback_direct:
                ok = self._execute_direct_ik_move(
                    px,
                    py,
                    pz,
                    qx,
                    qy,
                    qz,
                    qw,
                    speed_scale=self._recovery_path_vel_scale,
                )
            if ok:
                self.get_logger().info(
                    f"恢复路径已执行（插值步={self._recovery_interp_steps}）: "
                    f"终点=({px:.4f},{py:.4f},{pz:.4f})"
                )
            else:
                self.get_logger().warn("恢复路径未执行完成（插值与直达均失败）")
        except Exception as e:
            self.get_logger().error(f"恢复微调异常: {e}")
        finally:
            with self._lock:
                self._busy = False

    def _fk_pos_err_m(
        self, joints: List[float], px: float, py: float, pz: float
    ) -> Optional[float]:
        """法兰 FK 位置与 ``(px,py,pz)`` 的欧氏距离（米）；目标为法兰坐标时使用。"""
        fk = self._robot.compute_forward_kinematics(self._arm, joints)
        if fk is None:
            return None
        pos, _e = fk
        return float(
            np.sqrt(
                (float(pos.x) - px) ** 2
                + (float(pos.y) - py) ** 2
                + (float(pos.z) - pz) ** 2
            )
        )

    def _fk_tcp_pos_err_m(
        self, joints: List[float], px: float, py: float, pz: float
    ) -> Optional[float]:
        """FK 后 TCP 与基座系路点 ``(px,py,pz)``（TCP）的距离 (m)。"""
        fk = self._robot.compute_forward_kinematics(self._arm, joints)
        if fk is None:
            return None
        pos, eu = fk
        conv = getattr(self._robot, "flange_pose_to_tcp_base_xyz", None)
        if callable(conv):
            tcp_xyz = conv(
                float(pos.x),
                float(pos.y),
                float(pos.z),
                float(eu.x),
                float(eu.y),
                float(eu.z),
            )
            if tcp_xyz is not None:
                return float(
                    np.sqrt(
                        (float(tcp_xyz[0]) - px) ** 2
                        + (float(tcp_xyz[1]) - py) ** 2
                        + (float(tcp_xyz[2]) - pz) ** 2
                    )
                )
        return self._fk_pos_err_m(joints, px, py, pz)

    def _fk_tcp_orientation_error_rad(
        self,
        joints: List[float],
        qx: float,
        qy: float,
        qz: float,
        qw: float,
    ) -> Optional[float]:
        """FK 后 TCP 姿态与目标四元数之间的旋转角 (rad)。"""
        fk = self._robot.compute_forward_kinematics(self._arm, joints)
        if fk is None:
            return None
        p, eu = fk
        conv = getattr(self._robot, "flange_pose_to_tcp_base_pose", None)
        if callable(conv):
            tcp_pe = conv(
                float(p.x),
                float(p.y),
                float(p.z),
                float(eu.x),
                float(eu.y),
                float(eu.z),
            )
            if tcp_pe is not None:
                _p, eu = tcp_pe
        try:
            r_cur = R.from_euler(
                "xyz",
                [float(eu.x), float(eu.y), float(eu.z)],
            )
            r_tgt = R.from_quat(
                [float(qx), float(qy), float(qz), float(qw)]
            )
            return float((r_cur.inv() * r_tgt).magnitude())
        except Exception:
            return None

    def _ik_solution_valid_full_tcp_pose(
        self,
        joints: List[float],
        wx: float,
        wy: float,
        wz: float,
        qx: float,
        qy: float,
        qz: float,
        qw: float,
        pos_tol_m: float,
        orient_tol_rad: float,
    ) -> bool:
        if joints is None or len(joints) < 7:
            return False
        pos_err = self._fk_tcp_pos_err_m(joints, wx, wy, wz)
        if pos_err is None or pos_err > float(pos_tol_m):
            return False
        orient_err = self._fk_tcp_orientation_error_rad(
            joints, qx, qy, qz, qw
        )
        if orient_err is None:
            return True
        return float(orient_err) <= float(orient_tol_rad)

    def _ik_solve_full_tcp_pose(
        self,
        wx: float,
        wy: float,
        wz: float,
        qx: float,
        qy: float,
        qz: float,
        qw: float,
        initial: List[float],
        *,
        pos_tol_m: float,
        orient_tol_rad: Optional[float] = None,
    ) -> Optional[List[float]]:
        """全姿态：TCP 目标 → 法兰 IK；验收用 TCP 位置 + 姿态误差。"""
        o_tol = (
            self._ik_orient_tol_rad
            if orient_tol_rad is None
            else float(orient_tol_rad)
        )
        resolved = self._tcp_goal_to_flange_goal_for_move(
            float(wx), float(wy), float(wz), qx, qy, qz, qw
        )
        if resolved is None:
            return None
        fp, fe = resolved
        q_tgt = self._solve_ik(
            float(fp.x),
            float(fp.y),
            float(fp.z),
            (float(fe.x), float(fe.y), float(fe.z)),
            initial,
        )
        if q_tgt is None or len(q_tgt) < 7:
            return None
        if self._ik_solution_valid_full_tcp_pose(
            list(q_tgt[:7]), wx, wy, wz, qx, qy, qz, qw, pos_tol_m, o_tol
        ):
            return list(q_tgt[:7])
        return None

    def _should_skip_movej_for_pure_rotation(
        self,
        wx: float,
        wy: float,
        wz: float,
        pos_tol_m: float,
        qx: float,
        qy: float,
        qz: float,
        qw: float,
    ) -> bool:
        """TCP 已在路点附近但姿态差大：MoveJ 常 idle，改关节 IK。"""
        tcp_err = self._tcp_position_error_to_goal_m(wx, wy, wz)
        if tcp_err is None or tcp_err > float(pos_tol_m):
            return False
        d_rad = self._goal_orientation_delta_rad(qx, qy, qz, qw)
        if d_rad is None:
            return False
        return float(d_rad) >= float(self._movej_skip_pure_rotation_rad)

    def _move_full_tcp_pose_via_joint_ik(
        self,
        wx: float,
        wy: float,
        wz: float,
        qx: float,
        qy: float,
        qz: float,
        qw: float,
        spd: float,
        acc: float,
        pos_tol_m: float,
        *,
        orient_tol_rad: Optional[float] = None,
        check_goal_orientation: bool = True,
    ) -> bool:
        """跳过 MoveJ，IK+MoveAbsJ 到全 TCP 位姿。"""
        q_prev = self._current_joints()
        ik_o_tol = (
            self._ik_orient_tol_rad
            if orient_tol_rad is None
            else float(orient_tol_rad)
        )
        q_tgt = self._ik_solve_full_tcp_pose(
            wx,
            wy,
            wz,
            qx,
            qy,
            qz,
            qw,
            q_prev,
            pos_tol_m=pos_tol_m,
            orient_tol_rad=ik_o_tol,
        )
        if q_tgt is None:
            return False
        if not self._robot.move_to_joint_target(
            self._arm, q_tgt, speed=spd, accel=acc, block=self._sdk_block
        ):
            return False
        tcp_err = self._tcp_position_error_to_goal_m(wx, wy, wz)
        if tcp_err is not None and tcp_err > float(pos_tol_m):
            return False
        if not check_goal_orientation:
            return True
        d_rad = self._goal_orientation_delta_rad(qx, qy, qz, qw)
        o_tol = float(self._staged_midpoint_orient_tol_rad)
        if d_rad is not None and float(d_rad) > o_tol:
            return False
        return True

    def _align_orientation_wrist_descent(
        self,
        qx: float,
        qy: float,
        qz: float,
        qw: float,
        spd: float,
        acc: float,
        *,
        pos_hold_m: float,
    ) -> bool:
        """calcIk 失败时：在当前 TCP 附近只调腕部关节，减小姿态误差（不依赖 6D IK）。"""
        orient_tol = float(self._staged_midpoint_orient_tol_rad)
        p_ref = self._tcp_xyz_in_base_now()
        if p_ref is None:
            return False
        ref = np.array([float(p_ref[0]), float(p_ref[1]), float(p_ref[2])])
        js = self._current_joints()
        if js is None or len(js) < 7:
            return False
        q = [float(x) for x in js[:7]]

        def _score(joints: List[float]) -> Optional[float]:
            pe = self._fk_tcp_pos_err_m(joints, float(ref[0]), float(ref[1]), float(ref[2]))
            if pe is not None and pe > float(pos_hold_m):
                return None
            return self._fk_tcp_orientation_error_rad(
                joints, qx, qy, qz, qw
            )

        d0 = _score(q)
        if d0 is not None and d0 < orient_tol:
            return True
        steps = (0.18, 0.10, 0.05, 0.025)
        wrist = list(self._staged_wrist_joint_indices)
        self.get_logger().info(
            f"分阶段② 腕部关节搜索对准姿态 (Δ≈{float(d0) if d0 is not None else -1:.3f} rad, "
            f"关节 idx={wrist}, 保持 TCP±{pos_hold_m:.3f}m)"
        )
        for _outer in range(48):
            d_cur = _score(q)
            if d_cur is not None and d_cur < orient_tol:
                break
            best_q: Optional[List[float]] = None
            best_d = d_cur
            for ji in wrist:
                if ji < 0 or ji >= len(q):
                    continue
                for sign in (-1, 1):
                    for st in steps:
                        qt = list(q)
                        qt[ji] = float(qt[ji]) + float(sign) * float(st)
                        dt = _score(qt)
                        if dt is None:
                            continue
                        if best_d is None or dt < best_d - 1e-5:
                            best_d = dt
                            best_q = qt
            if best_q is None or best_d is None:
                break
            if d_cur is not None and best_d >= d_cur - 1e-5:
                break
            q = best_q
            self._trace(
                f"  腕部搜索 Δ={float(best_d):.3f} rad → MoveAbsJ "
                f"(j5={q[4]:.3f} …)"
            )
            if not self._robot.move_to_joint_target(
                self._arm, q, speed=spd, accel=acc, block=self._sdk_block
            ):
                self.get_logger().warn(
                    f"腕部搜索 MoveAbsJ 失败: {self._robot.get_last_error()}"
                )
                return False
        d_end = self._goal_orientation_delta_rad(qx, qy, qz, qw)
        if d_end is not None and float(d_end) <= orient_tol:
            self._trace(f"分阶段② 腕部搜索完成 {self._tcp_pose_str_short()}")
            return True
        self.get_logger().warn(
            f"腕部搜索结束姿态仍偏差 Δ={float(d_end) if d_end is not None else -1:.3f} rad"
        )
        return False

    def _tcp_euler_xyz_now(self) -> Optional[Tuple[float, float, float]]:
        """当前 TCP 在基座系 xyz 欧拉角 (rad)。"""
        q = self._tcp_quat_xyzw_now()
        if q is None:
            return None
        try:
            rpy = R.from_quat(
                [float(q[0]), float(q[1]), float(q[2]), float(q[3])]
            ).as_euler("xyz")
            return float(rpy[0]), float(rpy[1]), float(rpy[2])
        except Exception:
            return None

    def _move_tcp_locked_orient_stage3_step(
        self,
        wx: float,
        wy: float,
        wz: float,
        qx: float,
        qy: float,
        qz: float,
        qw: float,
        spd: float,
        acc: float,
        *,
        step_label: str,
        pos_tol_m: float,
    ) -> bool:
        """分阶段③ 单步：锁终点四元数，calcIk/SearchElbow + MoveAbsJ（不用 MoveJ）。"""
        resolved = self._tcp_goal_to_flange_goal_for_move(
            float(wx), float(wy), float(wz), qx, qy, qz, qw
        )
        if resolved is None:
            self.get_logger().warn(f"分阶段③-{step_label} tcp→flange 不可用")
            return False
        fp, fe = resolved
        self._trace(
            f"  ③-{step_label} IK+关节 tcp=({wx:.4f},{wy:.4f},{wz:.4f}) "
            f"锁终点姿态 fl rpy_deg=({float(np.degrees(float(fe.x))):.1f},"
            f"{float(np.degrees(float(fe.y))):.1f},"
            f"{float(np.degrees(float(fe.z))):.1f})"
        )
        pos_ik = max(float(pos_tol_m) * 3.0, float(self._ik_waypoint_tol) * 2.5, 0.018)
        q_prev = self._current_joints()
        q_sol = self._ik_solve_full_tcp_pose(
            float(wx),
            float(wy),
            float(wz),
            qx,
            qy,
            qz,
            qw,
            q_prev,
            pos_tol_m=pos_ik,
            orient_tol_rad=self._ik_orient_tol_rad,
        )
        if q_sol is None or len(q_sol) < 7:
            q_raw = self._solve_ik(
                float(fp.x),
                float(fp.y),
                float(fp.z),
                (float(fe.x), float(fe.y), float(fe.z)),
                q_prev,
            )
            if q_raw is not None and len(q_raw) >= 7:
                self._trace(
                    f"  ③-{step_label} FK 预检未过，仍采用 calcIk/SearchElbow 解"
                )
                q_sol = list(q_raw[:7])
        if q_sol is None or len(q_sol) < 7:
            err = ""
            try:
                err = str(self._robot.get_last_error() or "").strip()
            except Exception:
                pass
            self.get_logger().warn(
                f"分阶段③-{step_label} calcIk/SearchElbow 无解"
                + (f": {err}" if err else "")
            )
            return False
        if not self._robot.move_to_joint_target(
            self._arm, q_sol, speed=spd, accel=acc, block=self._sdk_block
        ):
            self.get_logger().warn(
                f"分阶段③-{step_label} IK+关节失败: {self._robot.get_last_error()}"
            )
            return False
        tcp_err = self._tcp_position_error_to_goal_m(wx, wy, wz)
        if tcp_err is not None and tcp_err > float(pos_tol_m):
            self.get_logger().warn(
                f"分阶段③-{step_label} IK+关节后 TCP 偏差 {tcp_err:.4f} m "
                f"> {float(pos_tol_m):.4f} m"
            )
            return False
        self._trace(f"  ③-{step_label} IK+关节完成 {self._tcp_pose_str_short()}")
        return True

    def _move_to_terminal_zxy_movej(
        self,
        tx: float,
        ty: float,
        tz: float,
        qx: float,
        qy: float,
        qz: float,
        qw: float,
        spd: float,
        acc: float,
    ) -> bool:
        """分阶段③：② 已锁姿态后，基座系位置 Z→X→Y 分三步至终端（每步 IK+关节）。"""
        p0 = self._tcp_xyz_in_base_now()
        if p0 is None:
            self.get_logger().warn("分阶段③：无法读取当前 TCP 位置")
            return False
        x0, y0, z0 = float(p0[0]), float(p0[1]), float(p0[2])
        pos_tol = float(self._ik_pos_tol)
        skip_m = max(pos_tol * 0.5, 0.004)
        steps: List[Tuple[str, float, float, float]] = [
            ("Z", float(x0), float(y0), float(tz)),
            ("X", float(tx), float(y0), float(tz)),
            ("Y", float(tx), float(ty), float(tz)),
        ]
        self.get_logger().info(
            "分阶段③ 位置 Z→X→Y（锁终点姿态，关节 IK） "
            f"({x0:.4f},{y0:.4f},{z0:.4f}) → ({tx:.4f},{ty:.4f},{tz:.4f})"
        )
        for label, wx, wy, wz in steps:
            act = self._tcp_xyz_in_base_now()
            if act is not None:
                d_step = float(
                    np.linalg.norm(
                        np.array([wx, wy, wz], dtype=np.float64)
                        - np.array(
                            [float(act[0]), float(act[1]), float(act[2])],
                            dtype=np.float64,
                        )
                    )
                )
                if d_step <= skip_m:
                    self._trace(
                        f"  ③-{label} 跳过：距路点 {d_step:.4f} m ≤ {skip_m:.4f} m"
                    )
                    continue
            if not self._move_tcp_locked_orient_stage3_step(
                wx,
                wy,
                wz,
                qx,
                qy,
                qz,
                qw,
                spd,
                acc,
                step_label=label,
                pos_tol_m=pos_tol,
            ):
                return False
        orient_tol = float(self._staged_midpoint_orient_tol_rad)
        d1 = self._goal_orientation_delta_rad(qx, qy, qz, qw)
        if d1 is not None and float(d1) > orient_tol:
            self.get_logger().warn(
                f"分阶段③ 三步后姿态偏差 Δ={float(d1):.3f} rad > {orient_tol:.3f} rad"
            )
            return False
        self._trace(f"分阶段③ 位置 Z→X→Y 完成 {self._tcp_pose_str_short()}")
        return True

    def _align_orientation_in_place(
        self,
        qx: float,
        qy: float,
        qz: float,
        qw: float,
        spd: float,
        acc: float,
    ) -> bool:
        """分阶段②：在当前 TCP 一次 calcIk/SearchElbow + MoveAbsJ 对准终点姿态。"""
        orient_tol = float(self._staged_midpoint_orient_tol_rad)
        d0 = self._goal_orientation_delta_rad(qx, qy, qz, qw)
        if d0 is not None and d0 < orient_tol:
            self._trace(
                f"姿态已对齐 (Δ={d0:.3f} rad < {orient_tol:.3f})，跳过②"
            )
            return True
        p_tcp = self._tcp_xyz_in_base_now()
        if p_tcp is None:
            self.get_logger().warn("分阶段②：无法读取当前 TCP 位置")
            return False
        wx, wy, wz = float(p_tcp[0]), float(p_tcp[1]), float(p_tcp[2])
        pos_tol_ik = max(0.03, float(self._ik_waypoint_tol) * 3.0)
        pos_hold = max(pos_tol_ik, 0.028)
        self.get_logger().info(
            "分阶段② 当前 TCP calcIk/SearchElbow+MoveAbsJ @ "
            f"tcp=({wx:.4f},{wy:.4f},{wz:.4f})"
        )
        q_sol = self._ik_solve_full_tcp_pose(
            wx,
            wy,
            wz,
            qx,
            qy,
            qz,
            qw,
            self._current_joints(),
            pos_tol_m=pos_tol_ik,
            orient_tol_rad=self._ik_orient_tol_rad,
        )
        if q_sol is None or len(q_sol) < 7:
            resolved = self._tcp_goal_to_flange_goal_for_move(
                wx, wy, wz, qx, qy, qz, qw
            )
            if resolved is not None:
                fp, fe = resolved
                q_raw = self._solve_ik(
                    float(fp.x),
                    float(fp.y),
                    float(fp.z),
                    (float(fe.x), float(fe.y), float(fe.z)),
                    self._current_joints(),
                )
                if q_raw is not None and len(q_raw) >= 7:
                    self.get_logger().info(
                        "分阶段② FK 预检未过，仍采用 calcIk/SearchElbow 解执行"
                    )
                    q_sol = list(q_raw[:7])
        if q_sol is not None and len(q_sol) >= 7:
            self._trace("  ② move_to_joint_target …")
            if self._robot.move_to_joint_target(
                self._arm,
                q_sol,
                speed=spd,
                accel=acc,
                block=self._sdk_block,
            ):
                d1 = self._goal_orientation_delta_rad(qx, qy, qz, qw)
                if d1 is None or float(d1) <= orient_tol:
                    self._trace(
                        f"分阶段② IK+关节完成 {self._tcp_pose_str_short()}"
                    )
                    return True
                self.get_logger().warn(
                    f"分阶段② IK+关节后姿态仍偏差 Δ={float(d1):.3f} rad > {orient_tol:.3f} rad"
                )
            else:
                self.get_logger().warn(
                    f"分阶段② MoveAbsJ 失败: {self._robot.get_last_error()}"
                )
        else:
            err = ""
            try:
                err = str(self._robot.get_last_error() or "").strip()
            except Exception:
                pass
            self.get_logger().warn(
                "分阶段② calcIk/SearchElbow 无解"
                + (f": {err}" if err else "")
            )
        if self._staged_orient_wrist_descent:
            return self._align_orientation_wrist_descent(
                qx, qy, qz, qw, spd, acc, pos_hold_m=pos_hold
            )
        return False

    def _execute_staged_direct_to_terminal(
        self,
        tx: float,
        ty: float,
        tz: float,
        qx: float,
        qy: float,
        qz: float,
        qw: float,
        spd: float,
        acc: float,
    ) -> bool:
        """分阶段③：② 完成后基座系位置 Z→X→Y 三步至终端（锁姿态，无插值路点）。"""
        p0 = self._tcp_xyz_in_base_now()
        dist = None
        if p0 is not None:
            dist = float(
                np.linalg.norm(
                    np.array([float(tx), float(ty), float(tz)], dtype=np.float64)
                    - np.array(
                        [float(p0[0]), float(p0[1]), float(p0[2])], dtype=np.float64
                    )
                )
            )
        if dist is not None:
            self.get_logger().info(
                f"分阶段③ 至终端 ({tx:.4f},{ty:.4f},{tz:.4f})，"
                f"距当前 TCP 直线 {dist:.3f} m"
            )
        pos_tol = float(self._ik_pos_tol)
        if self._move_to_terminal_zxy_movej(
            float(tx),
            float(ty),
            float(tz),
            qx,
            qy,
            qz,
            qw,
            spd,
            acc,
        ):
            tcp_err = self._tcp_position_error_to_goal_m(float(tx), float(ty), float(tz))
            o_tol = float(self._staged_midpoint_orient_tol_rad)
            d_orient = self._goal_orientation_delta_rad(qx, qy, qz, qw)
            pos_ok = tcp_err is None or float(tcp_err) <= pos_tol
            orient_ok = d_orient is None or float(d_orient) <= o_tol
            if pos_ok and orient_ok:
                return True
            self.get_logger().warn(
                "分阶段③ 三步 MoveJ 后未达终端容差"
                + (
                    f" TCP 偏差 {float(tcp_err):.4f} m"
                    if tcp_err is not None
                    else ""
                )
                + (
                    f" 姿态 Δ={float(d_orient):.3f} rad"
                    if d_orient is not None
                    else ""
                )
                + "，试关节 IK"
            )
        else:
            self.get_logger().warn("分阶段③ Z→X→Y 未完成，试终端一次关节 IK")
        pos_ik = max(pos_tol * 3.0, float(self._ik_waypoint_tol) * 2.5, 0.018)
        q_prev = self._current_joints()
        q_sol = self._ik_solve_full_tcp_pose(
            float(tx),
            float(ty),
            float(tz),
            qx,
            qy,
            qz,
            qw,
            q_prev,
            pos_tol_m=pos_ik,
            orient_tol_rad=self._ik_orient_tol_rad,
        )
        if q_sol is None or len(q_sol) < 7:
            resolved = self._tcp_goal_to_flange_goal_for_move(
                float(tx), float(ty), float(tz), qx, qy, qz, qw
            )
            if resolved is not None:
                fp, fe = resolved
                q_raw = self._solve_ik(
                    float(fp.x),
                    float(fp.y),
                    float(fp.z),
                    (float(fe.x), float(fe.y), float(fe.z)),
                    q_prev,
                )
                if q_raw is not None and len(q_raw) >= 7:
                    self.get_logger().info(
                        "分阶段③ 直达：FK 预检未过，仍采用 calcIk/SearchElbow 解执行"
                    )
                    q_sol = list(q_raw[:7])
        if q_sol is None or len(q_sol) < 7:
            err = ""
            try:
                err = str(self._robot.get_last_error() or "").strip()
            except Exception:
                pass
            self.get_logger().warn(
                f"分阶段③ 直达 IK 无解（终端 tcp=({tx:.4f},{ty:.4f},{tz:.4f})）"
                + (f": {err}" if err else "")
            )
            return False
        self._trace("  ③ 直达 move_to_joint_target …")
        if not self._robot.move_to_joint_target(
            self._arm,
            q_sol,
            speed=spd,
            accel=acc,
            block=self._sdk_block,
        ):
            self.get_logger().warn(
                f"分阶段③ 直达关节运动失败: {self._robot.get_last_error()}"
            )
            return False
        tcp_err = self._tcp_position_error_to_goal_m(float(tx), float(ty), float(tz))
        if tcp_err is not None and tcp_err > pos_tol:
            self.get_logger().warn(
                f"分阶段③ 直达完成但 TCP 偏差 {tcp_err:.4f} m > {pos_tol:.4f} m"
            )
            return False
        o_tol = float(self._staged_midpoint_orient_tol_rad)
        d_orient = self._goal_orientation_delta_rad(qx, qy, qz, qw)
        if d_orient is not None and float(d_orient) > o_tol:
            self.get_logger().warn(
                f"分阶段③ 直达完成但姿态偏差 Δ={float(d_orient):.3f} rad > {o_tol:.3f} rad"
            )
            return False
        self._trace(f"分阶段③ 直达完成 {self._tcp_pose_str_short()}")
        return True

    def _tcp_to_flange_keep_current_tcp_orient(
        self, wx: float, wy: float, wz: float
    ) -> Optional[Tuple[LbotPosition, LbotEuler]]:
        """TCP 路点 + 当前 TCP 姿态 → 法兰 MoveJ/IK 目标（分阶段「仅位置」段）。"""
        q = self._tcp_quat_xyzw_now()
        if q is None:
            return None
        return self._tcp_goal_to_flange_goal_for_move(
            float(wx),
            float(wy),
            float(wz),
            float(q[0]),
            float(q[1]),
            float(q[2]),
            float(q[3]),
        )

    def _solve_ik(
        self,
        px: float,
        py: float,
        pz: float,
        euler_xyz: Tuple[float, float, float],
        initial: List[float],
    ) -> Optional[List[float]]:
        pos = LbotPosition(float(px), float(py), float(pz))
        rx, ry, rz = euler_xyz
        eul = LbotEuler(float(rx), float(ry), float(rz))
        return self._robot.compute_inverse_kinematics(
            self._arm, pos, eul, initial_joints=list(initial)
        )

    def _ik_candidates_position_only(
        self,
        px: float,
        py: float,
        pz: float,
        initial: List[float],
        *,
        pos_tol_m: Optional[float] = None,
    ) -> Optional[List[float]]:
        """仅位置：保持当前 TCP 姿态，将 TCP 路点转为法兰目标后 IK；FK 校验用 TCP 距离。"""
        tol = self._ik_pos_tol if pos_tol_m is None else max(1e-4, float(pos_tol_m))
        q_tcp = self._tcp_quat_xyzw_now()
        if q_tcp is None:
            return None
        resolved = self._tcp_goal_to_flange_goal_for_move(
            float(px),
            float(py),
            float(pz),
            float(q_tcp[0]),
            float(q_tcp[1]),
            float(q_tcp[2]),
            float(q_tcp[3]),
        )
        if resolved is None:
            return None
        fp, fe = resolved
        q = self._solve_ik(
            float(fp.x),
            float(fp.y),
            float(fp.z),
            (float(fe.x), float(fe.y), float(fe.z)),
            initial,
        )
        if q is None or len(q) < 7:
            return None
        err = self._fk_tcp_pos_err_m(list(q[:7]), px, py, pz)
        if err is not None and err <= tol:
            return list(q[:7])
        return None

    def _segment_count_cartesian(
        self,
        x0: float,
        y0: float,
        z0: float,
        px: float,
        py: float,
        pz: float,
        *,
        interp_fixed_steps: Optional[int],
        step_length_m: Optional[float] = None,
    ) -> int:
        """沿直线 TCP→目标的插值段数（每段终点为 t=k/n 处，n 段即 n 个路点）。"""
        if interp_fixed_steps is not None:
            return max(1, min(self._interp_max_steps, int(interp_fixed_steps)))
        if not self._cartesian_interp_enabled:
            return 1
        step_len = (
            float(self._interp_step_len)
            if step_length_m is None
            else max(0.0, float(step_length_m))
        )
        if step_len > 0:
            dist = math.sqrt(
                (float(px) - x0) ** 2
                + (float(py) - y0) ** 2
                + (float(pz) - z0) ** 2
            )
            if dist < 1e-9:
                return 1
            return max(
                1,
                min(
                    self._interp_max_steps,
                    int(math.ceil(dist / step_len)),
                ),
            )
        return max(1, min(self._interp_max_steps, int(self._interp_steps)))

    def _cartesian_waypoints(
        self,
        px: float,
        py: float,
        pz: float,
        *,
        interp_fixed_steps: Optional[int] = None,
        allow_y_bump: bool = True,
        step_length_m: Optional[float] = None,
    ) -> List[Tuple[float, float, float]]:
        """当前 TCP → 目标 的笛卡尔直线插值；若已知桌面，则路径点 z 不低于桌面+净空。"""
        floor_z: Optional[float] = None
        if self._table_valid:
            floor_z = float(self._table_surface_z) + float(self._interp_table_clearance_m)
        pose = self._robot.get_cartesian_pose(self._arm)
        if pose is None:
            wz = float(pz)
            if floor_z is not None:
                wz = max(wz, floor_z)
            return [(float(px), float(py), wz)]

        # 必须与目标 (px,py,pz) 同系：均为 TCP（基座）。误用法兰 xyz 作起点会把
        # 插值路点拉偏，固定姿态 MoveJ 易在某步长时间卡住或反馈几乎不动。
        p_tcp0 = self._tcp_xyz_in_base_now()
        if p_tcp0 is not None:
            x0, y0, z0 = float(p_tcp0[0]), float(p_tcp0[1]), float(p_tcp0[2])
        else:
            p0, _eu = pose
            x0, y0, z0 = float(p0.x), float(p0.y), float(p0.z)
        n = self._segment_count_cartesian(
            x0,
            y0,
            z0,
            px,
            py,
            pz,
            interp_fixed_steps=interp_fixed_steps,
            step_length_m=step_length_m,
        )
        yb = float(self._interp_y_sin_bump_m)
        dx = abs(float(px) - x0)
        dy = abs(float(py) - y0)
        dz = abs(float(pz) - z0)
        use_y_bump = (
            allow_y_bump
            and yb > 1e-9
            and dx >= 0.025
            and dy < 0.002
            and dz < 0.002
        )
        pts: List[Tuple[float, float, float]] = []
        for k in range(1, n + 1):
            t = k / float(n)
            wx = x0 + t * (float(px) - x0)
            wy = y0 + t * (float(py) - y0)
            if use_y_bump:
                wy += yb * math.sin(math.pi * t)
            wz = z0 + t * (float(pz) - z0)
            if floor_z is not None:
                wz = max(wz, floor_z)
            pts.append((wx, wy, wz))
        return pts

    def _execute_cartesian_path(
        self,
        px: float,
        py: float,
        pz: float,
        qx: float,
        qy: float,
        qz: float,
        qw: float,
        *,
        speed_scale: float = 1.0,
        interp_steps_override: Optional[int] = None,
        use_tail_approach: bool = True,
    ) -> bool:
        interp_fixed: Optional[int] = None
        if interp_steps_override is not None:
            interp_fixed = max(1, min(self._interp_max_steps, int(interp_steps_override)))
        return self._execute_cartesian_path_inner(
            px,
            py,
            pz,
            qx,
            qy,
            qz,
            qw,
            speed_scale=speed_scale,
            use_tail_approach=use_tail_approach,
            interp_fixed_steps=interp_fixed,
        )

    def _floor_z_for_interp(self) -> Optional[float]:
        if self._table_valid:
            return float(self._table_surface_z) + float(self._interp_table_clearance_m)
        return None

    def _apply_floor_z(self, wz: float, floor_z: Optional[float]) -> float:
        if floor_z is not None:
            return max(float(wz), float(floor_z))
        return float(wz)

    def _tcp_xyz_now(self) -> Optional[np.ndarray]:
        """尾迹/距离判断用：与 ``_tcp_xyz_in_base_now`` 一致（TCP 基座 xyz）。"""
        return self._tcp_xyz_in_base_now()

    def _tcp_xyz_in_base_now(self) -> Optional[np.ndarray]:
        """当前 TCP 在基座系 xyz（由法兰位姿与 toolset.end 推算；无则回退为法兰 xyz）。"""
        pose = self._robot.get_cartesian_pose(self._arm)
        if pose is None:
            return None
        p, eu = pose
        fn = getattr(self._robot, "flange_pose_to_tcp_base_xyz", None)
        if callable(fn):
            v = fn(
                float(p.x),
                float(p.y),
                float(p.z),
                float(eu.x),
                float(eu.y),
                float(eu.z),
            )
            if v is not None:
                return v
        return np.array([float(p.x), float(p.y), float(p.z)], dtype=np.float64)

    @staticmethod
    def _waypoints_same_tcp_xyz(
        waypoints: List[Tuple[float, float, float]], *, eps_m: float = 1e-4
    ) -> bool:
        # 单点路经「无相邻点可比」，若返回 True 会误触纯姿态后的 TCP 收回（post_orient trim）。
        if not waypoints or len(waypoints) < 2:
            return False
        x0, y0, z0 = waypoints[0]
        for wx, wy, wz in waypoints[1:]:
            if (
                abs(wx - x0) > eps_m
                or abs(wy - y0) > eps_m
                or abs(wz - z0) > eps_m
            ):
                return False
        return True

    def _trim_tcp_after_pure_orientation(
        self,
        wx: float,
        wy: float,
        wz: float,
        qx: float,
        qy: float,
        qz: float,
        qw: float,
        spd: float,
        acc: float,
        pos_tol_m: float,
        q_prev: List[float],
    ) -> List[float]:
        """纯姿态后 TCP xyz 漂移时，保持目标四元数再收一次位置（MoveJ，失败则 IK+关节）。"""
        out = list(q_prev)
        act = self._tcp_xyz_in_base_now()
        if act is None:
            return out
        thr = float(self._post_orient_trim_trigger_m)
        if thr <= 0.0:
            thr = 1e-6
        err = float(
            np.linalg.norm(
                act - np.array([float(wx), float(wy), float(wz)], dtype=np.float64)
            )
        )
        if err <= thr:
            return out
        self._trace(
            f"_trim_tcp_after_pure_orient 位漂={err:.4f}m (>{thr:.4f})，"
            f"同姿态收回 TCP=({wx:.4f},{wy:.4f},{wz:.4f})"
        )
        resolved = self._tcp_goal_to_flange_goal_for_move(wx, wy, wz, qx, qy, qz, qw)
        if resolved is None:
            self.get_logger().warn("姿态后位置收回：TCP→法兰 不可用，跳过")
            return out
        pos, eul_step = resolved
        mj_ok = False
        if not self._cartesian_primary_prefer_joint_ik():
            mj_ok = self._robot.move_to_pose_target(
                self._arm, pos, eul_step, spd, acc, block=self._sdk_block
            )
        if mj_ok and self._movej_tcp_verify:
            tcp_err = self._tcp_position_error_to_goal_m(wx, wy, wz)
            vthr = max(float(pos_tol_m) * 4.0, 0.015) + _TCP_VERIFY_SLACK_M
            if tcp_err is not None and tcp_err > vthr:
                self.get_logger().warn(
                    f"_trim_tcp MoveJ 名义成功但 TCP 偏差 {tcp_err:.4f} m > {vthr:.4f} m，试 IK"
                )
                mj_ok = False
        if mj_ok:
            out = self._current_joints()
            self._trace(
                f"_trim_tcp_after_pure_orient MoveJ 完成 {self._tcp_pose_str_short()}"
            )
            return out
        if not self._cartesian_primary_prefer_joint_ik():
            self.get_logger().warn(
                f"姿态后位置收回 MoveJ 失败: {self._robot.get_last_error()}，试 IK"
            )
        fp, fe = resolved
        q_tgt = self._solve_ik(
            float(fp.x),
            float(fp.y),
            float(fp.z),
            (float(fe.x), float(fe.y), float(fe.z)),
            out,
        )
        if q_tgt is None or len(q_tgt) < 7:
            self.get_logger().warn("姿态后位置收回 IK 无解")
            return out
        err_ik = self._fk_pos_err_m(list(q_tgt[:7]), float(fp.x), float(fp.y), float(fp.z))
        if err_ik is None or err_ik > pos_tol_m:
            self.get_logger().warn(
                f"姿态后位置收回 IK 校验未过 fk_err={err_ik} tol={pos_tol_m:.4f}"
            )
            return out
        if self._robot.move_to_joint_target(
            self._arm,
            q_tgt,
            speed=spd,
            accel=acc,
            block=self._sdk_block,
        ):
            out = self._current_joints()
            self._trace(
                f"_trim_tcp_after_pure_orient 关节 完成 {self._tcp_pose_str_short()}"
            )
        else:
            self.get_logger().warn(
                f"姿态后位置收回关节失败: {self._robot.get_last_error()}"
            )
        return out

    def _linear_waypoints_p0_to_p1(
        self,
        p0: np.ndarray,
        p1: np.ndarray,
        n: int,
        floor_z: Optional[float],
    ) -> List[Tuple[float, float, float]]:
        n = max(1, int(n))
        out: List[Tuple[float, float, float]] = []
        for k in range(1, n + 1):
            t = k / float(n)
            w = p0 + t * (p1 - p0)
            wz = self._apply_floor_z(float(w[2]), floor_z)
            out.append((float(w[0]), float(w[1]), wz))
        return out

    def _linear_waypoints_y_only(
        self,
        p0: np.ndarray,
        y_end: float,
        n: int,
        floor_z: Optional[float],
    ) -> List[Tuple[float, float, float]]:
        """仅沿基座 Y 轴平移：p0 → (p0.x, y_end, p0.z)，z 每步做桌面下限。"""
        n = max(1, int(n))
        x0 = float(p0[0])
        y0 = float(p0[1])
        z0 = self._apply_floor_z(float(p0[2]), floor_z)
        out: List[Tuple[float, float, float]] = []
        for k in range(1, n + 1):
            t = k / float(n)
            wy = y0 + t * (float(y_end) - y0)
            wz = self._apply_floor_z(z0, floor_z)
            out.append((x0, float(wy), wz))
        return out

    def _linear_waypoints_xy_only(
        self,
        p0: np.ndarray,
        x_end: float,
        y_end: float,
        n: int,
        floor_z: Optional[float],
    ) -> List[Tuple[float, float, float]]:
        """仅 XY 平移，Z 固定为 p0.z（经桌面下限）。"""
        n = max(1, int(n))
        x0, y0 = float(p0[0]), float(p0[1])
        z_fix = self._apply_floor_z(float(p0[2]), floor_z)
        out: List[Tuple[float, float, float]] = []
        for k in range(1, n + 1):
            t = k / float(n)
            wx = x0 + t * (float(x_end) - x0)
            wy = y0 + t * (float(y_end) - y0)
            out.append((float(wx), float(wy), z_fix))
        return out

    def _build_tail_staged_pre_waypoints(
        self,
        p0: np.ndarray,
        app2: np.ndarray,
        app3: np.ndarray,
        floor_z: Optional[float],
    ) -> List[Tuple[float, float, float]]:
        """分阶段预接近：Y 对齐到 app3.y，再在 XY 上靠近 app2（Z 不变），随后尾迹三点负责 app2 的 Z 与后续。"""
        y1 = float(app3[1])
        z0 = self._apply_floor_z(float(p0[2]), floor_z)
        p_start = np.array([float(p0[0]), float(p0[1]), float(z0)], dtype=np.float64)
        out: List[Tuple[float, float, float]] = []
        if abs(float(p_start[1]) - y1) > 1e-5:
            out.extend(
                self._linear_waypoints_y_only(
                    p_start, y1, self._tail_staged_y_n, floor_z
                )
            )
        p_y_done = np.array(
            [float(p0[0]), float(y1), float(z0)], dtype=np.float64
        )
        dxy = float(
            np.hypot(float(p_y_done[0]) - float(app2[0]), float(p_y_done[1]) - float(app2[1]))
        )
        if dxy > 1e-4:
            out.extend(
                self._linear_waypoints_xy_only(
                    p_y_done,
                    float(app2[0]),
                    float(app2[1]),
                    self._tail_staged_xy_n,
                    floor_z,
                )
            )
        return out

    def _move_tail_joint_preset(self, speed_scale: float) -> bool:
        if not self._tail_joint_preset_enabled:
            return True
        raw = self._raw_joint_positions()
        if raw is None or len(raw) < 7:
            self.get_logger().warn("尾迹关节预置跳过：无有效关节反馈")
            return False
        q = [float(x) for x in raw[:7]]
        if abs(q[self._tail_preset_i] - float(self._tail_preset_rad)) < 0.02:
            return True
        q[self._tail_preset_i] = float(self._tail_preset_rad)
        spd0, acc0 = self._joint_speed_accel()
        sc = max(0.05, float(speed_scale))
        spd = spd0 * sc
        acc = acc0 * sc
        ok = self._robot.move_to_joint_target(
            self._arm, q, speed=spd, accel=acc, block=self._sdk_block
        )
        if ok:
            self.get_logger().info(
                f"尾迹接近：关节{self._tail_preset_i + 1} 已设为 {self._tail_preset_rad:.4f} rad"
            )
        else:
            self.get_logger().warn(
                f"尾迹关节{self._tail_preset_i + 1} 运动失败: {self._robot.get_last_error()}"
            )
        return bool(ok)

    def _execute_one_cartesian_segment(
        self,
        waypoints: List[Tuple[float, float, float]],
        qx: float,
        qy: float,
        qz: float,
        qw: float,
        spd: float,
        acc: float,
        *,
        final_tol_last: bool = True,
        force_position_only: bool = False,
        prefer_joint_ik: Optional[bool] = None,
    ) -> Tuple[bool, List[float]]:
        """执行一段笛卡尔路点链，返回 (成功, 末关节角)。

        ``prefer_joint_ik``：``None`` 时用 ``cartesian_primary_mode``（``auto_by_arm`` 时右臂 IK 优先）；
        ``True`` 全程 IK+MoveAbsJ；``False`` 在 ``use_linear_move_to_pose`` 时 MoveJ 优先、失败回退 IK。
        xcore 且 ``use_linear_move_to_pose`` 且非 IK 优先时，先 ``MoveJ``（``move_to_pose_target``）。
        全姿态时话题目标为 **TCP(end)** 在基座系位姿，经 SDK 转为 **flangeInBase** 再下发（与 ``move_to_pose_target`` 语义一致）。
        若本段为**同 TCP 位置、仅变姿态**（纯姿态），MoveJ 完成后若实测 TCP 与目标 xyz 偏差超过
        ``post_orient_tcp_pos_trim_trigger_m``，则在**保持目标四元数**下自动再收一次位置（可关
        ``post_orient_tcp_pos_trim_enabled``）。
        ``force_position_only``：本段仅约束位置（握刀接近前段，避免一开始就锁死终点姿态）。
        """
        q_prev = self._current_joints()
        nwp = len(waypoints)
        pj = (
            self._cartesian_primary_prefer_joint_ik()
            if prefer_joint_ik is None
            else bool(prefer_joint_ik)
        )
        use_linear = self._use_linear_move_to_pose and not pj
        full_o = self._use_full_orientation_ik(qx, qy, qz, qw) and not force_position_only

        def _ik_for_wp(
            wx: float, wy: float, wz: float, tol: float, q0: List[float]
        ) -> Optional[List[float]]:
            if full_o:
                return self._ik_solve_full_tcp_pose(
                    wx,
                    wy,
                    wz,
                    qx,
                    qy,
                    qz,
                    qw,
                    q0,
                    pos_tol_m=tol,
                    orient_tol_rad=self._ik_orient_tol_rad,
                )
            return self._ik_candidates_position_only(
                wx, wy, wz, q0, pos_tol_m=tol
            )

        if use_linear:
            if not full_o:
                self._trace(
                    f"_execute_one_cartesian_segment MoveJ: nwp={nwp} full_orient_ik={full_o} "
                    f"tcp→flange(保持当前TCP姿态) spd={spd:.3f} acc={acc:.3f} "
                    f"sdk_block={self._sdk_block}"
                )
            else:
                self._trace(
                    f"_execute_one_cartesian_segment MoveJ: nwp={nwp} full_orient_ik={full_o} "
                    f"tcp→flange(6D SDK) spd={spd:.3f} acc={acc:.3f} "
                    f"sdk_block={self._sdk_block}"
                )
            for i, (wx, wy, wz) in enumerate(waypoints):
                is_last = i == nwp - 1
                tol = (
                    self._ik_pos_tol
                    if (is_last and final_tol_last)
                    else self._ik_waypoint_tol
                )
                if full_o:
                    resolved = self._tcp_goal_to_flange_goal_for_move(
                        wx, wy, wz, qx, qy, qz, qw
                    )
                    if resolved is not None:
                        pos, eul_step = resolved
                        self._trace(
                            f"  MoveJ 步 {i + 1}/{nwp} tcp=({wx:.4f},{wy:.4f},{wz:.4f}) → "
                            f"flange=({float(pos.x):.4f},{float(pos.y):.4f},{float(pos.z):.4f}) "
                            f"rpy_deg=({float(np.degrees(float(eul_step.x))):.1f},"
                            f"{float(np.degrees(float(eul_step.y))):.1f},"
                            f"{float(np.degrees(float(eul_step.z))):.1f}) "
                            f"tol={tol:.4f} is_last={is_last}"
                        )
                    else:
                        rx, ry, rz = self._euler_xyz_for_linear_move(qx, qy, qz, qw)
                        pos = LbotPosition(float(wx), float(wy), float(wz))
                        eul_step = LbotEuler(rx, ry, rz)
                        self.get_logger().warn(
                            "tcp_goal_base_to_flange_pose 不可用，回退旧语义（TCP 坐标当法兰）"
                        )
                        self._trace(
                            f"  MoveJ 步 {i + 1}/{nwp} 目标(m)=({wx:.4f},{wy:.4f},{wz:.4f}) "
                            f"tol={tol:.4f} is_last={is_last}"
                        )
                else:
                    resolved = self._tcp_to_flange_keep_current_tcp_orient(
                        wx, wy, wz
                    )
                    if resolved is not None:
                        pos, eul_step = resolved
                        self._trace(
                            f"  MoveJ 步 {i + 1}/{nwp} tcp=({wx:.4f},{wy:.4f},{wz:.4f}) → "
                            f"flange=({float(pos.x):.4f},{float(pos.y):.4f},{float(pos.z):.4f}) "
                            f"rpy_deg=({float(np.degrees(float(eul_step.x))):.1f},"
                            f"{float(np.degrees(float(eul_step.y))):.1f},"
                            f"{float(np.degrees(float(eul_step.z))):.1f}) "
                            f"tol={tol:.4f} is_last={is_last}"
                        )
                    else:
                        pose = self._robot.get_cartesian_pose(self._arm)
                        if pose is None:
                            self.get_logger().warn(
                                f"仅位置 MoveJ：tcp→flange 失败且无笛卡尔反馈，跳过步 {i + 1}/{nwp}"
                            )
                            return False, q_prev
                        _p, eu = pose
                        pos = LbotPosition(float(wx), float(wy), float(wz))
                        eul_step = LbotEuler(float(eu.x), float(eu.y), float(eu.z))
                        self.get_logger().warn(
                            "仅位置 MoveJ：tcp→flange 不可用，回退用法兰当前姿态（坐标仍可能偏差）"
                        )
                        self._trace(
                            f"  MoveJ 步 {i + 1}/{nwp} 目标(m)=({wx:.4f},{wy:.4f},{wz:.4f}) "
                            f"tol={tol:.4f} is_last={is_last}"
                        )
                skip_mj = full_o and self._should_skip_movej_for_pure_rotation(
                    wx, wy, wz, tol, qx, qy, qz, qw
                )
                # 单段（nwp==1，如 cartesian_interp_enabled:=false）时 SDK 常仍返回 True 但 TCP 明显未到位；
                # 与 movej_post_tcp_position_verify_enable 无关，此处强制做一次 TCP 校验，不通过则走 IK+关节回退。
                if skip_mj:
                    self._trace(
                        f"  MoveJ 步 {i + 1}/{nwp} 跳过：TCP 已到位、仅差姿态，改关节 IK"
                    )
                    ok = False
                else:
                    ok = self._robot.move_to_pose_target(
                        self._arm, pos, eul_step, spd, acc, block=self._sdk_block
                    )
                verify_tcp = self._movej_tcp_verify or nwp == 1 or not full_o
                if ok and verify_tcp:
                    tcp_err = self._tcp_position_error_to_goal_m(wx, wy, wz)
                    verify_thr = max(float(tol) * 4.0, 0.015) + _TCP_VERIFY_SLACK_M
                    if tcp_err is not None and tcp_err > verify_thr:
                        self.get_logger().warn(
                            f"MoveJ 步 {i + 1}/{nwp} SDK 返回成功但 TCP 偏差 {tcp_err:.4f} m "
                            f"> {verify_thr:.4f} m（目标 tcp=({wx:.4f},{wy:.4f},{wz:.4f})），"
                            "改 IK+关节"
                        )
                        ok = False
                if ok and full_o:
                    d_orient = self._goal_orientation_delta_rad(qx, qy, qz, qw)
                    o_thr = float(self._ik_orient_tol_rad)
                    if d_orient is not None and float(d_orient) > o_thr:
                        self.get_logger().warn(
                            f"MoveJ 步 {i + 1}/{nwp} SDK 返回成功但姿态偏差 "
                            f"Δ={float(d_orient):.3f} rad > {o_thr:.3f} rad，改 IK+关节"
                        )
                        ok = False
                if ok:
                    q_prev = self._current_joints()
                    self._trace(f"  MoveJ 步 {i + 1}/{nwp} 完成 {self._tcp_pose_str_short()}")
                    continue
                self.get_logger().warn(
                    f"move_to_pose_target 失败 步 {i + 1}/{nwp}: "
                    f"{self._robot.get_last_error()}；本步回退 IK+关节"
                )
                q_tgt = _ik_for_wp(wx, wy, wz, tol, q_prev)
                if q_tgt is None or len(q_tgt) < 7:
                    self.get_logger().warn(
                        f"回退 IK 无解：步 {i + 1}/{nwp} "
                        f"waypoint=({wx:.4f},{wy:.4f},{wz:.4f}) tol={tol:.4f}m"
                    )
                    return False, q_prev
                self._trace(
                    f"  回退关节 步 {i + 1}/{nwp} move_to_joint_target …"
                )
                ok2 = self._robot.move_to_joint_target(
                    self._arm,
                    q_tgt,
                    speed=spd,
                    accel=acc,
                    block=self._sdk_block,
                )
                if not ok2:
                    self.get_logger().warn(
                        f"move_to_joint_target（回退）失败：步 {i + 1}/{nwp} "
                        f"{self._robot.get_last_error()}"
                    )
                    return False, q_prev
                tcp_err = self._tcp_position_error_to_goal_m(wx, wy, wz)
                if tcp_err is not None and tcp_err > float(tol):
                    self.get_logger().warn(
                        f"回退关节 步 {i + 1}/{nwp} 完成但 TCP 偏差 {tcp_err:.4f} m "
                        f"> tol={tol:.4f} m（目标 tcp=({wx:.4f},{wy:.4f},{wz:.4f})）"
                    )
                    return False, q_prev
                if full_o:
                    d_orient = self._goal_orientation_delta_rad(qx, qy, qz, qw)
                    o_thr = float(self._ik_orient_tol_rad)
                    if d_orient is not None and float(d_orient) > o_thr:
                        self.get_logger().warn(
                            f"回退关节 步 {i + 1}/{nwp} 完成但姿态偏差 "
                            f"Δ={float(d_orient):.3f} rad > {o_thr:.3f} rad"
                        )
                        return False, q_prev
                q_prev = list(q_tgt[:7])
                self._trace(
                    f"  回退关节 步 {i + 1}/{nwp} 完成 {self._tcp_pose_str_short()}"
                )
            if (
                self._post_orient_trim_enabled
                and full_o
                and nwp >= 2
                and self._waypoints_same_tcp_xyz(waypoints)
            ):
                tx, ty, tz = waypoints[-1]
                tol_last = (
                    self._ik_pos_tol
                    if final_tol_last
                    else self._ik_waypoint_tol
                )
                q_prev = self._trim_tcp_after_pure_orientation(
                    tx,
                    ty,
                    tz,
                    qx,
                    qy,
                    qz,
                    qw,
                    spd,
                    acc,
                    tol_last,
                    q_prev,
                )
            return True, q_prev

        mode = "joint-IK(锁姿态)" if (pj and full_o) else "joint-IK"
        self._trace(
            f"_execute_one_cartesian_segment {mode}: nwp={nwp} "
            f"spd={spd:.3f} acc={acc:.3f}"
        )
        for i, (wx, wy, wz) in enumerate(waypoints):
            is_last = i == nwp - 1
            tol = self._ik_pos_tol if (is_last and final_tol_last) else self._ik_waypoint_tol
            q_tgt = _ik_for_wp(wx, wy, wz, tol, q_prev)
            if q_tgt is None or len(q_tgt) < 7:
                self.get_logger().warn(
                    f"笛卡尔插值 IK 无解：步 {i + 1}/{nwp} "
                    f"waypoint=({wx:.4f},{wy:.4f},{wz:.4f}) tol={tol:.4f}m"
                )
                return False, q_prev
            self._trace(
                f"  joint 步 {i + 1}/{nwp} → ({wx:.4f},{wy:.4f},{wz:.4f}) tol={tol:.4f}"
            )
            ok = self._robot.move_to_joint_target(
                self._arm,
                q_tgt,
                speed=spd,
                accel=acc,
                block=self._sdk_block,
            )
            self._trace_robot_move_timing()
            if not ok:
                self.get_logger().warn(
                    f"move_to_joint_target 失败：步 {i + 1}/{nwp} "
                    f"{self._robot.get_last_error()}"
                )
                return False, q_prev
            tcp_err = self._tcp_position_error_to_goal_m(wx, wy, wz)
            if tcp_err is not None and tcp_err > float(tol):
                self.get_logger().warn(
                    f"joint 步 {i + 1}/{nwp} 完成但 TCP 偏差 {tcp_err:.4f} m > tol={tol:.4f} m"
                )
                return False, q_prev
            q_prev = list(q_tgt[:7])
            self._trace(f"  joint 步 {i + 1}/{nwp} 完成 {self._tcp_pose_str_short()}")
        return True, q_prev

    def _execute_staged_position_then_orient_path(
        self,
        waypoints: List[Tuple[float, float, float]],
        qx: float,
        qy: float,
        qz: float,
        qw: float,
        *,
        speed_scale: float = 1.0,
    ) -> bool:
        """① 路径前段仅位置 → ② 对准终点姿态 → ③ 直达或插值至终端。"""
        n = len(waypoints)
        if n < 2:
            return False
        split_idx = max(
            1,
            min(n - 1, int(round(n * float(self._staged_position_fraction)))),
        )
        pre = waypoints[:split_idx]
        tx, ty, tz = waypoints[-1]
        spd0, acc0 = self._joint_speed_accel()
        sc = max(0.05, float(speed_scale))
        spd = spd0 * sc
        acc = acc0 * sc
        post_desc = (
            f"③位置 Z→X→Y 关节IK 至终端 ({tx:.4f},{ty:.4f},{tz:.4f})"
            if self._staged_post_direct_to_goal
            else f"③插值至终端 ({tx:.4f},{ty:.4f},{tz:.4f})"
        )
        self.get_logger().info(
            "分阶段笛卡尔："
            f"①仅位置 {len(pre)}/{n} 步 → "
            f"②当前 TCP 一次 IK+关节 对齐终点姿态 → "
            f"{post_desc}"
        )
        ok, _ = self._execute_one_cartesian_segment(
            pre,
            qx,
            qy,
            qz,
            qw,
            spd,
            acc,
            final_tol_last=False,
            force_position_only=True,
        )
        if not ok:
            self.get_logger().warn("分阶段笛卡尔：前段（仅位置）未完成")
            return False
        if not self._align_orientation_in_place(qx, qy, qz, qw, spd, acc):
            self.get_logger().warn("分阶段笛卡尔：姿态对齐（②）未完成")
            return False
        if self._staged_post_direct_to_goal:
            return self._execute_staged_direct_to_terminal(
                float(tx), float(ty), float(tz), qx, qy, qz, qw, spd, acc
            )
        allow_bump = not self._staged_post_disable_y_bump
        post_step_m: Optional[float] = None
        if self._staged_post_interp_step_len > 0:
            post_step_m = float(self._staged_post_interp_step_len)
        post = self._cartesian_waypoints(
            float(tx),
            float(ty),
            float(tz),
            allow_y_bump=allow_bump,
            step_length_m=post_step_m,
        )
        if not post:
            post = [(float(tx), float(ty), float(tz))]
        p0 = self._tcp_xyz_in_base_now()
        if p0 is not None:
            dist_post = float(
                np.linalg.norm(
                    np.array([float(tx), float(ty), float(tz)], dtype=np.float64)
                    - np.array(
                        [float(p0[0]), float(p0[1]), float(p0[2])], dtype=np.float64
                    )
                )
            )
            seg_m = dist_post / float(len(post)) if post else 0.0
            step_desc = (
                f"步长≈{post_step_m:.3f}m"
                if post_step_m is not None
                else f"步数={self._interp_steps}"
            )
            self.get_logger().info(
                f"分阶段③ TCP ({float(p0[0]):.4f},{float(p0[1]):.4f},{float(p0[2]):.4f})"
                f" → 终端 ({tx:.4f},{ty:.4f},{tz:.4f})，"
                f"直线 {dist_post:.3f}m / {len(post)} 路点（均段≈{seg_m:.3f}m，{step_desc}），"
                f"{'关节IK' if self._staged_post_use_joint_ik else 'MoveJ'}"
            )
        else:
            self.get_logger().info(
                f"分阶段③ 至终端 ({tx:.4f},{ty:.4f},{tz:.4f})，"
                f"{len(post)} 路点（锁终点姿态）"
            )
        ok, _ = self._execute_one_cartesian_segment(
            post,
            qx,
            qy,
            qz,
            qw,
            spd,
            acc,
            final_tol_last=True,
            force_position_only=False,
            prefer_joint_ik=self._staged_post_use_joint_ik,
        )
        if not ok:
            self.get_logger().warn("分阶段笛卡尔：后段（③ 至终端）未完成")
        return ok

    def _execute_tail_approach_path(
        self,
        px: float,
        py: float,
        pz: float,
        qx: float,
        qy: float,
        qz: float,
        qw: float,
        *,
        speed_scale: float,
        interp_fixed_steps: Optional[int] = None,
    ) -> bool:
        """终点前：预插值（可选分阶段 Y→app2 或直线 p0→app3）→ 尾迹三点 + 关节预置 → 终点。"""
        floor_z = self._floor_z_for_interp()
        tgt = np.array([float(px), float(py), float(pz)], dtype=np.float64)
        app3 = np.array(
            [
                float(px),
                float(py) - float(self._tail_off_y),
                float(pz) + float(self._tail_off_zu),
            ],
            dtype=np.float64,
        )
        app3[2] = self._apply_floor_z(float(app3[2]), floor_z)
        app2 = np.array(
            [
                float(app3[0]),
                float(app3[1]) + float(self._tail_dy),
                float(app3[2]),
            ],
            dtype=np.float64,
        )
        app2[2] = self._apply_floor_z(float(app2[2]), floor_z)
        app1 = np.array(
            [float(app2[0]), float(app2[1]), float(app2[2]) - float(self._tail_dz)],
            dtype=np.float64,
        )
        app1[2] = self._apply_floor_z(float(app1[2]), floor_z)
        end = np.array(
            [
                float(px),
                float(py),
                self._apply_floor_z(float(pz), floor_z),
            ],
            dtype=np.float64,
        )

        p0 = self._tcp_xyz_now()
        if p0 is None:
            self.get_logger().warn("尾迹接近：无 TCP，退回直线插值")
            wps = self._cartesian_waypoints(
                px, py, pz, interp_fixed_steps=interp_fixed_steps
            )
            spd0, acc0 = self._joint_speed_accel()
            sc = max(0.05, float(speed_scale))
            ok, _ = self._execute_one_cartesian_segment(
                wps,
                qx,
                qy,
                qz,
                qw,
                spd0 * sc,
                acc0 * sc,
                final_tol_last=True,
            )
            return ok

        spd0, acc0 = self._joint_speed_accel()
        sc = max(0.05, float(speed_scale))
        spd = spd0 * sc
        acc = acc0 * sc

        d_app = float(np.linalg.norm(p0 - app3))
        single_seg = (
            not self._cartesian_interp_enabled
            and interp_fixed_steps is None
        )
        if single_seg:
            n_pre = 1
        elif self._interp_step_len > 0 and interp_fixed_steps is None:
            n_pre = max(
                self._tail_pre_min,
                min(
                    self._interp_max_steps,
                    int(math.ceil(d_app / float(self._interp_step_len))),
                ),
            )
        else:
            n_pre = max(self._tail_pre_min, int(self._interp_steps) - 4)
        use_staged = (
            self._tail_staged_pre
            and d_app >= self._tail_early_eps
            and not single_seg
        )
        z_pre = float(self._apply_floor_z(float(p0[2]), floor_z))
        if use_staged:
            pre_early_ref = np.array(
                [float(app2[0]), float(app2[1]), z_pre], dtype=np.float64
            )
        else:
            pre_early_ref = app3
        if d_app < self._tail_early_eps:
            pre_pts = [
                (float(app3[0]), float(app3[1]), float(app3[2]))
            ]
            self.get_logger().info(
                "尾迹接近：已贴近切入点，跳过多段预插值，直接进入尾迹三点+关节预置"
            )
        elif use_staged:
            pre_pts = self._build_tail_staged_pre_waypoints(
                p0, app2, app3, floor_z
            )
            self.get_logger().info(
                "尾迹分阶段预接近：先 Y→app3.y 再 XY→(app2.x,app2.y)，随后尾迹三点 "
                f"(y步={self._tail_staged_y_n}, xy步={self._tail_staged_xy_n})"
            )
        else:
            pre_pts = self._linear_waypoints_p0_to_p1(p0, app3, n_pre, floor_z)

        skipped = False
        for i, wp in enumerate(pre_pts):
            seg = [wp]
            ok, q_prev = self._execute_one_cartesian_segment(
                seg,
                qx,
                qy,
                qz,
                qw,
                spd,
                acc,
                final_tol_last=False,
            )
            if not ok:
                return False
            tcp = self._tcp_xyz_now()
            if (
                tcp is not None
                and not skipped
                and (len(pre_pts) - i - 1) > 0
                and float(np.linalg.norm(tcp - pre_early_ref))
                < self._tail_early_eps
            ):
                self.get_logger().info(
                    "尾迹接近：执行中已提前到达预段参考点，跳过后续预插值点"
                )
                skipped = True
                break

        if not self._move_tail_joint_preset(speed_scale):
            return False

        tail_pts = [
            (float(app2[0]), float(app2[1]), float(app2[2])),
            (float(app1[0]), float(app1[1]), float(app1[2])),
            (float(end[0]), float(end[1]), float(end[2])),
        ]
        ok, _ = self._execute_one_cartesian_segment(
            tail_pts,
            qx,
            qy,
            qz,
            qw,
            spd,
            acc,
            final_tol_last=True,
        )
        return ok

    def _execute_cartesian_path_inner(
        self,
        px: float,
        py: float,
        pz: float,
        qx: float,
        qy: float,
        qz: float,
        qw: float,
        *,
        speed_scale: float = 1.0,
        use_tail_approach: bool = True,
        interp_fixed_steps: Optional[int] = None,
    ) -> bool:
        self._ensure_zero_escape_preset()
        if self._should_use_staged_pos_then_orient(qx, qy, qz, qw):
            wps_staged = self._cartesian_waypoints(
                px, py, pz, interp_fixed_steps=interp_fixed_steps
            )
            if len(wps_staged) >= 2:
                ok_st = self._execute_staged_position_then_orient_path(
                    wps_staged,
                    qx,
                    qy,
                    qz,
                    qw,
                    speed_scale=speed_scale,
                )
                if ok_st:
                    return True
                self.get_logger().warn(
                    "分阶段笛卡尔失败，退回单段直线插值（全程锁终点姿态）"
                )
        use_tail = bool(use_tail_approach and self._tail_approach_enabled)
        if use_tail and self._tail_skip_if_goal_within > 0.0:
            p0chk = self._tcp_xyz_now()
            if p0chk is not None:
                d_goal = float(
                    np.linalg.norm(
                        p0chk
                        - np.array(
                            [float(px), float(py), float(pz)], dtype=np.float64
                        )
                    )
                )
                if d_goal <= self._tail_skip_if_goal_within:
                    use_tail = False
                    self.get_logger().info(
                        "尾迹接近已跳过（‖TCP−目标位置‖="
                        f"{d_goal:.3f}m <= {self._tail_skip_if_goal_within:.3f}m），"
                        "使用直线笛卡尔插值"
                    )
        if use_tail:
            return self._execute_tail_approach_path(
                px,
                py,
                pz,
                qx,
                qy,
                qz,
                qw,
                speed_scale=speed_scale,
                interp_fixed_steps=interp_fixed_steps,
            )
        waypoints = self._cartesian_waypoints(
            px, py, pz, interp_fixed_steps=interp_fixed_steps
        )
        spd0, acc0 = self._joint_speed_accel()
        sc = max(0.05, float(speed_scale))
        spd = spd0 * sc
        acc = acc0 * sc
        ok, _ = self._execute_one_cartesian_segment(
            waypoints,
            qx,
            qy,
            qz,
            qw,
            spd,
            acc,
            final_tol_last=True,
        )
        return ok

    def _execute_direct_ik_move(
        self,
        px: float,
        py: float,
        pz: float,
        qx: float,
        qy: float,
        qz: float,
        qw: float,
        *,
        speed_scale: float = 1.0,
    ) -> bool:
        """插值失败时：单步直达目标（与插值前行为一致）。"""
        self._ensure_zero_escape_preset()
        initial = self._current_joints()
        spd0, acc0 = self._joint_speed_accel()
        sc = max(0.05, float(speed_scale))
        spd = spd0 * sc
        acc = acc0 * sc
        if self._use_linear_move_to_pose and not self._cartesian_primary_prefer_joint_ik():
            if self._use_full_orientation_ik(qx, qy, qz, qw):
                resolved = self._tcp_goal_to_flange_goal_for_move(
                    px, py, pz, qx, qy, qz, qw
                )
                if resolved is not None:
                    pos, eul = resolved
                else:
                    rx, ry, rz = self._euler_xyz_for_linear_move(qx, qy, qz, qw)
                    pos = LbotPosition(float(px), float(py), float(pz))
                    eul = LbotEuler(rx, ry, rz)
            else:
                resolved = self._tcp_to_flange_keep_current_tcp_orient(px, py, pz)
                if resolved is not None:
                    pos, eul = resolved
                else:
                    pose = self._robot.get_cartesian_pose(self._arm)
                    if pose is None:
                        pos = LbotPosition(float(px), float(py), float(pz))
                        eul = LbotEuler(0.0, 0.0, 0.0)
                    else:
                        _p, eu = pose
                        pos = LbotPosition(float(px), float(py), float(pz))
                        eul = LbotEuler(float(eu.x), float(eu.y), float(eu.z))
            skip_mj = self._use_full_orientation_ik(
                qx, qy, qz, qw
            ) and self._should_skip_movej_for_pure_rotation(
                px, py, pz, self._ik_pos_tol, qx, qy, qz, qw
            )
            mj_ok = False
            if not skip_mj:
                self._trace(
                    f"_execute_direct_ik_move 尝试 MoveJ 终点=({px:.4f},{py:.4f},{pz:.4f}) "
                    f"spd={spd:.3f}"
                )
                mj_ok = self._robot.move_to_pose_target(
                    self._arm, pos, eul, spd, acc, block=self._sdk_block
                )
            if mj_ok:
                tcp_err = self._tcp_position_error_to_goal_m(px, py, pz)
                vthr = max(float(self._ik_pos_tol) * 5.0, 0.015) + _TCP_VERIFY_SLACK_M
                d_orient = self._goal_orientation_delta_rad(qx, qy, qz, qw)
                o_bad = (
                    self._use_full_orientation_ik(qx, qy, qz, qw)
                    and d_orient is not None
                    and float(d_orient) > float(self._ik_orient_tol_rad)
                )
                pos_bad = tcp_err is not None and tcp_err > vthr
                if (self._movej_tcp_verify and pos_bad) or o_bad:
                    if pos_bad:
                        self.get_logger().warn(
                            f"直达 MoveJ 名义成功但 TCP 偏差 {tcp_err:.4f} m > {vthr:.4f} m，改关节 IK"
                        )
                    elif o_bad:
                        self.get_logger().warn(
                            f"直达 MoveJ 名义成功但姿态偏差 Δ={float(d_orient):.3f} rad，改关节 IK"
                        )
                else:
                    self._trace(
                        f"_execute_direct_ik_move MoveJ 成功 {self._tcp_pose_str_short()}"
                    )
                    return True
            elif not skip_mj:
                self.get_logger().warn(
                    f"直达 MoveJ 失败: {self._robot.get_last_error()}，改关节 IK"
                )
        q_tgt: Optional[List[float]]
        if self._use_full_orientation_ik(qx, qy, qz, qw):
            q_tgt = self._ik_solve_full_tcp_pose(
                px,
                py,
                pz,
                qx,
                qy,
                qz,
                qw,
                initial,
                pos_tol_m=self._ik_pos_tol,
                orient_tol_rad=self._ik_orient_tol_rad,
            )
        else:
            q_tgt = self._ik_candidates_position_only(
                px, py, pz, initial, pos_tol_m=self._ik_pos_tol
            )
        if q_tgt is None or len(q_tgt) < 7:
            self.get_logger().warn("直达目标 IK 仍无解")
            return False
        self._trace(
            f"_execute_direct_ik_move move_to_joint_target 终点=({px:.4f},{py:.4f},{pz:.4f})"
        )
        ok = self._robot.move_to_joint_target(
            self._arm, q_tgt, speed=spd, accel=acc, block=self._sdk_block
        )
        if not ok:
            self.get_logger().warn(
                f"直达 move_to_joint_target 失败: {self._robot.get_last_error()}"
            )
            return False
        tcp_err = self._tcp_position_error_to_goal_m(px, py, pz)
        if tcp_err is not None and tcp_err > float(self._ik_pos_tol):
            self.get_logger().warn(
                f"直达关节完成但 TCP 偏差 {tcp_err:.4f} m > tol={self._ik_pos_tol:.4f} m"
            )
            return False
        return True

    def _table_workspace_cb(self, msg: TableWorkspace):
        if not bool(msg.valid):
            self._table_valid = False
            self.get_logger().warn("收到桌面工作区 valid=false，已清除本地桌面模型")
            return
        self._table_valid = True
        self._table_surface_z = float(msg.table_surface_z_m)
        self._table_x_min = float(msg.x_min_m)
        self._table_x_max = float(msg.x_max_m)
        self._table_y_min = float(msg.y_min_m)
        self._table_y_max = float(msg.y_max_m)
        lx = self._table_x_max - self._table_x_min
        wy = self._table_y_max - self._table_y_min
        fid = (msg.header.frame_id or "Body_Base_link").strip()
        z_min_path = self._table_surface_z + self._interp_table_clearance_m
        self.get_logger().info(
            f"[桌面工作区] frame={fid} 表面 z={self._table_surface_z:.4f} m, "
            f"长(ΔX)={lx:.4f} m, 宽(ΔY)={wy:.4f} m, "
            f"x∈[{self._table_x_min:.3f},{self._table_x_max:.3f}] "
            f"y∈[{self._table_y_min:.3f},{self._table_y_max:.3f}]；"
            f"插值路径 z≥{z_min_path:.4f} m（物体规避可后续扩展）"
        )

    def _apply_tool_frame(self) -> bool:
        robot = self._robot
        arm = self._arm
        pos = LbotPosition(self._tx, self._ty, self._tz)
        eul = LbotEuler(self._tr, self._tp, self._tw)
        if not robot.set_tool_frame(arm, self._tool_name, pos, eul):
            self.get_logger().error(f"set_tool_frame 失败: {robot.get_last_error()}")
            return False
        if not robot.change_tool_frame(arm, self._tool_name):
            self.get_logger().error(f"change_tool_frame 失败: {robot.get_last_error()}")
            return False
        self.get_logger().info(f"已切换工具坐标系: {self._tool_name}")
        return True

    def _emit_segment_done(self, tag: str) -> None:
        """``tag`` ∈ OK | FAIL | SKIP_safety | SKIP_interval | SKIP_busy"""
        if not self._publish_segment_done:
            return
        self._segment_done_seq += 1
        m = String()
        m.data = f"{self._segment_done_seq}:{tag}"
        self._segment_done_pub.publish(m)

    def _close_o6_if_any(self) -> None:
        h = self._o6_hand
        if h is None:
            return
        try:
            h.close()
        except Exception:
            pass
        self._o6_hand = None

    def _ensure_o6(self) -> bool:
        if self._o6_hand is not None:
            return True
        try:
            lb_src = _ensure_linkerbot_sdk_on_path(_LINKERBOT_SDK_SRC)
            from linkerbot import O6  # type: ignore
        except Exception as e:
            self.get_logger().error(
                f"无法导入 linkerbot O6: {e}（SDK 路径={_LINKERBOT_SDK_SRC}，"
                f"exists={os.path.isdir(_LINKERBOT_SDK_SRC)}；可设 -p linkerbot_sdk_src:=... 或 "
                f"-p xcore_sdk_root:=.../xcoresdk_python-v0.5.1.ar_12）"
            )
            return False
        if self._hand_o6_side not in ("left", "right"):
            self.get_logger().error(f"hand_o6_side 须为 left|right: {self._hand_o6_side!r}")
            return False
        try:
            self._o6_hand = O6(
                side=self._hand_o6_side,
                interface_name=self._hand_can_if,
                interface_type=self._hand_can_if_type,
            )
            self.get_logger().info(
                "O6 手已连接: "
                f"CAN if={self._hand_can_if} type={self._hand_can_if_type} side={self._hand_o6_side}"
            )
            return True
        except Exception as e:
            self.get_logger().error(f"O6 手 CAN 打开失败: {e}")
            self._o6_hand = None
            return False

    @staticmethod
    def _parse_execute_sequence_json(raw: str) -> Dict[str, Any]:
        data = json.loads(raw)
        if not isinstance(data, dict):
            raise ValueError("sequence root must be object")
        schema = str(data.get("schema", "")).strip()
        if schema and schema != "xcore_follow_sequence_v1":
            raise ValueError(f"unsupported schema: {schema!r}")
        quat = data.get("quat")
        if not isinstance(quat, (list, tuple)) or len(quat) != 4:
            raise ValueError("quat must be [qx,qy,qz,qw]")
        wps = data.get("waypoints")
        if not isinstance(wps, list) or not wps:
            raise ValueError("waypoints must be non-empty list")
        for i, wp in enumerate(wps):
            if not isinstance(wp, dict):
                raise ValueError(f"waypoints[{i}] must be object")
            for k in ("x", "y", "z"):
                if k not in wp:
                    raise ValueError(f"waypoints[{i}] missing {k}")
        return data

    def _run_execute_sequence_spec(self, spec: Dict[str, Any]) -> bool:
        """在已持有 ``_busy`` 时调用：连续单段 IK，段间不套用 min_move_interval。"""
        self._ensure_zero_escape_preset()
        seq_tol = self._sequence_joint_converge_tol_for_arm()
        if self._robot is not None:
            if self._sequence_skip_joint_converge:
                self._robot.set_joint_converge_skip_override(True)
            else:
                self._robot.set_joint_converge_tol_override(seq_tol)
        if self._sequence_skip_joint_converge:
            self.get_logger().info(
                f"execute_sequence：跳过 idle 后关节收敛等待（仅 motion_wait）；"
                f"arm={self._arm_type}"
            )
        else:
            self.get_logger().info(
                f"execute_sequence 关节收敛容差={seq_tol:.1f}deg "
                f"(arm={self._arm_type}，默认其它路径={self._sdk_joint_converge_tol_deg:.1f}deg)"
            )
        try:
            return self._run_execute_sequence_spec_inner(spec)
        finally:
            if self._robot is not None:
                self._robot.set_joint_converge_tol_override(None)
                self._robot.set_joint_converge_skip_override(False)

    def _run_execute_sequence_spec_inner(self, spec: Dict[str, Any]) -> bool:
        qx, qy, qz, qw = [float(v) for v in spec["quat"]]
        inter = float(spec.get("inter_sleep_sec", self._sequence_inter_sleep))
        inter = max(0.0, inter)
        wps: List[Dict[str, Any]] = list(spec["waypoints"])
        n = len(wps)
        spd0, acc0 = self._joint_speed_accel()
        for i, wp in enumerate(wps):
            if self._safety_status == "STOP":
                self.get_logger().error("序列中止：safety=STOP")
                return False
            if self._safety_status != "OK":
                self.get_logger().warn(
                    f"序列中止于 {i + 1}/{n}：safety={self._safety_status!r}"
                )
                return False
            label = str(wp.get("label", f"{i + 1}/{n}")).strip() or f"{i + 1}/{n}"
            px = float(wp["x"])
            py = float(wp["y"])
            pz = float(wp["z"])
            px, py, pz = self._clip_goal_for_obstacle(px, py, pz)
            self.get_logger().info(
                f"序列 {label}: pos=({px:.4f},{py:.4f},{pz:.4f}), "
                f"quat=({qx:.4f},{qy:.4f},{qz:.4f},{qw:.4f})"
            )
            ok, _ = self._execute_one_cartesian_segment(
                [(px, py, pz)],
                qx,
                qy,
                qz,
                qw,
                spd0,
                acc0,
                final_tol_last=True,
            )
            if not ok:
                self.get_logger().error(f"序列失败于 {label}")
                return False
            if i + 1 < n and inter > 0.0:
                time.sleep(inter)
        self.get_logger().info(f"序列全部完成：{n} 个航点")
        return True

    def _execute_sequence_cb(self, msg: String) -> None:
        raw = (msg.data or "").strip()
        if not raw:
            self._emit_segment_done("FAIL")
            return
        try:
            spec = self._parse_execute_sequence_json(raw)
        except Exception as e:
            self.get_logger().error(f"execute_sequence JSON 无效: {e}")
            self._emit_segment_done("FAIL")
            return

        with self._lock:
            if self._busy:
                self.get_logger().warn("execute_sequence：跟随 busy，丢弃")
                self._emit_segment_done("SKIP_busy")
                return
            self._busy = True

        def _worker() -> None:
            tag = "FAIL"
            try:
                if self._safety_status != "OK":
                    self.get_logger().warn(
                        f"execute_sequence 放弃：safety={self._safety_status!r}"
                    )
                    tag = "SKIP_safety"
                    return
                ok = bool(self._run_execute_sequence_spec(spec))
                tag = "OK" if ok else "FAIL"
                if ok:
                    self._last_move_t = time.monotonic()
            except Exception as e:
                self.get_logger().error(f"execute_sequence 执行异常: {e}")
                tag = "FAIL"
            finally:
                with self._lock:
                    self._busy = False
                self._emit_segment_done(tag)

        threading.Thread(
            target=_worker, daemon=True, name="follow_execute_sequence"
        ).start()

    def _hand_o6_command_cb(self, msg: String) -> None:
        if not self._hand_o6_enable:
            return
        raw = (msg.data or "").strip()
        if not raw:
            self._emit_segment_done("FAIL")
            return
        parts = [p.strip() for p in raw.split(",") if p.strip() != ""]
        if len(parts) != 6:
            self.get_logger().error(f"hand_o6_deg 需要 6 个 0–100 数值，收到: {raw!r}")
            self._emit_segment_done("FAIL")
            return
        try:
            vals = [float(x) for x in parts]
        except ValueError:
            self._emit_segment_done("FAIL")
            return
        for v in vals:
            if v < 0.0 or v > 100.0:
                self.get_logger().error(f"手关节角度须在 [0,100]: {vals}")
                self._emit_segment_done("FAIL")
                return

        vals_copy = list(vals)

        def _worker() -> None:
            """CAN/O6 在独立线程执行，避免阻塞 rclpy 单线程 executor（否则机械臂回调也卡死）。"""
            with self._o6_cmd_serial:
                if self._safety_status != "OK":
                    self.get_logger().warn(
                        f"O6 放弃：safety={self._safety_status!r}（需 OK 才执行 set_angles）"
                    )
                    self._emit_segment_done("SKIP_safety")
                    return
                # 五步刚结束时 _target_cb 可能尚未把 _busy 置回 False；短暂等待避免误判 SKIP_busy/FAIL。
                tw0 = time.monotonic()
                arm_idle = False
                while time.monotonic() - tw0 < 10.0:
                    with self._lock:
                        if not self._busy:
                            self._busy = True
                            arm_idle = True
                            break
                    time.sleep(0.02)
                if not arm_idle:
                    self.get_logger().error(
                        "O6：10s 内机械臂仍 busy（上条笛卡尔未完成），放弃本次抓握"
                    )
                    self._emit_segment_done("SKIP_busy")
                    return
                ok = False
                try:
                    if not self._ensure_o6():
                        self.get_logger().error(
                            "O6 手未就绪：_ensure_o6=False（检查 CAN 是否被占用、"
                            "hand_can_interface、linkerbot 导入与 hand_o6_side=left|right）"
                        )
                    else:
                        self._o6_hand.angle.set_angles(vals_copy)
                        if self._hand_o6_settle_sec > 0.0:
                            time.sleep(self._hand_o6_settle_sec)
                        self.get_logger().info(f"O6 set_angles(0–100 标度)={vals_copy}")
                        ok = True
                        self._last_move_t = time.monotonic()
                except Exception as e:
                    self.get_logger().error(f"O6 手 set_angles 失败: {e}")
                    ok = False
                finally:
                    with self._lock:
                        self._busy = False
                    self._emit_segment_done("OK" if ok else "FAIL")

        threading.Thread(target=_worker, daemon=True, name="o6_hand_cmd").start()

    def _obstacle_box_cb(self, msg: ObstacleBox) -> None:
        with self._obs_lock:
            if not bool(msg.valid):
                self._obs_valid = False
                self.get_logger().info("避障盒已关闭 (ObstacleBox.valid:=false)")
                return
            self._obs_xmin = float(msg.min_x_m)
            self._obs_xmax = float(msg.max_x_m)
            self._obs_ymin = float(msg.min_y_m)
            self._obs_ymax = float(msg.max_y_m)
            self._obs_zmin = float(msg.min_z_m)
            self._obs_zmax = float(msg.max_z_m)
            self._obs_valid = True
        self.get_logger().info(
            "避障盒启用: "
            f"x∈[{self._obs_xmin:.3f},{self._obs_xmax:.3f}], "
            f"y∈[{self._obs_ymin:.3f},{self._obs_ymax:.3f}], "
            f"z∈[{self._obs_zmin:.3f},{self._obs_zmax:.3f}]"
        )

    def _clip_goal_for_obstacle(self, px: float, py: float, pz: float) -> Tuple[float, float, float]:
        with self._obs_lock:
            if not self._obs_valid:
                return px, py, pz
            xmin, xmax = self._obs_xmin, self._obs_xmax
            ymin, ymax = self._obs_ymin, self._obs_ymax
            zmin, zmax = self._obs_zmin, self._obs_zmax
        margin = 1e-3
        if (
            px < xmin
            or px > xmax
            or py < ymin
            or py > ymax
            or pz < zmin
            or pz > zmax
        ):
            return px, py, pz
        candidates = [
            (xmin - margin, py, pz),
            (xmax + margin, py, pz),
            (px, ymin - margin, pz),
            (px, ymax + margin, pz),
            (px, py, zmin - margin),
            (px, py, zmax + margin),
        ]
        best = (px, py, pz)
        best_d = 1e18
        for cx, cy, cz in candidates:
            d = (cx - px) ** 2 + (cy - py) ** 2 + (cz - pz) ** 2
            if d < best_d:
                best_d = d
                best = (cx, cy, cz)
        self.get_logger().info(
            "目标落入避障盒内，沿最短位移推到盒外: "
            f"({px:.4f},{py:.4f},{pz:.4f}) → ({best[0]:.4f},{best[1]:.4f},{best[2]:.4f})"
        )
        return best

    @staticmethod
    def _parse_move_abs_joints_rad(raw: str) -> Optional[List[float]]:
        parts = [
            p.strip()
            for p in str(raw or "").replace(";", ",").split(",")
            if p.strip()
        ]
        if len(parts) != 7:
            return None
        try:
            return [float(x) for x in parts]
        except ValueError:
            return None

    def _move_abs_joints_cb(self, msg: String) -> None:
        joints = self._parse_move_abs_joints_rad(msg.data)
        if joints is None:
            self.get_logger().error(
                "move_abs_joints 需要 7 个弧度（逗号分隔），收到: "
                f"{(msg.data or '')!r}"
            )
            self._emit_segment_done("FAIL")
            return
        threading.Thread(
            target=self._move_abs_joints_worker,
            args=(joints,),
            daemon=True,
            name="move_abs_joints",
        ).start()

    def _move_abs_joints_worker(self, target_joints: List[float]) -> None:
        if self._safety_status != "OK":
            self.get_logger().warn(
                f"move_abs_joints 跳过: safety={self._safety_status!r}（需 OK）"
            )
            self._emit_segment_done("SKIP_safety")
            return
        with self._lock:
            if self._busy:
                self.get_logger().warn("move_abs_joints 跳过: 跟随忙 (_busy)")
                self._emit_segment_done("SKIP_busy")
                return
            self._busy = True
        ok = False
        self._joint_converge_skip_enter(self._move_abs_joints_skip_joint_converge)
        try:
            q = [float(x) for x in target_joints[:7]]
            spd, acc = self._joint_speed_accel()
            sc = max(0.05, float(self._escape_preset_vel_scale))
            ok = bool(
                self._robot.move_to_joint_target(
                    self._arm,
                    q,
                    speed=spd * sc,
                    accel=acc * sc,
                    block=self._sdk_block,
                )
            )
            self._trace_robot_move_timing()
            if ok:
                self._last_move_t = time.monotonic()
                self.get_logger().info(
                    "move_abs_joints: MoveAbsJ → "
                    + ", ".join(f"J{i + 1}={q[i]:.4f}" for i in range(7))
                )
            else:
                self.get_logger().warn(
                    f"move_abs_joints: move_to_joint_target 失败 "
                    f"{self._robot.get_last_error()}"
                )
        finally:
            self._joint_converge_skip_exit()
            with self._lock:
                self._busy = False
            self._emit_segment_done("OK" if ok else "FAIL")

    def _escape_joint5_cb(self, msg: Float64) -> None:
        threading.Thread(
            target=self._escape_joint5_worker,
            args=(float(msg.data),),
            daemon=True,
            name="escape_joint5",
        ).start()

    def _escape_joint5_worker(self, angle_rad: float) -> None:
        if self._safety_status != "OK":
            self.get_logger().warn(
                f"escape_joint5 跳过: safety={self._safety_status!r}（需 OK）"
            )
            self._emit_segment_done("SKIP_safety")
            return
        with self._lock:
            if self._busy:
                self.get_logger().warn("escape_joint5 跳过: 跟随忙 (_busy)")
                self._emit_segment_done("SKIP_busy")
                return
            self._busy = True
        ok = False
        try:
            js = self._raw_joint_positions()
            if js is None or len(js) < 7:
                self.get_logger().error("escape_joint5: 无有效关节反馈")
            else:
                q = [float(x) for x in js[:7]]
                q[4] = float(angle_rad)
                spd, acc = self._joint_speed_accel()
                sc = max(0.05, float(self._escape_preset_vel_scale))
                ok = bool(
                    self._robot.move_to_joint_target(
                        self._arm,
                        q,
                        speed=spd * sc,
                        accel=acc * sc,
                        block=self._sdk_block,
                    )
                )
                if ok:
                    self._last_move_t = time.monotonic()
                    self.get_logger().info(
                        f"escape_joint5: 关节5(0-based idx 4) → {angle_rad:.4f} rad"
                    )
                else:
                    self.get_logger().warn(
                        f"escape_joint5: move_to_joint_target 失败 "
                        f"{self._robot.get_last_error()}"
                    )
        finally:
            with self._lock:
                self._busy = False
            self._emit_segment_done("OK" if ok else "FAIL")

    def _safety_cb(self, msg: String):
        status = (msg.data or "").strip().upper()
        if status not in ("OK", "HOLD", "STOP"):
            return
        if status != self._safety_status:
            self.get_logger().warn(f"安全状态更新: {self._safety_status} -> {status}")
        self._safety_status = status

    def _target_cb(self, msg: PoseStamped):
        if self._safety_status != "OK":
            if self._safety_status == "STOP":
                self.get_logger().error("安全状态 STOP：拒绝执行目标")
            else:
                nowt = time.monotonic()
                if nowt - self._last_hold_skip_log_t >= self._hold_skip_log_period:
                    self.get_logger().warn(
                        "安全状态 HOLD：暂不执行目标（与 OK 交替多为监控 stale/几何判据或"
                        "目标与安全消息先后到达，见 max_target_stale_sec / 监控日志）"
                    )
                    self._last_hold_skip_log_t = nowt
            self._emit_segment_done("SKIP_safety")
            return

        now = time.monotonic()
        if now - self._last_move_t < self._min_interval:
            rem = self._min_interval - (now - self._last_move_t)
            if now - self._last_min_interval_skip_log_t >= 2.0:
                self.get_logger().warn(
                    "丢弃目标：距上次跟随完成过短 "
                    f"({now - self._last_move_t:.3f}s < min_move_interval_sec={self._min_interval:.3f}s)，"
                    f"约 {rem:.2f}s 后再发；或调低 min_move_interval_sec；"
                    "监控 xcore_monitor_handle_sequence 应在两步间使用 "
                    "post_reach_sleep_before_next_target_sec（默认 1.55）。"
                )
                self._last_min_interval_skip_log_t = now
            self._emit_segment_done("SKIP_interval")
            return
        with self._lock:
            if self._busy:
                nowb = time.monotonic()
                if nowb - self._last_busy_skip_log_t >= 2.0:
                    self.get_logger().warn(
                        "丢弃目标：跟随仍在执行上一条（_busy），本条未入队；"
                        "若持续出现请检查是否多线程 executor 或上一条 SDK 阻塞。"
                    )
                    self._last_busy_skip_log_t = nowb
                self._emit_segment_done("SKIP_busy")
                return
            self._busy = True

        ok_path = False
        self._joint_converge_skip_enter(self._target_pose_skip_joint_converge)
        try:
            px = float(msg.pose.position.x)
            py = float(msg.pose.position.y)
            pz = float(msg.pose.position.z)
            px, py, pz = self._clip_goal_for_obstacle(px, py, pz)
            qx = float(msg.pose.orientation.x)
            qy = float(msg.pose.orientation.y)
            qz = float(msg.pose.orientation.z)
            qw = float(msg.pose.orientation.w)

            self.get_logger().info(
                f"收到跟随目标(基座): "
                f"pos=({px:.4f}, {py:.4f}, {pz:.4f}), "
                f"quat=({qx:.4f},{qy:.4f},{qz:.4f},{qw:.4f})"
            )

            ok_path = self._execute_cartesian_path(px, py, pz, qx, qy, qz, qw)
            if not ok_path and self._interp_fallback_direct:
                self.get_logger().warn(
                    "笛卡尔插值未全程完成，尝试直达终点 IK（interp_ik_fallback_direct）"
                )
                ok_path = self._execute_direct_ik_move(px, py, pz, qx, qy, qz, qw)
            if ok_path:
                spd, _acc = self._joint_speed_accel()
                self.get_logger().info(
                    f"跟随执行完成: 终点=({px:.4f},{py:.4f},{pz:.4f}), "
                    f"interp_steps={self._interp_steps}, position_only={self._position_only}, "
                    f"speed={spd:.2f}"
                )
                self._last_move_t = time.monotonic()
            else:
                self.get_logger().warn(
                    "本次跟随未执行完成（插值与直达 IK 均失败；检查 TCP 是否可达、"
                    "sdk_ik_pos_tol_m、标定与 Body_Base_link 一致性）"
                )
        except Exception as e:
            self.get_logger().error(f"处理目标失败: {e}")
            ok_path = False
        finally:
            self._joint_converge_skip_exit()
            with self._lock:
                self._busy = False
            try:
                self._emit_segment_done("OK" if ok_path else "FAIL")
            except Exception:
                pass

    def _publish_current_tcp_pose(self):
        if self._robot is None:
            return
        try:
            pose = self._robot.get_cartesian_pose(self._arm)
            if pose is None:
                if not getattr(self, "_warned_tcp_cartesian_none", False):
                    self._warned_tcp_cartesian_none = True
                    self.get_logger().warn(
                        "get_cartesian_pose 返回 None，暂未发布 current_tcp_pose；"
                        "监控节点会收不到首帧 TCP（请查控制器/SDK 状态）。"
                    )
                return
            pos, euler = pose
            conv = getattr(self._robot, "flange_pose_to_tcp_base_pose", None)
            if callable(conv):
                tcp_pe = conv(
                    float(pos.x),
                    float(pos.y),
                    float(pos.z),
                    float(euler.x),
                    float(euler.y),
                    float(euler.z),
                )
                if tcp_pe is not None:
                    pos, euler = tcp_pe
            msg = PoseStamped()
            msg.header.stamp = self.get_clock().now().to_msg()
            msg.header.frame_id = "Body_Base_link"
            msg.pose.position.x = float(pos.x)
            msg.pose.position.y = float(pos.y)
            msg.pose.position.z = float(pos.z)
            q = R.from_euler(
                "xyz",
                [float(euler.x), float(euler.y), float(euler.z)],
            ).as_quat()
            msg.pose.orientation.x = float(q[0])
            msg.pose.orientation.y = float(q[1])
            msg.pose.orientation.z = float(q[2])
            msg.pose.orientation.w = float(q[3])
            self._tcp_pose_pub.publish(msg)
        except Exception as e:
            self.get_logger().warn(f"发布当前 TCP 位姿失败: {e}")

    def destroy_node(self):
        self._close_o6_if_any()
        if self._robot is not None:
            try:
                self._robot.disconnect()
            except Exception:
                pass
            self._robot = None
        super().destroy_node()


# 本工位全链默认域（与 realsense_vision_pose_stack.launch.py ros_domain_id 默认一致）
_DEFAULT_ROS_DOMAIN_ID = "42"


def main(args=None):
    os.environ.setdefault("ROS_DOMAIN_ID", _DEFAULT_ROS_DOMAIN_ID)
    rclpy.init(args=args)
    node = None
    try:
        node = ObjectFollowTcpNode()
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        if node is not None:
            node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
