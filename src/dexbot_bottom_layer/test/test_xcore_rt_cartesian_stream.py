import threading
import time
from types import SimpleNamespace

import numpy as np
import pytest
from builtin_interfaces.msg import Time
from geometry_msgs.msg import PoseStamped

from dexbot_bottom_layer.lbot_catch.arm_api.Python.lbot.lbot_robot_xcore import (
    LbotArm,
    LbotEuler,
    LbotPosition,
    XCoreLbotRobot,
)
from dexbot_bottom_layer.xcore_controller_node import RobotControllerNode


class _FakeRtController:
    def __init__(self):
        self.fc_coor = None
        self.control_loop = None
        self.start_mode = None
        self.start_loop_flag = None
        self.stop_move_calls = 0
        self.stop_loop_calls = 0

    def setFcCoor(self, matrix16, frame_type, ec):
        self.fc_coor = (list(matrix16), frame_type)
        ec["ec"] = 0

    def setControlLoopCar(self, callback, priority=0, useStateDataInLoop=False):
        self.control_loop = {
            "callback": callback,
            "priority": priority,
            "use_state": useStateDataInLoop,
        }

    def startMove(self, mode, ec=None):
        self.start_mode = mode
        if ec is not None:
            ec["ec"] = 0

    def startLoop(self, blocking):
        self.start_loop_flag = blocking

    def stopMove(self, ec=None):
        self.stop_move_calls += 1
        if ec is not None:
            ec["ec"] = 0

    def stopLoop(self, ec=None):
        self.stop_loop_calls += 1
        if ec is not None:
            ec["ec"] = 0

    def reconnectNetwork(self, ec):
        ec["ec"] = 0


class _FakeRobot:
    def __init__(self, rt_controller):
        self.rt_controller = rt_controller
        self.calls = []

    def setOperateMode(self, mode, ec):
        self.calls.append(("setOperateMode", mode))
        ec["ec"] = 0

    def setPowerState(self, value, ec):
        self.calls.append(("setPowerState", bool(value)))
        ec["ec"] = 0

    def setMotionControlMode(self, mode, ec):
        self.calls.append(("setMotionControlMode", mode))
        ec["ec"] = 0

    def setRtNetworkTolerance(self, value, ec):
        self.calls.append(("setRtNetworkTolerance", value))
        ec["ec"] = 0

    def getRtMotionController(self):
        return self.rt_controller


class _FakeXCore:
    class OperateMode:
        automatic = "automatic"

    class MotionControlMode:
        RtCommandMode = "rt"
        NrtCommandMode = "nrt"

    class RtControllerMode:
        cartesianPosition = "cartesian_position"
        cartesianImpedance = "cartesian_impedance"

    class FrameType:
        world = "world"

    class CartesianPosition:
        def __init__(self, matrix16):
            self.matrix16 = list(matrix16)
            self.finished = False

        def setFinished(self):
            self.finished = True


def _make_robot_backend():
    backend = XCoreLbotRobot()
    backend._connected = True
    backend._xcore = _FakeXCore()
    backend._rt_stream_lock = threading.RLock()
    backend._rt_cartesian_active = False
    backend._rt_cartesian_stop = threading.Event()
    backend._rt_cartesian_target = None
    backend._rt_cartesian_last_target_ts = 0.0
    backend._rt_cartesian_timeout_s = 0.2
    backend._rt_cartesian_position_only = False
    backend._rt_cartesian_mode = None
    backend._rt_cartesian_error = ""
    backend._rt_cartesian_status = "inactive"
    backend._state_streaming = False
    backend._state_stream_interval_ms = 8
    backend._mode_rt = False
    backend._joint_count = 7
    backend._last_pose = (
        LbotPosition(x=-0.4, y=0.1, z=0.2),
        LbotEuler(x=0.0, y=0.1, z=-0.2),
    )
    now = time.time()
    backend._last_state_ts = now
    backend._last_pose_ts = now
    backend._last_joint_ts = now
    rt_controller = _FakeRtController()
    backend._robot = _FakeRobot(rt_controller)
    return backend, rt_controller


