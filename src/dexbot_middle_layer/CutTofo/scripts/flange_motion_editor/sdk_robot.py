"""xCore SDK helpers for flange motion capture (direct connection, no ROS)."""

from __future__ import annotations

import os
import threading
import time
from typing import Callable, List, Optional

from sdk_paths import setup_lbot_imports, setup_sdk_imports

setup_sdk_imports()

from dexbot_high_layer.slice_cucumber.sdk_support import (  # noqa: E402
    connect_robot,
    DEFAULT_LOCAL_IP,
    DEFAULT_ROBOT_IP,
    resolve_local_ip_for_rt,
    xCoreSDK_python,
)


def connect_robot_for_capture(
    robot_ip: str,
    local_ip: str,
    robot_class: str,
):
    """Raw xCore SDK robot — for drag + posture sampling during capture."""
    lip = resolve_local_ip_for_rt(robot_ip, local_ip)
    return connect_robot(robot_ip, lip, robot_class)


def connect_lbot_for_motion(
    robot_ip: str,
    local_ip: str,
    robot_class: str,
):
    """LbotRobot wrapper — required for move_rt_cartesian_path replay."""
    setup_lbot_imports()
    from lbot.lbot_robot import LbotRobot  # noqa: WPS433

    lip = resolve_local_ip_for_rt(robot_ip, local_ip)
    os.environ["DEXBOT_XCORE_LOCAL_IP"] = lip
    os.environ["DEXBOT_XCORE_ROBOT_CLASS"] = robot_class

    robot = LbotRobot(robot_ip)
    if not robot.connect():
        err = ""
        getter = getattr(robot, "get_last_error", None)
        if callable(getter):
            err = str(getter() or "")
        raise RuntimeError(err or "LbotRobot.connect() failed")
    return robot


def read_flange_pose6(robot) -> List[float]:
    """Synchronous flangeInBase [x,y,z,rx,ry,rz]. Works with raw SDK or LbotRobot."""
    getter = getattr(robot, "get_cartesian_pose", None)
    if callable(getter):
        try:
            from lbot.lbot_api import LbotArm  # noqa: WPS433

            pose = getter(LbotArm.RIGHT_ARM)
        except TypeError:
            pose = getter()
        if pose is not None:
            pos, euler = pose
            return [
                float(pos.x),
                float(pos.y),
                float(pos.z),
                float(euler.x),
                float(euler.y),
                float(euler.z),
            ]
        err = ""
        last_err = getattr(robot, "get_last_error", None)
        if callable(last_err):
            err = str(last_err() or "")
        raise RuntimeError(err or "get_cartesian_pose returned None")

    ec: dict = {}
    pose6 = robot.posture(xCoreSDK_python.CoordinateType.flangeInBase, ec)
    if ec.get("ec", 0) != 0:
        msg = ec.get("message", ec)
        raise RuntimeError(f"posture(flangeInBase) failed: {msg}")
    values = [float(v) for v in pose6[:6]]
    if len(values) != 6:
        raise RuntimeError(f"unexpected posture length: {len(values)}")
    return values


def move_rt_cartesian_path(
    robot,
    waypoints_pose6: List[List[float]],
    *,
    duration_s: float = 0.0,
    speed_scale: float = 1.0,
    max_linear_velocity: float = 0.03,
    max_acceleration: float = 0.2,
    max_angular_velocity: float = 0.35,
    use_impedance: bool = False,
    stiffness: Optional[List[float]] = None,
    timeout_s: float = 120.0,
    min_duration_s: float = 0.1,
) -> bool:
    mover = getattr(robot, "move_rt_cartesian_path", None)
    if not callable(mover):
        raise AttributeError(
            "当前 robot 对象不支持 move_rt_cartesian_path；"
            "回放请使用 connect_lbot_for_motion() 而非 connect_robot_for_capture()"
        )
    if stiffness is None:
        stiffness = [3000.0, 3000.0, 3000.0, 300.0, 300.0, 300.0]
    result = mover(
        waypoints_pose6,
        duration_s=float(duration_s),
        speed_scale=float(speed_scale),
        max_linear_velocity=float(max_linear_velocity),
        max_acceleration=float(max_acceleration),
        max_angular_velocity=float(max_angular_velocity),
        use_impedance=bool(use_impedance),
        stiffness=stiffness,
        timeout_s=float(timeout_s),
        min_duration_s=float(min_duration_s),
    )
    if isinstance(result, dict):
        if not result.get("ok", False) and result.get("message"):
            raise RuntimeError(str(result["message"]))
        return bool(result.get("ok", False))
    return bool(result)


