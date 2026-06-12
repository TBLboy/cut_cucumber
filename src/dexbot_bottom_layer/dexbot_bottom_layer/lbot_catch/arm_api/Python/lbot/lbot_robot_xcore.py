"""
xCore SDK backend for LbotRobot compatibility.

This module exposes a subset of the original LbotRobot API and keeps the
same method signatures used by RobotController.
"""

from __future__ import annotations

import importlib
import math
import os
import subprocess
import sys
import threading
import time
from datetime import timedelta
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple

import numpy as np

from .lbot_api import LbotArm, LbotEuler, LbotPosition


def _default_xcore_sdk_root() -> str:
    """
    优先使用仓库内置的 xCore SDK（随 dexbot_bottom_layer 一起 vendored）。

    本文件路径：
      .../dexbot_bottom_layer/dexbot_bottom_layer/lbot_catch/arm_api/Python/lbot/lbot_robot_xcore.py
    需要回到：
      .../dexbot_bottom_layer/dexbot_bottom_layer/
    然后拼上：
      xcoresdk_python-v0.5.1.ar_12
    """
    here = os.path.dirname(os.path.abspath(__file__))
    sdk_dirname = "xcoresdk_python-v0.5.1.ar_12"

    # 1) 从当前文件向上找（适用于源码树里直接运行）
    cur = here
    for _ in range(12):
        cand = os.path.join(cur, sdk_dirname)
        if os.path.isdir(os.path.join(cand, "Release", "linux")):
            return cand
        parent = os.path.dirname(cur)
        if parent == cur:
            break
        cur = parent

    # 2) 兼容 colcon --symlink-install：模块路径可能在 build/ 或 install/，
    #    通过 workspace_root/src/dexbot_bottom_layer/dexbot_bottom_layer 推导 SDK 路径。
    #    例如：.../dexbot_ros2_ws/build/dexbot_bottom_layer/... -> .../dexbot_ros2_ws/src/...
    marker = os.sep + "build" + os.sep
    if marker in here:
        ws_root = here.split(marker, 1)[0]
        for base in (ws_root, os.path.join(ws_root, "dexbot_ros2_ws")):
            cand = os.path.join(
                base,
                "src",
                "dexbot_bottom_layer",
                "dexbot_bottom_layer",
                sdk_dirname,
            )
            if os.path.isdir(os.path.join(cand, "Release", "linux")):
                return cand
    marker = os.sep + "install" + os.sep
    if marker in here:
        ws_root = here.split(marker, 1)[0]
        for base in (ws_root, os.path.join(ws_root, "dexbot_ros2_ws")):
            cand = os.path.join(
                base,
                "src",
                "dexbot_bottom_layer",
                "dexbot_bottom_layer",
                sdk_dirname,
            )
            if os.path.isdir(os.path.join(cand, "Release", "linux")):
                return cand

    try:
        from dexbot_bottom_layer.ws_paths import xcore_sdk_root as _ws_sdk

        cand = _ws_sdk()
        if os.path.isdir(os.path.join(cand, "Release", "linux")):
            return cand
    except Exception:
        pass

    # 3) 保底：仍按“内层包目录”推导一次
    inner_pkg = os.path.abspath(os.path.join(here, "..", "..", "..", "..", ".."))
    return os.path.join(inner_pkg, sdk_dirname)


DEFAULT_XCORE_SDK_ROOT = _default_xcore_sdk_root()
LEGACY_XCORE_SDK_ROOT = DEFAULT_XCORE_SDK_ROOT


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


