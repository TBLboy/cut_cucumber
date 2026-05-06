"""ROS-backed arm control helpers used by GUI pages."""

from __future__ import annotations

import json
import logging
import math
import time
from copy import deepcopy
from dataclasses import dataclass
from pathlib import Path

from services.registry import ServiceRegistry


_log = logging.getLogger("tkinter")


@dataclass(frozen=True)
class ArmStateSnapshot:
    service_message: str
    joints_rad: list[float]
    pose6: list[float] | None


@dataclass(frozen=True)
class WorldJogConfig:
    step_mm: float
    speed_scale: float
    max_linear_velocity: float
    max_angular_velocity: float
    use_impedance: bool


@dataclass(frozen=True)
class ServoConfig:
    speed_scale: float
    max_linear_velocity: float
    max_angular_velocity: float
    max_acceleration: float
    use_impedance: bool
    stiffness: list[float]


@dataclass(frozen=True)
class ComfortParams:
    margins_deg: list[float]
    max_iterations: int
    learning_rate: float
    weight_limit: float
    weight_mid: float
    weight_smooth: float
    pose_tolerance_m: float
    pose_tolerance_rad: float
    speed: float
    zone_mm: float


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


def load_arm_bank(path: Path) -> dict[str, dict]:
    if not path.exists():
        return {}
    with open(path, encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict):
        raise ValueError("arm bank file must be a JSON object")
    out: dict[str, dict] = {}
    for key, value in data.items():
        out[str(key)] = value if isinstance(value, dict) else {"joints": value}
    return out


