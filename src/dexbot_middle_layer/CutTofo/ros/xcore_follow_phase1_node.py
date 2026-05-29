#!/usr/bin/env python3
"""
阶段一拔刀跟随节点（瘦版）：经 ``XCoreLbotRobot`` 直连 SDK，不内嵌 SDK 包装。

支持：
- ``/follow/execute_sequence``：五步批量接近
- ``/follow/target_pose``：单点 TCP（抓握后沿 Y 回撤）
- ``/follow/hand_o6_deg``：O6 抓握
- ``/follow/move_abs_joints_rad``：七关节 MoveAbsJ 回位
- ``/follow/safety_status`` 门控 + ``/follow/segment_done`` 握手
- ``/follow/current_tcp_pose`` 反馈
"""

from __future__ import annotations

import json
import os
import threading
import time
from typing import Any, Callable, Dict, List, Optional

import rclpy
from dexbot_bottom_layer.lbot_catch.arm_api.Python.lbot.lbot_api import (
    LbotArm,
    LbotEuler,
    LbotPosition,
)
from dexbot_bottom_layer.lbot_catch.arm_api.Python.lbot.lbot_robot_xcore import (
    XCoreLbotRobot,
)
from geometry_msgs.msg import PoseStamped
from rclpy.node import Node
from rclpy.qos import DurabilityPolicy, HistoryPolicy, QoSProfile, ReliabilityPolicy
from scipy.spatial.transform import Rotation as R
from std_msgs.msg import String

from CutTofo.ros.xcore_phase1_motion import move_tcp_fixed_orientation, run_follow_sequence
from CutTofo.ros.xcore_phase1_paths import (
    default_xcore_sdk_root,
    ensure_linkerbot_sdk_on_path,
    resolve_linkerbot_sdk_src,
)

_TCP_POSE_QOS = QoSProfile(
    reliability=ReliabilityPolicy.RELIABLE,
    durability=DurabilityPolicy.VOLATILE,
    history=HistoryPolicy.KEEP_LAST,
    depth=10,
)

_DEFAULT_ROS_DOMAIN_ID = "42"


def _as_bool(v: Any) -> bool:
    if isinstance(v, bool):
        return v
    if isinstance(v, (int, float)):
        return v != 0
    return str(v).strip().lower() in ("1", "true", "yes", "on")


def _arm_from_param(arm_type: str) -> LbotArm:
    s = (arm_type or "").strip().lower()
    if s in ("right", "r", "1"):
        return LbotArm.RIGHT_ARM
    return LbotArm.LEFT_ARM


