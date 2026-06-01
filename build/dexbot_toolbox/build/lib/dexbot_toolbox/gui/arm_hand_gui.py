#!/usr/bin/env python3
"""机械臂 + 灵巧手一体化 GUI（Tkinter）。

目标：
- 复用仓库内 linkerbot SDK 控制灵巧手（O6 / L25 / L20lite）
- 通过 ROS2 service（/robot/*）控制机械臂（由 dexbot_bottom_layer/xcore_controller_node 提供）

依赖（系统包）：
- python3-tk（Tkinter）

运行（在工作空间已 source install/setup.bash 后）：
  ros2 run dexbot_toolbox arm_hand_gui

或直接：
  python3 -m dexbot_toolbox.gui.arm_hand_gui

Arm 区「Record 模式」选 eye_on_base 时，「Record -> next id」会把当前 7 轴追加写入
config1/calibration_result_samples.json（与 dexbot_bringup calibration.launch 的
replay_poses_file 格式一致），供手眼自动标定按这些点复现。
"""

from __future__ import annotations

import json
import math
import os
import subprocess
import sys
import threading
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Literal
from scipy.spatial.transform import Rotation as R

try:
    import tkinter as tk
    from tkinter import messagebox, ttk
except Exception as exc:  # pragma: no cover
    raise RuntimeError("Tkinter 不可用：请安装 python3-tk 并在图形环境运行。") from exc


def _find_ws_root(start: Path) -> Path | None:
    """从当前文件向上找工作空间根（包含 src/ 且有 dexbot_bottom_layer 包）。"""
    p = start.resolve()
    for _ in range(10):
        src = p / "src"
        if src.is_dir() and (src / "dexbot_bottom_layer").exists():
            return p
        p = p.parent
    return None


def _ensure_linkerbot_on_syspath(ws_root: Path) -> None:
    """将仓库内 linkerbot-python-sdk/src 加入 sys.path。"""
    sdk_src = (
        ws_root
        / "src"
        / "dexbot_bottom_layer"
        / "dexbot_bottom_layer"
        / "linkerbot-python-sdk"
        / "src"
    )
    if sdk_src.is_dir():
        s = str(sdk_src)
        if s not in sys.path:
            sys.path.insert(0, s)


def _ensure_xcoresdk_on_syspath(ws_root: Path) -> Path:
    """将仓库内 xCoreSDK_python 的 Release 路径加入 sys.path。"""
    root = (
        ws_root
        / "src"
        / "dexbot_bottom_layer"
        / "dexbot_bottom_layer"
        / "xcoresdk_python-v0.5.1.ar_12"
    )
    release = root / "Release"
    linux_dir = release / "linux"
    pyi_dir = linux_dir / "xCoreSDK_python"
    for p in (root, release, linux_dir, pyi_dir):
        if p.is_dir():
            sp = str(p)
            if sp not in sys.path:
                sys.path.insert(0, sp)
    return root


def clamp(v: float, lo: float = 0.0, hi: float = 100.0) -> float:
    return max(lo, min(hi, float(v)))


HandModel = Literal["o6", "l25", "l20lite"]


O6_JOINTS = ("thumb_flex", "thumb_abd", "index", "middle", "ring", "pinky")
L25_JOINTS = (
    "thumb_abd",
    "thumb_yaw",
    "thumb_root1",
    "thumb_tip",
    "index_abd",
    "index_root1",
    "index_tip",
    "middle_abd",
    "middle_root1",
    "middle_tip",
    "ring_abd",
    "ring_root1",
    "ring_tip",
    "pinky_abd",
    "pinky_root1",
    "pinky_tip",
)
L20LITE_JOINTS = (
    "thumb_flex",
    "thumb_abd",
    "index_flex",
    "middle_flex",
    "ring_flex",
    "pinky_flex",
    "index_abd",
    "ring_abd",
    "pinky_abd",
    "thumb_yaw",
)


@dataclass(frozen=True)
class PoseFile:
    path: Path
    angles: list[float]
    saved_at_unix: float | None
    note: str | None

    @classmethod
    def load(cls, path: Path, dof: int) -> "PoseFile":
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        angles = data.get("angles")
        if not isinstance(angles, list) or len(angles) != dof:
            raise ValueError(f"pose 文件缺少 angles[{dof}]")
        ang = [clamp(float(x)) for x in angles]
        ts = data.get("saved_at_unix")
        saved_at = float(ts) if ts is not None else None
        note = data.get("note")
        note_s = str(note) if note is not None else None
        return cls(path=path, angles=ang, saved_at_unix=saved_at, note=note_s)


def _parse_seq(s: str) -> list[str]:
    """Parse '1-3,8,10-12' -> ['1','2','3','8','10','11','12']."""
    s = (s or "").strip()
    if not s:
        return []
    out: list[str] = []
    parts: list[str] = []
    for chunk in s.replace("\n", ",").replace("\t", ",").split(","):
        c = chunk.strip()
        if c:
            parts.append(c)
    for p in parts:
        if "-" in p:
            a, b = p.split("-", 1)
            a = a.strip()
            b = b.strip()
            if not a or not b:
                continue
            try:
                ia = int(a)
                ib = int(b)
            except Exception:
                continue
            step = 1 if ib >= ia else -1
            for i in range(ia, ib + step, step):
                out.append(str(i))
        else:
            out.append(p)
    return out


def _classify_mixed_sequence_token(
    token: str, *, arm_bank: dict[str, dict], pose_files: list[Path]
) -> tuple[str, str | Path]:
    t = str(token or "").strip()
    if not t:
        raise ValueError("empty sequence token")
    if t in arm_bank:
        return "arm", t

    matches = [p for p in pose_files if p.stem == t]
    if len(matches) == 1:
        return "hand", matches[0]
    if len(matches) > 1:
        raise ValueError(f"ambiguous hand pose token: {t}")
    raise ValueError(f"unknown sequence token: {t}")


def _load_arm_bank(path: Path) -> dict[str, dict]:
    if not path.exists():
        return {}
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict):
        raise ValueError("bank file must be a JSON object/dict")
    out: dict[str, dict] = {}
    for k, v in data.items():
        out[str(k)] = v if isinstance(v, dict) else {"joints": v}
    return out