class XCoreLbotRobot:
    """xCore implementation compatible with the existing LbotRobot usage."""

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
        self._last_joint_ts = 0.0
        self._last_pose_ts = 0.0

        self._state_callbacks = []
        self._error_callbacks = []
        self._event_watchers: Dict[int, Callable[[Dict[str, Any]], None]] = {}

        self._follow_controller = None
        self._follow_active = False
        self._follow_scale = 1.5
        self._follow_last_ts = 0.0
        self._follow_available = True
        self._rt_follow_enabled = self._parse_bool(
            os.environ.get("DEXBOT_XCORE_RT_FOLLOW", "0"), default=False
        )
        self._fallback_follow_last_ts = 0.0
        self._fallback_follow_min_interval_s = 0.04
        self._rt_stream_lock = threading.RLock()
        self._rt_cartesian_active = False
        self._rt_cartesian_mode = "inactive"
        self._rt_cartesian_error = ""
        self._rt_cartesian_use_impedance = False
        self._rt_cartesian_position_only = False
        self._rt_cartesian_timeout_s = 5.0
        self._rt_cartesian_timeout_ms = 5000
        self._rt_cartesian_target: Optional[List[float]] = None
        self._rt_cartesian_last_target_ts = 0.0
        self._rt_cartesian_rt = None

        self._mode_rt = False
        self._state_streaming = False
        self._state_stream_interval_ms = 8
        self._state_pump_stop = threading.Event()
        self._state_pump_thread: Optional[threading.Thread] = None
        self._state_pump_hz = 100.0  # 固定 pump 频率：让 UDP 状态持续“出队”进入缓存

        self._tool_frames: Dict[str, Tuple[LbotPosition, LbotEuler]] = {}
        self._work_frames: Dict[str, Tuple[LbotPosition, LbotEuler]] = {}
        self._current_tool_name = "tool0"
        self._current_work_name = "wobj0"

        self._sdk_root = os.environ.get("DEXBOT_XCORE_SDK_ROOT", DEFAULT_XCORE_SDK_ROOT)
        self._local_ip = os.environ.get("DEXBOT_XCORE_LOCAL_IP", "").strip()
        self._robot_class_pref = os.environ.get("DEXBOT_XCORE_ROBOT_CLASS", "").strip()
        self._calibrate_force_before_rt_path = self._parse_bool(
            os.environ.get("DEXBOT_XCORE_CALIBRATE_FORCE_BEFORE_RT_PATH", "1"),
            default=True,
        )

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
            self._start_state_pump()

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
        self.stop_rt_cartesian_stream()
        self._stop_follow()
        self._stop_state_pump()
        self._stop_state_stream()
        self._clear_all_event_watchers()

        if self._robot is not None:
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
        self._mode_rt = False

    def is_connected(self) -> bool:
        return self._connected

    def supports_lbot_api_state(self) -> bool:
        return False

    def calibrate_force_sensor(self, all_axes: bool = True, sensor_id: int = 0) -> bool:
        """Run xCore force/torque zero calibration while the robot is stationary."""
        if self._robot is None or not self._connected:
            self._set_last_error("机器人未连接")
            return False
        try:
            ec = {}
            self._robot.calibrateForceSensor(bool(all_axes), int(sensor_id), ec)
            self._raise_if_ec(ec, "calibrateForceSensor")
            return True
        except Exception as e:
            self._set_last_error(str(e))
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
        # “全部 UDP”：优先返回后台 pump 更新的缓存，避免 service/GUI 轮询时触发 SDK 阻塞查询。
        with self._state_lock:
            cached = None if self._last_joints is None else list(self._last_joints)
            age = time.time() - float(self._last_joint_ts or 0.0)

        if cached is not None and age <= 1.0:
            return cached

        # 缓存过旧时，做一次轻量刷新（仍优先走状态流）。失败则回退缓存。
        joints = self._query_joint_positions()
        if joints is None:
            return cached
        with self._state_lock:
            self._last_joints = list(joints)
            now = time.time()
            self._last_joint_ts = now
            self._last_state_ts = max(float(self._last_pose_ts or 0.0), now)
        return list(joints)

    def query_joint_positions_for_readout(self) -> Optional[List[float]]:
        """GUI /joint_states 专用：同步 jointPos，绕过 UDP 流缓存。

        示教拖动时 UDP jointPos_m 可能长期不变，但 jointPos() 能反映真机位置。
        """
        if not self._connected or self._robot is None:
            return None
        try:
            ec: dict = {}
            joints = self._robot.jointPos(ec)
            if self._ec_has_error(ec):
                raise RuntimeError(self._format_ec(ec))
            values = [float(v) for v in joints[: self._joint_count]]
            if len(values) != self._joint_count:
                return None
            with self._state_lock:
                self._last_joints = list(values)
                now = time.time()
                self._last_joint_ts = now
                self._last_state_ts = max(float(self._last_pose_ts or 0.0), now)
            return values
        except Exception as e:
            self._set_last_error(str(e))
            return None

    def get_cartesian_pose(self, arm: LbotArm) -> Optional[Tuple[LbotPosition, LbotEuler]]:
        del arm
        if not self._connected:
            return None
        with self._state_lock:
            pose_cached = self._last_pose
            age = time.time() - float(self._last_pose_ts or 0.0)
        if pose_cached is not None and age <= 1.0:
            return pose_cached

        pose = self._query_cartesian_pose()
        if pose is None:
            return pose_cached
        joints = self._query_joint_positions()
        if joints is not None:
            self._update_cache(joints, pose)
        else:
            with self._state_lock:
                self._last_pose = pose
                now = time.time()
                self._last_pose_ts = now
                self._last_state_ts = max(float(self._last_joint_ts or 0.0), now)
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
            self._stop_follow()
            self._prepare_nrt_mode()
            joints = self._normalize_joints(target_joints)
            speed_ratio = self._clamp(self._speed_to_ratio(speed), 0.02, 1.0)
            sdk_speed = self._ratio_to_absj_speed(speed_ratio)

            cmd = self._xcore.MoveAbsJCommand(joints, sdk_speed, 0)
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

            if block and not self._wait_motion_done(timeout=60.0):
                self._set_last_error("等待关节运动完成超时")
                return False

            pose = self._query_cartesian_pose()
            if pose is not None:
                self._update_cache(joints, pose)
            return True
        except Exception as e:
            self._set_last_error(str(e))
            self._notify_error(-1, str(e))
            return False

    def move_joint_sequence_target(
        self,
        arm: LbotArm,
        target_joint_sequence: List[List[float]],
        speed: float = 0.5,
        accel: float = 0.1,
        zone_mm: int = 0,
        block: bool = True,
    ) -> bool:
        del arm, accel
        if not self._connected:
            self._set_last_error("机器人未连接")
            return False

        try:
            if not target_joint_sequence:
                self._set_last_error("关节序列为空")
                return False

            self._stop_follow()
            self._prepare_nrt_mode()

            speed_ratio = self._clamp(self._speed_to_ratio(speed), 0.02, 1.0)
            sdk_speed = self._ratio_to_absj_speed(speed_ratio)
            sdk_zone = int(max(0, zone_mm))

            cmds = []
            for joints_i in target_joint_sequence:
                joints = self._normalize_joints(joints_i)
                cmd = self._xcore.MoveAbsJCommand(joints, sdk_speed, sdk_zone)
                try:
                    cmd.jointSpeed = speed_ratio
                except Exception:
                    pass
                cmds.append(cmd)

            ec = {}
            self._robot.moveReset(ec)
            self._raise_if_ec(ec, "moveReset")

            cmd_id = self._xcore.PyString()
            self._robot.moveAppend(cmds, cmd_id, ec)
            self._raise_if_ec(ec, "moveAppend(MoveAbsJSequence)")

            self._robot.moveStart(ec)
            self._raise_if_ec(ec, "moveStart")

            if block and not self._wait_motion_done(timeout=60.0):
                self._set_last_error("等待关节序列完成超时")
                return False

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
            cmd = self._xcore.MoveJCommand(target, self._cartesian_speed_to_mm(speed), 0)

            ec = {}
            self._robot.moveReset(ec)
            self._raise_if_ec(ec, "moveReset")

            cmd_id = self._xcore.PyString()
            self._robot.moveAppend([cmd], cmd_id, ec)
            self._raise_if_ec(ec, "moveAppend(MoveJ)")

            self._robot.moveStart(ec)
            self._raise_if_ec(ec, "moveStart")

            if block and not self._wait_motion_done(timeout=60.0):
                self._set_last_error("等待 MoveJ 完成超时")
                return False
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
            cmd = self._xcore.MoveLCommand(target, self._cartesian_speed_to_mm(speed), 0)

            ec = {}
            self._robot.moveReset(ec)
            self._raise_if_ec(ec, "moveReset")

            cmd_id = self._xcore.PyString()
            self._robot.moveAppend([cmd], cmd_id, ec)
            self._raise_if_ec(ec, "moveAppend(MoveL)")

            self._robot.moveStart(ec)
            self._raise_if_ec(ec, "moveStart")

            if block and not self._wait_motion_done(timeout=60.0):
                self._set_last_error("等待 MoveL 完成超时")
                return False
            return True
        except Exception as e:
            self._set_last_error(str(e))
            self._notify_error(-1, str(e))
            return False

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
                # 重要：**不要**把命令目标写进 _last_joints。
                # _last_joints 是 UDP 状态缓存（由 _start_state_pump 后台 100Hz 刷新，
                # 代表机器人“真实当前关节”），用于 get_joint_positions() / /joint_states / FK。
                # 如果把命令目标覆盖进来，下游所有"当前位姿"读取都会短暂看到一个未来值，
                # 接着 pump 更新回真实值 → 上层 _last_target_joints 的一致性校验就会
                # 反复打印「外部手动运动 / UDP 疑似过时 / 已重同步」，并导致 GUI record 录到目标值。
                return True
            except Exception as e:
                self._follow_available = False
                self._set_last_error(f"FollowPosition 不可用，降级到 NRT: {e}")

        # 降级路径：短非阻塞 MoveAbsJ
        try:
            self._prepare_nrt_mode()
            now = time.time()
            if now - self._fallback_follow_last_ts < self._fallback_follow_min_interval_s:
                # 同上：命令节流时不写缓存，保持 _last_joints 由 UDP pump 独占。
                return True

            follow_ratio = 0.15 if follow else 0.08
            cmd = self._xcore.MoveAbsJCommand(
                target, self._ratio_to_absj_speed(follow_ratio), 0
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
            # 降级路径同样不把命令目标写进 UDP 缓存。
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
            target = self._xcore.CartesianPosition(target_end)
            ec: Dict[str, Any] = {}
            joints = self._model.calcIk(target, self._toolset, ec)
            if not self._ec_has_error(ec):
                return self._normalize_joints(joints)
            search = getattr(self._model, "calcIk_SearchElbow", None)
            if callable(search):
                ec2: Dict[str, Any] = {}
                joints2 = search(target, self._toolset, 0.05, ec2)
                if not self._ec_has_error(ec2):
                    return self._normalize_joints(joints2)
                self._set_last_error(
                    f"calcIk/SearchElbow 失败: {self._format_ec(ec2) or self._format_ec(ec)}"
                )
                return None
            self._set_last_error(f"calcIk 失败: {self._format_ec(ec)}")
            return None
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

    def stop_motion_pause(self) -> bool:
        """
        暂停当前运动（不断电），语义对齐 GUI/1 `joint_pose_bank.py` 的 emergency-stop：
        - NRT: robot.stop()
        - RT: getRtMotionController().stopMove/stopLoop + stopReceiveRobotState
        对应 xCore move_example 里 pause 分支的 robot.stop()（stop2 类“暂停”体感）。
        """
        if not self._connected or self._robot is None:
            self._set_last_error("机器人未连接")
            return False
        try:
            try:
                self.stop_rt_cartesian_stream()
            except Exception:
                pass
            ec: Dict[str, Any] = {}
            try:
                self._robot.stop(ec)
            except Exception:
                pass
            try:
                rt = self._robot.getRtMotionController()
                ec = {}
                rt.stopMove(ec)
                ec = {}
                rt.stopLoop(ec)
            except Exception:
                pass
            # 关键：不要直接 stopReceiveRobotState() 而不更新内部标志，
            # 否则后续 get_state/get_current_pose 会误以为状态流仍在，导致“状态不更新/MoveL不动”。
            try:
                self._stop_state_stream()
            except Exception:
                pass
            # pause 后恢复到默认状态流频率，保证 joints/pose 持续刷新
            try:
                interval = int(getattr(self, "_state_stream_interval_ms", 8) or 8)
                if interval <= 0:
                    interval = 8
                self._start_state_stream(interval_ms=interval)
            except Exception:
                pass
            return True
        except Exception as e:
            self._set_last_error(str(e))
            return False

    def start_rt_cartesian_stream(
        self,
        timeout_ms: int = 5000,
        use_impedance: bool = False,
        position_only: bool = False,
        stiffness: Optional[Sequence[float]] = None,
        desired_force: Optional[Sequence[float]] = None,
    ) -> bool:
        if not self._connected or self._robot is None:
            self._set_last_error("机器人未连接")
            return False

        timeout_ms = max(50, int(timeout_ms))
        stiffness_vec = self._normalize_rt_vector(
            stiffness,
            default=[800.0, 800.0, 800.0, 80.0, 80.0, 80.0],
        )
        desired_force_vec = self._normalize_rt_vector(
            desired_force,
            default=[0.0, 0.0, 0.0, 0.0, 0.0, 0.0],
        )

        try:
            with self._rt_stream_lock:
                if self._rt_cartesian_active:
                    self._stop_rt_cartesian_stream_locked(
                        restore_nrt=True,
                        status="inactive",
                        message="restarting rt cartesian stream",
                    )

                self._stop_follow()
                self._ensure_power_ready()

                # 先停止任何正在执行的运动并切回 NRT，确保干净状态
                print("[RT_STREAM_BACKEND] step 1: stop + wait idle", flush=True)
                try:
                    ec_stop = {}
                    self._robot.stop(ec_stop)
                except Exception:
                    pass
                self._wait_motion_done(timeout=5.0)

                # 按 SDK 官方示例顺序：先下电 → NRT → 设 tolerance → automatic → RT → 上电
                print("[RT_STREAM_BACKEND] step 2: powerOff", flush=True)
                ec = {}
                try:
                    self._robot.setPowerState(False, ec)
                except Exception as _e:
                    print(f"[RT_STREAM_BACKEND] powerOff ignored: {_e}", flush=True)
                    ec = {}
                print("[RT_STREAM_BACKEND] step 3: NrtCommandMode", flush=True)
                ec = {}
                try:
                    self._robot.setMotionControlMode(
                        self._xcore.MotionControlMode.NrtCommandMode, ec
                    )
                except Exception as _e:
                    print(f"[RT_STREAM_BACKEND] NrtCommandMode ignored: {_e}", flush=True)
                    ec = {}

                print("[RT_STREAM_BACKEND] step 4: setRtNetworkTolerance", flush=True)
                ec = {}
                try:
                    self._robot.setRtNetworkTolerance(20, ec)
                    self._raise_if_ec(ec, "setRtNetworkTolerance")
                except Exception as _e:
                    print(f"[RT_STREAM_BACKEND] tolerance ignored: {_e}", flush=True)
                    ec = {}

                print("[RT_STREAM_BACKEND] step 5: setOperateMode(automatic)", flush=True)
                ec = {}
                self._robot.setOperateMode(self._xcore.OperateMode.automatic, ec)
                self._raise_if_ec(ec, "setOperateMode(automatic)")
                print("[RT_STREAM_BACKEND] step 6: setMotionControlMode(RtCommandMode)", flush=True)
                ec = {}
                self._robot.setMotionControlMode(
                    self._xcore.MotionControlMode.RtCommandMode, ec
                )
                self._raise_if_ec(ec, "setMotionControlMode(RtCommandMode)")
                print("[RT_STREAM_BACKEND] step 7: setPowerState(on)", flush=True)
                ec = {}
                self._robot.setPowerState(True, ec)
                self._raise_if_ec(ec, "setPowerState(on)")
                self._mode_rt = True
                print("[RT_STREAM_BACKEND] step 8: mode_rt = True", flush=True)

                self._stop_state_stream()
                self._start_state_stream(interval_ms=1)

                rt = self._robot.getRtMotionController()
                if rt is None:
                    raise RuntimeError("getRtMotionController() returned None")
                self._rt_cartesian_rt = rt

                identity16 = [
                    1.0,
                    0.0,
                    0.0,
                    0.0,
                    0.0,
                    1.0,
                    0.0,
                    0.0,
                    0.0,
                    0.0,
                    1.0,
                    0.0,
                    0.0,
                    0.0,
                    0.0,
                    1.0,
                ]
                ec = {}
                rt.setFcCoor(identity16, self._xcore.FrameType.world, ec)
                self._raise_if_ec(ec, "setFcCoor(world)")

                self._sync_toolset_from_robot(quiet=True)
                print(
                    "[RT_STREAM_BACKEND] RT cartesian: use flangeInBase 6D → 16-elem "
                    "pose matrix (identity toolset in RT loop) — matches slice example",
                    flush=True,
                )

                mode = self._xcore.RtControllerMode.cartesianPosition
                actual_use_impedance = bool(use_impedance)
                if actual_use_impedance:
                    ec = {}
                    rt.setCartesianImpedance(stiffness_vec, ec)
                    self._raise_if_ec(ec, "setCartesianImpedance")
                    ec = {}
                    rt.setCartesianImpedanceDesiredTorque(desired_force_vec, ec)
                    self._raise_if_ec(ec, "setCartesianImpedanceDesiredTorque")
                    mode = self._xcore.RtControllerMode.cartesianImpedance

                arm_token = getattr(LbotArm, "RIGHT_ARM", 1)
                current_pose = self.get_cartesian_pose(arm_token)
                if current_pose is None:
                    raise RuntimeError("无法获取当前 TCP pose，无法启动 RT 笛卡尔流")
                seed_pose = [
                    float(current_pose[0].x),
                    float(current_pose[0].y),
                    float(current_pose[0].z),
                    float(current_pose[1].x),
                    float(current_pose[1].y),
                    float(current_pose[1].z),
                ]

                # 7 轴机器人必须提供 elbow + confData，否则 SDK 无法解算唯一逆解
                current_joints = self._query_joint_positions()
                fk_template = None
                template_elbow = 0.0
                template_has_elbow = False
                template_conf_data: List[int] = []
                if current_joints is not None and self._model is not None:
                    try:
                        toolset_fk = self._toolset or self._xcore.Toolset()
                        ec_fk = {}
                        fk_template = self._model.calcFk(current_joints, toolset_fk, ec_fk)
                        if fk_template is not None:
                            template_has_elbow = bool(getattr(fk_template, "hasElbow", False))
                            template_elbow = float(getattr(fk_template, "elbow", 0.0))
                            template_conf_data = list(getattr(fk_template, "confData", []) or [])
                            print(
                                f"[RT_STREAM_BACKEND] FK template: hasElbow={template_has_elbow}, "
                                f"elbow={template_elbow:.4f}, confData={template_conf_data}",
                                flush=True,
                            )
                    except Exception as fe:
                        print(f"[RT_STREAM_BACKEND] FK template failed: {fe}", flush=True)

                # 7 轴机器人判定：joint 数 >= 7 或 elbow 非零 → 强制启用 hasElbow
                is_seven_axis = (
                    (current_joints is not None and len(current_joints) >= 7)
                    or abs(template_elbow) > 1e-6
                )
                if is_seven_axis:
                    template_has_elbow = True
                    print(
                        f"[RT_STREAM_BACKEND] 7-axis robot detected "
                        f"(joints={len(current_joints) if current_joints is not None else 'N/A'}, "
                        f"elbow={template_elbow:.4f}) → forcing hasElbow=True",
                        flush=True,
                    )

                # slice_cycle_continuous_anchor_impedance.py 没有调用 setFilterLimit，
                # 这里也保持一致；如需启用滤波再单独验证。
                print("[RT_STREAM_BACKEND] setFilterLimit skipped (match slice example)", flush=True)

                self._rt_cartesian_active = True
                self._rt_cartesian_mode = "running"
                self._rt_cartesian_error = ""
                self._rt_cartesian_use_impedance = actual_use_impedance
                self._rt_cartesian_position_only = bool(position_only)
                self._rt_cartesian_timeout_s = timeout_ms / 1000.0
                self._rt_cartesian_timeout_ms = timeout_ms
                self._rt_cartesian_target = list(seed_pose)
                self._rt_cartesian_last_target_ts = time.time()

                _cb_count = [0]
                _cmd_state = [list(seed_pose)]
                MAX_STEP_XYZ = 0.0005
                MAX_STEP_RPY = 0.005
                TWO_PI = 2.0 * math.pi
                XCORE = self._xcore
                _pose6_to_matrix16_rt = self._pose6_to_matrix16

                def callback():
                    with self._rt_stream_lock:
                        target_pose = list(self._rt_cartesian_target or seed_pose)
                    cur = _cmd_state[0]
                    for i in range(3):
                        err = target_pose[i] - cur[i]
                        if err > MAX_STEP_XYZ:
                            cur[i] += MAX_STEP_XYZ
                        elif err < -MAX_STEP_XYZ:
                            cur[i] -= MAX_STEP_XYZ
                        else:
                            cur[i] = target_pose[i]
                    for i in range(3, 6):
                        err = target_pose[i] - cur[i]
                        while err > math.pi:
                            err -= TWO_PI
                        while err < -math.pi:
                            err += TWO_PI
                        if err > MAX_STEP_RPY:
                            cur[i] += MAX_STEP_RPY
                        elif err < -MAX_STEP_RPY:
                            cur[i] -= MAX_STEP_RPY
                        else:
                            cur[i] = target_pose[i]
                    mat16 = _pose6_to_matrix16_rt(cur)
                    # 与 slice_cycle_continuous_anchor_impedance.py 完全一致：
                    # 仅传 4x4 齐次矩阵；不设置 elbow/confData，让 SDK 沿用当前姿态求逆解。
                    # 强加 elbow/confData 会过度约束 7 轴冗余，控制器执行几帧后会判超差并停机。
                    cmd = XCORE.CartesianPosition(mat16)
                    _cb_count[0] += 1
                    n = _cb_count[0]
                    if n <= 3 or n % 1000 == 0:
                        dist = math.sqrt(sum((target_pose[k]-cur[k])**2 for k in range(3)))
                        print(
                            f"[RT_CALLBACK] #{n} flange={[round(v,4) for v in cur]} "
                            f"target_fl={[round(v,4) for v in target_pose]} xyz_err={dist*1000:.1f}mm",
                            flush=True,
                        )
                    return cmd

                print(f"[RT_STREAM_BACKEND] step 9: setControlLoopCar, seed_pose={seed_pose}", flush=True)
                rt.setControlLoopCar(callback, priority=0, useStateDataInLoop=False)
                try:
                    ec = {}
                    rt.reconnectNetwork(ec)
                    print("[RT_STREAM_BACKEND] step 10: reconnectNetwork done", flush=True)
                except Exception as _e:
                    print(f"[RT_STREAM_BACKEND] reconnectNetwork ignored: {_e}", flush=True)

                try:
                    print(f"[RT_STREAM_BACKEND] step 11: startMove(mode={mode})", flush=True)
                    rt.startMove(mode)
                    print("[RT_STREAM_BACKEND] step 11: startMove OK", flush=True)
                except RuntimeError as err:
                    msg = str(err)
                    print(f"[RT_STREAM_BACKEND] startMove failed: {msg}", flush=True)
                    if actual_use_impedance and "fcstart" in msg.lower():
                        self._rt_cartesian_error = (
                            "startMove(cartesianImpedance) 被 FcStart 拒绝，已回退到 cartesianPosition"
                        )
                        actual_use_impedance = False
                        self._rt_cartesian_use_impedance = False
                        rt.startMove(self._xcore.RtControllerMode.cartesianPosition)
                    else:
                        raise
                print("[RT_STREAM_BACKEND] step 12: startLoop(False)", flush=True)
                rt.startLoop(False)
                # 重置 timeout 计时器：从 RT 流真正开始运行时算起，
                # 避免 startMove/startLoop 耗时导致启动阶段就超时
                self._rt_cartesian_last_target_ts = time.time()
                print("[RT_STREAM_BACKEND] step 13: RT stream started successfully!", flush=True)
                return True
        except Exception as e:
            self._set_last_error(str(e))
            with self._rt_stream_lock:
                self._stop_rt_cartesian_stream_locked(
                    restore_nrt=True,
                    status="error",
                    message=str(e),
                )
            return False

    def update_rt_cartesian_target(self, pose6: Sequence[float]) -> bool:
        if not self._connected:
            self._set_last_error("机器人未连接")
            return False
        if pose6 is None or len(pose6) < 6:
            self._set_last_error("pose6 必须包含 6 个元素")
            return False
        try:
            with self._rt_stream_lock:
                if not self._rt_cartesian_active:
                    raise RuntimeError("RT 笛卡尔流未启动")
                target = [float(v) for v in pose6[:6]]
                if self._rt_cartesian_position_only and self._rt_cartesian_target is not None:
                    target[3:] = self._rt_cartesian_target[3:]
                self._rt_cartesian_target = target
                self._rt_cartesian_last_target_ts = time.time()
                if self._rt_cartesian_mode in ("timeout", "error", "inactive"):
                    self._rt_cartesian_mode = "running"
                    self._rt_cartesian_error = ""
            return True
        except Exception as e:
            self._set_last_error(str(e))
            return False

    def stop_rt_cartesian_stream(
        self,
        *,
        status: str = "inactive",
        message: str = "",
    ) -> bool:
        try:
            with self._rt_stream_lock:
                self._stop_rt_cartesian_stream_locked(
                    restore_nrt=True,
                    status=status,
                    message=message,
                )
            return True
        except Exception as e:
            self._set_last_error(str(e))
            return False

    # ------------------------------------------------------------------
    # RT 单段笛卡尔运动（1:1 复刻 slice_cycle 的 cut 段：预规划 + 1kHz 线性插值）
    #
    # 设计要点（不要改动）：
    #  - 1ms 周期，setControlLoopCar 内只做 i/total_steps 的位姿矩阵线性插值
    #  - anchor 取自 robot.posture(flangeInBase, ec)，不走 get_cartesian_pose 的间接缓存
    #  - duration_s 决定速度；duration_s=0 时由后端按距离/角度自动算
    #  - 段执行完毕后 setMotionControlMode(NRT) 但保留电源，避免下段再次重新上电的滞后
    #  - 完成后同步 _last_target_joints[arm]，消除上层 _process_joint_feedback 的"手动运动"误报
    # ------------------------------------------------------------------
    def move_rt_cartesian_segment(
        self,
        target_pose6: Sequence[float],
        duration_s: float = 0.0,
        *,
        speed_scale: float = 1.0,
        max_linear_velocity: float = 0.0,
        max_angular_velocity: float = 0.0,
        use_impedance: bool = False,
        stiffness: Optional[Sequence[float]] = None,
        timeout_s: Optional[float] = None,
        min_duration_s: float = 1.5,
    ) -> Dict[str, Any]:
        if target_pose6 is None or len(list(target_pose6)) < 6:
            raise ValueError("target_pose6 必须是 [x,y,z,rx,ry,rz]")
        target = [float(v) for v in list(target_pose6)[:6]]

        speed_scale = float(speed_scale) if speed_scale and speed_scale > 0 else 1.0
        max_linear_velocity = float(max_linear_velocity) if max_linear_velocity and max_linear_velocity > 0 else 0.0
        max_angular_velocity = float(max_angular_velocity) if max_angular_velocity and max_angular_velocity > 0 else 0.0

        stiffness_vec = self._normalize_rt_vector(
            stiffness,
            default=[3000.0, 3000.0, 1500.0, 200.0, 200.0, 200.0],
        )

        result: Dict[str, Any] = {
            "ok": False,
            "message": "",
            "executed_steps": 0,
            "elapsed_s": 0.0,
        }

        rt = None
        cb_count = [0]
        plan: Dict[str, Any] = {}
        TWO_PI = 2.0 * math.pi

        try:
            with self._rt_stream_lock:
                if self._rt_cartesian_active:
                    self._stop_rt_cartesian_stream_locked(
                        restore_nrt=True,
                        status="inactive",
                        message="rt segment overrides existing rt stream",
                    )

                self._stop_follow()
                self._ensure_power_ready()

                # 1) 进入 RT 模式（顺序与 slice 脚本一致：automatic → power on → tolerance → RT 模式）
                print("[RT_SEG] step 1: stop + wait idle", flush=True)
                try:
                    ec_stop = {}
                    self._robot.stop(ec_stop)
                except Exception:
                    pass
                self._wait_motion_done(timeout=5.0)

                print("[RT_SEG] step 2: setOperateMode(automatic)", flush=True)
                ec = {}
                self._robot.setOperateMode(self._xcore.OperateMode.automatic, ec)
                self._raise_if_ec(ec, "setOperateMode(automatic)")

                print("[RT_SEG] step 3: setPowerState(on)", flush=True)
                ec = {}
                self._robot.setPowerState(True, ec)
                self._raise_if_ec(ec, "setPowerState(on)")

                print("[RT_SEG] step 4: setRtNetworkTolerance", flush=True)
                ec = {}
                try:
                    self._robot.setRtNetworkTolerance(20, ec)
                    self._raise_if_ec(ec, "setRtNetworkTolerance")
                except Exception as _e:
                    print(f"[RT_SEG] tolerance ignored: {_e}", flush=True)

                print("[RT_SEG] step 5: setMotionControlMode(RtCommandMode)", flush=True)
                ec = {}
                self._robot.setMotionControlMode(
                    self._xcore.MotionControlMode.RtCommandMode, ec
                )
                self._raise_if_ec(ec, "setMotionControlMode(RtCommandMode)")
                self._mode_rt = True

                rt = self._robot.getRtMotionController()
                if rt is None:
                    raise RuntimeError("getRtMotionController() returned None")

                self._rt_reconnect_network(rt, "RT_SEG")

                # 2) 与 slice 脚本一致：setFcCoor(identity, world) + setCartesianImpedance
                identity16 = [
                    1.0, 0.0, 0.0, 0.0,
                    0.0, 1.0, 0.0, 0.0,
                    0.0, 0.0, 1.0, 0.0,
                    0.0, 0.0, 0.0, 1.0,
                ]
                ec = {}
                rt.setFcCoor(identity16, self._xcore.FrameType.world, ec)
                self._raise_if_ec(ec, "setFcCoor(world)")

                ec = {}
                try:
                    rt.setCartesianImpedance(stiffness_vec, ec)
                    self._raise_if_ec(ec, "setCartesianImpedance")
                except Exception as _e:
                    print(f"[RT_SEG] setCartesianImpedance ignored: {_e}", flush=True)
                ec = {}
                try:
                    rt.setCartesianImpedanceDesiredTorque(
                        [0.0, 0.0, 0.0, 0.0, 0.0, 0.0], ec
                    )
                except Exception:
                    pass

                # 3) anchor：用 SDK 原生 posture(flangeInBase)，与 slice 脚本完全一致
                self._sync_toolset_from_robot(quiet=True)
                ec = {}
                anchor_pose6 = self._robot.posture(
                    self._xcore.CoordinateType.flangeInBase, ec
                )
                self._raise_if_ec(ec, "posture(flangeInBase) for RT segment anchor")
                anchor = [float(v) for v in list(anchor_pose6)[:6]]
                anchor_mat = self._pose6_to_matrix16(anchor)
                target_mat = self._pose6_to_matrix16(target)

                # 4) duration 自动估算（按距离 + 姿态差 + speed_scale）
                dx = target_mat[3] - anchor_mat[3]
                dy = target_mat[7] - anchor_mat[7]
                dz = target_mat[11] - anchor_mat[11]
                dist_m = math.sqrt(dx * dx + dy * dy + dz * dz)

                def _wrap_pi(v: float) -> float:
                    while v > math.pi:
                        v -= TWO_PI
                    while v < -math.pi:
                        v += TWO_PI
                    return v

                drx = abs(_wrap_pi(target[3] - anchor[3]))
                dry = abs(_wrap_pi(target[4] - anchor[4]))
                drz = abs(_wrap_pi(target[5] - anchor[5]))
                drot_rad = max(drx, dry, drz)

                duration_s = float(duration_s) if duration_s and duration_s > 0 else 0.0
                if duration_s <= 0.0:
                    # ~0.125 m/s 直线 + ~0.5 rad/s 角速度，min 1.5s
                    auto = max(min_duration_s, dist_m * 8.0 + drot_rad * 2.0)
                    duration_s = auto / max(speed_scale, 0.05)

                # 用户/参数限速：超速则拉长 duration_s
                if max_linear_velocity > 0.0 and dist_m > 1e-6:
                    min_t_lin = dist_m / max_linear_velocity
                    if min_t_lin > duration_s:
                        duration_s = min_t_lin
                if max_angular_velocity > 0.0 and drot_rad > 1e-6:
                    min_t_rot = drot_rad / max_angular_velocity
                    if min_t_rot > duration_s:
                        duration_s = min_t_rot

                duration_s = max(0.05, float(duration_s))
                dt = 0.001
                total_steps = max(1, int(math.ceil(duration_s / dt)))
                wall_timeout = float(timeout_s) if timeout_s and timeout_s > 0 else (duration_s + 5.0)

                plan = {
                    "anchor": anchor,
                    "target": target,
                    "dist_m": dist_m,
                    "drot_rad": drot_rad,
                    "duration_s": duration_s,
                    "total_steps": total_steps,
                    "wall_timeout": wall_timeout,
                }
                print(
                    f"[RT_SEG] plan: dist={dist_m*1000:.1f}mm drot={math.degrees(drot_rad):.1f}deg "
                    f"duration={duration_s:.2f}s steps={total_steps} timeout={wall_timeout:.2f}s",
                    flush=True,
                )

                idx = [0]
                done_flag = [False]
                pose6_to_matrix16 = self._pose6_to_matrix16
                XCORE = self._xcore
                base_rot = list(anchor_mat)
                base_rot[3] = 0.0
                base_rot[7] = 0.0
                base_rot[11] = 0.0
                tx, ty, tz = anchor_mat[3], anchor_mat[7], anchor_mat[11]
                ux, uy, uz = target_mat[3], target_mat[7], target_mat[11]
                # 姿态做 pose6 维度的线性插值（与 slice cut 段一致：旋转矩阵不变只改平移；
                # 姿态线性插值在小角度差下足够稳，用 _pose6_to_matrix16 重新合成保证刚性矩阵）
                ax, ay, az = anchor[3], anchor[4], anchor[5]
                bx, by, bz = target[3], target[4], target[5]
                # 把 b 调到与 a 最近的等价角，避免 pi 跨越
                bx = ax + _wrap_pi(bx - ax)
                by = ay + _wrap_pi(by - ay)
                bz = az + _wrap_pi(bz - az)

                def callback():
                    i = idx[0]
                    idx[0] = i + 1
                    cb_count[0] = idx[0]
                    if i >= total_steps - 1:
                        cmd = XCORE.CartesianPosition(target_mat)
                        cmd.setFinished()
                        done_flag[0] = True
                        return cmd
                    t = (i + 1) / total_steps
                    if t > 1.0:
                        t = 1.0
                    xyz_only_changed = drot_rad < 1e-4
                    if xyz_only_changed:
                        mat = list(base_rot)
                        mat[3] = tx + (ux - tx) * t
                        mat[7] = ty + (uy - ty) * t
                        mat[11] = tz + (uz - tz) * t
                    else:
                        cur6 = [
                            tx + (ux - tx) * t,
                            ty + (uy - ty) * t,
                            tz + (uz - tz) * t,
                            ax + (bx - ax) * t,
                            ay + (by - ay) * t,
                            az + (bz - az) * t,
                        ]
                        mat = pose6_to_matrix16(cur6)
                    cmd = XCORE.CartesianPosition(mat)
                    n = idx[0]
                    if n == 1 or n % 1000 == 0 or n == total_steps:
                        print(
                            f"[RT_SEG_CB] #{n}/{total_steps} t={t:.3f} xyz=[{mat[3]:.4f},{mat[7]:.4f},{mat[11]:.4f}]",
                            flush=True,
                        )
                    return cmd

                rt.setControlLoopCar(callback, priority=0, useStateDataInLoop=False)
                try:
                    rec_ec = {}
                    rt.reconnectNetwork(rec_ec)
                except Exception as _e:
                    print(f"[RT_SEG] reconnectNetwork ignored: {_e}", flush=True)

                time.sleep(0.05)
                mode = self._xcore.RtControllerMode.cartesianPosition
                if use_impedance:
                    mode = self._xcore.RtControllerMode.cartesianImpedance
                try:
                    rt.startMove(mode)
                except RuntimeError as e:
                    msg = str(e)
                    if "FcStart" in msg or "fcstart" in msg.lower():
                        print(
                            "[RT_SEG] startMove(impedance) FcStart 拒绝；回退到 cartesianPosition",
                            flush=True,
                        )
                        rt.startMove(self._xcore.RtControllerMode.cartesianPosition)
                    else:
                        raise
                rt.startLoop(False)
                t_start = time.time()

            # 4) 阻塞等段完成（出锁，避免阻塞 stop_rt_segment 等并发）
            elapsed = 0.0
            while True:
                elapsed = time.time() - t_start
                if done_flag[0] or idx[0] >= total_steps:
                    break
                if elapsed > wall_timeout:
                    raise RuntimeError(
                        f"RT segment timeout after {elapsed:.2f}s "
                        f"(plan duration={duration_s:.2f}s, executed={idx[0]}/{total_steps})"
                    )
                time.sleep(0.01)

            result["ok"] = True
            result["message"] = "ok"
            result["executed_steps"] = int(idx[0])
            result["elapsed_s"] = float(elapsed)
            print(
                f"[RT_SEG] done: executed={idx[0]}/{total_steps} elapsed={elapsed:.2f}s",
                flush=True,
            )
        except Exception as e:
            self._set_last_error(str(e))
            result["ok"] = False
            result["message"] = str(e)
            result["executed_steps"] = int(cb_count[0])
            print(f"[RT_SEG] ERROR: {e}", flush=True)
        finally:
            with self._rt_stream_lock:
                if rt is not None:
                    try:
                        rt.stopMove()
                    except Exception:
                        pass
                    try:
                        rt.stopLoop()
                    except Exception:
                        pass
                # 段执行完成 → 切回 NRT，但保留电源（与 slice 风格一致：powerOff 留给上层显式调用）
                try:
                    ec = {}
                    self._robot.setMotionControlMode(
                        self._xcore.MotionControlMode.NrtCommandMode, ec
                    )
                except Exception as _e:
                    print(f"[RT_SEG] restore NRT ignored: {_e}", flush=True)
                self._mode_rt = False

            # 末尾把当前真实 joint 暴露到 result，方便 controller_node 同步到上层缓存
            try:
                final_joints = self._query_joint_positions()
                if final_joints is not None:
                    result["final_joints_rad"] = list(final_joints)
            except Exception:
                pass

        return result

    @staticmethod
    def _wrap_pi(v: float, two_pi: float) -> float:
        while v > math.pi:
            v -= two_pi
        while v < -math.pi:
            v += two_pi
        return v

    @staticmethod
    def _trapezoid_s_and_T(
        S: float, v_max: float, a_max: float
    ) -> Tuple[float, float, float, float, float]:
        """梯形/三角形速度曲线：沿路径长度 S，最大线速度 v_max，加速度 a_max。

        返回 (T_total, t_acc, t_cruise, s_acc, v_eff)：
        - T_total：总时长
        - t_acc：加速段时长（= 减速段）
        - t_cruise：匀速段时长（三角形时为 0）
        - s_acc：加速段结束时的弧长
        - v_eff：梯形时用 v_max；三角形时为 sqrt(S*a_max)
        """
        if S <= 1e-12:
            return 0.0, 0.0, 0.0, 0.0, 0.0
        v_max = max(float(v_max), 1e-6)
        a_max = max(float(a_max), 1e-6)
        t_acc = v_max / a_max
        s_acc = 0.5 * a_max * t_acc * t_acc
        if 2.0 * s_acc >= S - 1e-12:
            # 三角形：单峰速度
            T = 2.0 * math.sqrt(S / a_max)
            v_peak = a_max * (T / 2.0)
            return T, T / 2.0, 0.0, S / 2.0, v_peak
        s_cruise = S - 2.0 * s_acc
        t_cruise = s_cruise / v_max
        T = 2.0 * t_acc + t_cruise
        return T, t_acc, t_cruise, s_acc, v_max

    @staticmethod
    def _trapezoidal_s_at_t(
        S: float,
        t_acc: float,
        t_cruise: float,
        s_acc: float,
        v_cruise: float,
        a_max: float,
        T: float,
        t: float,
    ) -> float:
        """0<=t<=T 时沿路径已走过的弧长 s(t)；S 为路径总长。"""
        if S <= 1e-12 or T <= 1e-12:
            return 0.0
        t = max(0.0, min(float(t), T))
        if t <= t_acc + 1e-12:
            return 0.5 * a_max * t * t
        if t <= t_acc + t_cruise + 1e-12:
            dt = t - t_acc
            return s_acc + v_cruise * dt
        return S - 0.5 * a_max * (T - t) ** 2

    def _piecewise_rt_path_pose6(
        self,
        anchor6: Sequence[float],
        waypoints6: List[Sequence[float]],
        u: float,
        *,
        rot_weight_m_per_rad: float = 0.12,
    ) -> Tuple[List[float], List[float], float]:
        """折线路径上参数 u∈[0,1] 处的 pose6；返回 (pose6, 每段长度列表, 总长).

        长度度量：各段 ||Δxyz|| + rot_weight * max(|Δrpy|)（欧拉已沿链展开避免跳变）。
        """
        two_pi = 2.0 * math.pi
        chain: List[List[float]] = [list(float(x) for x in anchor6[:6])]
        for w in waypoints6:
            chain.append([float(x) for x in w[:6]])
        for i in range(1, len(chain)):
            for k in range(3, 6):
                chain[i][k] = chain[i - 1][k] + self._wrap_pi(
                    chain[i][k] - chain[i - 1][k], two_pi
                )
        seg_len: List[float] = []
        for i in range(len(chain) - 1):
            a, b = chain[i], chain[i + 1]
            dxyz = math.sqrt(
                sum((b[j] - a[j]) ** 2 for j in range(3))
            )
            drot = max(abs(b[k] - a[k]) for k in range(3, 6))
            seg_len.append(dxyz + rot_weight_m_per_rad * drot)
        total_l = float(sum(seg_len)) if seg_len else 0.0
        if total_l < 1e-9:
            return list(chain[-1]), seg_len, total_l
        u = max(0.0, min(1.0, float(u)))
        s = u * total_l
        acc = 0.0
        for i, L in enumerate(seg_len):
            if s <= acc + L + 1e-12 or i == len(seg_len) - 1:
                local = 0.0 if L < 1e-12 else (s - acc) / L
                local = max(0.0, min(1.0, local))
                a, b = chain[i], chain[i + 1]
                pose = [a[j] + local * (b[j] - a[j]) for j in range(6)]
                return pose, seg_len, total_l
            acc += L
        return list(chain[-1]), seg_len, total_l

    def move_rt_cartesian_path(
        self,
        waypoints_pose6: List[Sequence[float]],
        duration_s: float = 0.0,
        *,
        speed_scale: float = 1.0,
        max_linear_velocity: float = 0.0,
        max_acceleration: float = 0.0,
        max_angular_velocity: float = 0.0,
        use_impedance: bool = False,
        stiffness: Optional[Sequence[float]] = None,
        timeout_s: Optional[float] = None,
        min_duration_s: float = 1.5,
    ) -> Dict[str, Any]:
        """多路点连续 RT 笛卡尔（单会话、折线、中间路点不停）。

        duration_s <= 0：沿路径弧长 **梯形速度**（一次加速 → 匀速 → 一次减速），
        全程只有头尾加减速，中间匀速段，不会在 6、7 处单独加减速。
        duration_s > 0：强制总时长，沿路径 **匀速**（线性 s(t)，兼容旧行为）。
        """
        if not waypoints_pose6:
            raise ValueError("waypoints_pose6 不能为空")
        for w in waypoints_pose6:
            if w is None or len(list(w)) < 6:
                raise ValueError("每个路点必须是长度>=6 的 pose6")

        speed_scale = float(speed_scale) if speed_scale and speed_scale > 0 else 1.0
        max_linear_velocity = (
            float(max_linear_velocity) if max_linear_velocity and max_linear_velocity > 0 else 0.0
        )
        max_angular_velocity = (
            float(max_angular_velocity)
            if max_angular_velocity and max_angular_velocity > 0
            else 0.0
        )
        max_acceleration = (
            float(max_acceleration) if max_acceleration and max_acceleration > 0 else 0.35
        )
        stiffness_vec = self._normalize_rt_vector(
            stiffness,
            default=[3000.0, 3000.0, 1500.0, 200.0, 200.0, 200.0],
        )

        result: Dict[str, Any] = {
            "ok": False,
            "message": "",
            "executed_steps": 0,
            "elapsed_s": 0.0,
        }
        rt = None
        cb_count = [0]
        TWO_PI = 2.0 * math.pi

        try:
            with self._rt_stream_lock:
                if self._rt_cartesian_active:
                    self._stop_rt_cartesian_stream_locked(
                        restore_nrt=True,
                        status="inactive",
                        message="rt path overrides existing rt stream",
                    )
                self._stop_follow()
                self._ensure_power_ready()

                print("[RT_PATH] step 1: stop + wait idle", flush=True)
                try:
                    ec_stop = {}
                    self._robot.stop(ec_stop)
                except Exception:
                    pass
                self._wait_motion_done(timeout=5.0)

                print("[RT_PATH] step 2: setOperateMode(automatic)", flush=True)
                ec = {}
                self._robot.setOperateMode(self._xcore.OperateMode.automatic, ec)
                self._raise_if_ec(ec, "setOperateMode(automatic)")

                print("[RT_PATH] step 3: setPowerState(on)", flush=True)
                ec = {}
                self._robot.setPowerState(True, ec)
                self._raise_if_ec(ec, "setPowerState(on)")

                print("[RT_PATH] step 3.5: setToolset(tool0, wobj0)", flush=True)
                try:
                    toolset = self._try_set_toolset_by_names("tool0", "wobj0", quiet=True)
                    if toolset is not None:
                        self._current_tool_name = "tool0"
                        self._current_work_name = "wobj0"
                        self._toolset = toolset
                        self._tool_frames["tool0"] = self._frame_to_pose(toolset.end)
                        self._work_frames["wobj0"] = self._frame_to_pose(toolset.ref)
                    else:
                        print("[RT_PATH] setToolset(tool0,wobj0) ignored: unavailable", flush=True)
                except Exception as _e:
                    print(f"[RT_PATH] setToolset(tool0,wobj0) ignored: {_e}", flush=True)

                print("[RT_PATH] step 4: setRtNetworkTolerance", flush=True)
                ec = {}
                try:
                    self._robot.setRtNetworkTolerance(20, ec)
                    self._raise_if_ec(ec, "setRtNetworkTolerance")
                except Exception as _e:
                    print(f"[RT_PATH] tolerance ignored: {_e}", flush=True)

                if self._calibrate_force_before_rt_path:
                    print("[RT_PATH] step 4.5: calibrateForceSensor(all axes)", flush=True)
                    ec = {}
                    try:
                        self._robot.calibrateForceSensor(True, 0, ec)
                        self._raise_if_ec(ec, "calibrateForceSensor(all axes)")
                    except Exception as _e:
                        print(f"[RT_PATH] calibrateForceSensor ignored: {_e}", flush=True)

                print("[RT_PATH] step 5: setMotionControlMode(RtCommandMode)", flush=True)
                ec = {}
                self._robot.setMotionControlMode(
                    self._xcore.MotionControlMode.RtCommandMode, ec
                )
                self._raise_if_ec(ec, "setMotionControlMode(RtCommandMode)")
                self._mode_rt = True

                rt = self._robot.getRtMotionController()
                if rt is None:
                    raise RuntimeError("getRtMotionController() returned None")

                self._rt_reconnect_network(rt, "RT_PATH")

                identity16 = [
                    1.0, 0.0, 0.0, 0.0,
                    0.0, 1.0, 0.0, 0.0,
                    0.0, 0.0, 1.0, 0.0,
                    0.0, 0.0, 0.0, 1.0,
                ]
                ec = {}
                rt.setFcCoor(identity16, self._xcore.FrameType.world, ec)
                self._raise_if_ec(ec, "setFcCoor(world)")

                ec = {}
                try:
                    rt.setCartesianImpedance(stiffness_vec, ec)
                    self._raise_if_ec(ec, "setCartesianImpedance")
                except Exception as _e:
                    print(f"[RT_PATH] setCartesianImpedance ignored: {_e}", flush=True)
                ec = {}
                try:
                    rt.setCartesianImpedanceDesiredTorque(
                        [0.0, 0.0, 0.0, 0.0, 0.0, 0.0], ec
                    )
                except Exception:
                    pass

                self._sync_toolset_from_robot(quiet=True)
                ec = {}
                anchor_pose6 = self._robot.posture(
                    self._xcore.CoordinateType.flangeInBase, ec
                )
                self._raise_if_ec(ec, "posture(flangeInBase) for RT path anchor")
                anchor = [float(v) for v in list(anchor_pose6)[:6]]

                wp_list = [[float(v) for v in list(w)[:6]] for w in waypoints_pose6]
                _, seg_lens, path_metric = self._piecewise_rt_path_pose6(
                    anchor, wp_list, 1.0
                )
                # 纯直线总长 + 各段最大转角（与单段 drot_rad 语义一致）
                chain_a: List[List[float]] = [list(anchor)]
                for w in wp_list:
                    chain_a.append([float(x) for x in w])
                for i in range(1, len(chain_a)):
                    for k in range(3, 6):
                        chain_a[i][k] = chain_a[i - 1][k] + self._wrap_pi(
                            chain_a[i][k] - chain_a[i - 1][k], TWO_PI
                        )
                l_xyz = 0.0
                drot_sum = 0.0
                for i in range(len(chain_a) - 1):
                    a, b = chain_a[i], chain_a[i + 1]
                    l_xyz += math.sqrt(
                        sum((b[j] - a[j]) ** 2 for j in range(3))
                    )
                    drot_sum += max(abs(b[k] - a[k]) for k in range(3, 6))

                S_path = float(path_metric)
                v_max = (
                    float(max_linear_velocity)
                    if max_linear_velocity and max_linear_velocity > 0
                    else 0.15
                )
                v_max *= max(speed_scale, 0.05)
                a_max = max_acceleration * max(speed_scale, 0.05)

                duration_override = float(duration_s) if duration_s and duration_s > 0 else 0.0
                dt = 0.001
                use_linear_time = duration_override > 0.0
                T_final = 0.0
                T_trap = 0.0
                t_acc = 0.0
                t_cruise = 0.0
                s_acc = 0.0
                v_mid = 0.0

                if use_linear_time:
                    T_final = max(0.05, duration_override)
                else:
                    T_trap, t_acc, t_cruise, s_acc, v_mid = self._trapezoid_s_and_T(
                        S_path, v_max, a_max
                    )
                    T_final = float(T_trap)
                    if max_angular_velocity > 1e-9 and drot_sum > 1e-9:
                        t_rot = drot_sum / max_angular_velocity
                        if t_rot > T_final:
                            T_final = t_rot

                total_steps = max(1, int(math.ceil(T_final / dt)))
                wall_timeout = (
                    float(timeout_s) if timeout_s and timeout_s > 0 else (T_final + 15.0)
                )

                print(
                    f"[RT_PATH] plan: n_wp={len(wp_list)} S_path={S_path*1000:.1f}mm_eq "
                    f"drot_sum={math.degrees(drot_sum):.1f}deg "
                    f"trapezoid={not use_linear_time} T_final={T_final:.3f}s "
                    f"v_max={v_max:.3f} a_max={a_max:.3f} steps={total_steps} segs={seg_lens}",
                    flush=True,
                )

                pose6_to_matrix16 = self._pose6_to_matrix16
                XCORE = self._xcore
                final_mat = pose6_to_matrix16(wp_list[-1])
                idx = [0]
                done_flag = [False]

                def callback():
                    i = idx[0]
                    idx[0] = i + 1
                    cb_count[0] = idx[0]
                    if i >= total_steps - 1:
                        cmd = XCORE.CartesianPosition(final_mat)
                        cmd.setFinished()
                        done_flag[0] = True
                        return cmd
                    t_wall = (i + 1) * dt
                    if use_linear_time:
                        u_lin = min(1.0, t_wall / max(T_final, 1e-9))
                        s_along = u_lin * S_path
                    elif T_trap < 1e-9 or S_path < 1e-12:
                        # 极短路或梯形退化：按总时长匀速拉满路径
                        u_lin = min(1.0, t_wall / max(T_final, 1e-9))
                        s_along = u_lin * S_path
                    else:
                        tau = t_wall * (T_trap / T_final) if T_final > 1e-9 else t_wall
                        tau = min(tau, T_trap)
                        s_along = self._trapezoidal_s_at_t(
                            S_path,
                            t_acc,
                            t_cruise,
                            s_acc,
                            v_mid,
                            a_max,
                            T_trap,
                            tau,
                        )
                    u_pose = s_along / S_path if S_path > 1e-12 else 1.0
                    u_pose = max(0.0, min(1.0, u_pose))
                    cur6, _, _ = self._piecewise_rt_path_pose6(anchor, wp_list, u_pose)
                    mat = pose6_to_matrix16(cur6)
                    cmd = XCORE.CartesianPosition(mat)
                    n = idx[0]
                    if n == 1 or n % 1000 == 0 or n == total_steps:
                        print(
                            f"[RT_PATH_CB] #{n}/{total_steps} t_wall={t_wall:.3f}s "
                            f"u_pose={u_pose:.3f} xyz=[{mat[3]:.4f},{mat[7]:.4f},{mat[11]:.4f}]",
                            flush=True,
                        )
                    return cmd

                rt.setControlLoopCar(callback, priority=0, useStateDataInLoop=False)
                try:
                    rec_ec = {}
                    rt.reconnectNetwork(rec_ec)
                except Exception as _e:
                    print(f"[RT_PATH] reconnectNetwork ignored: {_e}", flush=True)

                time.sleep(0.05)
                mode = self._xcore.RtControllerMode.cartesianPosition
                if use_impedance:
                    mode = self._xcore.RtControllerMode.cartesianImpedance
                try:
                    rt.startMove(mode)
                except RuntimeError as e:
                    msg = str(e)
                    if "FcStart" in msg or "fcstart" in msg.lower():
                        print(
                            "[RT_PATH] startMove(impedance) FcStart 拒绝；回退到 cartesianPosition",
                            flush=True,
                        )
                        rt.startMove(self._xcore.RtControllerMode.cartesianPosition)
                    else:
                        raise
                rt.startLoop(False)
                t_start = time.time()

            elapsed = 0.0
            while True:
                elapsed = time.time() - t_start
                if done_flag[0] or idx[0] >= total_steps:
                    break
                if elapsed > wall_timeout:
                    raise RuntimeError(
                        f"RT path timeout after {elapsed:.2f}s "
                        f"(T_final={T_final:.2f}s, executed={idx[0]}/{total_steps})"
                    )
                time.sleep(0.01)

            result["ok"] = True
            result["message"] = "ok"
            result["executed_steps"] = int(idx[0])
            result["elapsed_s"] = float(elapsed)
            print(
                f"[RT_PATH] done: executed={idx[0]}/{total_steps} elapsed={elapsed:.2f}s",
                flush=True,
            )
        except Exception as e:
            self._set_last_error(str(e))
            result["ok"] = False
            result["message"] = str(e)
            result["executed_steps"] = int(cb_count[0])
            print(f"[RT_PATH] ERROR: {e}", flush=True)
        finally:
            with self._rt_stream_lock:
                if rt is not None:
                    try:
                        rt.stopMove()
                    except Exception:
                        pass
                    try:
                        rt.stopLoop()
                    except Exception:
                        pass
                try:
                    ec = {}
                    self._robot.setMotionControlMode(
                        self._xcore.MotionControlMode.NrtCommandMode, ec
                    )
                except Exception as _e:
                    print(f"[RT_PATH] restore NRT ignored: {_e}", flush=True)
                self._mode_rt = False
            try:
                final_joints = self._query_joint_positions()
                if final_joints is not None:
                    result["final_joints_rad"] = list(final_joints)
            except Exception:
                pass

        return result

    def get_rt_cartesian_stream_state(self) -> Dict[str, Any]:
        with self._rt_stream_lock:
            now = time.time()
            age_s = 0.0
            if self._rt_cartesian_last_target_ts > 0.0:
                age_s = max(0.0, now - self._rt_cartesian_last_target_ts)
            timed_out = bool(
                self._rt_cartesian_active
                and self._rt_cartesian_timeout_s > 0.0
                and age_s > self._rt_cartesian_timeout_s
            )
            state = self._rt_cartesian_mode
            if timed_out and state == "running":
                state = "timeout"
            return {
                "active": bool(self._rt_cartesian_active),
                "status": str(state),
                "message": str(self._rt_cartesian_error or ""),
                "use_impedance": bool(self._rt_cartesian_use_impedance),
                "position_only": bool(self._rt_cartesian_position_only),
                "timeout_ms": int(self._rt_cartesian_timeout_ms),
                "last_target_age_ms": float(age_s * 1000.0),
                "timed_out": bool(timed_out),
                "target_pose": (
                    list(self._rt_cartesian_target)
                    if self._rt_cartesian_target is not None
                    else None
                ),
            }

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

    def wait_for_motion_completion(self, timeout: float = 30.0) -> bool:
        return self._wait_motion_done(timeout=timeout)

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

    @staticmethod
    def _normalize_rt_vector(
        values: Optional[Sequence[float]],
        *,
        default: Sequence[float],
    ) -> List[float]:
        if values is None:
            return [float(v) for v in default[:6]]
        vals = [float(v) for v in list(values)[:6]]
        if len(vals) < 6:
            vals.extend(float(default[i]) for i in range(len(vals), 6))
        return vals[:6]

    @staticmethod
    def _pose6_to_matrix16(pose6: Sequence[float]) -> List[float]:
        x, y, z, rx, ry, rz = [float(v) for v in pose6[:6]]
        cx, sx = math.cos(rx), math.sin(rx)
        cy, sy = math.cos(ry), math.sin(ry)
        cz, sz = math.cos(rz), math.sin(rz)

        rz_m = [[cz, -sz, 0.0], [sz, cz, 0.0], [0.0, 0.0, 1.0]]
        ry_m = [[cy, 0.0, sy], [0.0, 1.0, 0.0], [-sy, 0.0, cy]]
        rx_m = [[1.0, 0.0, 0.0], [0.0, cx, -sx], [0.0, sx, cx]]

        def mm(a: List[List[float]], b: List[List[float]]) -> List[List[float]]:
            return [
                [
                    a[i][0] * b[0][j] + a[i][1] * b[1][j] + a[i][2] * b[2][j]
                    for j in range(3)
                ]
                for i in range(3)
            ]

        rot = mm(mm(rz_m, ry_m), rx_m)
        return [
            rot[0][0],
            rot[0][1],
            rot[0][2],
            x,
            rot[1][0],
            rot[1][1],
            rot[1][2],
            y,
            rot[2][0],
            rot[2][1],
            rot[2][2],
            z,
            0.0,
            0.0,
            0.0,
            1.0,
        ]

    def _rt_cartesian_command_from_pose(self, pose6: Sequence[float]):
        """兼容旧路径：把 flangeInBase 6D 位姿封装成 RT 可用的 CartesianPosition。

        关键点（对齐 slice_cycle_continuous_anchor_impedance.py）：
        - 使用 4x4 齐次矩阵构造 CartesianPosition（而不是 6D 重载），避免 SDK
          把命令当作角度/向量列表解析。
        - 坐标系即 flangeInBase（配合 setFcCoor(identity, world)），因此不做
          flange→endInRef 的二次转换。
        """
        mat16 = self._pose6_to_matrix16(pose6)
        return self._xcore.CartesianPosition(mat16)

    def _stop_rt_cartesian_stream_locked(
        self,
        *,
        restore_nrt: bool,
        status: str,
        message: str,
    ) -> None:
        rt = self._rt_cartesian_rt
        if rt is not None:
            try:
                ec = {}
                rt.stopMove(ec)
            except Exception:
                pass
            try:
                ec = {}
                rt.stopLoop(ec)
            except Exception:
                pass
        self._rt_cartesian_rt = None
        self._rt_cartesian_active = False
        self._rt_cartesian_mode = str(status or "inactive")
        self._rt_cartesian_error = str(message or "")
        if restore_nrt and self._robot is not None:
            try:
                self._prepare_nrt_mode()
            except Exception:
                pass
            try:
                interval = int(getattr(self, "_state_stream_interval_ms", 8) or 8)
                if interval <= 0:
                    interval = 8
                self._stop_state_stream()
                self._start_state_stream(interval_ms=interval)
            except Exception:
                pass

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

        _add(self._sdk_root)
        _add(DEFAULT_XCORE_SDK_ROOT)
        _add(LEGACY_XCORE_SDK_ROOT)
        # 兼容：有人把 SDK 放在工程根目录旁边（~/Yiping/xcoresdk...）
        _add(os.path.expanduser("~/Yiping/xcoresdk_python-v0.5.1.ar_12"))
        # 兼容：固定工作区默认位置（最常见）
        _add(
            os.path.join(
                os.path.expanduser("~/Yiping/dexbot_ros2_ws"),
                "src",
                "dexbot_bottom_layer",
                "dexbot_bottom_layer",
                "xcoresdk_python-v0.5.1.ar_12",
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

    def _rt_reconnect_network(self, rt, label: str = "RT") -> None:
        """RT 力控/笛卡尔指令前刷新 UDP 通道，避免 setFcCoor 报 network (256)。"""
        try:
            ec: Dict[str, Any] = {}
            rt.reconnectNetwork(ec)
            if self._ec_has_error(ec):
                print(
                    f"[{label}] reconnectNetwork warn: {self._format_ec(ec)}",
                    flush=True,
                )
            else:
                print(f"[{label}] reconnectNetwork OK", flush=True)
        except Exception as exc:
            print(f"[{label}] reconnectNetwork ignored: {exc}", flush=True)
        time.sleep(0.05)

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
        if self._robot is None:
            return False
        t0 = time.time()
        while time.time() - t0 < timeout:
            try:
                ec = {}
                st = self._robot.operationState(ec)
                if self._ec_has_error(ec):
                    self._set_last_error(self._format_ec(ec))
                    return False
                if st in (self._xcore.OperationState.idle, self._xcore.OperationState.unknown):
                    return True
            except Exception as e:
                self._set_last_error(str(e))
                return False
            time.sleep(0.05)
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

    def _start_state_pump(self):
        if self._state_pump_thread is not None and self._state_pump_thread.is_alive():
            return
        self._state_pump_stop.clear()

        def loop():
            # 后台持续 pump UDP 状态 → 更新缓存。不要在这里持有任何运动相关锁。
            dt = 1.0 / max(1.0, float(self._state_pump_hz))
            while not self._state_pump_stop.wait(timeout=dt):
                try:
                    if self._robot is None or self._xcore is None or not self._state_streaming:
                        continue
                    # pump 队列
                    try:
                        self._robot.updateRobotState(timedelta(milliseconds=1))
                    except Exception:
                        continue

                    # joints
                    joint_buffer = self._xcore.PyTypeVectorDouble()
                    self._robot.getStateData(
                        self._xcore.RtSupportedFields.jointPos_m,
                        joint_buffer,
                        int(self._joint_count),
                    )
                    joints = [float(v) for v in joint_buffer.content()[: self._joint_count]]
                    if len(joints) != self._joint_count:
                        continue

                    # tcp pose (xyz) + abc
                    pos_buf = self._xcore.PyTypeVectorDouble()
                    abc_buf = self._xcore.PyTypeVectorDouble()
                    self._robot.getStateData(
                        self._xcore.RtSupportedFields.tcpPose_m,
                        pos_buf,
                        3,
                    )
                    self._robot.getStateData(
                        self._xcore.RtSupportedFields.tcpPoseAbc_m,
                        abc_buf,
                        3,
                    )
                    pos_vals = [float(v) for v in pos_buf.content()[:3]]
                    abc_vals = [float(v) for v in abc_buf.content()[:3]]
                    if len(pos_vals) != 3 or len(abc_vals) != 3:
                        continue
                    pose = (
                        LbotPosition(x=pos_vals[0], y=pos_vals[1], z=pos_vals[2]),
                        LbotEuler(x=abc_vals[0], y=abc_vals[1], z=abc_vals[2]),
                    )

                    self._update_cache(joints, pose)
                except Exception:
                    # pump 线程永不抛出
                    continue

        self._state_pump_thread = threading.Thread(target=loop, daemon=True)
        self._state_pump_thread.start()

    def _stop_state_stream(self):
        if self._robot is None or not self._state_streaming:
            return
        try:
            self._robot.stopReceiveRobotState()
        except Exception:
            pass
        self._state_streaming = False

    def _stop_state_pump(self):
        self._state_pump_stop.set()
        t = self._state_pump_thread
        if t is not None and t.is_alive():
            try:
                t.join(timeout=1.0)
            except Exception:
                pass
        self._state_pump_thread = None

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

    def _flange_to_end_pose_with_base(
        self, flange_pose_6: Sequence[float], base_in_world
    ) -> List[float]:
        """同 _flange_to_end_pose，但使用调用方缓存的 baseFrame（供 RT 1kHz 回调，避免每周期 baseFrame）。"""
        try:
            if self._toolset is None:
                return list(flange_pose_6)
            util = getattr(self._xcore, "utility", None)
            if util is None or not hasattr(util, "FlanInBaseToEndInRef"):
                return list(flange_pose_6)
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
        """基座系 TCP 位姿 → flangeInBase（与 toolset.end 一致）。"""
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
        if not self._connected or self._toolset is None or self._xcore is None:
            return None
        try:
            util = getattr(self._xcore, "utility", None)
            if util is None or not hasattr(util, "postureToTransArray"):
                return None
            fl6 = [float(fx), float(fy), float(fz), float(erx), float(ery), float(erz)]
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
            now = time.time()
            self._last_joint_ts = now
            self._last_pose_ts = now
            self._last_state_ts = now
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