def save_arm_bank(path: Path, bank: dict[str, dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)

    def key_fn(item):
        key = item[0]
        try:
            return (0, int(key))
        except Exception:
            return (1, key)

    ordered = {key: bank[key] for key, _ in sorted(bank.items(), key=key_fn)}
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(ordered, handle, indent=2, ensure_ascii=False)


def next_arm_id(bank: dict[str, dict]) -> str:
    current = 0
    for key in bank.keys():
        try:
            current = max(current, int(key))
        except Exception:
            continue
    return str(current + 1)


def pose_msg_to_dict(pose) -> dict:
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


def pose_dict_to_pose6(pose_dict: dict) -> list[float]:
    orientation = dict(pose_dict.get("orientation") or {})
    position = dict(pose_dict.get("position") or {})
    quat = [
        float(orientation.get("x", 0.0)),
        float(orientation.get("y", 0.0)),
        float(orientation.get("z", 0.0)),
        float(orientation.get("w", 1.0)),
    ]
    from scipy.spatial.transform import Rotation as R

    euler = R.from_quat(quat).as_euler("xyz")
    return [
        float(position["x"]),
        float(position["y"]),
        float(position["z"]),
        float(euler[0]),
        float(euler[1]),
        float(euler[2]),
    ]


def make_arm_bank_record(joint_positions: list[float], pose_dict: dict, *, saved_at_unix: float | None = None) -> dict:
    return {
        "format": "ros_movejoints_pose_v3",
        "saved_at_unix": float(time.time() if saved_at_unix is None else saved_at_unix),
        "joint_positions": [float(value) for value in joint_positions],
        "cartesian_pose_frame": "flangeInBase",
        "cartesian_pose_semantic": "flange_native",
        "cartesian_pose": json.loads(json.dumps(pose_dict)),
    }


class ArmControlService:
    def __init__(self, services: ServiceRegistry) -> None:
        self._services = services

    def refresh_state(self) -> ArmStateSnapshot:
        _log.info("[arm] refresh_state called")
        bridge = self._services.get_ros_bridge()
        if not bridge.wait_clients([bridge.cli_state], timeout_s=3.0):
            _log.error("[arm] refresh_state: /robot/get_state not reachable")
            raise RuntimeError("/robot/get_state is not reachable")
        response = bridge.call(bridge.cli_state, bridge.GetRobotState.Request(), timeout_s=3.0)
        if not getattr(response, "success", False):
            _log.error("[arm] refresh_state: get_state failed: %s", getattr(response, "message", ""))
            raise RuntimeError(getattr(response, "message", "get_state failed"))
        joints = [float(value) for value in list(getattr(response, "joint_positions", []))]
        latest_pose = bridge.get_latest_cart_pose6(max_age_s=1.2)
        result = ArmStateSnapshot(
            service_message=str(getattr(response, "message", "") or "ok"),
            joints_rad=joints,
            pose6=[float(value) for value in latest_pose] if latest_pose and len(latest_pose) == 6 else None,
        )
        _log.info("[arm] refresh_state ok: joints=%s pose=%s msg=%s", joints[:3] if joints else None, result.pose6[:3] if result.pose6 else None, result.service_message)
        return result

    def current_state_record(self) -> tuple[list[float], dict, str]:
        _log.debug("[arm] current_state_record called")
        bridge = self._services.get_ros_bridge()
        joints = bridge.get_latest_joint_rad(max_age_s=1.2)
        pose6 = bridge.get_latest_cart_pose6(max_age_s=1.2)
        if joints is not None and len(joints) == 7 and pose6 is not None and len(pose6) == 6:
            _log.info("[arm] current_state_record ok: source=topics joints=%s", joints[:3])
            return [float(value) for value in joints], self._pose6_to_pose_dict(pose6), "topics"

        if not bridge.wait_clients([bridge.cli_state], timeout_s=5.0):
            _log.error("[arm] current_state_record: /robot/get_state not reachable")
            raise RuntimeError("/robot/get_state is not reachable")
        response = bridge.call(bridge.cli_state, bridge.GetRobotState.Request(), timeout_s=3.0)
        if not getattr(response, "success", False):
            _log.error("[arm] current_state_record: get_state failed: %s", getattr(response, "message", ""))
            raise RuntimeError(getattr(response, "message", "get_state failed"))
        joints = [float(value) for value in list(getattr(response, "joint_positions", []))]
        if len(joints) != 7:
            _log.error("[arm] current_state_record: expected 7 joints, got %d", len(joints))
            raise RuntimeError(f"expected 7 joints, got {len(joints)}")
        _log.info("[arm] current_state_record ok: source=get_state joints=%s", joints[:3])
        return joints, pose_msg_to_dict(response.cartesian_pose), "get_state"

    def goto_joint_positions(self, joints_rad: list[float], *, speed_scale: float = 0.4) -> str:
        _log.debug("[arm] goto_joint_positions joints=%s speed=%.2f", joints_rad[:3] if joints_rad else None, speed_scale)
        bridge = self._services.get_ros_bridge()
        if not bridge.wait_clients([bridge.cli_movej], timeout_s=5.0):
            _log.error("[arm] goto_joint_positions: /robot/move_joints not reachable")
            raise RuntimeError("/robot/move_joints is not reachable")
        request = bridge.MoveJoints.Request()
        request.joint_positions = [float(value) for value in joints_rad]
        request.speed = max(0.01, min(1.0, float(speed_scale)))
        response = bridge.call(bridge.cli_movej, request, timeout_s=120.0)
        if not getattr(response, "success", False):
            _log.error("[arm] goto_joint_positions failed: %s", getattr(response, "message", ""))
            raise RuntimeError(getattr(response, "message", "move_joints failed"))
        _log.info("[arm] goto_joint_positions ok: %s", getattr(response, "message", "ok"))
        return str(getattr(response, "message", "") or "ok")

    def set_enabled(self, enable: bool) -> str:
        action = "Enable" if enable else "Disable"
        _log.info("[arm] %s called", action)
        bridge = self._services.get_ros_bridge()
        if not bridge.wait_clients([bridge.cli_enable], timeout_s=3.0):
            _log.error("[arm] %s: /robot/enable_arm not reachable", action)
            raise RuntimeError("/robot/enable_arm is not reachable")
        request = bridge.EnableArm.Request()
        request.enable = enable
        response = bridge.call(bridge.cli_enable, request, timeout_s=5.0)
        if not getattr(response, "success", False):
            _log.error("[arm] %s failed: %s", action, getattr(response, "message", ""))
            raise RuntimeError(getattr(response, "message", f"{action} failed"))
        _log.info("[arm] %s ok: %s", action, getattr(response, "message", ""))
        return str(getattr(response, "message", "") or "ok")

    def set_estop(self, enable: bool) -> str:
        action = "E-Stop" if enable else "Recover"
        _log.info("[arm] %s called", action)
        bridge = self._services.get_ros_bridge()
        if not bridge.wait_clients([bridge.cli_estop], timeout_s=3.0):
            _log.error("[arm] %s: /robot/emergency_stop not reachable", action)
            raise RuntimeError("/robot/emergency_stop is not reachable")
        request = bridge.EmergencyStop.Request()
        request.enable = enable
        response = bridge.call(bridge.cli_estop, request, timeout_s=5.0)
        if not getattr(response, "success", False):
            _log.error("[arm] %s failed: %s", action, getattr(response, "message", ""))
            raise RuntimeError(getattr(response, "message", f"{action} failed"))
        _log.info("[arm] %s ok: %s", action, getattr(response, "message", ""))
        return str(getattr(response, "message", "") or "ok")

    def clear_errors(self) -> str:
        _log.info("[arm] clear_errors called")
        bridge = self._services.get_ros_bridge()
        if not bridge.wait_clients([bridge.cli_clear], timeout_s=3.0):
            _log.error("[arm] clear_errors: /robot/clear_errors not reachable")
            raise RuntimeError("/robot/clear_errors is not reachable")
        response = bridge.call(bridge.cli_clear, bridge.ClearErrors.Request(), timeout_s=8.0)
        if not getattr(response, "success", False):
            _log.error("[arm] clear_errors failed: %s", getattr(response, "message", ""))
            raise RuntimeError(getattr(response, "message", "Clear errors failed"))
        _log.info("[arm] clear_errors ok: %s", getattr(response, "message", ""))
        return str(getattr(response, "message", "") or "ok")

    def set_collision_detection(self, enable: bool) -> str:
        _log.info("[arm] set_collision_detection enable=%s", enable)
        bridge = self._services.get_ros_bridge()
        if not bridge.wait_clients([bridge.cli_collision], timeout_s=3.0):
            _log.error("[arm] set_collision_detection: /robot/set_collision_detection not reachable")
            raise RuntimeError("/robot/set_collision_detection is not reachable")
        request = bridge.SetCollisionDetection.Request()
        request.enable = enable
        request.fallback = 0.0
        request.sensitivity = []
        request.behaviour = ""
        response = bridge.call(bridge.cli_collision, request, timeout_s=5.0)
        if not getattr(response, "success", False):
            _log.error("[arm] set_collision_detection failed: %s", getattr(response, "message", ""))
            raise RuntimeError(getattr(response, "message", "collision toggle failed"))
        _log.info("[arm] set_collision_detection ok: %s", getattr(response, "message", ""))
        return str(getattr(response, "message", "") or "ok")

    def world_jog(self, axis: str, direction: int, config: WorldJogConfig) -> list[float]:
        _log.info("[arm] world_jog axis=%s direction=%s step_mm=%.1f", axis, direction, config.step_mm)
        axis_name = str(axis).strip().lower()
        if axis_name not in ("x", "y", "z"):
            _log.error("[arm] world_jog: invalid axis %s", axis)
            raise RuntimeError(f"invalid world jog axis: {axis}")

        bridge = self._services.get_ros_bridge()
        if not bridge.wait_clients([bridge.cli_state, bridge.cli_rt_segment], timeout_s=5.0):
            _log.error("[arm] world_jog: arm motion services not reachable")
            raise RuntimeError("required arm motion services are not reachable")

        state_response = bridge.call(bridge.cli_state, bridge.GetRobotState.Request(), timeout_s=3.0)
        if not getattr(state_response, "success", False):
            _log.error("[arm] world_jog: get_state failed: %s", getattr(state_response, "message", ""))
            raise RuntimeError(getattr(state_response, "message", "get_state failed"))

        current_pose = deepcopy(state_response.cartesian_pose)
        step_m = max(0.0001, float(config.step_mm) / 1000.0)
        sign = 1.0 if int(direction) >= 0 else -1.0
        if axis_name == "x":
            current_pose.position.x = float(current_pose.position.x) + sign * step_m
        elif axis_name == "y":
            current_pose.position.y = float(current_pose.position.y) + sign * step_m
        else:
            current_pose.position.z = float(current_pose.position.z) + sign * step_m

        request = bridge.MoveRtCartesianSegment.Request()
        request.target_pose = current_pose
        request.duration_s = 0.0
        request.speed_scale = max(0.05, min(3.0, float(config.speed_scale)))
        request.max_linear_velocity = max(0.0, float(config.max_linear_velocity))
        request.max_angular_velocity = max(0.0, float(config.max_angular_velocity))
        request.use_impedance = bool(config.use_impedance)
        request.stiffness = [3000.0, 3000.0, 1500.0, 200.0, 200.0, 200.0] if config.use_impedance else []

        response = bridge.call(bridge.cli_rt_segment, request, timeout_s=12.0)
        if response is None:
            _log.error("[arm] world_jog: RT segment timed out")
            raise RuntimeError("move_rt_cartesian_segment timed out")
        if not getattr(response, "success", False):
            _log.error("[arm] world_jog: RT segment failed: %s", getattr(response, "message", ""))
            raise RuntimeError(getattr(response, "message", "RT segment failed"))

        result = [
            float(current_pose.position.x),
            float(current_pose.position.y),
            float(current_pose.position.z),
        ]
        _log.info("[arm] world_jog ok: pos=(%.4f, %.4f, %.4f)", *result)
        return result

    def servo_move_segment(self, target_pose6: list[float], config: ServoConfig) -> dict:
        _log.info("[arm] servo_move_segment target=%s", target_pose6[:3] if target_pose6 else None)
        bridge = self._services.get_ros_bridge()
        if not bridge.wait_clients([bridge.cli_rt_segment, bridge.cli_state], timeout_s=5.0):
            _log.error("[arm] servo_move_segment: RT segment service not reachable")
            raise RuntimeError("RT segment service not reachable")

        current_pose = deepcopy(bridge.call(bridge.cli_state, bridge.GetRobotState.Request(), timeout_s=3.0).cartesian_pose)
        current_pose.position.x = float(target_pose6[0])
        current_pose.position.y = float(target_pose6[1])
        current_pose.position.z = float(target_pose6[2])
        from scipy.spatial.transform import Rotation as R
        quat = R.from_euler("xyz", [float(target_pose6[3]), float(target_pose6[4]), float(target_pose6[5])]).as_quat()
        current_pose.orientation.x = float(quat[0])
        current_pose.orientation.y = float(quat[1])
        current_pose.orientation.z = float(quat[2])
        current_pose.orientation.w = float(quat[3])

        request = bridge.MoveRtCartesianSegment.Request()
        request.target_pose = current_pose
        request.duration_s = 0.0
        request.speed_scale = max(0.05, min(3.0, float(config.speed_scale)))
        request.max_linear_velocity = max(0.0, float(config.max_linear_velocity))
        request.max_angular_velocity = max(0.0, float(config.max_angular_velocity))
        request.use_impedance = bool(config.use_impedance)
        request.stiffness = list(config.stiffness) if config.stiffness else []

        response = bridge.call(bridge.cli_rt_segment, request, timeout_s=30.0)
        if response is None:
            _log.error("[arm] servo_move_segment: timed out")
            raise RuntimeError("move_rt_cartesian_segment timed out")
        if not getattr(response, "success", False):
            _log.error("[arm] servo_move_segment failed: %s", getattr(response, "message", ""))
            raise RuntimeError(getattr(response, "message", "RT segment failed"))
        _log.info("[arm] servo_move_segment ok: steps=%s elapsed=%.2f", getattr(response, "executed_steps", 0), getattr(response, "elapsed_s", 0.0))
        return {
            "success": getattr(response, "success", False),
            "executed_steps": getattr(response, "executed_steps", 0),
            "elapsed_s": getattr(response, "elapsed_s", 0.0),
        }

    def servo_move_path(self, waypoints: list[list[float]], duration_s: float, config: ServoConfig) -> dict:
        _log.info("[arm] servo_move_path waypoints=%d duration=%.1f", len(waypoints) if waypoints else 0, duration_s)
        bridge = self._services.get_ros_bridge()
        if not bridge.wait_clients([bridge.cli_rt_path, bridge.cli_state], timeout_s=5.0):
            _log.error("[arm] servo_move_path: RT path service not reachable")
            raise RuntimeError("RT path service not reachable")

        request = bridge.MoveRtCartesianPath.Request()
        request.waypoints = [self._pose6_to_ros_pose(p) for p in waypoints]
        request.duration_s = max(0.1, float(duration_s))
        request.speed_scale = max(0.05, min(3.0, float(config.speed_scale)))
        request.max_linear_velocity = max(0.0, float(config.max_linear_velocity))
        request.max_angular_velocity = max(0.0, float(config.max_angular_velocity))
        request.max_acceleration = max(0.0, float(config.max_acceleration))
        request.use_impedance = bool(config.use_impedance)
        request.stiffness = list(config.stiffness) if config.stiffness else []

        response = bridge.call(bridge.cli_rt_path, request, timeout_s=180.0)
        if response is None:
            _log.error("[arm] servo_move_path: timed out")
            raise RuntimeError("move_rt_cartesian_path timed out")
        if not getattr(response, "success", False):
            _log.error("[arm] servo_move_path failed: %s", getattr(response, "message", ""))
            raise RuntimeError(getattr(response, "message", "RT path failed"))
        _log.info("[arm] servo_move_path ok: steps=%s elapsed=%.2f", getattr(response, "executed_steps", 0), getattr(response, "elapsed_s", 0.0))
        return {
            "success": getattr(response, "success", False),
            "executed_steps": getattr(response, "executed_steps", 0),
            "elapsed_s": getattr(response, "elapsed_s", 0.0),
        }

    def stop_motion(self) -> str:
        _log.info("[arm] stop_motion called")
        bridge = self._services.get_ros_bridge()
        if not bridge.wait_clients([bridge.cli_stop_motion], timeout_s=3.0):
            _log.error("[arm] stop_motion: /robot/stop_motion not reachable")
            raise RuntimeError("/robot/stop_motion is not reachable")
        response = bridge.call(bridge.cli_stop_motion, bridge.StopMotion.Request(), timeout_s=5.0)
        if not getattr(response, "success", False):
            _log.error("[arm] stop_motion failed: %s", getattr(response, "message", ""))
            raise RuntimeError(getattr(response, "message", "stop_motion failed"))
        _log.info("[arm] stop_motion ok")
        return str(getattr(response, "message", "") or "ok")

    def rt_follow_start(self, seq: str, hz: float, segment_s: float, state_ms: float, speed: float) -> str:
        _log.info("[arm] rt_follow_start seq=%s hz=%.1f seg_s=%.2f speed=%.2f", seq, hz, segment_s, speed)
        bridge = self._services.get_ros_bridge()
        if not bridge.wait_clients([bridge.cli_rt_start], timeout_s=3.0):
            _log.error("[arm] rt_follow_start: /robot/start_rt_follow not reachable")
            raise RuntimeError("/robot/start_rt_follow is not reachable")
        request = bridge.StartRtFollow.Request()
        request.seq = seq
        request.hz = max(1.0, min(500.0, float(hz)))
        request.segment_s = max(0.05, min(5.0, float(segment_s)))
        request.state_ms = max(10.0, min(2000.0, float(state_ms)))
        request.speed = max(0.0, min(1.0, float(speed)))
        response = bridge.call(bridge.cli_rt_start, request, timeout_s=5.0)
        if not getattr(response, "success", False):
            _log.error("[arm] rt_follow_start failed: %s", getattr(response, "message", ""))
            raise RuntimeError(getattr(response, "message", "start_rt_follow failed"))
        _log.info("[arm] rt_follow_start ok")
        return str(getattr(response, "message", "") or "ok")

    def rt_follow_stop(self) -> str:
        _log.info("[arm] rt_follow_stop called")
        bridge = self._services.get_ros_bridge()
        if not bridge.wait_clients([bridge.cli_rt_stop], timeout_s=3.0):
            _log.error("[arm] rt_follow_stop: /robot/stop_rt_follow not reachable")
            raise RuntimeError("/robot/stop_rt_follow is not reachable")
        response = bridge.call(bridge.cli_rt_stop, bridge.StopRtFollow.Request(), timeout_s=5.0)
        if not getattr(response, "success", False):
            _log.error("[arm] rt_follow_stop failed: %s", getattr(response, "message", ""))
            raise RuntimeError(getattr(response, "message", "stop_rt_follow failed"))
        _log.info("[arm] rt_follow_stop ok")
        return str(getattr(response, "message", "") or "ok")

    def optimize_joint_comfort(self, params: ComfortParams) -> dict:
        _log.info("[arm] optimize_joint_comfort margins=%s", params.margins_deg[:3] if params.margins_deg else None)
        bridge = self._services.get_ros_bridge()
        if not bridge.wait_clients([bridge.cli_comfort], timeout_s=3.0):
            _log.error("[arm] optimize_joint_comfort: /robot/optimize_joint_comfort not reachable")
            raise RuntimeError("/robot/optimize_joint_comfort is not reachable")
        request = bridge.OptimizeJointComfort.Request()
        request.margins_deg = [float(x) for x in params.margins_deg]
        request.max_iterations = int(params.max_iterations)
        request.learning_rate = float(params.learning_rate)
        request.weight_limit = float(params.weight_limit)
        request.weight_mid = float(params.weight_mid)
        request.weight_smooth = float(params.weight_smooth)
        request.pose_tolerance_m = float(params.pose_tolerance_m)
        request.pose_tolerance_rad = float(params.pose_tolerance_rad)
        request.speed = max(0.0, min(1.0, float(params.speed) / 100.0))
        request.zone_mm = float(params.zone_mm)
        request.move = True
        response = bridge.call(bridge.cli_comfort, request, timeout_s=120.0)
        if not getattr(response, "success", False):
            _log.error("[arm] optimize_joint_comfort failed: %s", getattr(response, "message", ""))
            raise RuntimeError(getattr(response, "message", "comfort failed"))
        result = {
            "success": getattr(response, "success", False),
            "min_distance_before_deg": float(getattr(response, "min_distance_before_deg", 0.0)),
            "min_distance_after_deg": float(getattr(response, "min_distance_after_deg", 0.0)),
            "iterations": int(getattr(response, "iterations", 0)),
            "all_satisfied": bool(getattr(response, "all_satisfied", False)),
        }
        _log.info("[arm] optimize_joint_comfort ok: iterations=%d all_satisfied=%s", result["iterations"], result["all_satisfied"])
        return result

    def _pose6_to_ros_pose(self, pose6: list[float]):
        from scipy.spatial.transform import Rotation as R

        bridge = self._services.get_ros_bridge()
        ps = bridge.PoseStamped()
        ps.pose.position.x = float(pose6[0])
        ps.pose.position.y = float(pose6[1])
        ps.pose.position.z = float(pose6[2])
        quat = R.from_euler("xyz", [float(pose6[3]), float(pose6[4]), float(pose6[5])]).as_quat()
        ps.pose.orientation.x = float(quat[0])
        ps.pose.orientation.y = float(quat[1])
        ps.pose.orientation.z = float(quat[2])
        ps.pose.orientation.w = float(quat[3])
        return ps.pose

    def _pose6_to_pose_dict(self, pose6: list[float]) -> dict:
        from scipy.spatial.transform import Rotation as R

        quat = R.from_euler("xyz", [float(pose6[3]), float(pose6[4]), float(pose6[5])]).as_quat()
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