"""hand_controller.py - CAN 模式灵巧手控制器（L20lite / O6）。"""

import os
import sys
from typing import Any, Dict, List, Optional

import yaml


class HandController:
    """灵巧手控制器。

    支持模型：
    - l20lite: 10 维，兼容原 L10(0~255) 输入。
    - o6: 6 维，原生 O6(0~100) 接口，也兼容 0~255 输入归一化。
    """

    _DEFAULT_MODEL = "l20lite"
    _DEFAULT_CAN_BITRATE = 1_000_000
    _DEFAULT_CAN_RESTART_MS = 100
    _MODEL_JOINT_COUNT = {
        "l20lite": 10,
        "o6": 6,
    }

    def __init__(
        self,
        robot_instance,
        hand_type: str = "right",
        yaml_file: str = "L10_positions.yaml",
        can_interface: str = "can0",
        can_interface_type: str = "socketcan",
        hand_model: Optional[str] = None,
    ):
        self.robot = robot_instance  # 机械臂仍走旧链路，手部独立走 CAN
        self.hand_type = hand_type.lower()
        self.actions: Dict[str, List[int]] = {}
        self.can_interface = can_interface
        self.can_interface_type = can_interface_type
        model = (
            hand_model
            if hand_model is not None
            else os.environ.get("DEXBOT_HAND_MODEL", self._DEFAULT_MODEL)
        )
        self.hand_model = str(model).strip().lower()
        if self.hand_model not in self._MODEL_JOINT_COUNT:
            print(
                f"[灵巧手] 不支持 hand_model={self.hand_model}，"
                f"已回退到 {self._DEFAULT_MODEL}"
            )
            self.hand_model = self._DEFAULT_MODEL
        self._joint_count = self._MODEL_JOINT_COUNT[self.hand_model]
        self.hand = None
        self.last_error: Optional[str] = None

        self.load_actions_from_yaml(yaml_file, self.hand_type)
        self._init_can_hand()

    # ------------------------------------------------------------------
    # 初始化与配置
    # ------------------------------------------------------------------

    def _inspect_can_interface(self) -> tuple[Optional[bool], str]:
        """读取 CAN 接口状态摘要。"""
        flags_path = f"/sys/class/net/{self.can_interface}/flags"
        operstate_path = f"/sys/class/net/{self.can_interface}/operstate"
        summary = [f"if={self.can_interface}"]
        try:
            with open(operstate_path, "r", encoding="utf-8") as f:
                operstate = f.read().strip()
            if operstate:
                summary.append(f"operstate={operstate}")
        except FileNotFoundError:
            return False, f"if={self.can_interface} missing"
        except Exception:
            pass

        try:
            with open(flags_path, "r", encoding="utf-8") as f:
                flags = int(f.read().strip(), 16)
            is_up = bool(flags & 0x1)
            summary.append("flags=UP" if is_up else "flags=DOWN")
            return is_up, ", ".join(summary)
        except FileNotFoundError:
            return False, f"if={self.can_interface} missing"
        except Exception:
            summary.append("flags=unknown")
            return None, ", ".join(summary)

    def _is_can_interface_up(self) -> bool:
        """检查 CAN 接口是否处于 UP 状态（IFF_UP）。"""
        is_up, summary = self._inspect_can_interface()
        if is_up is False:
            self.last_error = f"CAN 接口未就绪: {summary}"
            return False
        if is_up is None:
            # 无法确认状态时，保持兼容并尝试连接。
            return True
        return True

    def _can_bringup_hint(self) -> str:
        return (
            f"sudo ip link set {self.can_interface} down && "
            f"sudo ip link set {self.can_interface} type can "
            f"bitrate {self._DEFAULT_CAN_BITRATE} "
            f"restart-ms {self._DEFAULT_CAN_RESTART_MS} && "
            f"sudo ip link set {self.can_interface} up"
        )

    def _format_hand_error(self, detail: str) -> str:
        message = str(detail).strip()
        is_up, summary = self._inspect_can_interface()
        parts = [message] if message else []
        if summary:
            parts.append(f"CAN状态={summary}")
        if is_up is False:
            parts.append(f"请先执行: {self._can_bringup_hint()}")
        elif (
            "CAN bus unavailable" in message
            or "No buffer space available" in message
            or "stopped CANMessageDispatcher" in message
        ):
            parts.append("CAN 接口已 UP，但总线通信失败；请检查 USB-CAN、手爪供电、接线和终端电阻。")
        return "; ".join(part for part in parts if part)

    def describe_status(self) -> str:
        """返回当前手爪/CAN 状态摘要，供上层日志直接使用。"""
        if self.last_error:
            return self._format_hand_error(self.last_error)
        _, summary = self._inspect_can_interface()
        return summary

    def _hand_needs_reconnect(self) -> bool:
        if self.hand is None:
            return False
        try:
            if hasattr(self.hand, "is_closed") and self.hand.is_closed():
                return True
        except Exception:
            pass
        if getattr(self.hand, "_bus_error", None) is not None:
            return True
        return bool(getattr(self.hand, "_closed", False))

    def _reset_hand(self) -> None:
        if self.hand is None:
            return
        try:
            self.hand.close()
        except Exception:
            pass
        self.hand = None

    @staticmethod
    def _is_recoverable_can_error(error: Exception) -> bool:
        message = str(error)
        markers = (
            "CAN bus unavailable",
            "No buffer space available",
            "Network is down",
            "stopped CANMessageDispatcher",
            "interface is closed",
        )
        return any(marker in message for marker in markers)

    def _init_can_hand(self) -> None:
        """初始化 CAN 灵巧手对象。"""
        try:
            if not self._is_can_interface_up():
                self.hand = None
                if self.last_error is None:
                    self.last_error = f"CAN 接口未 UP: {self.can_interface}"
                print(
                    f"[灵巧手] CAN 接口未就绪: {self._format_hand_error(self.last_error)}"
                )
                return
            self.hand = self._create_can_hand(
                model=self.hand_model,
                side=self.hand_type,
                interface_name=self.can_interface,
                interface_type=self.can_interface_type,
            )
            self.last_error = None
            print(
                f"[灵巧手] CAN 已连接: model={self.hand_model} side={self.hand_type} "
                f"if={self.can_interface} type={self.can_interface_type}"
            )
        except Exception as e:
            self.hand = None
            self.last_error = self._format_hand_error(str(e))
            print(f"[灵巧手] CAN 初始化失败: {self.last_error}")

    @staticmethod
    def _import_hand_class(class_name: str):
        """延迟导入 linkerbot hand class，支持本地 repo 兜底。"""
        try:
            import linkerbot as lb  # type: ignore
        except ImportError:
            env_sdk = os.environ.get("DEXBOT_LINKERBOT_SDK")
            candidates = []
            if env_sdk:
                env_sdk = env_sdk.strip()
                if env_sdk:
                    if env_sdk.endswith("/src"):
                        candidates.append(env_sdk)
                    else:
                        candidates.append(os.path.join(env_sdk, "src"))
            candidates.extend(
                [
                    os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))), "..", "install", "linkerbot_python_sdk", "src"),
                ]
            )
            for local_sdk in candidates:
                if os.path.isdir(local_sdk) and local_sdk not in sys.path:
                    sys.path.insert(0, local_sdk)
            import linkerbot as lb  # type: ignore
        return getattr(lb, class_name)

    @classmethod
    def _create_can_hand(
        cls,
        model: str,
        side: str,
        interface_name: str,
        interface_type: str,
    ):
        class_name = "L20lite" if model == "l20lite" else "O6"
        hand_cls = cls._import_hand_class(class_name)
        return hand_cls(
            side=side,
            interface_name=interface_name,
            interface_type=interface_type,
        )

    def close(self) -> None:
        """关闭 hand 连接。"""
        if self.hand is None:
            return
        try:
            self.hand.close()
        except Exception:
            pass
        self.hand = None

    @property
    def joint_count(self) -> int:
        """当前模型关节维度。"""
        return self._joint_count

    # ------------------------------------------------------------------
    # YAML 动作
    # ------------------------------------------------------------------

    def _try_add_action(self, name: str, pos: List[Any]) -> None:
        values = [int(round(v)) for v in pos]
        if len(values) != self._joint_count:
            return
        self.actions[name] = values

    def load_actions_from_yaml(self, filepath: str, hand_type: str) -> None:
        """从 YAML 加载预定义动作（动作值按 0~255 存储）。"""
        try:
            search_paths = [
                filepath,
                os.path.join("config", filepath),
                os.path.join(os.path.dirname(__file__), "..", "config", filepath),
            ]
            for path in search_paths:
                if not os.path.exists(path):
                    continue
                with open(path, "r", encoding="utf-8") as f:
                    data = yaml.safe_load(f)

                if not data:
                    continue

                hand_key_map = {"left": "LEFT_HAND", "right": "RIGHT_HAND"}
                hand_key = hand_key_map.get(hand_type, hand_type.upper() + "_HAND")

                if isinstance(data, list):
                    for action in data:
                        if isinstance(action, dict) and "ACTION_NAME" in action:
                            name = action["ACTION_NAME"]
                            pos = action.get("POSITION", [])
                            self._try_add_action(name, pos)
                elif hand_key in data and isinstance(data[hand_key], list):
                    for action in data[hand_key]:
                        if isinstance(action, dict) and "ACTION_NAME" in action:
                            name = action["ACTION_NAME"]
                            pos = action.get("POSITION", [])
                            self._try_add_action(name, pos)
                else:
                    for name, positions in data.items():
                        if isinstance(positions, dict) and hand_type in positions:
                            self._try_add_action(name, positions[hand_type])
                        elif isinstance(positions, list):
                            self._try_add_action(name, positions)

                print(
                    f"[灵巧手] 已加载 {len(self.actions)} 个动作: "
                    f"{list(self.actions.keys())}"
                )
                return

            print(f"[灵巧手] 未找到配置文件: {filepath}")
        except Exception as e:
            self.last_error = str(e)
            print(f"[灵巧手] 加载动作失败: {e}")

    def list_actions(self) -> List[str]:
        """列出所有动作名。"""
        return list(self.actions.keys())

    def execute_action(self, action_name: str) -> bool:
        """执行 YAML 预定义动作。"""
        if action_name not in self.actions:
            available = list(self.actions.keys())
            preview = ", ".join(available[:12])
            if len(available) > 12:
                preview += ", ..."
            base_err = (
                f"unknown action '{action_name}'"
                f" (loaded={len(available)}, model={self.hand_model}, joints={self._joint_count})"
            )
            if preview:
                self.last_error = f"{base_err}, available=[{preview}]"
            else:
                self.last_error = (
                    f"{base_err}, no actions loaded; "
                    "check hand_model/gripper_config compatibility"
                )
            print(f"[灵巧手] 未知动作: {action_name}")
            print(f"   可用动作: {list(self.actions.keys())}")
            return False
        return self.set_position(self.actions[action_name])

    # ------------------------------------------------------------------
    # L10(0~255) <-> Hand(0~100) 映射
    # ------------------------------------------------------------------

    def _ensure_ready(self) -> bool:
        if self.hand is not None and not self._hand_needs_reconnect():
            return True
        if self._hand_needs_reconnect():
            reason = self.describe_status()
            print(f"[灵巧手] 检测到 CAN 连接异常，尝试重连: {reason}")
            self._reset_hand()
        self._init_can_hand()
        return self.hand is not None

    def _call_with_reconnect(self, operation_name: str, callback, failure_value):
        if not self._ensure_ready():
            return failure_value
        try:
            result = callback()
            self.last_error = None
            return result
        except Exception as e:
            detail = self._format_hand_error(str(e))
            if self._is_recoverable_can_error(e):
                print(f"[灵巧手] {operation_name}检测到 CAN 异常，尝试重连后重试一次...")
                self.last_error = detail
                self._reset_hand()
                if self._ensure_ready():
                    try:
                        result = callback()
                        self.last_error = None
                        return result
                    except Exception as retry_e:
                        detail = self._format_hand_error(str(retry_e))
            self.last_error = detail
            print(f"[灵巧手] {operation_name}失败: {detail}")
            return failure_value

    @staticmethod
    def _clamp(v: float, lo: float, hi: float) -> float:
        return max(lo, min(hi, v))

    def _normalize_percent(self, values: List[float]) -> List[float]:
        if len(values) != self._joint_count:
            raise ValueError(f"需要 {self._joint_count} 个值，实际 {len(values)}")
        max_v = max(values) if values else 0.0
        if max_v > 100.0:
            # 兼容旧 L10/L6 输入：0~255 -> 0~100
            return [self._clamp(v * 100.0 / 255.0, 0.0, 100.0) for v in values]
        return [self._clamp(v, 0.0, 100.0) for v in values]

    def _percent_to_u8(self, values: List[float]) -> List[int]:
        return [
            int(round(self._clamp(v, 0.0, 100.0) * 255.0 / 100.0)) for v in values
        ]

    @staticmethod
    def _force_sensor_to_flat_u8(force_data: Any) -> tuple[int, int, List[int]]:
        """将 force sensor 数据转换为扁平 uint8 列表。"""
        values = getattr(force_data, "values", None)
        if values is None:
            return 0, 0, []

        rows = 0
        cols = 0
        try:
            shape = tuple(getattr(values, "shape", ()))
            if len(shape) >= 2:
                rows = int(shape[0])
                cols = int(shape[1])
        except Exception:
            rows = 0
            cols = 0

        try:
            flat_values = values.reshape(-1).tolist()
        except Exception:
            try:
                flat_values = values.tolist()
                if isinstance(flat_values, list) and flat_values and isinstance(
                    flat_values[0], list
                ):
                    flat_values = [
                        cell for row in flat_values for cell in row
                    ]
            except Exception:
                flat_values = []

        try:
            return rows, cols, [int(v) for v in flat_values]
        except Exception:
            return rows, cols, []

    # ------------------------------------------------------------------
    # 控制接口（兼容旧接口 + 增强）
    # ------------------------------------------------------------------

    def set_position(self, positions: List[float]) -> bool:
        """设置手指位置（支持 0~255 或 0~100 输入）。"""
        try:
            values = self._normalize_percent(list(positions))
        except Exception as e:
            self.last_error = str(e)
            print(f"[灵巧手] 设置位置失败: {e}")
            return False

        def _apply():
            self.hand.angle.set_angles(values)
            return True

        return bool(self._call_with_reconnect("设置位置", _apply, False))

    def set_velocity(self, velocities: List[float]) -> bool:
        """设置手指速度（支持 0~255 或 0~100 输入）。"""
        try:
            values = self._normalize_percent(list(velocities))
        except Exception as e:
            self.last_error = str(e)
            print(f"[灵巧手] 设置速度失败: {e}")
            return False

        def _apply():
            self.hand.speed.set_speeds(values)
            return True

        return bool(self._call_with_reconnect("设置速度", _apply, False))

    def set_effort(self, efforts: List[float]) -> bool:
        """设置手指力矩（支持 0~255 或 0~100 输入）。"""
        try:
            values = self._normalize_percent(list(efforts))
        except Exception as e:
            self.last_error = str(e)
            print(f"[灵巧手] 设置力矩失败: {e}")
            return False

        def _apply():
            self.hand.torque.set_torques(values)
            return True

        return bool(self._call_with_reconnect("设置力矩", _apply, False))

    def get_snapshot(self) -> Optional[Dict[str, Any]]:
        """获取快照（含 0~100 与 0~255 两种表示）。"""
        def _fetch_snapshot():
            snap = self.hand.get_snapshot()
            if snap is None:
                return None

            result: Dict[str, Any] = {
                "timestamp": getattr(snap, "timestamp", None),
                "model": "O6" if self.hand_model == "o6" else "L20lite",
                "side": self.hand_type,
            }

            if getattr(snap, "angle", None) is not None:
                vals = snap.angle.angles.to_list()
                result["angle_pct"] = vals
                result["angle_u8"] = self._percent_to_u8(vals)
            if getattr(snap, "speed", None) is not None:
                vals = snap.speed.speeds.to_list()
                result["speed_pct"] = vals
                result["speed_u8"] = self._percent_to_u8(vals)
            if getattr(snap, "torque", None) is not None:
                vals = snap.torque.torques.to_list()
                result["torque_pct"] = vals
                result["torque_u8"] = self._percent_to_u8(vals)

            force = getattr(snap, "force_sensor", None)
            if force is not None:
                force_rows = 0
                force_cols = 0
                for finger_name in ("thumb", "index", "middle", "ring", "pinky"):
                    finger = getattr(force, finger_name, None)
                    rows, cols, flat = self._force_sensor_to_flat_u8(finger)
                    if rows > 0 and cols > 0 and (force_rows == 0 or force_cols == 0):
                        force_rows = rows
                        force_cols = cols
                    result[f"force_{finger_name}_u8"] = flat
                result["force_rows"] = force_rows
                result["force_cols"] = force_cols
            return result

        return self._call_with_reconnect("获取快照", _fetch_snapshot, None)
