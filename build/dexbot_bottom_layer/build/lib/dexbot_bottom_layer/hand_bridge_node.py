#!/usr/bin/env python3
"""
Dexrob Hand Bridge Node
=======================

独立灵巧手 CAN 控制节点（不依赖 /robot/gripper_action 字符串协议）。
提供强类型服务：
- /hand/execute_action
- /hand/set_position
- /hand/set_velocity
- /hand/set_effort
- /hand/get_snapshot
- /hand/list_actions
"""

import os
from typing import Iterable, List

import rclpy
from rclpy.node import Node

from dexbot_interfaces_low.srv import (
    HandExecuteAction,
    HandGetSnapshot,
    HandListActions,
    HandSetEffort,
    HandSetPosition,
    HandSetVelocity,
)
from .xcore_controller.hand_controller import HandController


class HandBridgeNode(Node):
    """独立手控桥接节点。"""

    DEFAULT_JOINT_COUNT = 10

    def __init__(self):
        super().__init__("hand_bridge_node")

        self.declare_parameter("hand_type", "right")
        self.declare_parameter("hand_config", "L10_positions.yaml")
        self.declare_parameter("hand_can_interface", "can0")
        self.declare_parameter("hand_can_interface_type", "socketcan")
        self.declare_parameter(
            "hand_model", os.environ.get("DEXBOT_HAND_MODEL", "l20lite")
        )

        self.hand_type = str(self.get_parameter("hand_type").value).lower()
        self.hand_config = str(self.get_parameter("hand_config").value)
        self.hand_can_interface = str(self.get_parameter("hand_can_interface").value)
        self.hand_can_interface_type = str(
            self.get_parameter("hand_can_interface_type").value
        )
        self.hand_model = str(self.get_parameter("hand_model").value).lower()

        self.get_logger().info(
            "Starting hand bridge: "
            f"hand_type={self.hand_type}, config={self.hand_config}, "
            f"can_if={self.hand_can_interface}, can_type={self.hand_can_interface_type}, "
            f"model={self.hand_model}"
        )

        self.hand = self._create_hand_controller()

        self.srv_execute_action = self.create_service(
            HandExecuteAction, "/hand/execute_action", self.execute_action_callback
        )
        self.srv_set_position = self.create_service(
            HandSetPosition, "/hand/set_position", self.set_position_callback
        )
        self.srv_set_velocity = self.create_service(
            HandSetVelocity, "/hand/set_velocity", self.set_velocity_callback
        )
        self.srv_set_effort = self.create_service(
            HandSetEffort, "/hand/set_effort", self.set_effort_callback
        )
        self.srv_get_snapshot = self.create_service(
            HandGetSnapshot, "/hand/get_snapshot", self.get_snapshot_callback
        )
        self.srv_list_actions = self.create_service(
            HandListActions, "/hand/list_actions", self.list_actions_callback
        )

        self.get_logger().info("Hand bridge services ready")

    def _create_hand_controller(self) -> HandController:
        return HandController(
            robot_instance=None,
            hand_type=self.hand_type,
            yaml_file=self.hand_config,
            can_interface=self.hand_can_interface,
            can_interface_type=self.hand_can_interface_type,
            hand_model=self.hand_model,
        )

    def _ensure_hand(self) -> bool:
        if self.hand is None:
            self.hand = self._create_hand_controller()
        return self.hand is not None

    @staticmethod
    def _to_float_list(values: Iterable[float]) -> List[float]:
        return [float(v) for v in values]

    def _validate_values(self, values: List[float]) -> str:
        expected = getattr(self.hand, "joint_count", self.DEFAULT_JOINT_COUNT)
        if len(values) != expected:
            return f"Expected {expected} values, got {len(values)}"
        return ""

    def _hand_error(self) -> str:
        if self.hand is None:
            return ""
        if hasattr(self.hand, "describe_status"):
            try:
                detail = str(self.hand.describe_status() or "").strip()
                if detail:
                    return detail
            except Exception:
                pass
        err = getattr(self.hand, "last_error", None)
        if err is None:
            return ""
        err = str(err).strip()
        return err

    def execute_action_callback(self, request, response):
        try:
            if not self._ensure_hand():
                response.success = False
                detail = self._hand_error()
                response.message = (
                    f"Hand controller unavailable: {detail}"
                    if detail
                    else "Hand controller unavailable"
                )
                return response
            action_name = request.action_name.strip()
            success = self.hand.execute_action(action_name)
            response.success = bool(success)
            if success:
                response.message = f"Action '{action_name}' completed"
            else:
                detail = self._hand_error()
                response.message = (
                    f"Action '{action_name}' failed: {detail}"
                    if detail
                    else f"Action '{action_name}' failed"
                )
        except Exception as e:
            response.success = False
            response.message = f"Error: {e}"
            self.get_logger().error(response.message)
        return response

    def set_position_callback(self, request, response):
        try:
            if not self._ensure_hand():
                response.success = False
                detail = self._hand_error()
                response.message = (
                    f"Hand controller unavailable: {detail}"
                    if detail
                    else "Hand controller unavailable"
                )
                return response
            values = self._to_float_list(request.values)
            err = self._validate_values(values)
            if err:
                response.success = False
                response.message = err
                return response
            success = self.hand.set_position(values)
            response.success = bool(success)
            if success:
                response.message = "Position set"
            else:
                detail = self._hand_error()
                response.message = (
                    f"Position set failed: {detail}"
                    if detail
                    else "Position set failed"
                )
        except Exception as e:
            response.success = False
            response.message = f"Error: {e}"
            self.get_logger().error(response.message)
        return response

    def set_velocity_callback(self, request, response):
        try:
            if not self._ensure_hand():
                response.success = False
                detail = self._hand_error()
                response.message = (
                    f"Hand controller unavailable: {detail}"
                    if detail
                    else "Hand controller unavailable"
                )
                return response
            values = self._to_float_list(request.values)
            err = self._validate_values(values)
            if err:
                response.success = False
                response.message = err
                return response
            success = self.hand.set_velocity(values)
            response.success = bool(success)
            if success:
                response.message = "Velocity set"
            else:
                detail = self._hand_error()
                response.message = (
                    f"Velocity set failed: {detail}"
                    if detail
                    else "Velocity set failed"
                )
        except Exception as e:
            response.success = False
            response.message = f"Error: {e}"
            self.get_logger().error(response.message)
        return response

    def set_effort_callback(self, request, response):
        try:
            if not self._ensure_hand():
                response.success = False
                detail = self._hand_error()
                response.message = (
                    f"Hand controller unavailable: {detail}"
                    if detail
                    else "Hand controller unavailable"
                )
                return response
            values = self._to_float_list(request.values)
            err = self._validate_values(values)
            if err:
                response.success = False
                response.message = err
                return response
            success = self.hand.set_effort(values)
            response.success = bool(success)
            if success:
                response.message = "Effort set"
            else:
                detail = self._hand_error()
                response.message = (
                    f"Effort set failed: {detail}"
                    if detail
                    else "Effort set failed"
                )
        except Exception as e:
            response.success = False
            response.message = f"Error: {e}"
            self.get_logger().error(response.message)
        return response

    def get_snapshot_callback(self, request, response):
        del request
        try:
            if not self._ensure_hand():
                response.success = False
                detail = self._hand_error()
                response.message = (
                    f"Hand controller unavailable: {detail}"
                    if detail
                    else "Hand controller unavailable"
                )
                return response
            snap = self.hand.get_snapshot()
            if snap is None:
                response.success = False
                detail = self._hand_error()
                response.message = (
                    f"Snapshot unavailable: {detail}"
                    if detail
                    else "Snapshot unavailable"
                )
                return response

            response.success = True
            response.message = "Snapshot retrieved"
            response.timestamp = float(snap.get("timestamp") or 0.0)
            response.model = str(snap.get("model") or "")
            response.side = str(snap.get("side") or "")
            response.angle_pct = [float(v) for v in (snap.get("angle_pct") or [])]
            response.angle_u8 = [int(v) for v in (snap.get("angle_u8") or [])]
            response.speed_pct = [float(v) for v in (snap.get("speed_pct") or [])]
            response.speed_u8 = [int(v) for v in (snap.get("speed_u8") or [])]
            response.torque_pct = [float(v) for v in (snap.get("torque_pct") or [])]
            response.torque_u8 = [int(v) for v in (snap.get("torque_u8") or [])]
            response.force_rows = int(snap.get("force_rows") or 0)
            response.force_cols = int(snap.get("force_cols") or 0)
            response.force_thumb_u8 = [
                int(v) for v in (snap.get("force_thumb_u8") or [])
            ]
            response.force_index_u8 = [
                int(v) for v in (snap.get("force_index_u8") or [])
            ]
            response.force_middle_u8 = [
                int(v) for v in (snap.get("force_middle_u8") or [])
            ]
            response.force_ring_u8 = [int(v) for v in (snap.get("force_ring_u8") or [])]
            response.force_pinky_u8 = [
                int(v) for v in (snap.get("force_pinky_u8") or [])
            ]
        except Exception as e:
            response.success = False
            response.message = f"Error: {e}"
            self.get_logger().error(response.message)
        return response

    def list_actions_callback(self, request, response):
        del request
        try:
            if not self._ensure_hand():
                response.success = False
                detail = self._hand_error()
                response.message = (
                    f"Hand controller unavailable: {detail}"
                    if detail
                    else "Hand controller unavailable"
                )
                response.actions = []
                return response
            actions = self.hand.list_actions()
            response.success = True
            response.message = "Actions listed"
            response.actions = list(actions)
        except Exception as e:
            response.success = False
            response.message = f"Error: {e}"
            response.actions = []
            self.get_logger().error(response.message)
        return response

    def destroy_node(self):
        self.get_logger().info("Shutting down hand bridge node")
        if self.hand is not None:
            try:
                self.hand.close()
            except Exception:
                pass
            self.hand = None
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    node = None
    try:
        node = HandBridgeNode()
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        if node is not None:
            node.destroy_node()
        rclpy.shutdown()