def open_drag(robot, *, verbose: bool = True) -> bool:
    """Enable teach/drag mode. Prefer physical button (enable_btn=False) first."""
    ec: dict = {}
    robot.setMotionControlMode(xCoreSDK_python.MotionControlMode.NrtCommandMode, ec)
    if ec.get("ec", 0) != 0:
        return False
    ec = {}
    robot.setOperateMode(xCoreSDK_python.OperateMode.manual, ec)
    if ec.get("ec", 0) != 0:
        return False
    ec = {}
    robot.setPowerState(False, ec)
    if ec.get("ec", 0) != 0:
        return False
    ec = {}
    robot.moveReset(ec)
    if verbose:
        print(f"  moveReset ec={ec.get('ec', 0)}")
    if ec.get("ec", 0) != 0:
        return False
    time.sleep(0.5)

    candidates = [
        (xCoreSDK_python.DragParameterSpace.cartesianSpace, xCoreSDK_python.DragParameterType.freely, False),
        (xCoreSDK_python.DragParameterSpace.cartesianSpace, xCoreSDK_python.DragParameterType.freely, True),
        (xCoreSDK_python.DragParameterSpace.jointSpace, xCoreSDK_python.DragParameterType.freely, False),
        (xCoreSDK_python.DragParameterSpace.jointSpace, xCoreSDK_python.DragParameterType.freely, True),
    ]
    for space, drag_type, enable_btn in candidates:
        tmp_ec: dict = {}
        robot.enableDrag(space, drag_type, tmp_ec, enable_btn)
        if verbose:
            print(
                f"  enableDrag(space={space}, type={drag_type}, btn={enable_btn}) "
                f"-> ec={tmp_ec.get('ec', -1)}"
            )
        if tmp_ec.get("ec", -1) == 0:
            return True
    return False


def close_drag(robot, *, verbose: bool = True) -> None:
    ec: dict = {}
    try:
        robot.disableDrag(ec)
        if verbose and ec.get("ec", 0) != 0:
            print(f"  disableDrag ec={ec.get('ec')} msg={ec.get('message', '')}")
    except Exception as exc:
        if verbose:
            print(f"  disableDrag exception: {exc}")


def sample_loop(
    robot,
    hz: float,
    stop_event: threading.Event,
    out: list,
    lock: threading.Lock,
    lost_count: list,
    on_error: Optional[Callable[[Exception], None]] = None,
) -> None:
    """Background flange pose sampling; each read uses its own ec dict."""
    interval = 1.0 / max(1.0, float(hz))
    coord = xCoreSDK_python.CoordinateType.flangeInBase
    while not stop_event.is_set():
        t_start = time.perf_counter()
        try:
            ec: dict = {}
            pose6 = robot.posture(coord, ec)
            if ec.get("ec", 0) != 0:
                raise RuntimeError(str(ec.get("message", ec)))
            ts = time.time()
            with lock:
                out.append({"ts": ts, "pose6": [float(v) for v in pose6[:6]]})
        except Exception as exc:
            lost_count[0] += 1
            if on_error is not None:
                on_error(exc)
        elapsed = time.perf_counter() - t_start
        if elapsed < interval:
            time.sleep(interval - elapsed)


__all__ = [
    "DEFAULT_LOCAL_IP",
    "DEFAULT_ROBOT_IP",
    "close_drag",
    "connect_lbot_for_motion",
    "connect_robot_for_capture",
    "move_rt_cartesian_path",
    "open_drag",
    "read_flange_pose6",
    "sample_loop",
    "xCoreSDK_python",
]
