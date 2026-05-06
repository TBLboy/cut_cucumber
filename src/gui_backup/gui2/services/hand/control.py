"""Minimal CAN hand control helpers for the unified Arm + Hand page."""

from __future__ import annotations

import json
import subprocess
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Literal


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
class HandPoseFile:
    path: Path
    angles: list[float]
    saved_at_unix: float | None
    note: str | None

    @classmethod
    def load(cls, path: Path, dof: int) -> "HandPoseFile":
        with open(path, encoding="utf-8") as handle:
            data = json.load(handle)
        angles = data.get("angles")
        if not isinstance(angles, list) or len(angles) != dof:
            raise ValueError(f"pose file missing angles[{dof}]")
        ts = data.get("saved_at_unix")
        note = data.get("note")
        return cls(
            path=path,
            angles=[clamp(float(value)) for value in angles],
            saved_at_unix=float(ts) if ts is not None else None,
            note=str(note) if note is not None else None,
        )


@dataclass(frozen=True)
class HandConfig:
    model: HandModel
    side: str
    iface: str
    timeout_ms: float
    settle_ms: float
    torque_limit: float
    send_torque_before_apply: bool


class HandControlService:
    def __init__(self, ws_root: Path) -> None:
        self._ws_root = ws_root
        self._hand = None
        self._connected_side: str | None = None
        self._sensor_source = None
        self._model: HandModel | None = None

    def shutdown(self) -> None:
        self.disconnect()

    def hand_joints(self, model: HandModel) -> tuple[str, ...]:
        if model == "o6":
            return O6_JOINTS
        if model == "l20lite":
            return L20LITE_JOINTS
        return L25_JOINTS

    def hand_dof(self, model: HandModel) -> int:
        return len(self.hand_joints(model))

    def pose_dir(self, model: HandModel, side: str) -> Path:
        if model == "o6":
            return self._ws_root / "poses" / "poses_o6"
        return self._ws_root / "poses" / f"poses_{model}_{side}"

    def list_pose_files(self, model: HandModel, side: str) -> list[Path]:
        directory = self.pose_dir(model, side)
        if not directory.is_dir():
            return []
        if model == "o6":
            return sorted(path for path in directory.glob("*.json") if path.is_file())
        return sorted(directory.glob("pose_*.json"))

    def save_pose(self, config: HandConfig, angles: list[float], note: str | None) -> str:
        directory = self.pose_dir(config.model, config.side)
        directory.mkdir(parents=True, exist_ok=True)
        next_index = 1
        for path in sorted(directory.glob("pose_*.json")):
            try:
                next_index = max(next_index, int(path.stem.split("_", 1)[1]) + 1)
            except Exception:
                continue
        out_path = directory / f"pose_{next_index:03d}.json"
        payload = {
            "model": config.model.upper(),
            "side": config.side,
            "iface": config.iface,
            "angles": [float(value) for value in angles],
            "joint_order": list(self.hand_joints(config.model)),
            "saved_at_unix": time.time(),
            "note": note or None,
        }
        with open(out_path, "w", encoding="utf-8") as handle:
            json.dump(payload, handle, indent=2, ensure_ascii=False)
        return out_path.name

    def load_pose(self, path: Path, model: HandModel) -> list[float]:
        pose = HandPoseFile.load(path, self.hand_dof(model))
        return [float(value) for value in pose.angles]

    def delete_pose(self, path: Path) -> str:
        if not path.exists():
            raise RuntimeError(f"pose file not found: {path.name}")
        path.unlink()
        return path.name

    def connect(self, config: HandConfig) -> str:
        if self._hand is not None:
            return "already connected"
        ok, err = self._ensure_can_ready(config.iface)
        if not ok:
            raise RuntimeError(err)
        hand_cls = self._load_hand_cls(config.model)
        try:
            self._hand = hand_cls(side=config.side, interface_name=config.iface)
            self._hand.__enter__()
            self._connected_side = config.side
            self._model = config.model
            return f"connected ({config.iface}, {config.side})"
        except Exception:
            self._hand = None
            self._connected_side = None
            self._model = None
            raise

    def disconnect(self) -> str:
        if self._hand is None:
            return "disconnected"
        try:
            try:
                self._hand.stop_polling()
            except Exception:
                pass
            self._hand.__exit__(None, None, None)
        finally:
            self._hand = None
            self._connected_side = None
            self._sensor_source = None
            self._model = None
        return "disconnected"

    def apply_angles(self, config: HandConfig, angles: list[float]) -> str:
        hand = self._require_hand(config)
        self._bus_quiet_begin(hand)
        try:
            self._send_torque_preset(config, hand)
            hand.angle.set_angles([clamp(value) for value in angles])
            settle = max(0.0, float(config.settle_ms)) / 1000.0
            if settle > 0:
                time.sleep(settle)
        finally:
            self._bus_quiet_end(config.model, hand)
        return "applied"

    def readback_angles(self, config: HandConfig) -> list[float]:
        hand = self._require_hand(config)
        self._bus_quiet_begin(hand)
        try:
            data = hand.angle.get_blocking(timeout_ms=max(1.0, float(config.timeout_ms)))
        finally:
            self._bus_quiet_end(config.model, hand)
        return [clamp(float(value)) for value in data.angles.to_list()]

    def _require_hand(self, config: HandConfig):
        if self._hand is None:
            raise RuntimeError("hand not connected")
        if self._connected_side != config.side:
            raise RuntimeError("connected hand side does not match selected side")
        return self._hand

    def _load_hand_cls(self, model: HandModel):
        if model == "o6":
            from linkerbot import O6

            return O6
        if model == "l20lite":
            from linkerbot import L20lite

            return L20lite
        from linkerbot import L25

        return L25

    def _load_sensor_source(self, model: HandModel):
        if self._sensor_source is not None and self._model == model:
            return self._sensor_source
        if model == "o6":
            from linkerbot.hand.o6.events import SensorSource
        elif model == "l20lite":
            from linkerbot.hand.l20lite.events import SensorSource
        else:
            from linkerbot.hand.l25.events import SensorSource
        self._sensor_source = SensorSource
        return SensorSource

    def _bus_quiet_begin(self, hand) -> None:
        try:
            hand.stop_polling()
            time.sleep(0.012)
        except Exception:
            pass

    def _bus_quiet_end(self, model: HandModel, hand) -> None:
        try:
            sensor_source = self._load_sensor_source(model)
            hand.start_polling({sensor_source.ANGLE: 1 / 30})
        except Exception:
            pass

    def _send_torque_preset(self, config: HandConfig, hand) -> None:
        if not config.send_torque_before_apply:
            return
        if not hasattr(hand, "torque"):
            return
        hand.torque.set_torques([clamp(config.torque_limit)] * self.hand_dof(config.model))

    def _can_is_up(self, iface: str) -> bool:
        try:
            state_file = Path("/sys/class/net") / iface / "operstate"
            if state_file.is_file():
                return state_file.read_text(encoding="utf-8").strip().lower() in {"up", "unknown"}
        except Exception:
            pass
        try:
            result = subprocess.run(
                ["ip", "-details", "link", "show", iface],
                capture_output=True,
                text=True,
                check=False,
            )
            output = (result.stdout or "") + "\n" + (result.stderr or "")
            return " state UP " in output
        except Exception:
            return False

    def _ensure_can_ready(self, iface: str) -> tuple[bool, str]:
        if self._can_is_up(iface):
            return True, ""
        try:
            subprocess.run(["ip", "link", "set", iface, "up"], capture_output=True, text=True, check=False)
        except Exception:
            pass
        if self._can_is_up(iface):
            return True, ""
        command = (
            f"sudo ip link set {iface} down || true\n"
            f"sudo ip link set {iface} type can bitrate 1000000 restart-ms 100 "
            "berr-reporting on loopback off listen-only off one-shot off || "
            f"sudo ip link set {iface} type can bitrate 1000000\n"
            f"sudo ip link set {iface} txqueuelen 1000\n"
            f"sudo ip link set {iface} up"
        )
        return False, f"CAN interface {iface} is down. Run:\n{command}"