def test_rt_cartesian_stream_lifecycle():
    backend, rt_controller = _make_robot_backend()

    started = backend.start_rt_cartesian_stream(
        timeout_ms=150,
        use_impedance=False,
        position_only=False,
    )

    assert started is True
    assert backend.get_rt_cartesian_stream_state()["active"] is True
    assert backend.get_rt_cartesian_stream_state()["status"] == "running"
    assert rt_controller.start_mode == _FakeXCore.RtControllerMode.cartesianPosition
    assert rt_controller.control_loop is not None

    target = [-0.3, 0.1, 0.2, 0.0, 0.1, -0.2]
    backend.update_rt_cartesian_target(target)
    state = backend.get_rt_cartesian_stream_state()
    assert state["target_pose"] == target
    assert state["timed_out"] is False

    stopped = backend.stop_rt_cartesian_stream()
    assert stopped is True
    state = backend.get_rt_cartesian_stream_state()
    assert state["active"] is False
    assert state["status"] == "inactive"
    assert rt_controller.stop_move_calls >= 1
    assert rt_controller.stop_loop_calls >= 1


def test_rt_cartesian_stream_times_out_without_target_updates():
    backend, _ = _make_robot_backend()
    assert backend.start_rt_cartesian_stream(timeout_ms=50) is True

    time.sleep(0.08)
    state = backend.get_rt_cartesian_stream_state()

    assert state["timed_out"] is True
    assert state["status"] == "timeout"


def test_rt_cartesian_command_converts_flange_pose_before_sdk_command():
    backend, _ = _make_robot_backend()
    backend._flange_to_end_pose = lambda pose6: [
        pose6[0] + 1.0,
        pose6[1] + 2.0,
        pose6[2] + 3.0,
        pose6[3],
        pose6[4],
        pose6[5],
    ]

    cmd = backend._rt_cartesian_command_from_pose([0.1, 0.2, 0.3, 0.0, 0.0, 0.0])

    assert cmd.matrix16[3] == pytest.approx(1.1)
    assert cmd.matrix16[7] == pytest.approx(2.2)
    assert cmd.matrix16[11] == pytest.approx(3.3)


def test_get_cartesian_pose_does_not_treat_fresh_joint_timestamp_as_fresh_pose():
    backend, _ = _make_robot_backend()
    backend._connected = True
    stale_pose = (
        LbotPosition(x=1.0, y=2.0, z=3.0),
        LbotEuler(x=0.1, y=0.2, z=0.3),
    )
    fresh_pose = (
        LbotPosition(x=4.0, y=5.0, z=6.0),
        LbotEuler(x=0.4, y=0.5, z=0.6),
    )
    backend._last_pose = stale_pose
    backend._last_pose_ts = time.time() - 2.0
    backend._last_joints = [0.0] * 7
    backend._last_joint_ts = time.time()
    backend._query_cartesian_pose = lambda: fresh_pose
    backend._query_joint_positions = lambda: [0.1] * 7

    pose = backend.get_cartesian_pose(LbotArm.RIGHT_ARM)

    assert pose[0].x == pytest.approx(4.0)
    assert pose[0].y == pytest.approx(5.0)
    assert pose[0].z == pytest.approx(6.0)


def test_node_blocks_rt_stream_when_other_motion_modes_are_active():
    node = RobotControllerNode.__new__(RobotControllerNode)
    node._cartjog_thread = SimpleNamespace(is_alive=lambda: True)
    node._rtfollow_thread = None
    node._rt_cart_stream_active = False

    allowed, reason = node._can_start_rt_cartesian_stream()

    assert allowed is False
    assert reason == "cartesian_jog_active"


def test_node_blocks_rt_stream_when_move_service_is_active():
    node = RobotControllerNode.__new__(RobotControllerNode)
    node._cartjog_thread = None
    node._rtfollow_thread = None
    node._rt_cart_stream_active = False
    node._motion_srv_active = "move_joints"

    allowed, reason = node._can_start_rt_cartesian_stream()

    assert allowed is False
    assert reason == "motion_service_active:move_joints"


def test_node_ignores_non_flange_in_base_pose_targets():
    updates = []

    class _FakeRobot:
        @staticmethod
        def update_rt_cartesian_target(pose6):
            updates.append(pose6)
            return True

    node = RobotControllerNode.__new__(RobotControllerNode)
    node.controller = SimpleNamespace(robot=_FakeRobot())
    node._rt_cart_stream_lock = threading.RLock()
    node._rt_cart_stream_active = True
    node._rt_cart_stream_last_pose = None
    node._rt_cart_stream_last_msg_time = 0.0
    node._is_rt_cartesian_stream_active = lambda: True
    node.get_logger = lambda: SimpleNamespace(warn=lambda *args, **kwargs: None)

    msg = PoseStamped()
    msg.header.frame_id = "map"
    msg.pose.orientation.w = 1.0

    node.rt_cartesian_stream_target_callback(msg)

    assert updates == []