def _append_eye_on_base_replay_file(path: Path, joints_rad: list[float], *, arm_type: str) -> int:
    """追加一组 7 轴关节（弧度）到手眼 replay JSON；返回当前总组数。"""
    path = path.expanduser()
    path.parent.mkdir(parents=True, exist_ok=True)
    jrad = [float(x) for x in joints_rad]
    if len(jrad) != 7:
        raise ValueError(f"需要 7 个关节角，得到 {len(jrad)}")
    poses_rad: list[list[float]] = []
    if path.is_file():
        try:
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
        except Exception:
            data = {}
        if isinstance(data, dict) and isinstance(data.get("poses_joint_rad"), list):
            poses_rad = [list(map(float, row)) for row in data["poses_joint_rad"]]
        elif isinstance(data, list):
            poses_rad = [list(map(float, row)) for row in data]
    poses_rad.append(jrad)
    out = {
        "version": 1,
        "schema": "dexbot_hand_eye_replay_v1",
        "arm_type": arm_type,
        "tcp_pose_coord_mode": "base",
        "poses_joint_rad": poses_rad,
        "poses_joint_deg": [[math.degrees(float(x)) for x in row] for row in poses_rad],
        "n_poses": len(poses_rad),
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    return len(poses_rad)


def _save_arm_bank(path: Path, bank: dict[str, dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)

    def key_fn(item):
        k = item[0]
        try:
            return (0, int(k))
        except Exception:
            return (1, k)

    ordered = {k: bank[k] for k, _ in sorted(bank.items(), key=key_fn)}
    with open(path, "w", encoding="utf-8") as f:
        json.dump(ordered, f, indent=2, ensure_ascii=False)


def _next_arm_id(bank: dict[str, dict]) -> str:
    n = 0
    for k in bank.keys():
        try:
            n = max(n, int(k))
        except Exception:
            continue
    return str(n + 1)


def _pose_msg_to_dict(pose) -> dict:
    return {
        "position": {
            "x": float(pose.position.x),
            "y": float(pose.position.y),
            "z": float(pose.position.z),
        },
        "orientation": {
            "x": float(pose.orientation.x),
            "y": float(pose.orientation.y),
            "z": float(pose.orientation.z),
            "w": float(pose.orientation.w),
        },
    }


def _pose6_to_pose_dict(pose6: list[float]) -> dict:
    """与 PoseStamped 解析一致：xyz + euler(xyz) -> geometry_msgs Pose dict。"""
    quat = R.from_euler(
        "xyz",
        [float(pose6[3]), float(pose6[4]), float(pose6[5])],
    ).as_quat()
    return {
        "position": {
            "x": float(pose6[0]),
            "y": float(pose6[1]),
            "z": float(pose6[2]),
        },
        "orientation": {
            "x": float(quat[0]),
            "y": float(quat[1]),
            "z": float(quat[2]),
            "w": float(quat[3]),
        },
    }


def _pose_dict_to_pose6(pose_dict: dict) -> list[float]:
    position = dict(pose_dict.get("position") or {})
    orientation = dict(pose_dict.get("orientation") or {})
    quat = [
        float(orientation.get("x", 0.0)),
        float(orientation.get("y", 0.0)),
        float(orientation.get("z", 0.0)),
        float(orientation.get("w", 1.0)),
    ]
    euler = R.from_quat(quat).as_euler("xyz")
    return [
        float(position["x"]),
        float(position["y"]),
        float(position["z"]),
        float(euler[0]),
        float(euler[1]),
        float(euler[2]),
    ]


def _make_arm_bank_record(
    joint_positions: list[float], pose_dict: dict, *, saved_at_unix: float | None = None
) -> dict:
    if not isinstance(pose_dict, dict):
        raise ValueError("cartesian_pose 格式异常")
    return {
        "format": "ros_movejoints_pose_v3",
        "saved_at_unix": float(time.time() if saved_at_unix is None else saved_at_unix),
        "joint_positions": [float(x) for x in joint_positions],
        "cartesian_pose_frame": "flangeInBase",
        "cartesian_pose_semantic": "flange_native",
        "cartesian_pose": json.loads(json.dumps(pose_dict)),
    }


def _extract_servo_pose6_from_record(rec: dict) -> list[float]:
    pose_dict = rec.get("cartesian_pose")
    if not isinstance(pose_dict, dict):
        raise ValueError("该 bank 条目缺少 cartesian_pose，请重新 Record")
    rec_format = str(rec.get("format") or "").strip()
    pose_frame = str(rec.get("cartesian_pose_frame") or "").strip()
    pose_semantic = str(rec.get("cartesian_pose_semantic") or "").strip()
    if (
        rec_format != "ros_movejoints_pose_v3"
        or pose_frame != "flangeInBase"
        or pose_semantic != "flange_native"
    ):
        raise ValueError("该 bank 条目不是统一后的 flangeInBase 记录，请重新 Record")
    return _pose_dict_to_pose6(pose_dict)


def _xyz_distance(a_pose6: list[float] | None, b_pose6: list[float] | None) -> float | None:
    if a_pose6 is None or b_pose6 is None:
        return None
    try:
        dx = float(a_pose6[0]) - float(b_pose6[0])
        dy = float(a_pose6[1]) - float(b_pose6[1])
        dz = float(a_pose6[2]) - float(b_pose6[2])
        return math.sqrt(dx * dx + dy * dy + dz * dz)
    except Exception:
        return None


def _orientation_distance_rad(a_pose6: list[float] | None, b_pose6: list[float] | None) -> float | None:
    if a_pose6 is None or b_pose6 is None:
        return None
    try:
        a_rot = R.from_euler("xyz", [float(a_pose6[3]), float(a_pose6[4]), float(a_pose6[5])])
        b_rot = R.from_euler("xyz", [float(b_pose6[3]), float(b_pose6[4]), float(b_pose6[5])])
        return float((a_rot.inv() * b_rot).magnitude())
    except Exception:
        return None


def _compute_servo_progress(
    *,
    current_pose6: list[float] | None,
    start_pose6: list[float] | None,
    target_pose6: list[float],
    elapsed_s: float,
    nominal_duration_s: float,
    distance_fallback_m: float = 0.005,
) -> tuple[float, str]:
    total_dist = _xyz_distance(start_pose6, target_pose6)
    remain_dist = _xyz_distance(current_pose6, target_pose6)
    if (
        total_dist is not None
        and remain_dist is not None
        and total_dist > max(1e-9, float(distance_fallback_m))
    ):
        progress = 1.0 - (remain_dist / total_dist)
        return max(0.0, min(1.0, float(progress))), "distance"

    nominal = max(1e-6, float(nominal_duration_s))
    progress = float(elapsed_s) / nominal
    return max(0.0, min(1.0, progress)), "time"


def _is_servo_target_reached(
    *,
    current_pose6: list[float] | None,
    target_pose6: list[float],
    distance_fallback_m: float,
    orientation_tol_rad: float = 0.12,
) -> bool:
    remain_dist = _xyz_distance(current_pose6, target_pose6)
    if remain_dist is None:
        return False

    translation_tol_m = max(0.003, min(float(distance_fallback_m), 0.01))
    if remain_dist > max(1e-9, float(distance_fallback_m)):
        return remain_dist <= translation_tol_m

    orientation_dist = _orientation_distance_rad(current_pose6, target_pose6)
    if orientation_dist is None:
        return remain_dist <= translation_tol_m
    return remain_dist <= translation_tol_m and orientation_dist <= float(orientation_tol_rad)


class RosServiceBridge:
    """在 Tkinter 中安全调用 ROS2 service。"""

    def __init__(self, *, node_name: str = "arm_hand_gui_client", namespace: str | None = None) -> None:
        import rclpy  # noqa: WPS433
        from rclpy.executors import SingleThreadedExecutor  # noqa: WPS433
        from rclpy.node import Node  # noqa: WPS433
        from geometry_msgs.msg import PoseStamped  # noqa: WPS433
        from sensor_msgs.msg import JointState  # noqa: WPS433

        from dexbot_interfaces_low.srv import (  # noqa: WPS433
            ClearErrors,
            EmergencyStop,
            EnableArm,
            GetRobotState,
            MoveCartesian,
            MoveJoints,
            SetCollisionDetection,
            StartCartesianJog,
            StopCartesianJog,
            StartRtFollow,
            StopRtFollow,
            OptimizeJointComfort,
            StopMotion,
            StartRtCartesianStream,
            StopRtCartesianStream,
            MoveRtCartesianSegment,
            MoveRtCartesianPath,
        )
        from dexbot_interfaces_low.msg import RtCartesianStreamStatus  # noqa: WPS433

        self.rclpy = rclpy
        self.PoseStamped = PoseStamped
        self.GetRobotState = GetRobotState
        self.MoveCartesian = MoveCartesian
        self.MoveJoints = MoveJoints
        self.EnableArm = EnableArm
        self.EmergencyStop = EmergencyStop
        self.ClearErrors = ClearErrors
        self.SetCollisionDetection = SetCollisionDetection
        self.StartCartesianJog = StartCartesianJog
        self.StopCartesianJog = StopCartesianJog
        self.StartRtFollow = StartRtFollow
        self.StopRtFollow = StopRtFollow
        self.StartRtCartesianStream = StartRtCartesianStream
        self.StopRtCartesianStream = StopRtCartesianStream
        self.MoveRtCartesianSegment = MoveRtCartesianSegment
        self.MoveRtCartesianPath = MoveRtCartesianPath
        self.RtCartesianStreamStatus = RtCartesianStreamStatus
        self.OptimizeJointComfort = OptimizeJointComfort
        self.StopMotion = StopMotion

        if not rclpy.ok():
            rclpy.init(args=None)

        self._namespace = namespace
        self.node = Node(str(node_name).strip() or "arm_hand_gui_client")
        self.exec = SingleThreadedExecutor()
        self.exec.add_node(self.node)
        self._stop = threading.Event()
        self._spin_thread = threading.Thread(target=self._spin_loop, daemon=True)
        self._spin_thread.start()

        def _prefixed(name: str) -> str:
            if namespace:
                return f"/{namespace}{name}"
            return name

        # clients
        self.cli_state = self.node.create_client(GetRobotState, _prefixed("/robot/get_state"))
        self.cli_movej = self.node.create_client(MoveJoints, _prefixed("/robot/move_joints"))
        self.cli_movec = self.node.create_client(MoveCartesian, _prefixed("/robot/move_cartesian"))
        self.cli_enable = self.node.create_client(EnableArm, _prefixed("/robot/enable_arm"))
        self.cli_estop = self.node.create_client(EmergencyStop, _prefixed("/robot/emergency_stop"))
        self.cli_stop_motion = self.node.create_client(StopMotion, _prefixed("/robot/stop_motion"))
        self.cli_clear = self.node.create_client(ClearErrors, _prefixed("/robot/clear_errors"))
        self.cli_collision = self.node.create_client(
            SetCollisionDetection, _prefixed("/robot/set_collision_detection")
        )
        self.cli_cart_start = self.node.create_client(
            StartCartesianJog, _prefixed("/robot/start_cartesian_jog")
        )
        self.cli_cart_stop = self.node.create_client(
            StopCartesianJog, _prefixed("/robot/stop_cartesian_jog")
        )
        self.cli_rt_start = self.node.create_client(
            StartRtFollow, _prefixed("/robot/start_rt_follow")
        )
        self.cli_rt_stop = self.node.create_client(
            StopRtFollow, _prefixed("/robot/stop_rt_follow")
        )
        self.cli_servo_start = self.node.create_client(
            StartRtCartesianStream, _prefixed("/robot/start_rt_cartesian_stream")
        )
        self.cli_servo_stop = self.node.create_client(
            StopRtCartesianStream, _prefixed("/robot/stop_rt_cartesian_stream")
        )
        self.cli_rt_segment = self.node.create_client(
            MoveRtCartesianSegment, _prefixed("/robot/move_rt_cartesian_segment")
        )
        self.cli_rt_path = self.node.create_client(
            MoveRtCartesianPath, _prefixed("/robot/move_rt_cartesian_path")
        )
        self.cli_comfort = self.node.create_client(
            OptimizeJointComfort, _prefixed("/robot/optimize_joint_comfort")
        )
        self.pub_servo_target = self.node.create_publisher(
            PoseStamped, _prefixed("/robot/rt_cartesian_stream/target_pose"), 10
        )

        # /joint_states subscriber (preferred for realtime joints display + Record)
        self._latest_joint_deg = None
        self._latest_joint_rad = None
        self._latest_joint_ts = 0.0
        self._joint_msg_cnt = 0
        self._latest_rt_status = None
        self._latest_rt_status_ts = 0.0
        self._latest_cart_pose6 = None
        self._latest_cart_pose6_ts = 0.0

        def _on_cartesian_pose(msg: PoseStamped) -> None:
            try:
                q = [float(msg.pose.orientation.x), float(msg.pose.orientation.y),
                     float(msg.pose.orientation.z), float(msg.pose.orientation.w)]
                euler = R.from_quat(q).as_euler("xyz")
                self._latest_cart_pose6 = [
                    float(msg.pose.position.x), float(msg.pose.position.y),
                    float(msg.pose.position.z),
                    float(euler[0]), float(euler[1]), float(euler[2]),
                ]
                self._latest_cart_pose6_ts = time.time()
            except Exception:
                return

        self._cart_pose_sub = self.node.create_subscription(
            PoseStamped, _prefixed("/robot/cartesian_pose"), _on_cartesian_pose, 10
        )

        def _on_joint_state(msg: JointState) -> None:
            try:
                pos = list(getattr(msg, "position", []) or [])
                if len(pos) != 7:
                    return
                self._latest_joint_rad = [float(x) for x in pos]
                deg = [float(x) * 180.0 / 3.1415926535 for x in pos]
                self._latest_joint_deg = deg
                self._latest_joint_ts = time.time()
                self._joint_msg_cnt += 1
            except Exception:
                return

        self._joint_sub = self.node.create_subscription(JointState, _prefixed("/joint_states"), _on_joint_state, 10)

        def _on_rt_status(msg: RtCartesianStreamStatus) -> None:
            try:
                self._latest_rt_status = msg
                self._latest_rt_status_ts = time.time()
            except Exception:
                return

        self._rt_status_sub = self.node.create_subscription(
            RtCartesianStreamStatus,
            "/robot/rt_cartesian_stream/status",
            _on_rt_status,
            10,
        )

    def get_latest_joint_deg(self, max_age_s: float = 1.0):
        """返回最新 joints(deg)，超时返回 None。"""
        if self._latest_joint_deg is None:
            return None
        if (time.time() - float(self._latest_joint_ts)) > float(max_age_s):
            return None
        return list(self._latest_joint_deg)

    def get_latest_joint_rad(self, max_age_s: float = 1.0):
        """JointState.position（rad），与 /joint_states 一致；超时返回 None。"""
        if self._latest_joint_rad is None:
            return None
        if (time.time() - float(self._latest_joint_ts)) > float(max_age_s):
            return None
        return list(self._latest_joint_rad)

    def get_joint_topic_diag(self) -> tuple[int, float]:
        """返回 (msg_cnt, last_ts)。"""
        return int(self._joint_msg_cnt), float(self._latest_joint_ts)

    def get_latest_cart_pose6(self, max_age_s: float = 0.5):
        if self._latest_cart_pose6 is None:
            return None
        if (time.time() - float(self._latest_cart_pose6_ts)) > float(max_age_s):
            return None
        return list(self._latest_cart_pose6)

    def get_latest_rt_status(self, max_age_s: float = 1.0):
        if self._latest_rt_status is None:
            return None
        if (time.time() - float(self._latest_rt_status_ts)) > float(max_age_s):
            return None
        return self._latest_rt_status

    def _spin_loop(self) -> None:
        while not self._stop.is_set():
            try:
                self.exec.spin_once(timeout_sec=0.1)
            except Exception:
                time.sleep(0.05)

    def shutdown(self) -> None:
        self._stop.set()
        try:
            self.exec.shutdown()
        except Exception:
            pass
        try:
            self.node.destroy_node()
        except Exception:
            pass
        try:
            if self.rclpy.ok():
                self.rclpy.shutdown()
        except Exception:
            pass

    def wait_services(self, timeout_s: float = 3.0) -> bool:
        """等待全部 /robot/* 客户端（仅用于初始化自检；单次动作请用 wait_clients）。"""
        t0 = time.time()
        ok = True
        for cli in (
            self.cli_state,
            self.cli_movej,
            self.cli_movec,
            self.cli_enable,
            self.cli_estop,
            self.cli_stop_motion,
            self.cli_clear,
            self.cli_collision,
            self.cli_cart_start,
            self.cli_cart_stop,
            self.cli_rt_start,
            self.cli_rt_stop,
            self.cli_servo_start,
            self.cli_servo_stop,
            self.cli_rt_segment,
            self.cli_rt_path,
            self.cli_comfort,
        ):
            remain = max(0.0, timeout_s - (time.time() - t0))
            if remain <= 0:
                return False
            if not cli.wait_for_service(timeout_sec=remain):
                ok = False
        return ok

    def wait_clients(self, clients: list, timeout_s: float = 5.0) -> bool:
        """只等待本次调用需要的 service，避免 12 个 service 在 2s 内排队超时。"""
        t0 = time.time()
        for cli in clients:
            remain = max(0.0, timeout_s - (time.time() - t0))
            if remain <= 0:
                return False
            if not cli.wait_for_service(timeout_sec=min(remain, max(0.5, timeout_s))):
                return False
        return True

    def call(self, client, req, timeout_s: float) -> object:
        fut = client.call_async(req)
        t0 = time.time()
        while time.time() - t0 < timeout_s:
            if fut.done():
                return fut.result()
            time.sleep(0.01)
        raise TimeoutError(f"service call timeout after {timeout_s:.1f}s")


class ArmHandGUI:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.ws_root = _find_ws_root(Path(__file__))
        if self.ws_root is None:
            raise RuntimeError(
                "无法定位工作空间根目录。请从源码工作区运行，或设置 DEXBOT_WS_ROOT。"
            )
        _ensure_linkerbot_on_syspath(self.ws_root)

        from linkerbot import L25, O6  # noqa: WPS433
        from linkerbot.exceptions import CANError, TimeoutError  # noqa: WPS433
        from linkerbot.hand.o6.events import SensorSource as O6SensorSource  # noqa: WPS433
        from linkerbot.hand.l25.events import SensorSource as L25SensorSource  # noqa: WPS433

        self.O6 = O6
        self.L25 = L25
        self.L20lite = None
        self.CANError = CANError
        self.TimeoutError = TimeoutError
        self._O6SensorSource = O6SensorSource
        self._L25SensorSource = L25SensorSource
        self._L20liteSensorSource = None

        self.root.title("Arm + Hand GUI")
        # 真正的标题在 arm_bank_file_var 初始化后由 _update_window_title() 改写。
        self.hand = None
        self._connected_side: str | None = None
        self.ros: RosServiceBridge | None = None
        # 串行化机械臂运动，避免并发 MoveJ 与 executor 竞态
        self._arm_motion_lock = threading.Lock()

        # Hand connection (默认 O6：6-DoF)
        # 可通过环境变量覆盖默认值，便于多实例（左右臂）并行启动：
        #   DEXBOT_HAND_IFACE=can0/can1
        #   DEXBOT_HAND_SIDE=left/right
        self.hand_model_var = tk.StringVar(value="o6")
        self.iface_var = tk.StringVar(value=os.environ.get("DEXBOT_HAND_IFACE", "can0"))
        self.side_var = tk.StringVar(value=os.environ.get("DEXBOT_HAND_SIDE", "right"))
        self.status_var = tk.StringVar(value="disconnected")
        self.timeout_ms_var = tk.DoubleVar(value=1500.0)
        self.settle_ms_var = tk.DoubleVar(value=120.0)
        # 灵巧手 SDK：关节扭矩/力矩限幅为 0~100（无量纲百分比）；Apply / 序列里下发角度前先可选下发
        self.hand_torque_limit_var = tk.DoubleVar(value=5.0)
        self.hand_send_torque_before_apply_var = tk.BooleanVar(value=True)

        # Pose / sliders
        self.note_var = tk.StringVar(value="")
        self.nudge_step_var = tk.DoubleVar(value=1.0)
        self.slider_vars: dict[str, tk.DoubleVar] = {}
        self.pose_list: tk.Listbox | None = None

        # Arm settings
        # SDK drag (direct xCoreSDK, same as drag_example.py)
        # 默认 IP 遵循单一真相源：优先读环境变量 DEXBOT_ROBOT_IP，fallback 192.168.2.84。
        # 集中修改见 config/robot_defaults.env。
        self.arm_robot_ip_var = tk.StringVar(
            value=os.environ.get("DEXBOT_ROBOT_IP", "192.168.2.84")
        )
        self.arm_local_ip_var = tk.StringVar(value="192.168.2.100")
        self.arm_robot_class_var = tk.StringVar(value="xMateErProRobot")
        self.arm_drag_path_name_var = tk.StringVar(value="record1")

        # 记录"由 side 自动算出的默认 bank 路径"。
        # 当用户在 UI 里切 side 时，只有当 arm_bank_file_var 仍等于这个默认值
        # 才会跟着同步覆盖；如果用户手动改过路径，则保留用户选择。
        self._last_default_bank_path = str(self._default_bank_path())
        self.arm_bank_file_var = tk.StringVar(value=self._last_default_bank_path)
        # side 变化时同步刷新 bank 路径、hand pose 列表、窗口标题。
        self.side_var.trace_add("write", lambda *_: self._on_side_change())
        self.arm_record_mode_var = tk.StringVar(value="arm_bank")
        self.eye_on_base_file_var = tk.StringVar(
            value=str(self.ws_root / "src" / "config1" / "calibration_result_samples.json")
        )
        self.arm_status_var = tk.StringVar(value="arm: idle")
        self.arm_selected_id_var = tk.StringVar(value="1")
        self.arm_speed_var = tk.DoubleVar(value=100.0)
        self.arm_zone_var = tk.DoubleVar(value=10.0)
        self.arm_seq_var = tk.StringVar(value="1-3")
        self.arm_follow_scale_var = tk.DoubleVar(value=1.0)
        self.arm_follow_dt_ms_var = tk.DoubleVar(value=10.0)
        self.arm_rtfollow_hz_var = tk.DoubleVar(value=200.0)
        self.arm_rtfollow_segment_s_var = tk.DoubleVar(value=0.6)
        self.arm_rtfollow_state_ms_var = tk.DoubleVar(value=200.0)
        self.arm_servo_seq_var = tk.StringVar(value="1-3")
        self.arm_servo_switch_pct_var = tk.DoubleVar(value=80.0)
        self.arm_servo_segment_timeout_ms_var = tk.DoubleVar(value=2500.0)
        self.arm_servo_distance_fallback_mm_var = tk.DoubleVar(value=5.0)
        # Servo（RT 笛卡尔 path/segment）默认偏保守：折线路径在奇异附近易顶关节限位；
        # 需要更快时在 UI 里加大即可（speed_scale 上限仍由 worker 内 clamp）。
        self.arm_servo_speed_scale_var = tk.DoubleVar(value=0.55)
        self.arm_servo_max_lin_v_var = tk.DoubleVar(value=0.10)
        self.arm_servo_max_ang_v_var = tk.DoubleVar(value=0.45)
        self.arm_servo_max_accel_var = tk.DoubleVar(value=0.22)
        self.arm_servo_use_impedance_var = tk.BooleanVar(value=False)
        self.arm_servo_imp_btn_var = tk.StringVar(value="Impedance: OFF")
        self.arm_servo_status_var = tk.StringVar(value="servo: idle")
        # Base/World 轴向点动：基于当前 flangeInBase 位姿，调用 /robot/move_rt_cartesian_segment
        self.arm_world_step_mm_var = tk.DoubleVar(value=2.0)
        self.arm_world_speed_scale_var = tk.DoubleVar(value=0.35)
        self.arm_world_max_lin_v_var = tk.DoubleVar(value=0.06)
        self.arm_world_max_ang_v_var = tk.DoubleVar(value=0.30)
        self.arm_world_use_impedance_var = tk.BooleanVar(value=False)
        self.arm_world_imp_btn_var = tk.StringVar(value="Impedance: OFF")
        self.arm_world_status_var = tk.StringVar(value="world_jog: idle")
        # Slice cycle (ROS): 复刻 slice_cycle_fast... 的参数语义，但通信统一走 ROS service。
        self.arm_slice_cycles_var = tk.IntVar(value=70)
        # 切片任务三个语义参数（轴固定，避免混淆）：
        #   - 拉切距离 cut_drag_x_mm   : 沿 Base.X 有符号 mm（左臂实测向后拉 = X-）
        #   - 下切高度 cut_depth_y_mm  : 沿 Base.Y 有符号 mm（左臂实测往下压 = Y+，抬起 = Y-）
        #   - 切片厚度 step_z_mm       : 沿 Base.Z 有符号 mm（左臂实测侧移到下一片 = Z-）
        # 三个轴的物理方向以 GUI 上方"Base/World 点动"按钮为准，不同臂/不同安装可能符号相反，
        # 用户应先用点动按钮确认 +X/+Y/+Z 在物理上的方向，再到这里填入对应符号。
        # advance_axis_var / descent_axis_var / cut_move_mm 仅作历史兼容保留，UI 不再暴露。
        self.arm_slice_advance_axis_var = tk.StringVar(value="X")
        self.arm_slice_descent_axis_var = tk.StringVar(value="Y")
        self.arm_slice_cut_move_mm_var = tk.DoubleVar(value=40.0)
        self.arm_slice_cut_drag_x_mm_var = tk.DoubleVar(value=-40.0)
        self.arm_slice_cut_depth_y_mm_var = tk.DoubleVar(value=40.0)
        self.arm_slice_cut_drag_mode_var = tk.StringVar(value="saw")
        self.arm_slice_cut_drag_osc_mm_var = tk.DoubleVar(value=1.0)
        self.arm_slice_cut_drag_osc_cycles_var = tk.IntVar(value=2)
        self.arm_slice_cut_force_n_var = tk.DoubleVar(value=0.0)
        self.arm_slice_cut_duration_s_var = tk.DoubleVar(value=0.30)
        self.arm_slice_return_duration_s_var = tk.DoubleVar(value=0.30)
        self.arm_slice_return_to_step_between_s_var = tk.DoubleVar(value=0.0)
        self.arm_slice_step_x_mm_var = tk.DoubleVar(value=0.0)
        self.arm_slice_step_y_mm_var = tk.DoubleVar(value=0.0)
        self.arm_slice_step_z_mm_var = tk.DoubleVar(value=-3.0)
        self.arm_slice_step_duration_s_var = tk.DoubleVar(value=1.5)
        self.arm_slice_step_z_duration_s_var = tk.DoubleVar(value=0.1)
        self.arm_slice_between_s_var = tk.DoubleVar(value=0.0)
        self.arm_slice_corr_enable_var = tk.BooleanVar(value=True)
        self.arm_slice_corr_axis_var = tk.StringVar(value="xyz")
        self.arm_slice_corr_settle_s_var = tk.DoubleVar(value=0.06)
        self.arm_slice_corr_duration_s_var = tk.DoubleVar(value=0.10)
        self.arm_slice_corr_hold_s_var = tk.DoubleVar(value=0.02)
        self.arm_slice_corr_thresh_mm_var = tk.DoubleVar(value=0.05)
        self.arm_slice_corr_max_mm_var = tk.DoubleVar(value=2.0)
        self.arm_slice_kx_var = tk.DoubleVar(value=3000.0)
        self.arm_slice_ky_var = tk.DoubleVar(value=3000.0)
        self.arm_slice_kz_var = tk.DoubleVar(value=3000.0)
        self.arm_slice_krx_var = tk.DoubleVar(value=300.0)
        self.arm_slice_kry_var = tk.DoubleVar(value=300.0)
        self.arm_slice_krz_var = tk.DoubleVar(value=300.0)
        self.arm_slice_mode_var = tk.StringVar(value="i")
        self.arm_slice_end_hold_s_var = tk.DoubleVar(value=2.0)
        self.arm_slice_speed_scale_var = tk.DoubleVar(value=1.0)
        self.arm_slice_max_lin_v_var = tk.DoubleVar(value=0.0)
        self.arm_slice_max_ang_v_var = tk.DoubleVar(value=0.0)
        self.arm_slice_status_var = tk.StringVar(
            value="slice: idle (ROS mode, SDK direct disabled)"
        )
        self.arm_joint_status_var = tk.StringVar(value="joints: -")
        self._arm_joint_poll_inflight = False
        self._arm_joint_poll_fail_cnt = 0
        self._servo_stop_evt = threading.Event()
        self._servo_thread = None
        self._slice_stop_evt = threading.Event()
        self._slice_thread = None

        # Arm id list (1:1 with original UI)
        self.arm_ids_list: tk.Listbox | None = None

        # Comfort UI/state
        self._comfort_params_window: tk.Toplevel | None = None
        self.comfort_status_var = tk.StringVar(value="comfort: idle")
        self.comfort_margin_vars: list[tk.DoubleVar] = [tk.DoubleVar(value=10.0) for _ in range(7)]
        self.comfort_max_iter_var = tk.IntVar(value=100)
        self.comfort_learning_rate_var = tk.DoubleVar(value=0.1)
        self.comfort_weight_limit_var = tk.DoubleVar(value=100.0)
        self.comfort_weight_mid_var = tk.DoubleVar(value=0.1)
        self.comfort_weight_smooth_var = tk.DoubleVar(value=0.05)
        self.comfort_pose_tol_m_var = tk.DoubleVar(value=0.0001)
        self.comfort_pose_tol_rad_var = tk.DoubleVar(value=0.001)
        self.comfort_speed_var = tk.DoubleVar(value=100.0)
        self.comfort_zone_var = tk.DoubleVar(value=10.0)

        self._build_ui()
        self._rebuild_hand_sliders()
        self._refresh_pose_list()
        self._arm_refresh_ids()
        self._arm_joint_poll()

        # 把 side / bank 信息体现在标题里 + 终端日志，避免左右 GUI 摆一起分不清。
        self._update_window_title()
        try:
            bank_path = Path(self.arm_bank_file_var.get()).expanduser()
            cnt: int | str
            if bank_path.is_file():
                with open(bank_path, "r", encoding="utf-8") as fp:
                    cnt = len(json.load(fp) or {})
            else:
                cnt = "(file not exist)"
            print(
                f"[arm_hand_gui] side={self._side_normalized()} "
                f"hand_iface={self.iface_var.get()} "
                f"arm_ip={self.arm_robot_ip_var.get()} "
                f"bank={bank_path} pose_count={cnt}",
                flush=True,
            )
        except Exception as e:
            print(f"[arm_hand_gui] bank introspection failed: {e}", flush=True)

        # 远程 hand pose 接口（供 tools/dual_arm_slice_handoff.py 等外部协作脚本用）
        # 失败不阻断 GUI；只是无法被外部触发。
        self._remote_hand_topics_done = False
        try:
            self._register_remote_hand_topics()
        except Exception as e:
            print(f"[arm_hand_gui] remote hand topics init failed: {e}", flush=True)

        # Slice Cycle 广播接口（供外部协作脚本用真实 anchor / 参数同步触发逻辑）
        self._slice_broadcast_done = False
        self._slice_anchor_pub = None
        self._slice_params_pub = None
        self._slice_state_pub = None
        try:
            self._register_slice_broadcast_topics()
        except Exception as e:
            print(f"[arm_hand_gui] slice broadcast topics init failed: {e}", flush=True)

        # lazy xCoreSDK drag client
        self._xcore_robot = None
        self._xcore_mod = None
        self._xcore_ec: dict = {}

        # 关闭窗口时确保 ROS2 退出
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)

    def _on_close(self) -> None:
        try:
            self._servo_stop_evt.set()
            self._slice_stop_evt.set()
            if self.ros is not None:
                self.ros.shutdown()
        finally:
            self.root.destroy()

    # ---------- common ----------
    def _side_normalized(self) -> str:
        s = (self.side_var.get() or "right").strip().lower()
        return s if s in ("left", "right") else "right"

    def _hand_model(self) -> HandModel:
        m = (self.hand_model_var.get() or "l25").strip().lower()
        if m == "o6":
            return "o6"
        if m == "l20lite":
            return "l20lite"
        return "l25"

    def _hand_joints(self) -> tuple[str, ...]:
        m = self._hand_model()
        if m == "o6":
            return O6_JOINTS
        if m == "l20lite":
            return L20LITE_JOINTS
        return L25_JOINTS

    def _hand_dof(self) -> int:
        m = self._hand_model()
        if m == "o6":
            return 6
        if m == "l20lite":
            return 10
        return 16

    def _pose_dir(self) -> Path:
        """灵巧手 pose 目录：O6 固定目录；L25/L20lite 按 side 分目录。"""
        m = self._hand_model()
        if m == "o6":
            return self.ws_root / "poses" / "poses_o6"
        return self.ws_root / "poses" / f"poses_{m}_{self._side_normalized()}"

    def _list_pose_files(self) -> list[Path]:
        d = self._pose_dir()
        if not d.is_dir():
            return []
        if self._hand_model() == "o6":
            # poses_o6 里既有 GUI Save 生成的 pose_001.json，也有 right_catch 等自定义名；
            # 不能只列 pose_*，否则一旦存在 pose_*.json 就会把其它 json 全部隐藏。
            return sorted(p for p in d.glob("*.json") if p.is_file())
        return sorted(d.glob("pose_*.json"))

    def _next_pose_path(self) -> Path:
        d = self._pose_dir()
        d.mkdir(parents=True, exist_ok=True)
        existing = sorted(d.glob("pose_*.json"))
        n = 1
        for p in existing:
            try:
                idx = int(p.stem.split("_", 1)[1])
                n = max(n, idx + 1)
            except Exception:
                continue
        return d / f"pose_{n:03d}.json"

    # ---------- UI ----------
    def _build_ui(self) -> None:
        frm = ttk.Frame(self.root, padding=10)
        frm.grid(row=0, column=0, sticky="nsew")
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        frm.columnconfigure(0, weight=1)
        frm.rowconfigure(0, weight=1)

        # Main content split
        paned = ttk.Panedwindow(frm, orient="horizontal")
        paned.grid(row=0, column=0, sticky="nsew")

        left = ttk.Frame(paned, padding=(0, 0, 10, 0))
        right_outer = ttk.Frame(paned)
        paned.add(left, weight=3)
        paned.add(right_outer, weight=2)
        left.columnconfigure(0, weight=1)
        left.rowconfigure(3, weight=1)
        right_outer.columnconfigure(0, weight=1)
        right_outer.rowconfigure(0, weight=1)

        # 右侧 Arm 面板内容较长，放进可滚动容器，避免底部状态被窗口裁切。
        right_canvas = tk.Canvas(right_outer, highlightthickness=0, borderwidth=0)
        right_scroll = ttk.Scrollbar(right_outer, orient="vertical", command=right_canvas.yview)
        right_canvas.configure(yscrollcommand=right_scroll.set)
        right_canvas.grid(row=0, column=0, sticky="nsew")
        right_scroll.grid(row=0, column=1, sticky="ns")

        right = ttk.Frame(right_canvas)
        right.columnconfigure(0, weight=1)
        right_window = right_canvas.create_window((0, 0), window=right, anchor="nw")

        def _sync_right_scrollregion(_event=None) -> None:
            right_canvas.configure(scrollregion=right_canvas.bbox("all"))

        def _sync_right_width(event) -> None:
            right_canvas.itemconfigure(right_window, width=event.width)

        right.bind("<Configure>", _sync_right_scrollregion)
        right_canvas.bind("<Configure>", _sync_right_width)

        # Hand Connection（左栏）
        conn = ttk.LabelFrame(left, text="Hand Connection", padding=10)
        conn.grid(row=0, column=0, sticky="ew")
        conn.columnconfigure(8, weight=1)

        ttk.Label(conn, text="model").grid(row=0, column=0, sticky="w")
        mcb = ttk.Combobox(
            conn, textvariable=self.hand_model_var, values=("o6", "l25", "l20lite"), width=9, state="readonly"
        )
        mcb.grid(row=0, column=1, sticky="w", padx=(6, 12))
        mcb.bind("<<ComboboxSelected>>", lambda _e: self._on_model_change())

        ttk.Label(conn, text="iface").grid(row=0, column=2, sticky="w")
        ttk.Entry(conn, textvariable=self.iface_var, width=10).grid(
            row=0, column=3, sticky="w", padx=(6, 12)
        )
        ttk.Label(conn, text="side").grid(row=0, column=4, sticky="w")
        scb = ttk.Combobox(
            conn, textvariable=self.side_var, values=("left", "right"), width=6, state="readonly"
        )
        scb.grid(row=0, column=5, sticky="w", padx=(6, 12))

        ttk.Button(conn, text="Connect", command=self.connect).grid(row=0, column=6, sticky="w")
        ttk.Button(conn, text="Disconnect", command=self.disconnect).grid(
            row=0, column=7, sticky="w", padx=(8, 0)
        )
        ttk.Label(conn, textvariable=self.status_var).grid(row=0, column=8, sticky="e")

        # Hand Control（左栏）
        ctl = ttk.LabelFrame(left, text="Hand Control", padding=10)
        ctl.grid(row=1, column=0, sticky="ew", pady=(10, 0))
        ttk.Label(ctl, text="timeout_ms").grid(row=0, column=0, sticky="w")
        ttk.Entry(ctl, textvariable=self.timeout_ms_var, width=10).grid(
            row=0, column=1, sticky="w", padx=(6, 12)
        )
        ttk.Label(ctl, text="settle_ms").grid(row=0, column=2, sticky="w")
        ttk.Entry(ctl, textvariable=self.settle_ms_var, width=10).grid(
            row=0, column=3, sticky="w", padx=(6, 12)
        )
        ttk.Label(ctl, text="nudge").grid(row=0, column=4, sticky="w")
        ttk.Entry(ctl, textvariable=self.nudge_step_var, width=6).grid(
            row=0, column=5, sticky="w", padx=(6, 12)
        )
        ttk.Button(ctl, text="Apply", command=self.apply_angles).grid(row=0, column=6, sticky="e")
        ttk.Button(ctl, text="Readback", command=self.readback_angles).grid(
            row=0, column=7, sticky="e", padx=(8, 0)
        )
        ttk.Label(ctl, text="torque_lim(0~100)").grid(row=1, column=0, sticky="w", pady=(8, 0))
        ttk.Entry(ctl, textvariable=self.hand_torque_limit_var, width=8).grid(
            row=1, column=1, sticky="w", padx=(6, 12), pady=(8, 0)
        )
        ttk.Checkbutton(
            ctl,
            text="Apply/序列下发角度前先 set_torques（全关节同限幅）",
            variable=self.hand_send_torque_before_apply_var,
        ).grid(row=1, column=2, columnspan=6, sticky="w", pady=(8, 0))

        self.sliders_frame = ttk.LabelFrame(left, text="Angles (0~100)", padding=10)
        self.sliders_frame.grid(row=2, column=0, sticky="ew", pady=(10, 0))

        self.pose_frame = ttk.LabelFrame(left, text="Poses", padding=10)
        self.pose_frame.grid(row=3, column=0, sticky="nsew", pady=(10, 0))
        self.pose_frame.columnconfigure(0, weight=1)
        self.pose_frame.rowconfigure(1, weight=1)

        top = ttk.Frame(self.pose_frame)
        top.grid(row=0, column=0, sticky="ew")
        top.columnconfigure(1, weight=1)
        ttk.Label(top, text="note").grid(row=0, column=0, sticky="w")
        ttk.Entry(top, textvariable=self.note_var).grid(row=0, column=1, sticky="ew", padx=(6, 10))
        ttk.Button(top, text="Save", command=self.save_pose).grid(row=0, column=2, sticky="e")
        ttk.Button(top, text="Refresh", command=self._refresh_pose_list).grid(
            row=0, column=3, sticky="e", padx=(8, 0)
        )

        self.pose_list = tk.Listbox(self.pose_frame, height=8)
        self.pose_list.grid(row=1, column=0, sticky="nsew", pady=(10, 10))
        self.pose_list.bind("<Double-Button-1>", lambda _e: self.load_and_apply())

        btns = ttk.Frame(self.pose_frame)
        btns.grid(row=2, column=0, sticky="ew")
        ttk.Button(btns, text="Load -> Sliders", command=self.load_pose_to_sliders).grid(
            row=0, column=0, sticky="w"
        )
        ttk.Button(btns, text="Load & Apply", command=self.load_and_apply).grid(
            row=0, column=1, sticky="w", padx=(8, 0)
        )
        ttk.Button(btns, text="Delete", command=self.delete_pose).grid(
            row=0, column=2, sticky="w", padx=(8, 0)
        )

        # Arm side (1:1 with original UI layout)
        arm = ttk.LabelFrame(right, text="Arm", padding=10)
        arm.grid(row=0, column=0, sticky="nsew")
        arm.columnconfigure(0, weight=1)
        arm.columnconfigure(4, weight=1)

        # SDK drag connection (same as old UI)
        ttk.Label(
            arm,
            textvariable=self.arm_joint_status_var,
            font=("Arial", 8),
            foreground="darkblue",
        ).grid(row=0, column=0, columnspan=8, sticky="w", pady=(0, 6))

        conn = ttk.Frame(arm)
        conn.grid(row=1, column=0, columnspan=8, sticky="ew")
        ttk.Label(conn, text="robot_ip").grid(row=0, column=0, sticky="w")
        ttk.Entry(conn, textvariable=self.arm_robot_ip_var, width=14).grid(row=0, column=1, sticky="w", padx=(6, 12))
        ttk.Label(conn, text="local_ip").grid(row=0, column=2, sticky="w")
        ttk.Entry(conn, textvariable=self.arm_local_ip_var, width=14).grid(row=0, column=3, sticky="w", padx=(6, 12))
        ttk.Label(conn, text="class").grid(row=0, column=4, sticky="w")
        ttk.Combobox(
            conn,
            textvariable=self.arm_robot_class_var,
            values=("xMateErProRobot", "xMateRobot", "xMateCr5Robot"),
            width=14,
            state="readonly",
        ).grid(row=0, column=5, sticky="w", padx=(6, 12))

        ttk.Label(arm, text="bank_file").grid(row=2, column=0, sticky="w")
        ttk.Entry(arm, textvariable=self.arm_bank_file_var).grid(
            row=2, column=1, columnspan=6, sticky="ew", padx=(8, 0)
        )
        ttk.Button(arm, text="Refresh", command=self._arm_refresh_ids).grid(
            row=2, column=7, sticky="e", padx=(8, 0)
        )

        rec_mode_fr = ttk.Frame(arm)
        rec_mode_fr.grid(row=3, column=0, columnspan=8, sticky="ew", pady=(6, 0))
        ttk.Label(rec_mode_fr, text="Record 模式").grid(row=0, column=0, sticky="w")
        self._arm_record_mode_cb = ttk.Combobox(
            rec_mode_fr,
            textvariable=self.arm_record_mode_var,
            values=("arm_bank", "eye_on_base"),
            width=14,
            state="readonly",
        )
        self._arm_record_mode_cb.grid(row=0, column=1, sticky="w", padx=(8, 12))
        ttk.Label(
            rec_mode_fr,
            text="eye_on_base：每次 Record 追加 7 轴到下方 JSON（供手眼 replay_poses_file）",
            font=("Arial", 8),
            foreground="gray",
        ).grid(row=0, column=2, sticky="w")

        eye_fr = ttk.Frame(arm)
        eye_fr.grid(row=4, column=0, columnspan=8, sticky="ew", pady=(2, 0))
        ttk.Label(eye_fr, text="eye_on_base 文件").grid(row=0, column=0, sticky="w")
        ttk.Entry(eye_fr, textvariable=self.eye_on_base_file_var).grid(
            row=0, column=1, columnspan=5, sticky="ew", padx=(8, 8)
        )
        ttk.Button(eye_fr, text="清空列表", command=self.eye_on_base_clear).grid(
            row=0, column=6, sticky="e", padx=(8, 0)
        )

        # IDs list (left)
        self.arm_ids_list = tk.Listbox(arm, height=12)
        self.arm_ids_list.grid(row=6, column=0, columnspan=3, sticky="nsew", pady=(10, 10))
        self.arm_ids_list.bind("<<ListboxSelect>>", lambda _e: self._arm_on_select())
        self.arm_ids_list.bind("<Double-Button-1>", lambda _e: self.arm_execute())

        scroll = ttk.Scrollbar(arm, orient="vertical", command=self.arm_ids_list.yview)
        scroll.grid(row=6, column=3, sticky="ns", pady=(10, 10))
        self.arm_ids_list.configure(yscrollcommand=scroll.set)

        # right controls
        right_ctl = ttk.Frame(arm)
        right_ctl.grid(row=6, column=4, columnspan=4, sticky="nsew", pady=(10, 10), padx=(10, 0))
        right_ctl.columnconfigure(0, weight=1)
        right_ctl.columnconfigure(1, weight=1)
        right_ctl.columnconfigure(2, weight=1)

        ttk.Label(right_ctl, text="selected_id").grid(row=0, column=0, sticky="w")
        ttk.Entry(right_ctl, textvariable=self.arm_selected_id_var, width=10).grid(
            row=0, column=1, sticky="w", padx=(5, 0)
        )

        ttk.Button(right_ctl, text="Record -> next id", command=self.arm_record).grid(
            row=1, column=0, columnspan=3, sticky="ew", pady=(8, 0)
        )
        ttk.Button(right_ctl, text="Prev", command=self.arm_prev).grid(
            row=2, column=0, sticky="ew", pady=(8, 0)
        )
        ttk.Button(right_ctl, text="Next", command=self.arm_next).grid(
            row=2, column=1, sticky="ew", padx=(8, 0), pady=(8, 0)
        )

        ttk.Label(right_ctl, text="speed").grid(row=3, column=0, sticky="w", pady=(8, 0))
        ttk.Entry(right_ctl, textvariable=self.arm_speed_var, width=10).grid(
            row=3, column=1, sticky="w", pady=(8, 0)
        )
        ttk.Label(right_ctl, text="zone").grid(row=4, column=0, sticky="w", pady=(6, 0))
        ttk.Entry(right_ctl, textvariable=self.arm_zone_var, width=10).grid(
            row=4, column=1, sticky="w", pady=(6, 0)
        )

        ttk.Button(right_ctl, text="Execute (MoveAbsJ)", command=self.arm_execute).grid(
            row=5, column=0, columnspan=1, sticky="ew", pady=(10, 0)
        )

        estop_btn = ttk.Button(right_ctl, text="STOP", command=self.comfort_emergency_stop)
        estop_btn.grid(row=5, column=1, columnspan=2, sticky="ew", pady=(10, 0), padx=(8, 0))
        try:
            style = ttk.Style()
            style.configure(
                "Red.TButton",
                foreground="black",
                background="red",
                font=("Arial", 12, "bold"),
            )
            estop_btn.configure(style="Red.TButton")
        except Exception:
            pass

        ttk.Button(right_ctl, text="Delete", command=self.arm_delete).grid(
            row=6, column=0, columnspan=1, sticky="ew", pady=(8, 0)
        )
        ttk.Button(right_ctl, text="Optimize Joints", command=self.comfort_start, width=10).grid(
            row=6, column=1, columnspan=1, sticky="ew", pady=(8, 0), padx=(8, 4)
        )
        ttk.Button(right_ctl, text="Parameters", command=self.comfort_open_params, width=8).grid(
            row=6, column=2, columnspan=1, sticky="ew", pady=(8, 0), padx=(4, 0)
        )

        ttk.Label(right_ctl, textvariable=self.arm_status_var).grid(
            row=7, column=0, columnspan=3, sticky="w", pady=(10, 0)
        )

        drag = ttk.LabelFrame(arm, text="Drag (xCoreSDK direct)", padding=6)
        drag.grid(row=5, column=0, columnspan=8, sticky="ew", pady=(6, 0))
        ttk.Button(drag, text="D: Drag ON", command=self.drag_enable).grid(row=0, column=0, sticky="w")
        ttk.Button(drag, text="K: Drag OFF", command=self.drag_disable).grid(row=0, column=1, sticky="w", padx=(6, 0))
        ttk.Button(drag, text="Rec Start", command=self.drag_record_start).grid(row=0, column=2, sticky="w", padx=(10, 0))
        ttk.Button(drag, text="Rec Stop", command=self.drag_record_stop).grid(row=0, column=3, sticky="w", padx=(6, 0))
        ttk.Label(drag, text="name").grid(row=0, column=4, sticky="w", padx=(10, 0))
        ttk.Entry(drag, textvariable=self.arm_drag_path_name_var, width=10).grid(row=0, column=5, sticky="w", padx=(4, 0))
        ttk.Button(drag, text="Save", command=self.drag_record_save).grid(row=0, column=6, sticky="w", padx=(6, 0))
        ttk.Button(drag, text="Cancel", command=self.drag_record_cancel).grid(row=0, column=7, sticky="w", padx=(6, 0))

        seq = ttk.LabelFrame(arm, text="Sequence (continuous)", padding=10)
        seq.grid(row=7, column=0, columnspan=8, sticky="ew")
        seq.columnconfigure(1, weight=1)
        ttk.Label(seq, text="seq").grid(row=0, column=0, sticky="w")
        ttk.Entry(seq, textvariable=self.arm_seq_var).grid(row=0, column=1, sticky="ew", padx=(8, 8))
        ttk.Button(seq, text="Run sequence", command=self.arm_run).grid(row=0, column=2, sticky="e")
        ttk.Button(seq, text="RT Follow", command=self.arm_rtfollow).grid(row=0, column=3, sticky="e", padx=(8, 0))

        ttk.Label(seq, text="scale").grid(row=1, column=0, sticky="w", pady=(8, 0))
        ttk.Entry(seq, textvariable=self.arm_follow_scale_var, width=8).grid(row=1, column=1, sticky="w", pady=(8, 0))
        ttk.Label(seq, text="dt_ms").grid(row=1, column=2, sticky="w", pady=(8, 0))
        ttk.Entry(seq, textvariable=self.arm_follow_dt_ms_var, width=8).grid(row=1, column=3, sticky="w", pady=(8, 0))
        ttk.Label(seq, text="hz").grid(row=1, column=4, sticky="w", pady=(8, 0))
        ttk.Entry(seq, textvariable=self.arm_rtfollow_hz_var, width=8).grid(row=1, column=5, sticky="w", pady=(8, 0))
        ttk.Label(seq, text="segment_s").grid(row=2, column=0, sticky="w", pady=(6, 0))
        ttk.Entry(seq, textvariable=self.arm_rtfollow_segment_s_var, width=8).grid(row=2, column=1, sticky="w", pady=(6, 0))
        ttk.Label(seq, text="state_ms").grid(row=2, column=2, sticky="w", pady=(6, 0))
        ttk.Entry(seq, textvariable=self.arm_rtfollow_state_ms_var, width=8).grid(row=2, column=3, sticky="w", pady=(6, 0))

        servo = ttk.LabelFrame(arm, text="Servo Mode (RT Cartesian segment)", padding=10)
        servo.grid(row=8, column=0, columnspan=8, sticky="ew", pady=(10, 0))
        servo.columnconfigure(1, weight=1)
        ttk.Label(servo, text="seq").grid(row=0, column=0, sticky="w")
        ttk.Entry(servo, textvariable=self.arm_servo_seq_var).grid(row=0, column=1, sticky="ew", padx=(8, 8))
        ttk.Button(servo, text="Servo Start", command=self.arm_servo_start).grid(row=0, column=2, sticky="e")
        ttk.Button(servo, text="Servo Stop", command=self.arm_servo_stop).grid(row=0, column=3, sticky="e", padx=(8, 0))
        ttk.Label(servo, text="speed_scale").grid(row=1, column=0, sticky="w", pady=(8, 0))
        ttk.Entry(servo, textvariable=self.arm_servo_speed_scale_var, width=8).grid(row=1, column=1, sticky="w", pady=(8, 0))
        ttk.Label(servo, text="max_lin_v (m/s)").grid(row=1, column=2, sticky="w", pady=(8, 0))
        ttk.Entry(servo, textvariable=self.arm_servo_max_lin_v_var, width=8).grid(row=1, column=3, sticky="w", pady=(8, 0))
        ttk.Label(servo, text="max_ang_v (rad/s)").grid(row=2, column=0, sticky="w", pady=(6, 0))
        ttk.Entry(servo, textvariable=self.arm_servo_max_ang_v_var, width=8).grid(row=2, column=1, sticky="w", pady=(6, 0))
        ttk.Label(servo, text="max_accel (m/s²)").grid(row=2, column=2, sticky="w", pady=(6, 0))
        ttk.Entry(servo, textvariable=self.arm_servo_max_accel_var, width=8).grid(row=2, column=3, sticky="w", pady=(6, 0))
        ttk.Button(
            servo,
            textvariable=self.arm_servo_imp_btn_var,
            command=self.arm_servo_toggle_impedance,
        ).grid(row=1, column=4, rowspan=2, sticky="e", padx=(8, 0))
        ttk.Label(
            servo,
            text="多路点：梯形速度（全程一次加减速）；单点仍用 segment",
        ).grid(row=3, column=0, columnspan=4, sticky="w", pady=(6, 0))
        ttk.Label(servo, textvariable=self.arm_servo_status_var).grid(
            row=4, column=0, columnspan=4, sticky="w", pady=(8, 0)
        )

        world = ttk.LabelFrame(arm, text="Base/World XYZ 点动 (RT segment)", padding=10)
        world.grid(row=9, column=0, columnspan=8, sticky="ew", pady=(10, 0))
        world.columnconfigure(6, weight=1)
        ttk.Label(world, text="step_mm").grid(row=0, column=0, sticky="w")
        ttk.Entry(world, textvariable=self.arm_world_step_mm_var, width=8).grid(
            row=0, column=1, sticky="w", padx=(6, 12)
        )
        ttk.Label(world, text="speed_scale").grid(row=0, column=2, sticky="w")
        ttk.Entry(world, textvariable=self.arm_world_speed_scale_var, width=8).grid(
            row=0, column=3, sticky="w", padx=(6, 12)
        )
        ttk.Label(world, text="max_lin_v").grid(row=0, column=4, sticky="w")
        ttk.Entry(world, textvariable=self.arm_world_max_lin_v_var, width=8).grid(
            row=0, column=5, sticky="w", padx=(6, 12)
        )
        ttk.Label(world, text="max_ang_v").grid(row=0, column=6, sticky="w")
        ttk.Entry(world, textvariable=self.arm_world_max_ang_v_var, width=8).grid(
            row=0, column=7, sticky="w", padx=(6, 12)
        )
        ttk.Button(
            world,
            textvariable=self.arm_world_imp_btn_var,
            command=self.arm_world_toggle_impedance,
        ).grid(row=0, column=8, sticky="e")
        ttk.Label(world, textvariable=self.arm_world_status_var).grid(
            row=1, column=0, columnspan=9, sticky="w", pady=(8, 0)
        )
        ttk.Button(world, text="X-", command=lambda: self.arm_world_nudge("x", -1)).grid(
            row=2, column=0, sticky="ew", pady=(8, 0)
        )
        ttk.Button(world, text="X+", command=lambda: self.arm_world_nudge("x", +1)).grid(
            row=2, column=1, sticky="ew", padx=(6, 8), pady=(8, 0)
        )
        ttk.Button(world, text="Y-", command=lambda: self.arm_world_nudge("y", -1)).grid(
            row=2, column=2, sticky="ew", pady=(8, 0)
        )
        ttk.Button(world, text="Y+", command=lambda: self.arm_world_nudge("y", +1)).grid(
            row=2, column=3, sticky="ew", padx=(6, 8), pady=(8, 0)
        )
        ttk.Button(world, text="Z-", command=lambda: self.arm_world_nudge("z", -1)).grid(
            row=2, column=4, sticky="ew", pady=(8, 0)
        )
        ttk.Button(world, text="Z+", command=lambda: self.arm_world_nudge("z", +1)).grid(
            row=2, column=5, sticky="ew", padx=(6, 8), pady=(8, 0)
        )
        ttk.Label(
            world,
            text="坐标语义: flangeInBase。保持当前姿态，仅沿所选轴平移 step_mm；不做 GUI 侧 XYZ 安全阈值拦截。",
            font=("Arial", 8),
            foreground="gray",
        ).grid(row=3, column=0, columnspan=9, sticky="w", pady=(6, 0))

        slice_fr = ttk.LabelFrame(
            arm,
            text="Slice Cycle (single RT path, impedance ON)",
            padding=10,
        )
        slice_fr.grid(row=10, column=0, columnspan=8, sticky="ew", pady=(10, 0))
        for c in range(8):
            slice_fr.columnconfigure(c, weight=1 if c in (1, 3, 5, 7) else 0)

        # 派生显示：总切片侧移 = cycles × 切片厚度 (Z 方向)。这是物理上整刀走完后
        # 在切片厚度方向上累计的位移，不是"总下切深度"——下切高度每刀都从 anchor 重新出发，不累加。
        self.arm_slice_total_z_mm_var = tk.StringVar(value="0.0")

        def _update_total_z(*_args: object) -> None:
            try:
                cycles = int(self.arm_slice_cycles_var.get())
                step_mm = float(self.arm_slice_step_z_mm_var.get())
                self.arm_slice_total_z_mm_var.set(f"{cycles * step_mm:.2f}")
            except Exception:
                self.arm_slice_total_z_mm_var.set("--")

        self.arm_slice_cycles_var.trace_add("write", _update_total_z)
        self.arm_slice_step_z_mm_var.trace_add("write", _update_total_z)
        _update_total_z()

        # 行 0：循环次数 / 切割时间 / Start / Stop
        ttk.Label(slice_fr, text="循环次数").grid(row=0, column=0, sticky="w")
        ttk.Entry(slice_fr, textvariable=self.arm_slice_cycles_var, width=8).grid(
            row=0, column=1, sticky="w", padx=(6, 12)
        )
        ttk.Label(slice_fr, text="切割时间 s").grid(row=0, column=2, sticky="w")
        ttk.Entry(slice_fr, textvariable=self.arm_slice_cut_duration_s_var, width=8).grid(
            row=0, column=3, sticky="w", padx=(6, 12)
        )
        ttk.Button(slice_fr, text="Slice Start", command=self.arm_slice_start).grid(
            row=0, column=6, sticky="ew"
        )
        ttk.Button(slice_fr, text="Slice Stop", command=self.arm_slice_stop).grid(
            row=0, column=7, sticky="ew", padx=(6, 0)
        )

        # 行 1：下切高度 (Y) —— 每刀向下压多少（左臂实测：Y+ 向下、Y- 抬起）
        ttk.Label(slice_fr, text="下切高度 mm (Base.Y, 有符号)").grid(
            row=1, column=0, sticky="w", pady=(6, 0)
        )
        ttk.Entry(
            slice_fr, textvariable=self.arm_slice_cut_depth_y_mm_var, width=8
        ).grid(row=1, column=1, sticky="w", padx=(6, 12), pady=(6, 0))
        ttk.Label(
            slice_fr,
            text="正=Y+ 向下压 / 负=Y- 抬起",
            font=("Arial", 8),
            foreground="gray",
        ).grid(row=1, column=2, columnspan=4, sticky="w", pady=(6, 0))

        # 行 2：拉切距离 (X) —— 切的同时往后拉的拟人化长度（左臂实测：X- 向后）
        ttk.Label(slice_fr, text="拉切距离 mm (Base.X, 有符号)").grid(
            row=2, column=0, sticky="w", pady=(6, 0)
        )
        ttk.Entry(
            slice_fr, textvariable=self.arm_slice_cut_drag_x_mm_var, width=8
        ).grid(row=2, column=1, sticky="w", padx=(6, 12), pady=(6, 0))
        ttk.Label(
            slice_fr,
            text="正=X+ 向前推 / 负=X- 向后拉",
            font=("Arial", 8),
            foreground="gray",
        ).grid(row=2, column=2, columnspan=4, sticky="w", pady=(6, 0))

        # 行 3：切片厚度 (Z) —— 每片之间侧移多少（左臂实测：Z- 侧向到下一片）
        ttk.Label(slice_fr, text="切片厚度 mm (Base.Z, 有符号)").grid(
            row=3, column=0, sticky="w", pady=(6, 0)
        )
        ttk.Entry(
            slice_fr, textvariable=self.arm_slice_step_z_mm_var, width=8
        ).grid(row=3, column=1, sticky="w", padx=(6, 12), pady=(6, 0))
        ttk.Label(
            slice_fr,
            text="正=Z+ / 负=Z- (左臂常用 -3.0)",
            font=("Arial", 8),
            foreground="gray",
        ).grid(row=3, column=2, columnspan=2, sticky="w", pady=(6, 0))
        ttk.Label(slice_fr, text="总切片侧移 mm (=厚度×循环, 派生)").grid(
            row=3, column=4, sticky="w", pady=(6, 0)
        )
        ttk.Label(
            slice_fr,
            textvariable=self.arm_slice_total_z_mm_var,
            foreground="gray",
        ).grid(row=3, column=5, sticky="w", padx=(6, 12), pady=(6, 0))

        # 行 4：状态 + 行 5：使用说明
        ttk.Label(slice_fr, textvariable=self.arm_slice_status_var).grid(
            row=4, column=0, columnspan=8, sticky="w", pady=(8, 0)
        )
        ttk.Label(
            slice_fr,
            text=(
                "三个轴语义固定：拉切=Base.X、下切=Base.Y、切片厚度=Base.Z；方向以上方"
                "『Base/World 点动』按钮的 +/- 为准。轨迹：每个循环 anchor → cut_target(X+drag, Y+depth) → "
                "回 anchor，循环间沿 Z 累加切片厚度走到下一片 anchor。"
                "每次下切 / 拉切都从当前 anchor 出发，不会累加；只有切片厚度 Z 是逐刀累加的。"
                "默认强制 Impedance ON + 刚度 [3000,3000,3000,300,300,300]，"
                "全程单次 move_rt_cartesian_path（与 Servo RT 同路径，避免多段重入 FcStart 被拒导致退化为位置控制）。"
            ),
            font=("Arial", 8),
            foreground="gray",
            wraplength=900,
            justify="left",
        ).grid(row=5, column=0, columnspan=8, sticky="w", pady=(2, 0))

    def _on_model_change(self) -> None:
        if self.hand is not None:
            messagebox.showinfo("Model", "请先 Disconnect，再切换手型号。")
            return
        self._rebuild_hand_sliders()
        self._refresh_pose_list()

    def _rebuild_hand_sliders(self) -> None:
        for child in self.sliders_frame.winfo_children():
            child.destroy()
        joints = self._hand_joints()
        dof = len(joints)
        self.sliders_frame.configure(text=f"Angles (0~100) | model={self._hand_model()} dof={dof}")
        self.sliders_frame.columnconfigure(1, weight=1)
        self.sliders_frame.columnconfigure(6, weight=1)

        self.slider_vars = {j: tk.DoubleVar(value=100.0) for j in joints}
        half = (dof + 1) // 2
        for i, name in enumerate(joints):
            col_base = 0 if i < half else 5
            row = i if i < half else i - half
            ttk.Label(self.sliders_frame, text=name).grid(row=row, column=col_base + 0, sticky="w")
            ttk.Scale(
                self.sliders_frame,
                from_=0.0,
                to=100.0,
                orient="horizontal",
                variable=self.slider_vars[name],
                length=220,
            ).grid(row=row, column=col_base + 1, sticky="ew", padx=(8, 8))
            ttk.Entry(self.sliders_frame, width=6, textvariable=self.slider_vars[name]).grid(
                row=row, column=col_base + 2, sticky="e"
            )
            ttk.Button(
                self.sliders_frame,
                text="−",
                width=2,
                command=lambda n=name: self._nudge(n, -max(0.01, float(self.nudge_step_var.get()))),
            ).grid(row=row, column=col_base + 3, sticky="w", padx=(6, 0))
            ttk.Button(
                self.sliders_frame,
                text="+",
                width=2,
                command=lambda n=name: self._nudge(n, max(0.01, float(self.nudge_step_var.get()))),
            ).grid(row=row, column=col_base + 4, sticky="w", padx=(2, 0))

    def _nudge(self, joint: str, delta: float) -> None:
        self.slider_vars[joint].set(clamp(self.slider_vars[joint].get() + delta))

    # ---------- hand ops ----------
    def _can_is_up(self, iface: str) -> bool:
        try:
            state_file = Path("/sys/class/net") / iface / "operstate"
            if state_file.is_file():
                st = state_file.read_text(encoding="utf-8").strip().lower()
                return st in {"up", "unknown"}
        except Exception:
            pass
        try:
            r = subprocess.run(
                ["ip", "-details", "link", "show", iface],
                capture_output=True,
                text=True,
                check=False,
            )
            out = (r.stdout or "") + "\n" + (r.stderr or "")
            return " state UP " in out
        except Exception:
            return False

    def _ensure_can_ready(self, iface: str) -> tuple[bool, str]:
        if self._can_is_up(iface):
            return True, ""
        try:
            subprocess.run(
                ["ip", "link", "set", iface, "up"],
                capture_output=True,
                text=True,
                check=False,
            )
        except Exception:
            pass
        if self._can_is_up(iface):
            return True, ""
        cmd = (
            f"sudo ip link set {iface} down || true\n"
            f"sudo ip link set {iface} type can bitrate 1000000 restart-ms 100 "
            "berr-reporting on loopback off listen-only off one-shot off || "
            f"sudo ip link set {iface} type can bitrate 1000000\n"
            f"sudo ip link set {iface} txqueuelen 1000\n"
            f"sudo ip link set {iface} up"
        )
        return (
            False,
            f"CAN 接口 {iface} 未 UP（network is down）。\n"
            f"请在终端执行：\n{cmd}",
        )

    def connect(self) -> None:
        if self.hand is not None:
            self.status_var.set("already connected")
            return
        iface = self.iface_var.get().strip() or "can0"
        side = self._side_normalized()
        ok, err = self._ensure_can_ready(iface)
        if not ok:
            self.status_var.set(f"connect failed: {iface} down")
            messagebox.showerror("Connect failed", err)
            return
        try:
            self.status_var.set(f"connecting... ({iface}, {side})")
            m = self._hand_model()
            if m == "o6":
                cls = self.O6
            elif m == "l20lite":
                if self.L20lite is None:
                    from linkerbot import L20lite  # noqa: WPS433
                    self.L20lite = L20lite
                cls = self.L20lite
            else:
                cls = self.L25
            self.hand = cls(side=side, interface_name=iface)
            self.hand.__enter__()
            self._connected_side = side
            self.status_var.set(f"connected ({iface}, {side})")
        except Exception as e:
            self.hand = None
            self._connected_side = None
            self.status_var.set(f"connect failed: {e}")
            messagebox.showerror("Connect failed", str(e))

    def disconnect(self) -> None:
        if self.hand is None:
            self.status_var.set("disconnected")
            return
        try:
            self.status_var.set("disconnecting...")
            try:
                self.hand.stop_polling()
            except Exception:
                pass
            self.hand.__exit__(None, None, None)
        finally:
            self.hand = None
            self._connected_side = None
            self.status_var.set("disconnected")

    def _bus_quiet_begin(self) -> None:
        if self.hand is None:
            return
        try:
            self.hand.stop_polling()
            time.sleep(0.012)
        except Exception:
            pass

    def _sensor_source(self):
        """返回当前手型号对应的 SensorSource 枚举。"""
        m = self._hand_model()
        if m == "o6":
            return self._O6SensorSource
        if m == "l20lite":
            if self._L20liteSensorSource is None:
                from linkerbot.hand.l20lite.events import (  # noqa: WPS433
                    SensorSource as L20liteSensorSource,
                )
                self._L20liteSensorSource = L20liteSensorSource
            return self._L20liteSensorSource
        return self._L25SensorSource

    def _bus_quiet_end(self) -> None:
        if self.hand is None:
            return
        try:
            ss = self._sensor_source()
            self.hand.start_polling({ss.ANGLE: 1 / 30})
        except Exception:
            pass

    def _send_hand_torque_preset(self) -> None:
        """在 set_angles 前可选下发扭矩限幅（O6/L20lite/L25），SDK 约定 0~100。"""
        if self.hand is None or not bool(self.hand_send_torque_before_apply_var.get()):
            return
        if not hasattr(self.hand, "torque"):
            return
        tl = clamp(float(self.hand_torque_limit_var.get()), 0.0, 100.0)
        n = self._hand_dof()
        self.hand.torque.set_torques([tl] * n)

    def apply_angles(self) -> None:
        try:
            if self.hand is None:
                raise RuntimeError("未连接：请先 Connect")
            angles = [clamp(self.slider_vars[j].get()) for j in self._hand_joints()]
            self._bus_quiet_begin()
            try:
                self._send_hand_torque_preset()
                self.hand.angle.set_angles(angles)
                settle = max(0.0, float(self.settle_ms_var.get())) / 1000.0
                if settle > 0:
                    time.sleep(settle)
            finally:
                self._bus_quiet_end()
            self.status_var.set("applied")
        except Exception as e:
            self._bus_quiet_end()
            self.status_var.set(f"apply failed: {e}")
            messagebox.showerror("Apply failed", str(e))

    def readback_angles(self) -> None:
        try:
            if self.hand is None:
                raise RuntimeError("未连接：请先 Connect")
            timeout_ms = max(1.0, float(self.timeout_ms_var.get()))
            self._bus_quiet_begin()
            try:
                data = self.hand.angle.get_blocking(timeout_ms=timeout_ms)
            finally:
                self._bus_quiet_end()
            ang = [float(x) for x in data.angles.to_list()]
            for j, v in zip(self._hand_joints(), ang):
                self.slider_vars[j].set(clamp(v))
            self.status_var.set("readback ok")
        except Exception as e:
            self._bus_quiet_end()
            self.status_var.set(f"readback failed: {e}")
            messagebox.showerror("Readback failed", str(e))

    # ---------- pose ops ----------
    def _refresh_pose_list(self) -> None:
        if self.pose_list is None:
            return
        self.pose_list.delete(0, tk.END)
        for p in self._list_pose_files():
            self.pose_list.insert(tk.END, p.name)

    def _selected_pose_path(self) -> Path | None:
        if self.pose_list is None:
            return None
        sel = self.pose_list.curselection()
        if not sel:
            return None
        files = self._list_pose_files()
        idx = int(sel[0])
        if idx < 0 or idx >= len(files):
            return None
        return files[idx]

    # ---------- arm bank list helpers (1:1) ----------
    def _arm_bank_path(self) -> Path:
        return Path(self.arm_bank_file_var.get()).expanduser()

    def _arm_refresh_ids(self) -> None:
        if self.arm_ids_list is None:
            return
        try:
            bank = _load_arm_bank(self._arm_bank_path())
            ids = list(bank.keys())
            # numeric sort
            ids.sort(key=lambda x: int(x) if str(x).isdigit() else 10**9)
            self.arm_ids_list.delete(0, tk.END)
            for x in ids:
                self.arm_ids_list.insert(tk.END, str(x))
            self.arm_status_var.set(f"arm: {len(ids)} poses")
        except Exception as e:
            self.arm_status_var.set(f"arm: list failed ({e})")

    def _arm_on_select(self) -> None:
        if self.arm_ids_list is None:
            return
        sel = self.arm_ids_list.curselection()
        if not sel:
            return
        txt = self.arm_ids_list.get(sel[0])
        self.arm_selected_id_var.set(str(txt))

    def _arm_select_id(self, pid: str) -> None:
        if self.arm_ids_list is None:
            self.arm_selected_id_var.set(pid)
            return
        items = self.arm_ids_list.get(0, tk.END)
        for i, it in enumerate(items):
            if str(it) == str(pid):
                self.arm_ids_list.selection_clear(0, tk.END)
                self.arm_ids_list.selection_set(i)
                self.arm_ids_list.see(i)
                self.arm_selected_id_var.set(str(pid))
                return
        self.arm_selected_id_var.set(str(pid))

    def arm_prev(self) -> None:
        if self.arm_ids_list is None:
            return
        sel = self.arm_ids_list.curselection()
        if not sel:
            return
        i = max(0, int(sel[0]) - 1)
        pid = self.arm_ids_list.get(i)
        self._arm_select_id(str(pid))

    def arm_next(self) -> None:
        if self.arm_ids_list is None:
            return
        sel = self.arm_ids_list.curselection()
        if not sel:
            return
        i = min(self.arm_ids_list.size() - 1, int(sel[0]) + 1)
        pid = self.arm_ids_list.get(i)
        self._arm_select_id(str(pid))

    def arm_delete(self) -> None:
        pid = (self.arm_selected_id_var.get() or "").strip()
        if not pid:
            self.arm_status_var.set("arm: no id")
            return
        if not messagebox.askyesno("Confirm delete", f"删除 arm pose id={pid} ?"):
            return
        try:
            path = self._arm_bank_path()
            bank = _load_arm_bank(path)
            if pid in bank:
                bank.pop(pid, None)
                _save_arm_bank(path, bank)
            self._arm_refresh_ids()
            self.arm_status_var.set(f"arm: deleted id={pid}")
        except Exception as e:
            self.arm_status_var.set(f"arm: delete failed ({e})")

    def arm_execute(self) -> None:
        # 1:1: Execute selected id
        self.arm_goto()

    # ---------- cart jog ----------
    # 已删除（不再提供相对移动/步进控制）

    # ---------- comfort (1:1 buttons) ----------
    def comfort_emergency_stop(self) -> None:
        # 对齐 GUI/1：先停 jog/rt 线程，再调用「暂停运动」而非下电急停（stop2 体感）
        def worker() -> None:
            try:
                self._servo_stop_evt.set()
                ros = self._ensure_ros()
                if ros.cli_cart_stop.wait_for_service(timeout_sec=0.5):
                    ros.call(ros.cli_cart_stop, ros.StopCartesianJog.Request(), timeout_s=1.0)
                if ros.cli_rt_stop.wait_for_service(timeout_sec=0.5):
                    ros.call(ros.cli_rt_stop, ros.StopRtFollow.Request(), timeout_s=1.0)
                if ros.cli_servo_stop.wait_for_service(timeout_sec=0.5):
                    ros.call(ros.cli_servo_stop, ros.StopRtCartesianStream.Request(), timeout_s=1.0)
                if ros.cli_stop_motion.wait_for_service(timeout_sec=2.0):
                    req = ros.StopMotion.Request()
                    resp = ros.call(ros.cli_stop_motion, req, timeout_s=3.0)
                    if not getattr(resp, "success", False):
                        raise RuntimeError(getattr(resp, "message", "stop_motion failed"))
                self.root.after(0, lambda: self.arm_status_var.set("arm: STOP (pause, no power off)"))
                self.root.after(0, lambda: self.arm_servo_status_var.set("servo: stopped by STOP"))
            except Exception as e:
                self.root.after(0, lambda err=str(e): self.arm_status_var.set(f"arm: STOP failed ({err})"))

        threading.Thread(target=worker, daemon=True).start()

    def comfort_start(self) -> None:
        if not messagebox.askyesno(
            "确认",
            "这将自动调整关节位置，保持末端位姿不变，使所有关节满足安全裕度要求。\n是否继续？",
        ):
            return

        margins = [float(v.get()) for v in self.comfort_margin_vars]
        max_iter = int(self.comfort_max_iter_var.get())
        lr = float(self.comfort_learning_rate_var.get())
        wl = float(self.comfort_weight_limit_var.get())
        wm = float(self.comfort_weight_mid_var.get())
        ws = float(self.comfort_weight_smooth_var.get())
        tol_m = float(self.comfort_pose_tol_m_var.get())
        tol_rad = float(self.comfort_pose_tol_rad_var.get())
        speed = float(self.comfort_speed_var.get())
        zone = float(self.comfort_zone_var.get())

        self.comfort_status_var.set("optimizing...")

        def worker() -> None:
            try:
                ros = self._ensure_ros()
                if not ros.cli_comfort.wait_for_service(timeout_sec=2.0):
                    raise RuntimeError("service /robot/optimize_joint_comfort not available")
                req = ros.OptimizeJointComfort.Request()
                req.margins_deg = [float(x) for x in margins]
                req.max_iterations = int(max_iter)
                req.learning_rate = float(lr)
                req.weight_limit = float(wl)
                req.weight_mid = float(wm)
                req.weight_smooth = float(ws)
                req.pose_tolerance_m = float(tol_m)
                req.pose_tolerance_rad = float(tol_rad)
                req.speed = float(speed / 100.0)
                req.zone_mm = float(zone)
                req.move = True
                resp = ros.call(ros.cli_comfort, req, timeout_s=60.0)
                if not getattr(resp, "success", False):
                    raise RuntimeError(getattr(resp, "message", "comfort failed"))
                before = float(getattr(resp, "min_distance_before_deg", 0.0))
                after = float(getattr(resp, "min_distance_after_deg", 0.0))
                iters = int(getattr(resp, "iterations", 0))
                all_sat = bool(getattr(resp, "all_satisfied", False))
                status = (
                    f"OK: {before:.1f}° → {after:.1f}° ({iters} iter) | ready for RT"
                    if all_sat
                    else f"partial: {before:.1f}° → {after:.1f}° ({iters} iter) | not all satisfied"
                )
                self.root.after(0, lambda: self.comfort_status_var.set(status))
            except Exception as e:
                self.root.after(0, lambda err=str(e): self.comfort_status_var.set(f"failed: {err}"))

        threading.Thread(target=worker, daemon=True).start()

    def comfort_open_params(self) -> None:
        if self._comfort_params_window is not None:
            try:
                self._comfort_params_window.lift()
            except Exception:
                pass
            return

        win = tk.Toplevel(self.root)
        win.title("Joint Comfort Parameters")
        self._comfort_params_window = win
        win.protocol("WM_DELETE_WINDOW", lambda: self._comfort_params_on_close(win))

        frm = ttk.Frame(win, padding=10)
        frm.grid(row=0, column=0, sticky="nsew")
        win.columnconfigure(0, weight=1)
        win.rowconfigure(0, weight=1)

        margins = ttk.LabelFrame(frm, text="安全裕度 (deg)", padding=10)
        margins.grid(row=0, column=0, sticky="ew")
        for i in range(7):
            ttk.Label(margins, text=f"J{i+1}").grid(row=0, column=i, sticky="w")
            ttk.Entry(margins, textvariable=self.comfort_margin_vars[i], width=6).grid(row=1, column=i, sticky="w")

        opt = ttk.LabelFrame(frm, text="优化参数", padding=10)
        opt.grid(row=1, column=0, sticky="ew", pady=(10, 0))
        ttk.Label(opt, text="max_iter").grid(row=0, column=0, sticky="w")
        ttk.Entry(opt, textvariable=self.comfort_max_iter_var, width=10).grid(row=0, column=1, sticky="w", padx=(10, 0))
        ttk.Label(opt, text="学习率").grid(row=0, column=2, sticky="w", padx=(20, 0))
        ttk.Entry(opt, textvariable=self.comfort_learning_rate_var, width=10).grid(row=0, column=3, sticky="w", padx=(10, 0))

        ttk.Label(opt, text="限位避让权重").grid(row=1, column=0, sticky="w", pady=(8, 0))
        ttk.Entry(opt, textvariable=self.comfort_weight_limit_var, width=10).grid(row=1, column=1, sticky="w", padx=(10, 0), pady=(8, 0))
        ttk.Label(opt, text="中间位置偏好").grid(row=1, column=2, sticky="w", padx=(20, 0), pady=(8, 0))
        ttk.Entry(opt, textvariable=self.comfort_weight_mid_var, width=10).grid(row=1, column=3, sticky="w", padx=(10, 0), pady=(8, 0))
        ttk.Label(opt, text="平滑性权重").grid(row=2, column=0, sticky="w", pady=(8, 0))
        ttk.Entry(opt, textvariable=self.comfort_weight_smooth_var, width=10).grid(row=2, column=1, sticky="w", padx=(10, 0), pady=(8, 0))

        tol = ttk.LabelFrame(frm, text="容差", padding=10)
        tol.grid(row=2, column=0, sticky="ew", pady=(10, 0))
        ttk.Label(tol, text="位姿容差 (m)").grid(row=0, column=0, sticky="w")
        ttk.Entry(tol, textvariable=self.comfort_pose_tol_m_var, width=10).grid(row=0, column=1, sticky="w", padx=(10, 0))
        ttk.Label(tol, text="姿态容差 (rad)").grid(row=0, column=2, sticky="w", padx=(20, 0))
        ttk.Entry(tol, textvariable=self.comfort_pose_tol_rad_var, width=10).grid(row=0, column=3, sticky="w", padx=(10, 0))

        mv = ttk.LabelFrame(frm, text="移动参数", padding=10)
        mv.grid(row=3, column=0, sticky="ew", pady=(10, 0))
        ttk.Label(mv, text="移动速度").grid(row=0, column=0, sticky="w")
        ttk.Entry(mv, textvariable=self.comfort_speed_var, width=10).grid(row=0, column=1, sticky="w", padx=(10, 0))
        ttk.Label(mv, text="过渡区域").grid(row=0, column=2, sticky="w", padx=(20, 0))
        ttk.Entry(mv, textvariable=self.comfort_zone_var, width=10).grid(row=0, column=3, sticky="w", padx=(10, 0))

        btns = ttk.Frame(frm)
        btns.grid(row=4, column=0, sticky="ew", pady=(10, 0))
        ttk.Button(btns, text="关闭", command=lambda: self._comfort_params_on_close(win)).grid(row=0, column=1, sticky="e")

    def _comfort_params_on_close(self, win: tk.Toplevel) -> None:
        self._comfort_params_window = None
        win.destroy()

    # ---------- arm joints poll ----------
    def _arm_joint_poll(self) -> None:
        # 优先从 /joint_states 更新（实时、无 service 往返）
        try:
            ros = self._ensure_ros()
            deg = ros.get_latest_joint_deg(max_age_s=1.5)
            if deg is not None and len(deg) == 7:
                cnt, ts = ros.get_joint_topic_diag()
                age_ms = max(0.0, (time.time() - float(ts)) * 1000.0) if ts > 0 else 1e9
                txt = "joints(deg)[topic]: " + ", ".join([f"{v:.1f}" for v in deg]) + f" | age={age_ms:.0f}ms cnt={cnt}"
                self.arm_joint_status_var.set(txt)
                self._arm_joint_poll_fail_cnt = 0
            else:
                self._arm_joint_poll_fail_cnt += 1
                if self._arm_joint_poll_fail_cnt >= 25:
                    cnt, ts = ros.get_joint_topic_diag()
                    self.arm_joint_status_var.set(f"joints(deg): (no /joint_states) cnt={cnt} last_ts={ts:.3f}")
        except Exception:
            self._arm_joint_poll_fail_cnt += 1
        # UI 文本刷新不要过慢，否则看起来像状态卡住（即使 topic 本身是 20~50Hz）
        self.root.after(50, self._arm_joint_poll)

    # ---------- xCoreSDK drag (direct SDK, like drag_example.py) ----------
    def _xcore_import(self):
        if self._xcore_mod is not None:
            return self._xcore_mod
        _ensure_xcoresdk_on_syspath(self.ws_root)
        # same as drag_example.py: Linux -> Release.linux.xCoreSDK_python
        from Release.linux import xCoreSDK_python  # noqa: WPS433

        self._xcore_mod = xCoreSDK_python
        return self._xcore_mod

    def _xcore_get_robot(self):
        if self._xcore_robot is not None:
            return self._xcore_robot
        xcore = self._xcore_import()
        ip = (self.arm_robot_ip_var.get() or "").strip()
        cls = (self.arm_robot_class_var.get() or "xMateErProRobot").strip()
        if not ip:
            raise RuntimeError("robot_ip 为空")

        # best-effort bind local ip if SDK supports it (optional)
        local_ip = (self.arm_local_ip_var.get() or "").strip()
        if local_ip:
            os.environ["DEXBOT_XCORE_LOCAL_IP"] = local_ip

        robot_ctor = getattr(xcore, cls, None)
        if robot_ctor is None:
            raise RuntimeError(f"未知 robot class: {cls}")
        self._xcore_robot = robot_ctor(ip)
        self._xcore_ec = {}
        return self._xcore_robot

    def drag_enable(self) -> None:
        def worker() -> None:
            try:
                robot = self._xcore_get_robot()
                xcore = self._xcore_import()
                ec: dict = {}

                # same precondition as drag_example.py
                robot.setMotionControlMode(xcore.MotionControlMode.NrtCommandMode, ec)
                robot.setOperateMode(xcore.OperateMode.manual, ec)
                robot.setPowerState(False, ec)
                robot.moveReset(ec)

                # try combinations like drag_example.py
                trials = [
                    (xcore.DragParameterSpace.cartesianSpace, xcore.DragParameterType.freely, True),
                    (xcore.DragParameterSpace.cartesianSpace, xcore.DragParameterType.freely, False),
                    (xcore.DragParameterSpace.jointSpace, xcore.DragParameterType.freely, True),
                    (xcore.DragParameterSpace.jointSpace, xcore.DragParameterType.freely, False),
                ]
                last_msg = ""
                for space, drag_type, enable_btn in trials:
                    tmp = {}
                    robot.enableDrag(space, drag_type, tmp, enable_btn)
                    if tmp.get("ec", -1) == 0:
                        self.root.after(0, lambda: self.arm_status_var.set("arm: drag enabled"))
                        return
                    last_msg = str(tmp.get("message", "enableDrag failed"))
                raise RuntimeError(last_msg or "enableDrag failed")
            except Exception as e:
                self.root.after(0, lambda err=str(e): self.arm_status_var.set(f"arm: drag enable failed ({err})"))

        self.arm_status_var.set("arm: enabling drag ...")
        threading.Thread(target=worker, daemon=True).start()

    def drag_disable(self) -> None:
        def worker() -> None:
            try:
                robot = self._xcore_get_robot()
                ec: dict = {}
                robot.disableDrag(ec)
                self.root.after(0, lambda: self.arm_status_var.set("arm: drag disabled"))
            except Exception as e:
                self.root.after(0, lambda err=str(e): self.arm_status_var.set(f"arm: drag disable failed ({err})"))

        self.arm_status_var.set("arm: disabling drag ...")
        threading.Thread(target=worker, daemon=True).start()

    def drag_record_start(self) -> None:
        def worker() -> None:
            try:
                robot = self._xcore_get_robot()
                ec: dict = {}
                robot.startRecordPath(10, ec)
                self.root.after(0, lambda: self.arm_status_var.set("arm: drag record started"))
            except Exception as e:
                self.root.after(0, lambda err=str(e): self.arm_status_var.set(f"arm: record start failed ({err})"))

        self.arm_status_var.set("arm: start record ...")
        threading.Thread(target=worker, daemon=True).start()

    def drag_record_stop(self) -> None:
        def worker() -> None:
            try:
                robot = self._xcore_get_robot()
                ec: dict = {}
                robot.stopRecordPath(ec)
                self.root.after(0, lambda: self.arm_status_var.set("arm: drag record stopped"))
            except Exception as e:
                self.root.after(0, lambda err=str(e): self.arm_status_var.set(f"arm: record stop failed ({err})"))

        self.arm_status_var.set("arm: stop record ...")
        threading.Thread(target=worker, daemon=True).start()

    def drag_record_save(self) -> None:
        name = (self.arm_drag_path_name_var.get() or "").strip()
        if not name:
            self.arm_status_var.set("arm: empty path name")
            return

        def worker() -> None:
            try:
                robot = self._xcore_get_robot()
                ec: dict = {}
                robot.saveRecordPath(name, ec)
                self.root.after(0, lambda: self.arm_status_var.set(f"arm: saved path {name}"))
            except Exception as e:
                self.root.after(0, lambda err=str(e): self.arm_status_var.set(f"arm: record save failed ({err})"))

        self.arm_status_var.set(f"arm: saving path {name} ...")
        threading.Thread(target=worker, daemon=True).start()

    def drag_record_cancel(self) -> None:
        def worker() -> None:
            try:
                robot = self._xcore_get_robot()
                ec: dict = {}
                robot.cancelRecordPath(ec)
                self.root.after(0, lambda: self.arm_status_var.set("arm: record canceled"))
            except Exception as e:
                self.root.after(0, lambda err=str(e): self.arm_status_var.set(f"arm: record cancel failed ({err})"))

        self.arm_status_var.set("arm: cancel record ...")
        threading.Thread(target=worker, daemon=True).start()

    def save_pose(self) -> None:
        try:
            angles = [clamp(self.slider_vars[j].get()) for j in self._hand_joints()]
            note = self.note_var.get().strip() or None
            out = self._next_pose_path()
            payload = {
                "model": self._hand_model().upper(),
                "side": self._side_normalized(),
                "iface": self.iface_var.get().strip() or "can0",
                "angles": [float(x) for x in angles],
                "joint_order": list(self._hand_joints()),
                "saved_at_unix": time.time(),
                "note": note,
            }
            out.parent.mkdir(parents=True, exist_ok=True)
            with open(out, "w", encoding="utf-8") as f:
                json.dump(payload, f, indent=2, ensure_ascii=False)
            self._refresh_pose_list()
            self.status_var.set(f"saved {out.name}")
        except Exception as e:
            self.status_var.set(f"save failed: {e}")
            messagebox.showerror("Save failed", str(e))

    def load_pose_to_sliders(self) -> None:
        p = self._selected_pose_path()
        if p is None:
            messagebox.showinfo("Load", "请选择一个 pose 文件")
            return
        try:
            pf = PoseFile.load(p, self._hand_dof())
            for j, v in zip(self._hand_joints(), pf.angles):
                self.slider_vars[j].set(clamp(v))
            self.status_var.set(f"loaded {p.name}")
        except Exception as e:
            self.status_var.set(f"load failed: {e}")
            messagebox.showerror("Load failed", str(e))

    def load_and_apply(self) -> None:
        self.load_pose_to_sliders()
        self.apply_angles()

    def _apply_hand_pose_path(self, path: Path) -> None:
        pf = PoseFile.load(path, self._hand_dof())
        if self.hand is None:
            raise RuntimeError("手部未连接：请先 Connect")
        angles = [clamp(v) for v in pf.angles]
        self.root.after(
            0,
            lambda vals=tuple(angles): [
                self.slider_vars[j].set(v) for j, v in zip(self._hand_joints(), vals)
            ],
        )
        self._bus_quiet_begin()
        try:
            self._send_hand_torque_preset()
            self.hand.angle.set_angles(angles)
            settle = max(0.0, float(self.settle_ms_var.get())) / 1000.0
            if settle > 0:
                time.sleep(settle)
        finally:
            self._bus_quiet_end()

    def _register_remote_hand_topics(self) -> None:
        """注册 /<side>/hand/exec_pose (sub) 与 /<side>/hand/exec_status (pub)。

        side 取 DEXBOT_HAND_SIDE 环境变量（启动脚本注入），缺省退化到当前 GUI 的 side。
        topic 设计为绝对路径，左右 GUI 各自独占自己的 side 命名空间，互不冲突。
        外部脚本（如 tools/dual_arm_slice_handoff.py）publish 一个 std_msgs/String
        到 exec_pose（payload 为 pose 名，如 'pose_005' 或 'right_catch'），本 GUI 在
        Tk 主线程里调 _apply_hand_pose_path，完成后 publish 'OK <name>' 或
        'ERR <name>: <reason>' 到 exec_status。这样能让协作脚本"借"本 GUI 进程已经
        持有的 CAN 通道执行手 pose，避免另开 SDK 实例造成 CAN 抢占。
        """
        if getattr(self, "_remote_hand_topics_done", False):
            return
        side_raw = os.environ.get("DEXBOT_HAND_SIDE") or self._side_normalized() or ""
        side = side_raw.strip().lower() or "default"
        try:
            from std_msgs.msg import String  # noqa: WPS433
        except Exception as e:
            print(
                f"[arm_hand_gui] remote hand topics disabled (std_msgs missing): {e}",
                flush=True,
            )
            return
        try:
            ros = self._ensure_ros()
        except Exception as e:
            print(
                f"[arm_hand_gui] remote hand topics disabled (ROS bridge init failed): {e}",
                flush=True,
            )
            return
        self._remote_hand_pub = ros.node.create_publisher(
            String, f"/{side}/hand/exec_status", 10
        )

        def _on_remote_hand_pose(msg: String) -> None:
            name = (getattr(msg, "data", "") or "").strip()
            if not name:
                return
            self.root.after(0, lambda n=name: self._handle_remote_hand_pose(n))

        self._remote_hand_sub = ros.node.create_subscription(
            String, f"/{side}/hand/exec_pose", _on_remote_hand_pose, 10
        )
        self._remote_hand_topics_done = True
        print(
            f"[arm_hand_gui] remote hand topics ready: "
            f"sub=/{side}/hand/exec_pose  pub=/{side}/hand/exec_status",
            flush=True,
        )

    def _register_slice_broadcast_topics(self) -> None:
        """注册 /<side>/slice/{anchor,params,state} (pub)。

        外部协作脚本（如 tools/dual_arm_slice_handoff.py）订阅这三个话题，可以拿到
        真实 anchor 和当前切片参数，避免与 GUI 的状态漂移。
          - /<side>/slice/anchor  (geometry_msgs/PoseStamped) : 启动时 anchor_0 实际值
          - /<side>/slice/params  (std_msgs/String, JSON)     : drag_x/depth_y/step_z/cycles/cut_duration_s
          - /<side>/slice/state   (std_msgs/String)           : 'started' / 'done' / 'aborted'
        """
        if getattr(self, "_slice_broadcast_done", False):
            return
        side_raw = os.environ.get("DEXBOT_HAND_SIDE") or self._side_normalized() or ""
        side = side_raw.strip().lower() or "default"
        try:
            from std_msgs.msg import String  # noqa: WPS433
        except Exception as e:
            print(
                f"[arm_hand_gui] slice broadcast disabled (std_msgs missing): {e}",
                flush=True,
            )
            return
        try:
            ros = self._ensure_ros()
        except Exception as e:
            print(
                f"[arm_hand_gui] slice broadcast disabled (ROS bridge init failed): {e}",
                flush=True,
            )
            return
        self._slice_anchor_pub = ros.node.create_publisher(
            ros.PoseStamped, f"/{side}/slice/anchor", 10
        )
        self._slice_params_pub = ros.node.create_publisher(
            String, f"/{side}/slice/params", 10
        )
        self._slice_state_pub = ros.node.create_publisher(
            String, f"/{side}/slice/state", 10
        )
        self._slice_side_for_topics = side
        self._slice_broadcast_done = True
        print(
            f"[arm_hand_gui] slice broadcast topics ready: "
            f"pub=/{side}/slice/anchor  /{side}/slice/params  /{side}/slice/state",
            flush=True,
        )

    def _slice_publish_anchor(self, anchor6: list[float]) -> None:
        """发布 anchor_0 真实 Cartesian。失败不影响 slice 主流程。"""
        pub = getattr(self, "_slice_anchor_pub", None)
        if pub is None:
            return
        try:
            ros = self._ensure_ros()
            ps = ros.PoseStamped()
            try:
                ps.header.stamp = ros.node.get_clock().now().to_msg()
            except Exception:
                pass
            ps.header.frame_id = "base"
            ps.pose = self._pose6_to_geometry_pose(anchor6)
            pub.publish(ps)
        except Exception as e:
            print(f"[arm_hand_gui] slice anchor publish failed: {e}", flush=True)

    def _slice_publish_params(self, params: dict) -> None:
        pub = getattr(self, "_slice_params_pub", None)
        if pub is None:
            return
        try:
            from std_msgs.msg import String  # noqa: WPS433
            import json as _json  # noqa: WPS433
            m = String()
            m.data = _json.dumps(params, ensure_ascii=False)
            pub.publish(m)
        except Exception as e:
            print(f"[arm_hand_gui] slice params publish failed: {e}", flush=True)

    def _slice_publish_state(self, state: str) -> None:
        pub = getattr(self, "_slice_state_pub", None)
        if pub is None:
            return
        try:
            from std_msgs.msg import String  # noqa: WPS433
            m = String()
            m.data = str(state)
            pub.publish(m)
        except Exception as e:
            print(f"[arm_hand_gui] slice state publish failed: {e}", flush=True)

    def _handle_remote_hand_pose(self, name: str) -> None:
        """收到外部 exec_pose 请求 → 在 Tk 主线程查文件 + apply + publish 状态。"""
        try:
            from std_msgs.msg import String  # noqa: WPS433
        except Exception:
            return
        pub = getattr(self, "_remote_hand_pub", None)

        def _publish(text: str) -> None:
            if pub is None:
                return
            try:
                m = String()
                m.data = text
                pub.publish(m)
            except Exception:
                pass

        try:
            tried: list[Path] = []
            stems = [name]
            if not name.startswith("pose_"):
                stems.append(f"pose_{name}")
            tail = name.split("_", 1)[1] if name.startswith("pose_") else name
            tail_clean = tail.lstrip("0") or tail
            if tail_clean and tail_clean != tail:
                stems.append(f"pose_{tail_clean}")
            seen: set[str] = set()
            unique_stems: list[str] = []
            for s in stems:
                if s not in seen:
                    seen.add(s)
                    unique_stems.append(s)
            path: Path | None = None
            for stem in unique_stems:
                cand = self._pose_dir() / f"{stem}.json"
                tried.append(cand)
                if cand.is_file():
                    path = cand
                    break
            if path is None:
                tried_names = ", ".join(p.name for p in tried)
                raise RuntimeError(f"pose file not found, tried: {tried_names}")
            if self.hand is None:
                raise RuntimeError("hand not connected; please Connect in GUI first")
            self._apply_hand_pose_path(path)
            _publish(f"OK {path.stem}")
            try:
                self.status_var.set(f"remote hand: applied {path.stem}")
            except Exception:
                pass
        except Exception as e:
            _publish(f"ERR {name}: {e}")
            try:
                self.status_var.set(f"remote hand: failed {name} ({e})")
            except Exception:
                pass

    def delete_pose(self) -> None:
        p = self._selected_pose_path()
        if p is None:
            messagebox.showinfo("Delete", "请选择一个 pose 文件")
            return
        if not messagebox.askyesno("Confirm delete", f"删除 {p.name} ?"):
            return
        try:
            os.remove(p)
            self._refresh_pose_list()
            self.status_var.set(f"deleted {p.name}")
        except Exception as e:
            self.status_var.set(f"delete failed: {e}")
            messagebox.showerror("Delete failed", str(e))

    # ---------- arm via ROS2 services ----------
    def _default_bank_path(self) -> Path:
        side = self._side_normalized()
        # 使用你本机常见路径；可在 UI 里改
        return self.ws_root / f"joint_pose_bank_{side}.json"

    def _update_window_title(self) -> None:
        """把当前 side / bank 文件名写进窗口标题，便于多实例分辨。"""
        try:
            side = self._side_normalized().upper()
        except Exception:
            side = "?"
        try:
            bank_name = Path(self.arm_bank_file_var.get()).name
        except Exception:
            bank_name = "?"
        try:
            self.root.title(f"Arm + Hand GUI  [{side}]  bank={bank_name}")
        except Exception:
            pass

    def _on_side_change(self) -> None:
        """side combobox 改动 → 同步 arm bank 默认路径 + 刷新 hand pose 列表 + 标题。"""
        new_default = str(self._default_bank_path())
        try:
            cur = self.arm_bank_file_var.get().strip()
        except Exception:
            cur = ""
        if (not cur) or cur == self._last_default_bank_path:
            self.arm_bank_file_var.set(new_default)
        self._last_default_bank_path = new_default
        try:
            self._refresh_pose_list()
        except Exception:
            pass
        self._update_window_title()

    def _ensure_ros(self) -> RosServiceBridge:
        if self.ros is not None:
            return self.ros
        try:
            self.ros = RosServiceBridge()
            return self.ros
        except Exception as e:
            raise RuntimeError(
                "ROS2 client 初始化失败。请确认已 source install/setup.bash，且当前环境能 import rclpy / dexbot_interfaces_low。"
            ) from e

    def _arm_speed_factor(self) -> float:
        # UI: 0~100 -> service: 0~1
        try:
            return max(0.0, min(1.0, float(self.arm_speed_var.get()) / 100.0))
        except Exception:
            return 0.0

    def _prepare_arm_for_ros_motion(self, ros: RosServiceBridge) -> None:
        """若曾用本机 SDK 开过拖拽，会与 controller_node 的 MoveJ 冲突；执行前先关拖拽并尝试上电自动模式。"""
        try:
            if self._xcore_robot is not None:
                ec: dict = {}
                self._xcore_robot.disableDrag(ec)
        except Exception:
            pass
        try:
            if ros.cli_enable.wait_for_service(timeout_sec=2.0):
                req = ros.EnableArm.Request()
                req.enable = True
                resp = ros.call(ros.cli_enable, req, timeout_s=10.0)
                if not getattr(resp, "success", False):
                    pass  # 可能已上电，忽略
        except Exception:
            pass

    def arm_enable(self, enable: bool) -> None:
        def worker() -> None:
            try:
                ros = self._ensure_ros()
                if not ros.cli_enable.wait_for_service(timeout_sec=2.0):
                    raise RuntimeError("service /robot/enable_arm not available")
                req = ros.EnableArm.Request()
                req.enable = bool(enable)
                resp = ros.call(ros.cli_enable, req, timeout_s=5.0)
                if not getattr(resp, "success", False):
                    raise RuntimeError(getattr(resp, "message", "enable_arm failed"))
                self.root.after(0, lambda: self.arm_status_var.set(f"arm: {'enabled' if enable else 'disabled'}"))
            except Exception as e:
                self.root.after(0, lambda err=str(e): self.arm_status_var.set(f"arm: enable failed ({err})"))

        self.arm_status_var.set(f"arm: {'enabling' if enable else 'disabling'} ...")
        threading.Thread(target=worker, daemon=True).start()

    def arm_estop(self, enable: bool) -> None:
        def worker() -> None:
            try:
                ros = self._ensure_ros()
                if not ros.cli_estop.wait_for_service(timeout_sec=2.0):
                    raise RuntimeError("service /robot/emergency_stop not available")
                req = ros.EmergencyStop.Request()
                req.enable = bool(enable)
                resp = ros.call(ros.cli_estop, req, timeout_s=5.0)
                if not getattr(resp, "success", False):
                    raise RuntimeError(getattr(resp, "message", "emergency_stop failed"))
                self.root.after(0, lambda: self.arm_status_var.set(f"arm: {'estop' if enable else 'recovered'}"))
            except Exception as e:
                self.root.after(0, lambda err=str(e): self.arm_status_var.set(f"arm: estop failed ({err})"))

        self.arm_status_var.set(f"arm: {'STOPPING' if enable else 'recovering'} ...")
        threading.Thread(target=worker, daemon=True).start()

    def arm_clear_errors(self) -> None:
        def worker() -> None:
            try:
                ros = self._ensure_ros()
                if not ros.cli_clear.wait_for_service(timeout_sec=2.0):
                    raise RuntimeError("service /robot/clear_errors not available")
                req = ros.ClearErrors.Request()
                resp = ros.call(ros.cli_clear, req, timeout_s=8.0)
                if not getattr(resp, "success", False):
                    raise RuntimeError(getattr(resp, "message", "clear_errors failed"))
                self.root.after(0, lambda: self.arm_status_var.set("arm: fault cleared"))
            except Exception as e:
                self.root.after(0, lambda err=str(e): self.arm_status_var.set(f"arm: clear fault failed ({err})"))

        self.arm_status_var.set("arm: clearing faults ...")
        threading.Thread(target=worker, daemon=True).start()

    def arm_collision(self, enable: bool) -> None:
        def worker() -> None:
            try:
                ros = self._ensure_ros()
                if not ros.cli_collision.wait_for_service(timeout_sec=2.0):
                    raise RuntimeError("service /robot/set_collision_detection not available")
                req = ros.SetCollisionDetection.Request()
                req.enable = bool(enable)
                req.fallback = 0.0
                req.sensitivity = []
                req.behaviour = ""
                resp = ros.call(ros.cli_collision, req, timeout_s=5.0)
                if not getattr(resp, "success", False):
                    raise RuntimeError(getattr(resp, "message", "collision toggle failed"))
                self.root.after(0, lambda: self.arm_status_var.set(f"arm: collision {'ON' if enable else 'OFF'}"))
            except Exception as e:
                self.root.after(0, lambda err=str(e): self.arm_status_var.set(f"arm: collision failed ({err})"))

        self.arm_status_var.set(f"arm: collision {'ON' if enable else 'OFF'} ...")
        threading.Thread(target=worker, daemon=True).start()

    def arm_list(self) -> None:
        try:
            bank = _load_arm_bank(Path(self.arm_bank_file_var.get()).expanduser())
            self.arm_status_var.set(f"arm: bank poses={len(bank)}")
        except Exception as e:
            self.arm_status_var.set(f"arm: list failed ({e})")

    def _arm_state_pose6(self, ros: RosServiceBridge) -> list[float]:
        if not ros.wait_clients([ros.cli_state], timeout_s=5.0):
            raise RuntimeError("等待 /robot/get_state 超时")
        req = ros.GetRobotState.Request()
        resp = ros.call(ros.cli_state, req, timeout_s=3.0)
        if not getattr(resp, "success", False):
            raise RuntimeError(getattr(resp, "message", "get_state failed"))
        return _pose_dict_to_pose6(_pose_msg_to_dict(resp.cartesian_pose))

    # ---- arm record / cartesian jog 共用的 pose 源 ----
    # 两路接口（arm_record 的 `arm_bank` 模式、arm_world_nudge）都通过这一个 helper 拿"当前 flange pose"，
    # 时效阈值统一为 ROS_POSE_TOPIC_MAX_AGE_S。
    ROS_POSE_TOPIC_MAX_AGE_S = 1.2

    def _arm_get_current_pose6(self, ros: RosServiceBridge) -> list[float]:
        """严格与 `arm_record`（arm_bank 模式）同源的当前末端位姿获取。

        步骤:
          1. 先读 /robot/cartesian_pose 订阅缓存（和 Record 同源，也和 ros2 topic echo 一致）。
             该话题由 xcore_controller_node 直接用 xCore 后台 100Hz UDP pump 的
             TCP pose 缓存发布，**不**经过"过时→回退运动目标缓存"的 防抖逻辑，代表机器人真实位置。
          2. 话题超时才退路到 /robot/get_state 服务（与 Record 失败兜底一致）。
        """
        pose6 = ros.get_latest_cart_pose6(max_age_s=self.ROS_POSE_TOPIC_MAX_AGE_S)
        if pose6 is not None and len(pose6) == 6:
            return [float(v) for v in pose6]

        # 与 arm_record 完全一致的 service fallback
        try:
            return self._arm_state_pose6(ros)
        except Exception as e:
            raise RuntimeError(
                "未收到新鲜 /robot/cartesian_pose（>"
                f"{self.ROS_POSE_TOPIC_MAX_AGE_S:.1f}s），/robot/get_state 也不可用：{e}"
            )

    def arm_world_nudge(self, axis: str, direction: int) -> None:
        axis = str(axis).strip().lower()
        if axis not in ("x", "y", "z"):
            self.arm_world_status_var.set(f"world_jog: invalid axis={axis}")
            return
        sign = 1 if int(direction) >= 0 else -1

        def worker() -> None:
            try:
                with self._arm_motion_lock:
                    ros = self._ensure_ros()
                    if not ros.wait_clients([ros.cli_rt_segment], timeout_s=5.0):
                        raise RuntimeError("等待 /robot/move_rt_cartesian_segment 超时")

                    cur = self._arm_get_current_pose6(ros)
                    target = list(cur)
                    try:
                        step_mm = max(0.1, float(self.arm_world_step_mm_var.get()))
                    except Exception:
                        step_mm = 2.0
                    step_m = float(step_mm) / 1000.0
                    axis_idx = {"x": 0, "y": 1, "z": 2}[axis]
                    target[axis_idx] = float(target[axis_idx]) + float(sign) * step_m

                    try:
                        speed_scale = max(
                            0.05, min(3.0, float(self.arm_world_speed_scale_var.get()))
                        )
                    except Exception:
                        speed_scale = 0.35
                    try:
                        max_lin_v = max(0.0, float(self.arm_world_max_lin_v_var.get()))
                    except Exception:
                        max_lin_v = 0.06
                    try:
                        max_ang_v = max(0.0, float(self.arm_world_max_ang_v_var.get()))
                    except Exception:
                        max_ang_v = 0.30

                    req = ros.MoveRtCartesianSegment.Request()
                    req.target_pose = self._pose6_to_geometry_pose(target)
                    req.duration_s = 0.0
                    req.speed_scale = float(speed_scale)
                    req.max_linear_velocity = float(max_lin_v)
                    req.max_angular_velocity = float(max_ang_v)
                    use_imp = bool(self.arm_world_use_impedance_var.get())
                    req.use_impedance = use_imp
                    req.stiffness = [3000.0, 3000.0, 1500.0, 200.0, 200.0, 200.0] if use_imp else []

                    resp = ros.call(ros.cli_rt_segment, req, timeout_s=12.0)
                    if resp is None:
                        raise RuntimeError("move_rt_cartesian_segment 超时")
                    if not getattr(resp, "success", False):
                        raise RuntimeError(getattr(resp, "message", "RT segment failed"))

                    self.root.after(
                        0,
                        lambda t=target, a=axis, s=sign: self.arm_world_status_var.set(
                            f"world_jog: {a}{'+' if s > 0 else '-'} ok "
                            f"-> ({t[0]:.4f}, {t[1]:.4f}, {t[2]:.4f})"
                        ),
                    )
            except Exception as e:
                self.root.after(
                    0, lambda err=str(e): self.arm_world_status_var.set(f"world_jog: failed ({err})")
                )

        self.arm_world_status_var.set(
            f"world_jog: moving {axis}{'+' if sign > 0 else '-'} "
            f"(impedance={'on' if self.arm_world_use_impedance_var.get() else 'off'}) ..."
        )
        threading.Thread(target=worker, daemon=True).start()

    def arm_world_toggle_impedance(self) -> None:
        enabled = not bool(self.arm_world_use_impedance_var.get())
        self.arm_world_use_impedance_var.set(enabled)
        self.arm_world_imp_btn_var.set(f"Impedance: {'ON' if enabled else 'OFF'}")
        self.arm_world_status_var.set(
            f"world_jog: impedance {'enabled' if enabled else 'disabled'}"
        )

    def _servo_publish_target(self, ros: RosServiceBridge, pose6: list[float]) -> None:
        if not hasattr(self, "_servo_pub_count"):
            self._servo_pub_count = 0
        self._servo_pub_count += 1
        msg = ros.PoseStamped()
        msg.header.stamp = ros.node.get_clock().now().to_msg()
        msg.header.frame_id = "flangeInBase"
        msg.pose.position.x = float(pose6[0])
        msg.pose.position.y = float(pose6[1])
        msg.pose.position.z = float(pose6[2])
        quat = R.from_euler("xyz", [float(pose6[3]), float(pose6[4]), float(pose6[5])]).as_quat()
        msg.pose.orientation.x = float(quat[0])
        msg.pose.orientation.y = float(quat[1])
        msg.pose.orientation.z = float(quat[2])
        msg.pose.orientation.w = float(quat[3])
        ros.pub_servo_target.publish(msg)
        if self._servo_pub_count <= 5 or self._servo_pub_count % 50 == 0:
            print(f"[SERVO_PUB] #{self._servo_pub_count} pose6={[round(v,4) for v in pose6]}", flush=True)

    def _servo_thread_alive(self) -> bool:
        t = self._servo_thread
        return t is not None and t.is_alive()

    def _servo_stop_backend(self, ros: RosServiceBridge, *, pause_motion: bool) -> None:
        if ros.wait_clients([ros.cli_servo_stop], timeout_s=2.0):
            resp = ros.call(
                ros.cli_servo_stop,
                ros.StopRtCartesianStream.Request(),
                timeout_s=2.0,
            )
            if not getattr(resp, "success", False):
                raise RuntimeError(getattr(resp, "message", "stop_rt_cartesian_stream failed"))
        if pause_motion and ros.wait_clients([ros.cli_stop_motion], timeout_s=2.0):
            resp = ros.call(
                ros.cli_stop_motion,
                ros.StopMotion.Request(),
                timeout_s=3.0,
            )
            if not getattr(resp, "success", False):
                raise RuntimeError(getattr(resp, "message", "stop_motion failed"))

    def eye_on_base_clear(self) -> None:
        """清空 eye_on_base JSON 中的关节列表。"""
        path = Path(self.eye_on_base_file_var.get()).expanduser()
        if not messagebox.askyesno(
            "确认清空",
            f"将清空手眼 replay 关节列表（不影响 arm bank）：\n{path}",
        ):
            return
        try:
            arm_type = self._side_normalized()
            out = {
                "version": 1,
                "schema": "dexbot_hand_eye_replay_v1",
                "arm_type": arm_type,
                "tcp_pose_coord_mode": "base",
                "poses_joint_rad": [],
                "poses_joint_deg": [],
                "n_poses": 0,
            }
            path.parent.mkdir(parents=True, exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                json.dump(out, f, ensure_ascii=False, indent=2)
            self.arm_status_var.set(f"eye_on_base: 已清空 {path.name}")
        except Exception as e:
            messagebox.showerror("清空失败", str(e))
            self.arm_status_var.set(f"eye_on_base: clear failed ({e})")

    def arm_record(self) -> None:
        """Record 优先用 GUI 已订阅的 topic（与 ros2 topic echo 同源）：

        - 关节：/joint_states（由 xcore_controller_node 发布，源为 UDP/API 直读，不经「过时回退缓存」）
        - 末端：/robot/cartesian_pose（同上）
        二者均在时效内才采用；否则整单回退 /robot/get_state（其关节亦优先直读，与 eye_on_base 无关）。
        """

        def worker() -> None:
            try:
                ros = self._ensure_ros()
                mode = (self.arm_record_mode_var.get() or "arm_bank").strip()

                # 和 _arm_get_current_pose6（cartesian jog）一致的时效阈值。
                topic_age_s = self.ROS_POSE_TOPIC_MAX_AGE_S
                jr = ros.get_latest_joint_rad(max_age_s=topic_age_s)
                pose6 = ros.get_latest_cart_pose6(max_age_s=topic_age_s)

                joints: list[float] | None = None
                pose_dict = None
                src = "get_state"

                if jr is not None and len(jr) == 7:
                    joints = jr
                if pose6 is not None and len(pose6) == 6:
                    pose_dict = _pose6_to_pose_dict(pose6)

                if mode == "eye_on_base":
                    if joints is None:
                        if not ros.wait_clients([ros.cli_state], timeout_s=5.0):
                            raise RuntimeError("等待 /robot/get_state 超时")
                        req = ros.GetRobotState.Request()
                        resp = ros.call(ros.cli_state, req, timeout_s=3.0)
                        if not getattr(resp, "success", False):
                            raise RuntimeError(getattr(resp, "message", "get_state failed"))
                        joints = list(getattr(resp, "joint_positions", []))
                        src = "get_state"
                    else:
                        src = "joint_states"
                    if len(joints) != 7:
                        raise RuntimeError(f"joint_positions 长度异常: {len(joints)} (期望 7)")
                    out_path = Path(self.eye_on_base_file_var.get()).expanduser()
                    n = _append_eye_on_base_replay_file(
                        out_path, joints, arm_type=self._side_normalized()
                    )

                    def ui_eye() -> None:
                        self.arm_status_var.set(
                            f"eye_on_base: 已追加第 {n} 组 ({src}) -> {out_path.name}"
                        )

                    self.root.after(0, ui_eye)
                    return

                # arm_bank：关节+笛卡尔需成对；仅当两路 topic 都新鲜时采用，否则整单服务
                if joints is None or pose_dict is None:
                    if not ros.wait_clients([ros.cli_state], timeout_s=5.0):
                        raise RuntimeError("等待 /robot/get_state 超时")
                    req = ros.GetRobotState.Request()
                    resp = ros.call(ros.cli_state, req, timeout_s=3.0)
                    if not getattr(resp, "success", False):
                        raise RuntimeError(getattr(resp, "message", "get_state failed"))
                    joints = list(getattr(resp, "joint_positions", []))
                    if len(joints) != 7:
                        raise RuntimeError(f"joint_positions 长度异常: {len(joints)} (期望 7)")
                    pose_dict = _pose_msg_to_dict(resp.cartesian_pose)
                    src = "get_state"
                else:
                    src = "topics(/joint_states+/robot/cartesian_pose)"

                path = Path(self.arm_bank_file_var.get()).expanduser()
                bank = _load_arm_bank(path)
                pid = _next_arm_id(bank)
                bank[pid] = _make_arm_bank_record(
                    joints,
                    pose_dict,
                    saved_at_unix=time.time(),
                )
                _save_arm_bank(path, bank)

                def ui_ok() -> None:
                    self.arm_selected_id_var.set(pid)
                    self.arm_status_var.set(f"arm: recorded id={pid} [{src}]")
                    self._arm_refresh_ids()
                    self._arm_select_id(pid)

                self.root.after(0, ui_ok)
            except Exception as e:
                self.root.after(0, lambda err=str(e): self.arm_status_var.set(f"arm: record failed ({err})"))

        self.arm_status_var.set("arm: recording...")
        threading.Thread(target=worker, daemon=True).start()

    def arm_servo_stop(self) -> None:
        """Servo Stop：通知段间循环退出 + 调 /robot/stop_motion 让当前 RT 段尽快结束。"""
        self._servo_stop_evt.set()

        def worker() -> None:
            try:
                ros = self._ensure_ros()
                if ros.cli_stop_motion.wait_for_service(timeout_sec=1.0):
                    try:
                        ros.call(ros.cli_stop_motion, ros.StopMotion.Request(), timeout_s=1.5)
                    except Exception:
                        pass
                self.root.after(0, lambda: self.arm_servo_status_var.set("servo: stop requested"))
                self.root.after(0, lambda: self.arm_status_var.set("arm: servo stop requested"))
            except Exception as e:
                self.root.after(0, lambda err=str(e): self.arm_servo_status_var.set(f"servo: stop failed ({err})"))

        threading.Thread(target=worker, daemon=True).start()

    def arm_servo_start(self) -> None:
        """Servo Mode：连续多个 arm bank 路点合并为一次 /robot/move_rt_cartesian_path（折线匀速、中间不停）。

        - 若 sequence 中只有 arm id（如 6,7,8）→ 单条 RT 折线，不会在 7 处停顿
        - 混入 hand pose 时，在 hand 处拆段：hand 前的一段 arm 走 path，再执行手，再继续
        - 单个 arm id 仍走 /robot/move_rt_cartesian_segment
        """
        seq_s = (self.arm_servo_seq_var.get() or "").strip()
        tokens = _parse_seq(seq_s)
        if not tokens:
            self.arm_servo_status_var.set("servo: empty seq")
            return
        if self._servo_thread_alive():
            self.arm_servo_status_var.set("servo: already running")
            return

        try:
            speed_scale = max(0.05, min(3.0, float(self.arm_servo_speed_scale_var.get())))
        except Exception:
            speed_scale = 1.0
        try:
            max_lin_v = max(0.0, float(self.arm_servo_max_lin_v_var.get()))
        except Exception:
            max_lin_v = 0.20
        try:
            max_ang_v = max(0.0, float(self.arm_servo_max_ang_v_var.get()))
        except Exception:
            max_ang_v = 0.80
        try:
            max_accel = max(0.05, float(self.arm_servo_max_accel_var.get()))
        except Exception:
            max_accel = 0.35
        use_impedance = bool(self.arm_servo_use_impedance_var.get())
        stiffness_vec = [3000.0, 3000.0, 1500.0, 200.0, 200.0, 200.0]

        def worker() -> None:
            try:
                with self._arm_motion_lock:
                    self._servo_stop_evt.clear()
                    path = Path(self.arm_bank_file_var.get()).expanduser()
                    bank = _load_arm_bank(path)
                    pose_files = self._list_pose_files()

                    classified: list[tuple[str, str, object]] = []
                    for tok in tokens:
                        kind, value = _classify_mixed_sequence_token(
                            tok, arm_bank=bank, pose_files=pose_files
                        )
                        if kind == "arm":
                            rec = bank.get(str(value))
                            if rec is None:
                                raise RuntimeError(f"id={value} not in bank")
                            classified.append(("arm", str(value), _extract_servo_pose6_from_record(rec)))
                        else:
                            classified.append(("hand", tok, value))

                    ros = self._ensure_ros()
                    if not ros.wait_clients(
                        [ros.cli_rt_segment, ros.cli_rt_path, ros.cli_state], timeout_s=5.0
                    ):
                        raise RuntimeError("等待 RT segment/path 或 get_state 服务超时")

                    total = len(classified)
                    i = 0
                    while i < total:
                        if self._servo_stop_evt.is_set():
                            break
                        kind, label, payload = classified[i]

                        if kind == "hand":
                            next_label = classified[i + 1][1] if i + 1 < total else "end"
                            self.root.after(
                                0,
                                lambda lab=label, nxt=next_label, idx=i, n=total:
                                self.arm_servo_status_var.set(
                                    f"servo[{idx + 1}/{n}]: hand {lab} -> {nxt}"
                                ),
                            )
                            self._apply_hand_pose_path(payload)  # type: ignore[arg-type]
                            i += 1
                            continue

                        # 收集连续 arm 路点 → 一条 path（6,7,8 不停顿）
                        run_labels: list[str] = []
                        run_poses: list[list[float]] = []
                        j = i
                        while j < total and classified[j][0] == "arm":
                            run_labels.append(str(classified[j][1]))
                            run_poses.append(list(classified[j][2]))  # type: ignore[arg-type]
                            j += 1

                        if len(run_poses) >= 2:
                            labels_s = ",".join(run_labels)
                            next_after_path = (
                                str(classified[j][1]) if j < total else "end"
                            )
                            self.root.after(
                                0,
                                lambda ls=labels_s, nxt=next_after_path:
                                self.arm_servo_status_var.set(
                                    f"servo: arm path [{ls}] -> {nxt}"
                                ),
                            )
                            reqp = ros.MoveRtCartesianPath.Request()
                            reqp.waypoints = [
                                self._pose6_to_geometry_pose(p) for p in run_poses
                            ]
                            reqp.duration_s = 0.0
                            reqp.speed_scale = float(speed_scale)
                            reqp.max_linear_velocity = float(max_lin_v)
                            reqp.max_acceleration = float(max_accel)
                            reqp.max_angular_velocity = float(max_ang_v)
                            reqp.use_impedance = use_impedance
                            reqp.stiffness = list(stiffness_vec) if use_impedance else []
                            est_dur = max(3.0, 0.2 * len(run_poses) * 8.0) / max(
                                speed_scale, 0.05
                            )
                            srv_timeout = min(180.0, max(15.0, est_dur * 2.0 + 15.0))
                            print(
                                f"[SERVO] path [{labels_s}]: n={len(run_poses)} "
                                f"est_dur≈{est_dur:.1f}s speed_scale={speed_scale:.2f}",
                                flush=True,
                            )
                            resp = ros.call(ros.cli_rt_path, reqp, timeout_s=srv_timeout)
                            if resp is None:
                                raise RuntimeError(
                                    f"/move_rt_cartesian_path 超时 (path=[{labels_s}])"
                                )
                            if not getattr(resp, "success", False):
                                raise RuntimeError(
                                    f"RT path 失败 [{labels_s}]: "
                                    f"{getattr(resp, 'message', 'unknown')}"
                                )
                            print(
                                f"[SERVO] path [{labels_s}] done: "
                                f"steps={getattr(resp, 'executed_steps', 0)} "
                                f"elapsed={getattr(resp, 'elapsed_s', 0.0):.2f}s",
                                flush=True,
                            )
                            i = j
                            continue

                        # 单个 arm 路点
                        target_pose6 = list(run_poses[0])
                        lab = run_labels[0]
                        next_label = classified[i + 1][1] if i + 1 < total else "end"
                        self.root.after(
                            0,
                            lambda la=lab, nxt=next_label, idx=i, n=total:
                            self.arm_servo_status_var.set(
                                f"servo[{idx + 1}/{n}]: arm {la} -> {nxt} (RT segment)"
                            ),
                        )
                        req = ros.MoveRtCartesianSegment.Request()
                        req.target_pose = self._pose6_to_geometry_pose(target_pose6)
                        req.duration_s = 0.0
                        req.speed_scale = float(speed_scale)
                        req.max_linear_velocity = float(max_lin_v)
                        req.max_angular_velocity = float(max_ang_v)
                        req.use_impedance = use_impedance
                        req.stiffness = list(stiffness_vec) if use_impedance else []
                        try:
                            cur = ros.get_latest_cart_pose6(max_age_s=2.0)
                            if cur is None:
                                cur = self._arm_state_pose6(ros)
                            dist = math.sqrt(
                                sum(
                                    (float(target_pose6[k]) - float(cur[k])) ** 2
                                    for k in range(3)
                                )
                            )
                        except Exception:
                            dist = 0.5
                        est_dur = max(1.5, dist * 8.0) / max(speed_scale, 0.05)
                        srv_timeout = min(120.0, max(8.0, est_dur * 2.0 + 10.0))
                        print(
                            f"[SERVO] segment {lab}: dist≈{dist*1000:.0f}mm "
                            f"est_dur≈{est_dur:.1f}s speed_scale={speed_scale:.2f}",
                            flush=True,
                        )
                        resp = ros.call(ros.cli_rt_segment, req, timeout_s=srv_timeout)
                        if resp is None:
                            raise RuntimeError(f"/move_rt_cartesian_segment 调用超时 (id={lab})")
                        if not getattr(resp, "success", False):
                            raise RuntimeError(
                                f"RT 段失败 (id={lab}): {getattr(resp, 'message', 'unknown')}"
                            )
                        print(
                            f"[SERVO] segment {lab} done: steps={getattr(resp, 'executed_steps', 0)} "
                            f"elapsed={getattr(resp, 'elapsed_s', 0.0):.2f}s",
                            flush=True,
                        )
                        i += 1

                    if self._servo_stop_evt.is_set():
                        self.root.after(0, lambda: self.arm_servo_status_var.set("servo: stopped"))
                        self.root.after(0, lambda: self.arm_status_var.set("arm: servo stopped"))
                    else:
                        self.root.after(0, lambda: self.arm_servo_status_var.set("servo: done"))
                        self.root.after(0, lambda: self.arm_status_var.set("arm: servo done"))
            except Exception as e:
                import traceback
                print(f"\n[SERVO ERROR] {e}", flush=True)
                traceback.print_exc()
                self.root.after(0, lambda err=str(e): self.arm_servo_status_var.set(f"servo: failed ({err})"))
                self.root.after(0, lambda err=str(e): self.arm_status_var.set(f"arm: servo failed ({err})"))

        self.arm_servo_status_var.set(
            f"servo: starting seq={seq_s} (impedance={'on' if use_impedance else 'off'}) ..."
        )
        self.arm_status_var.set(f"arm: servo seq={seq_s} ...")
        self._servo_thread = threading.Thread(target=worker, daemon=True)
        self._servo_thread.start()

    def arm_servo_toggle_impedance(self) -> None:
        enabled = not bool(self.arm_servo_use_impedance_var.get())
        self.arm_servo_use_impedance_var.set(enabled)
        self.arm_servo_imp_btn_var.set(f"Impedance: {'ON' if enabled else 'OFF'}")
        self.arm_servo_status_var.set(
            f"servo: impedance {'enabled' if enabled else 'disabled'}"
        )

    def _slice_thread_alive(self) -> bool:
        t = self._slice_thread
        return t is not None and t.is_alive()

    def _slice_wait_interruptible(self, seconds: float) -> bool:
        sec = max(0.0, float(seconds))
        if sec <= 0.0:
            return True
        return not self._slice_stop_evt.wait(timeout=sec)

    def arm_slice_stop(self) -> None:
        self._slice_stop_evt.set()

        def worker() -> None:
            try:
                ros = self._ensure_ros()
                if ros.cli_stop_motion.wait_for_service(timeout_sec=1.0):
                    try:
                        ros.call(ros.cli_stop_motion, ros.StopMotion.Request(), timeout_s=2.0)
                    except Exception:
                        pass
            finally:
                self.root.after(0, lambda: self.arm_slice_status_var.set("slice: stop requested"))
                self.root.after(0, lambda: self.arm_status_var.set("arm: slice stop requested"))

        threading.Thread(target=worker, daemon=True).start()

    def arm_slice_start(self) -> None:
        """Slice Cycle：把全部循环展开为一条路径，单次 move_rt_cartesian_path 执行。

        关键设计（与 Servo Mode 完全一致）：
        - 进入一次 RT、握手一次 FcStart，避免多段重入触发 startMove(impedance) 被
          FcStart 拒绝→静默退化为 cartesianPosition（这是之前 GUI 多段 segment 模式
          下"开启之后不是阻抗控制 / RT 模式异常"的根因）。
        - 强制 use_impedance=True，使用默认刚度 [3000,3000,3000,300,300,300]，
          所有 corr/saw/cut_force_n/speed_scale 等均按隐藏默认值。

        三轴固定语义（不再让用户选轴，避免混淆）：
            拉切距离 = Base.X (有符号 mm)
            下切高度 = Base.Y (有符号 mm)
            切片厚度 = Base.Z (有符号 mm，循环间累加)

        每个循环（=切一片）的轨迹：
            anchor_i = anchor_0 + (0, 0, step_z * i)        # 沿 Z 走到本片起点
            cut_target_i = anchor_i + (drag_x, depth_y, 0)  # X-Y 复合：下压同时拉切
            anchor_i  → cut_target_i  → anchor_i            # 切下、回到起点
        循环间从 anchor_i 走到 anchor_{i+1}（仅沿 Z）。

        UI 仅暴露：cycles / cut_duration_s / cut_drag_x_mm / cut_depth_y_mm / step_z_mm。
        """
        if self._slice_thread_alive():
            self.arm_slice_status_var.set("slice: already running")
            return
        if self._servo_thread_alive():
            self.arm_slice_status_var.set("slice: servo running, stop it first")
            return

        try:
            cycles = max(1, int(self.arm_slice_cycles_var.get()))
            drag_x_m = float(self.arm_slice_cut_drag_x_mm_var.get()) / 1000.0
            depth_y_m = float(self.arm_slice_cut_depth_y_mm_var.get()) / 1000.0
            step_z_m = float(self.arm_slice_step_z_mm_var.get()) / 1000.0
            cut_duration_s = max(0.05, float(self.arm_slice_cut_duration_s_var.get()))
        except Exception as e:
            self.arm_slice_status_var.set(f"slice: bad args ({e})")
            return

        # cut 段是 (drag_x, depth_y, 0) 的复合位移，长度必须 > 0；
        # 二者全 0 = 不切，直接拒绝以免发出退化路径让 RT 误判。
        cut_seg_len = (drag_x_m**2 + depth_y_m**2) ** 0.5
        if cut_seg_len < 1e-6:
            self.arm_slice_status_var.set(
                "slice: 拉切距离 与 下切高度 不能都为 0"
            )
            return

        # 隐藏默认（保留 Tk 变量但不再在 UI 暴露）
        return_duration_s = max(0.05, float(self.arm_slice_return_duration_s_var.get()))
        step_seg_s = max(0.05, float(self.arm_slice_step_z_duration_s_var.get()))
        end_hold_s = max(0.0, float(self.arm_slice_end_hold_s_var.get()))
        # 强制阻抗 + 默认刚度
        use_impedance = True
        stiffness = [3000.0, 3000.0, 3000.0, 300.0, 300.0, 300.0]

        # 将 stop 事件预清，便于 worker 内部识别
        self._slice_stop_evt.clear()

        def worker() -> None:
            try:
                with self._arm_motion_lock:
                    ros = self._ensure_ros()
                    if not ros.wait_clients(
                        [ros.cli_rt_path, ros.cli_state], timeout_s=5.0
                    ):
                        raise RuntimeError(
                            "等待 /robot/move_rt_cartesian_path 或 /robot/get_state 超时"
                        )

                    anchor0 = self._arm_get_current_pose6(ros)
                    if len(anchor0) != 6:
                        raise RuntimeError("当前 pose6 长度异常")

                    # 广播：真实 anchor + 切片参数 + state=started
                    # 让外部协作脚本（如 dual_arm_slice_handoff）能精确同步触发逻辑
                    try:
                        self._slice_publish_anchor(list(anchor0))
                        self._slice_publish_params({
                            "anchor0": [float(v) for v in anchor0],
                            "drag_x_m": float(drag_x_m),
                            "depth_y_m": float(depth_y_m),
                            "step_z_m": float(step_z_m),
                            "cycles": int(cycles),
                            "cut_duration_s": float(cut_duration_s),
                            "return_duration_s": float(return_duration_s),
                            "step_seg_s": float(step_seg_s),
                        })
                        self._slice_publish_state("started")
                    except Exception as _e:
                        print(f"[SLICE] broadcast failed (non-fatal): {_e}", flush=True)

                    # 1) 构造完整路点序列（轴固定 X/Y/Z）
                    #   每个 cycle: anchor_i → cut_target → anchor_i
                    #     anchor_i = anchor_0 + (0, 0, step_z*i)
                    #     cut_target = anchor_i + (drag_x, depth_y, 0)
                    #   cycle 间:  anchor_i → anchor_{i+1} 沿 Z 累加 step_z
                    waypoints: list[list[float]] = []
                    total_path_len = 0.0
                    for ci in range(cycles):
                        anchor_i = list(anchor0)
                        anchor_i[2] += step_z_m * ci
                        cut_target = list(anchor_i)
                        cut_target[0] += drag_x_m
                        cut_target[1] += depth_y_m
                        # 推进 + 回退两个端点（cut → return）
                        waypoints.append(cut_target)
                        waypoints.append(anchor_i)
                        total_path_len += 2.0 * cut_seg_len
                        if (ci + 1) < cycles:
                            next_anchor = list(anchor0)
                            next_anchor[2] += step_z_m * (ci + 1)
                            waypoints.append(next_anchor)
                            total_path_len += abs(step_z_m)

                    # 2) 总时长：让 cut 段与用户 cut_duration_s 匹配。
                    #   linear-time 模式（duration_s>0）下，path 沿弧长匀速：
                    #   T_total / total_len = cut_duration_s / cut_seg_len
                    T_total = cut_duration_s * total_path_len / cut_seg_len
                    # 软上限避免误填导致超长执行
                    T_total = max(0.5, min(T_total, 600.0))
                    # 同时按 return / step 的合理时间做下限保护
                    expected_min = cycles * (cut_duration_s + return_duration_s) + max(
                        0, cycles - 1
                    ) * step_seg_s
                    T_total = max(T_total, expected_min)

                    # 3) 等效 cut 速度（仅作 UI 提示，底层已自带限速）
                    eff_cut_v = cut_seg_len / max(cut_duration_s, 1e-6)
                    self.root.after(
                        0,
                        lambda: self.arm_slice_status_var.set(
                            f"slice: running cycles={cycles} "
                            f"cut={cut_duration_s:.2f}s "
                            f"drag_X={drag_x_m * 1000:+.1f}mm "
                            f"depth_Y={depth_y_m * 1000:+.1f}mm "
                            f"step_Z={step_z_m * 1000:+.2f}mm/cyc "
                            f"cut_seg≈{cut_seg_len * 1000:.1f}mm "
                            f"total_len≈{total_path_len * 1000:.0f}mm "
                            f"T={T_total:.1f}s v≈{eff_cut_v:.3f}m/s imp=ON"
                        ),
                    )
                    self.root.after(
                        0,
                        lambda: self.arm_status_var.set(
                            "arm: slice running (single RT path) ..."
                        ),
                    )

                    if eff_cut_v > 0.30:
                        # 不阻断，仅提示；底层 v_max 还有 max_linear_velocity 兜底
                        print(
                            f"[SLICE] WARN eff_cut_v={eff_cut_v:.3f} m/s > 0.30，"
                            f"建议把切割时间调大或把 cut_move/drag 调小",
                            flush=True,
                        )

                    if self._slice_stop_evt.is_set():
                        self.root.after(0, lambda: self.arm_slice_status_var.set("slice: stopped"))
                        self.root.after(0, lambda: self.arm_status_var.set("arm: slice stopped"))
                        return

                    # 4) 单次 RT path 调用：use_impedance=True 全程不切回 NRT
                    reqp = ros.MoveRtCartesianPath.Request()
                    reqp.waypoints = [
                        self._pose6_to_geometry_pose(p) for p in waypoints
                    ]
                    reqp.duration_s = float(T_total)
                    reqp.speed_scale = 1.0
                    reqp.max_linear_velocity = 0.0
                    reqp.max_acceleration = 0.0
                    reqp.max_angular_velocity = 0.0
                    reqp.use_impedance = bool(use_impedance)
                    reqp.stiffness = list(stiffness)

                    srv_timeout = max(20.0, float(T_total) * 1.5 + 15.0)
                    print(
                        f"[SLICE] dispatch path: n_wp={len(waypoints)} "
                        f"T_total={T_total:.2f}s cut_seg={cut_seg_len * 1000:.1f}mm "
                        f"cycles={cycles} drag_X={drag_x_m * 1000:+.1f}mm "
                        f"depth_Y={depth_y_m * 1000:+.1f}mm "
                        f"step_Z={step_z_m * 1000:+.2f}mm/cyc",
                        flush=True,
                    )
                    resp = ros.call(ros.cli_rt_path, reqp, timeout_s=srv_timeout)

                    if resp is None:
                        raise RuntimeError("/robot/move_rt_cartesian_path 调用超时")
                    if not getattr(resp, "success", False):
                        raise RuntimeError(
                            getattr(resp, "message", "move_rt_cartesian_path failed")
                        )

                    self._slice_wait_interruptible(end_hold_s)

                    if self._slice_stop_evt.is_set():
                        self.root.after(0, lambda: self.arm_slice_status_var.set("slice: stopped"))
                        self.root.after(0, lambda: self.arm_status_var.set("arm: slice stopped"))
                        try:
                            self._slice_publish_state("aborted")
                        except Exception:
                            pass
                    else:
                        steps = int(getattr(resp, "executed_steps", 0))
                        elapsed = float(getattr(resp, "elapsed_s", 0.0))
                        self.root.after(
                            0,
                            lambda: self.arm_slice_status_var.set(
                                f"slice: done steps={steps} elapsed={elapsed:.2f}s"
                            ),
                        )
                        self.root.after(0, lambda: self.arm_status_var.set("arm: slice done"))
                        try:
                            self._slice_publish_state("done")
                        except Exception:
                            pass
            except Exception as e:
                import traceback
                print(f"\n[SLICE ERROR] {e}", flush=True)
                traceback.print_exc()
                self.root.after(
                    0,
                    lambda err=str(e): self.arm_slice_status_var.set(f"slice: failed ({err})"),
                )
                self.root.after(
                    0,
                    lambda err=str(e): self.arm_status_var.set(f"arm: slice failed ({err})"),
                )
                try:
                    self._slice_publish_state("aborted")
                except Exception:
                    pass

        self.arm_slice_status_var.set("slice: starting ...")
        self._slice_thread = threading.Thread(target=worker, daemon=True)
        self._slice_thread.start()

    def _pose6_to_geometry_pose(self, pose6: list[float]):
        """[x,y,z,rx,ry,rz] (XYZ 内旋) → geometry_msgs/Pose (含四元数)。"""
        ros = self._ensure_ros()
        ps = ros.PoseStamped()
        ps.pose.position.x = float(pose6[0])
        ps.pose.position.y = float(pose6[1])
        ps.pose.position.z = float(pose6[2])
        quat = R.from_euler("xyz", [float(pose6[3]), float(pose6[4]), float(pose6[5])]).as_quat()
        ps.pose.orientation.x = float(quat[0])
        ps.pose.orientation.y = float(quat[1])
        ps.pose.orientation.z = float(quat[2])
        ps.pose.orientation.w = float(quat[3])
        return ps.pose

    def arm_goto(self) -> None:
        pid = (self.arm_selected_id_var.get() or "").strip()
        if not pid:
            self.arm_status_var.set("arm: no id")
            return

        def worker() -> None:
            try:
                with self._arm_motion_lock:
                    path = Path(self.arm_bank_file_var.get()).expanduser()
                    bank = _load_arm_bank(path)
                    rec = bank.get(str(pid))
                    if rec is None:
                        raise RuntimeError(f"id={pid} not in bank")
                    joints = rec.get("joint_positions") or rec.get("joints")
                    if not isinstance(joints, list) or len(joints) != 7:
                        raise RuntimeError("bank 里该条目缺少 joint_positions[7]")
                    joints_f = [float(x) for x in joints]

                    ros = self._ensure_ros()
                    if not ros.wait_clients([ros.cli_movej], timeout_s=5.0):
                        raise RuntimeError("等待 /robot/move_joints 超时")
                    self._prepare_arm_for_ros_motion(ros)
                    req = ros.MoveJoints.Request()
                    req.target_joints = joints_f
                    req.speed = float(self._arm_speed_factor())
                    req.label = f"bank:{pid}"
                    resp = ros.call(ros.cli_movej, req, timeout_s=120.0)
                    if not getattr(resp, "success", False):
                        raise RuntimeError(getattr(resp, "message", "move_joints failed"))
                self.root.after(0, lambda: self.arm_status_var.set("arm: done"))
            except Exception as e:
                self.root.after(0, lambda err=str(e): self.arm_status_var.set(f"arm: goto failed ({err})"))

        self.arm_status_var.set(f"arm: goto id={pid} ...")
        threading.Thread(target=worker, daemon=True).start()

    def arm_run(self) -> None:
        seq_s = (self.arm_seq_var.get() or "").strip()
        ids = _parse_seq(seq_s)
        if not ids:
            self.arm_status_var.set("arm: empty seq")
            return

        def worker() -> None:
            try:
                with self._arm_motion_lock:
                    path = Path(self.arm_bank_file_var.get()).expanduser()
                    bank = _load_arm_bank(path)
                    pose_files = self._list_pose_files()
                    ros = self._ensure_ros()
                    if not ros.wait_clients([ros.cli_movej], timeout_s=5.0):
                        raise RuntimeError("等待 /robot/move_joints 超时")
                    self._prepare_arm_for_ros_motion(ros)
                    for pid in ids:
                        kind, value = _classify_mixed_sequence_token(
                            pid,
                            arm_bank=bank,
                            pose_files=pose_files,
                        )
                        if kind == "arm":
                            rec = bank.get(str(value))
                            if rec is None:
                                raise RuntimeError(f"id={value} not in bank")
                            joints = rec.get("joint_positions") or rec.get("joints")
                            if not isinstance(joints, list) or len(joints) != 7:
                                raise RuntimeError(f"id={value} 缺少 joint_positions[7]")
                            req = ros.MoveJoints.Request()
                            req.target_joints = [float(x) for x in joints]
                            req.speed = float(self._arm_speed_factor())
                            req.label = f"seq:{seq_s} id:{value}"
                            resp = ros.call(ros.cli_movej, req, timeout_s=120.0)
                            if not getattr(resp, "success", False):
                                raise RuntimeError(getattr(resp, "message", f"move_joints failed at id={value}"))
                            continue

                        pose_path = value
                        assert isinstance(pose_path, Path)
                        self._apply_hand_pose_path(pose_path)
                self.root.after(0, lambda: self.arm_status_var.set("arm: run ok"))
            except Exception as e:
                self.root.after(0, lambda err=str(e): self.arm_status_var.set(f"arm: run failed ({err})"))

        self.arm_status_var.set(f"arm: run seq={seq_s} ...")
        threading.Thread(target=worker, daemon=True).start()

    def arm_rtfollow(self) -> None:
        seq_s = (self.arm_seq_var.get() or "").strip()
        if not seq_s:
            self.arm_status_var.set("arm: empty seq")
            return

        hz = float(self.arm_rtfollow_hz_var.get())
        seg_s = float(self.arm_rtfollow_segment_s_var.get())
        state_ms = float(self.arm_rtfollow_state_ms_var.get())

        def worker() -> None:
            try:
                ros = self._ensure_ros()
                if not ros.cli_rt_start.wait_for_service(timeout_sec=2.0):
                    raise RuntimeError("service /robot/start_rt_follow not available")
                req = ros.StartRtFollow.Request()
                req.seq = seq_s
                req.hz = float(hz)
                req.segment_s = float(seg_s)
                req.state_ms = float(state_ms)
                req.speed = float(self._arm_speed_factor())
                resp = ros.call(ros.cli_rt_start, req, timeout_s=3.0)
                if not getattr(resp, "success", False):
                    raise RuntimeError(getattr(resp, "message", "start_rt_follow failed"))
                self.root.after(0, lambda: self.arm_status_var.set(f"arm: rtfollow started ({seq_s})"))
            except Exception as e:
                self.root.after(0, lambda err=str(e): self.arm_status_var.set(f"arm: rtfollow failed ({err})"))

        self.arm_status_var.set(f"arm: rtfollow seq={seq_s} ...")
        threading.Thread(target=worker, daemon=True).start()

    # cart_jog() 已删除


def main() -> int:
    root = tk.Tk()
    ArmHandGUI(root)
    root.mainloop()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