class XcoreFollowPhase1Node(Node):
    def __init__(self) -> None:
        super().__init__("xcore_follow_phase1")

        self.declare_parameter("robot_ip", "192.168.10.21")
        self.declare_parameter("arm_type", "right")
        self.declare_parameter("xcore_sdk_root", default_xcore_sdk_root())
        self.declare_parameter("xcore_local_ip", "")
        self.declare_parameter("xcore_robot_class", "")
        self.declare_parameter("target_topic", "/follow/target_pose")
        self.declare_parameter("safety_topic", "/follow/safety_status")
        self.declare_parameter("current_tcp_pose_topic", "/follow/current_tcp_pose")
        self.declare_parameter("segment_done_topic", "/follow/segment_done")
        self.declare_parameter("execute_sequence_topic", "/follow/execute_sequence")
        self.declare_parameter("hand_o6_enable", True)
        self.declare_parameter("hand_o6_command_topic", "/follow/hand_o6_deg")
        self.declare_parameter("hand_can_interface", "can0")
        self.declare_parameter("hand_can_interface_type", "socketcan")
        self.declare_parameter("hand_o6_side", "left")
        self.declare_parameter("hand_o6_settle_sec", 0.45)
        self.declare_parameter("move_abs_joints_topic", "/follow/move_abs_joints_rad")
        self.declare_parameter("tool_frame_name", "cut_tofo_tcp")
        self.declare_parameter("tool_offset_x", 0.025)
        self.declare_parameter("tool_offset_y", 0.0)
        self.declare_parameter("tool_offset_z", 0.08)
        self.declare_parameter("tool_offset_roll", 0.0)
        self.declare_parameter("tool_offset_pitch", 0.0)
        self.declare_parameter("tool_offset_yaw", 0.0)
        self.declare_parameter("vel_scale", 0.15)
        self.declare_parameter("accel_scale", 0.15)
        self.declare_parameter("min_move_interval_sec", 1.5)
        self.declare_parameter("sequence_inter_waypoint_sleep_sec", 0.05)
        self.declare_parameter("tcp_pose_pub_rate_hz", 10.0)
        self.declare_parameter("sdk_ik_pos_tol_m", 0.012)
        self.declare_parameter("linkerbot_sdk_src", "")

        self._robot_ip = str(self.get_parameter("robot_ip").value).strip()
        self._arm_type = str(self.get_parameter("arm_type").value).strip().lower()
        self._arm = _arm_from_param(self._arm_type)
        self._xcore_sdk_root = str(self.get_parameter("xcore_sdk_root").value).strip()
        self._xcore_local_ip = str(self.get_parameter("xcore_local_ip").value).strip()
        self._xcore_robot_class = str(self.get_parameter("xcore_robot_class").value).strip()
        self._target_topic = str(self.get_parameter("target_topic").value).strip()
        self._safety_topic = str(self.get_parameter("safety_topic").value).strip()
        self._current_tcp_topic = str(self.get_parameter("current_tcp_pose_topic").value).strip()
        self._segment_done_topic = str(self.get_parameter("segment_done_topic").value).strip()
        self._execute_sequence_topic = str(self.get_parameter("execute_sequence_topic").value).strip()
        self._hand_o6_enable = _as_bool(self.get_parameter("hand_o6_enable").value)
        self._hand_o6_topic = str(self.get_parameter("hand_o6_command_topic").value).strip()
        self._hand_can_if = str(self.get_parameter("hand_can_interface").value).strip()
        self._hand_can_if_type = str(self.get_parameter("hand_can_interface_type").value).strip()
        self._hand_o6_side = str(self.get_parameter("hand_o6_side").value).strip().lower()
        self._hand_o6_settle = max(0.0, float(self.get_parameter("hand_o6_settle_sec").value))
        self._move_abs_topic = str(self.get_parameter("move_abs_joints_topic").value).strip()
        self._tool_name = str(self.get_parameter("tool_frame_name").value).strip()
        self._tx = float(self.get_parameter("tool_offset_x").value)
        self._ty = float(self.get_parameter("tool_offset_y").value)
        self._tz = float(self.get_parameter("tool_offset_z").value)
        self._tr = float(self.get_parameter("tool_offset_roll").value)
        self._tp = float(self.get_parameter("tool_offset_pitch").value)
        self._tw = float(self.get_parameter("tool_offset_yaw").value)
        self._vel_scale = max(0.02, float(self.get_parameter("vel_scale").value))
        self._accel_scale = max(0.02, float(self.get_parameter("accel_scale").value))
        self._min_interval = max(0.0, float(self.get_parameter("min_move_interval_sec").value))
        self._sequence_inter_sleep = max(
            0.0, float(self.get_parameter("sequence_inter_waypoint_sleep_sec").value)
        )
        self._ik_tol = max(1e-4, float(self.get_parameter("sdk_ik_pos_tol_m").value))
        self._linkerbot_src_param = str(self.get_parameter("linkerbot_sdk_src").value).strip()

        self._safety_status = "HOLD"
        self._lock = threading.Lock()
        self._busy = False
        self._last_move_t = 0.0
        self._segment_done_seq = 0
        self._o6_hand = None
        self._o6_cmd_serial = threading.Lock()
        self._robot: Optional[XCoreLbotRobot] = None

        if self._xcore_sdk_root:
            os.environ["DEXBOT_XCORE_SDK_ROOT"] = self._xcore_sdk_root
        if self._xcore_local_ip:
            os.environ["DEXBOT_XCORE_LOCAL_IP"] = self._xcore_local_ip
        if self._xcore_robot_class:
            os.environ["DEXBOT_XCORE_ROBOT_CLASS"] = self._xcore_robot_class

        self._robot = XCoreLbotRobot(self._robot_ip)
        self.get_logger().info(
            f"连接 {self._robot_ip} arm={self._arm_type}（XCoreLbotRobot + SDK）…"
        )
        if not self._robot.connect():
            raise RuntimeError(f"机器人连接失败: {self._robot.get_last_error()}")
        if not self._apply_tool_frame():
            self.get_logger().error("工具坐标系设置失败")

        lb_src = resolve_linkerbot_sdk_src(self._xcore_sdk_root, self._linkerbot_src_param)
        ensure_linkerbot_sdk_on_path(lb_src)
        if self._hand_o6_enable:
            self.get_logger().info(f"linkerbot SDK: {lb_src} exists={os.path.isdir(lb_src)}")

        self.create_subscription(PoseStamped, self._target_topic, self._target_cb, 10)
        self.create_subscription(String, self._safety_topic, self._safety_cb, 10)
        if self._execute_sequence_topic:
            self.create_subscription(
                String, self._execute_sequence_topic, self._execute_sequence_cb, 10
            )
        if self._hand_o6_enable and self._hand_o6_topic:
            self.create_subscription(String, self._hand_o6_topic, self._hand_o6_cb, 10)
        if self._move_abs_topic:
            self.create_subscription(String, self._move_abs_topic, self._move_abs_joints_cb, 10)

        self._tcp_pose_pub = self.create_publisher(
            PoseStamped, self._current_tcp_topic, _TCP_POSE_QOS
        )
        self._segment_done_pub = self.create_publisher(String, self._segment_done_topic, 10)
        rate = max(1.0, float(self.get_parameter("tcp_pose_pub_rate_hz").value))
        self.create_timer(1.0 / rate, self._publish_current_tcp_pose)
        self._publish_current_tcp_pose()

        self.get_logger().info(
            "xcore_follow_phase1 已启动: "
            f"target={self._target_topic}, sequence={self._execute_sequence_topic}, "
            f"hand_o6={self._hand_o6_topic if self._hand_o6_enable else '(关)'}, "
            f"move_abs={self._move_abs_topic}, segment_done={self._segment_done_topic}"
        )

    def _joint_speed_accel(self) -> tuple[float, float]:
        return self._vel_scale, self._accel_scale

    def _apply_tool_frame(self) -> bool:
        assert self._robot is not None
        pos = LbotPosition(self._tx, self._ty, self._tz)
        eul = LbotEuler(self._tr, self._tp, self._tw)
        if not self._robot.set_tool_frame(self._arm, self._tool_name, pos, eul):
            return False
        return bool(self._robot.change_tool_frame(self._arm, self._tool_name))

    def _emit_segment_done(self, tag: str) -> None:
        self._segment_done_seq += 1
        m = String()
        m.data = f"{self._segment_done_seq}:{tag}"
        self._segment_done_pub.publish(m)

    def _safety_ok(self) -> bool:
        return self._safety_status == "OK"

    def _safety_cb(self, msg: String) -> None:
        status = (msg.data or "").strip().upper()
        if status in ("OK", "HOLD", "STOP") and status != self._safety_status:
            self.get_logger().info(f"安全状态: {self._safety_status} -> {status}")
            self._safety_status = status

    @staticmethod
    def _parse_sequence_json(raw: str) -> Dict[str, Any]:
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
            raise ValueError("waypoints empty")
        return data

    def _begin_motion_or_skip(self) -> Optional[str]:
        """返回 None 表示已占用 _busy；否则返回 segment_done 标签并勿执行。"""
        if self._safety_status != "OK":
            return "SKIP_safety" if self._safety_status != "STOP" else "SKIP_safety"
        now = time.monotonic()
        if now - self._last_move_t < self._min_interval:
            return "SKIP_interval"
        with self._lock:
            if self._busy:
                return "SKIP_busy"
            self._busy = True
        return None

    def _execute_sequence_cb(self, msg: String) -> None:
        raw = (msg.data or "").strip()
        if not raw:
            self._emit_segment_done("FAIL")
            return
        try:
            spec = self._parse_sequence_json(raw)
        except Exception as e:
            self.get_logger().error(f"execute_sequence JSON 无效: {e}")
            self._emit_segment_done("FAIL")
            return

        with self._lock:
            if self._busy:
                self._emit_segment_done("SKIP_busy")
                return
            self._busy = True

        def _worker() -> None:
            tag = "FAIL"
            try:
                if self._safety_status != "OK":
                    tag = "SKIP_safety"
                    return
                assert self._robot is not None
                spd, acc = self._joint_speed_accel()
                spec["inter_sleep_sec"] = spec.get(
                    "inter_sleep_sec", self._sequence_inter_sleep
                )
                ok = run_follow_sequence(
                    self._robot,
                    self._arm,
                    spec,
                    speed=spd,
                    accel=acc,
                    block=True,
                    ik_pos_tol_m=self._ik_tol,
                    safety_ok=self._safety_ok,
                )
                tag = "OK" if ok else "FAIL"
                if ok:
                    self._last_move_t = time.monotonic()
            except Exception as e:
                self.get_logger().error(f"execute_sequence 异常: {e}")
            finally:
                with self._lock:
                    self._busy = False
                self._emit_segment_done(tag)

        threading.Thread(target=_worker, daemon=True, name="phase1_sequence").start()

    def _target_cb(self, msg: PoseStamped) -> None:
        skip = self._begin_motion_or_skip()
        if skip:
            self._emit_segment_done(skip)
            return

        def _worker() -> None:
            tag = "FAIL"
            try:
                assert self._robot is not None
                px = float(msg.pose.position.x)
                py = float(msg.pose.position.y)
                pz = float(msg.pose.position.z)
                qx = float(msg.pose.orientation.x)
                qy = float(msg.pose.orientation.y)
                qz = float(msg.pose.orientation.z)
                qw = float(msg.pose.orientation.w)
                spd, acc = self._joint_speed_accel()
                ok = move_tcp_fixed_orientation(
                    self._robot,
                    self._arm,
                    px,
                    py,
                    pz,
                    qx,
                    qy,
                    qz,
                    qw,
                    speed=spd,
                    accel=acc,
                    block=True,
                    ik_pos_tol_m=self._ik_tol,
                )
                tag = "OK" if ok else "FAIL"
                if ok:
                    self._last_move_t = time.monotonic()
            except Exception as e:
                self.get_logger().error(f"target_pose 异常: {e}")
            finally:
                with self._lock:
                    self._busy = False
                self._emit_segment_done(tag)

        threading.Thread(target=_worker, daemon=True, name="phase1_target").start()

    def _ensure_o6(self) -> bool:
        if self._o6_hand is not None:
            return True
        try:
            from linkerbot import O6  # type: ignore

            self._o6_hand = O6(
                side=self._hand_o6_side,
                interface_name=self._hand_can_if,
                interface_type=self._hand_can_if_type,
            )
            return True
        except Exception as e:
            self.get_logger().error(f"O6 连接失败: {e}")
            return False

    def _hand_o6_cb(self, msg: String) -> None:
        if not self._hand_o6_enable:
            return
        parts = [p.strip() for p in (msg.data or "").split(",") if p.strip()]
        if len(parts) != 6:
            self._emit_segment_done("FAIL")
            return
        try:
            vals = [float(x) for x in parts]
        except ValueError:
            self._emit_segment_done("FAIL")
            return

        def _worker() -> None:
            with self._o6_cmd_serial:
                if self._safety_status != "OK":
                    self._emit_segment_done("SKIP_safety")
                    return
                tw0 = time.monotonic()
                acquired = False
                while time.monotonic() - tw0 < 10.0:
                    with self._lock:
                        if not self._busy:
                            self._busy = True
                            acquired = True
                            break
                    time.sleep(0.02)
                if not acquired:
                    self._emit_segment_done("SKIP_busy")
                    return
                ok = False
                try:
                    if self._ensure_o6():
                        self._o6_hand.angle.set_angles(vals)
                        if self._hand_o6_settle > 0.0:
                            time.sleep(self._hand_o6_settle)
                        ok = True
                        self._last_move_t = time.monotonic()
                except Exception as e:
                    self.get_logger().error(f"O6 set_angles 失败: {e}")
                finally:
                    with self._lock:
                        self._busy = False
                    self._emit_segment_done("OK" if ok else "FAIL")

        threading.Thread(target=_worker, daemon=True, name="phase1_o6").start()

    @staticmethod
    def _parse_joints_rad(raw: str) -> Optional[List[float]]:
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
        joints = self._parse_joints_rad(msg.data)
        if joints is None:
            self._emit_segment_done("FAIL")
            return
        skip = self._begin_motion_or_skip()
        if skip:
            self._emit_segment_done(skip)
            return

        def _worker() -> None:
            tag = "FAIL"
            try:
                assert self._robot is not None
                spd, acc = self._joint_speed_accel()
                ok = self._robot.move_to_joint_target(
                    self._arm, joints, speed=spd, accel=acc, block=True
                )
                tag = "OK" if ok else "FAIL"
                if ok:
                    self._last_move_t = time.monotonic()
                else:
                    self.get_logger().warn(
                        f"move_abs_joints 失败: {self._robot.get_last_error()}"
                    )
            finally:
                with self._lock:
                    self._busy = False
                self._emit_segment_done(tag)

        threading.Thread(target=_worker, daemon=True, name="phase1_move_abs").start()

    def _publish_current_tcp_pose(self) -> None:
        if self._robot is None:
            return
        try:
            pose = self._robot.get_cartesian_pose(self._arm)
            if pose is None:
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
            out = PoseStamped()
            out.header.stamp = self.get_clock().now().to_msg()
            out.header.frame_id = "Body_Base_link"
            out.pose.position.x = float(pos.x)
            out.pose.position.y = float(pos.y)
            out.pose.position.z = float(pos.z)
            q = R.from_euler(
                "xyz", [float(euler.x), float(euler.y), float(euler.z)]
            ).as_quat()
            out.pose.orientation.x = float(q[0])
            out.pose.orientation.y = float(q[1])
            out.pose.orientation.z = float(q[2])
            out.pose.orientation.w = float(q[3])
            self._tcp_pose_pub.publish(out)
        except Exception as e:
            self.get_logger().warn(f"发布 TCP 失败: {e}")

    def destroy_node(self) -> None:
        if self._o6_hand is not None:
            try:
                self._o6_hand.close()
            except Exception:
                pass
            self._o6_hand = None
        if self._robot is not None:
            try:
                self._robot.disconnect()
            except Exception:
                pass
            self._robot = None
        super().destroy_node()


def main(args: Optional[List[str]] = None) -> None:
    os.environ.setdefault("ROS_DOMAIN_ID", _DEFAULT_ROS_DOMAIN_ID)
    rclpy.init(args=args)
    node: Optional[XcoreFollowPhase1Node] = None
    try:
        node = XcoreFollowPhase1Node()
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