def test_node_ignores_empty_frame_id_pose_targets():
    updates = []

    class _FakeRobot:
        @staticmethod
        def update_rt_cartesian_target(pose6):
            updates.append(pose6)
            return True

    node = RobotControllerNode.__new__(RobotControllerNode)
    node.controller = SimpleNamespace(robot=_FakeRobot())
    node._rt_cart_stream_lock = threading.RLock()
    node._rt_cart_stream_active = True
    node._rt_cart_stream_last_pose = None
    node._rt_cart_stream_last_msg_time = 0.0
    node._is_rt_cartesian_stream_active = lambda: True
    node.get_logger = lambda: SimpleNamespace(warn=lambda *args, **kwargs: None)

    msg = PoseStamped()
    msg.header.frame_id = ""
    msg.pose.orientation.w = 1.0

    node.rt_cartesian_stream_target_callback(msg)

    assert updates == []


def test_node_status_publisher_stops_timed_out_stream():
    published = []

    class _FakeClock:
        @staticmethod
        def now():
            return SimpleNamespace(to_msg=lambda: Time(sec=123, nanosec=456))

    class _FakeRobot:
        def __init__(self):
            self.stop_calls = []
            self.state = {
                "active": True,
                "status": "running",
                "message": "",
                "use_impedance": False,
                "position_only": False,
                "timeout_ms": 100,
                "last_target_age_ms": 220.0,
                "timed_out": True,
                "target_pose": [-0.4, 0.1, 0.2, 0.0, 0.1, -0.2],
            }

        def get_rt_cartesian_stream_state(self):
            return dict(self.state)

        def stop_rt_cartesian_stream(self, *, status="inactive", message=""):
            self.stop_calls.append((status, message))
            self.state.update({
                "active": False,
                "status": status,
                "message": message,
                "timed_out": True,
            })
            return True

    node = RobotControllerNode.__new__(RobotControllerNode)
    node.controller = SimpleNamespace(robot=_FakeRobot())
    node._rt_cart_stream_lock = threading.RLock()
    node._rt_cart_stream_active = False
    node._rt_cart_stream_last_pose = None
    node._rt_cart_stream_last_msg_time = 0.0
    node._rt_cart_stream_timeout_ms = 100
    node._rt_cart_stream_status_pub = SimpleNamespace(publish=published.append)
    node.get_clock = lambda: _FakeClock()

    node._publish_rt_cartesian_stream_status()

    assert node.controller.robot.stop_calls
    assert node.controller.robot.stop_calls[0][0] == "timeout"
    assert published[-1].state == "timeout"
    assert published[-1].active is False


def test_get_state_returns_flange_pose_even_when_tool_offset_enabled():
    flange_pose = [-0.4, 0.1, 0.2, 0.0, 0.1, -0.2]
    grasp_calls = []
    node = RobotControllerNode.__new__(RobotControllerNode)
    node._enable_tool_offset = True
    node._refresh_runtime_modes_from_params = lambda: None
    node.controller = SimpleNamespace(
        get_current_joints=lambda: np.array([0.1] * 7, dtype=float),
        get_pose_from_joints_fk=lambda j: np.array(flange_pose, dtype=float),
        get_current_pose=lambda: flange_pose,
        get_current_grasp_pose=lambda: grasp_calls.append(True) or [9.0] * 6,
    )
    node.get_logger = lambda: SimpleNamespace(error=lambda *args, **kwargs: None)
    response = SimpleNamespace(
        joint_positions=[],
        cartesian_pose=SimpleNamespace(
            position=SimpleNamespace(x=0.0, y=0.0, z=0.0),
            orientation=SimpleNamespace(x=0.0, y=0.0, z=0.0, w=0.0),
        ),
        success=False,
        message="",
    )

    result = node.get_state_callback(SimpleNamespace(), response)

    assert grasp_calls == []
    assert result.success is True
    assert result.cartesian_pose.position.x == pytest.approx(flange_pose[0])
    assert result.cartesian_pose.position.y == pytest.approx(flange_pose[1])
    assert result.cartesian_pose.position.z == pytest.approx(flange_pose[2])

