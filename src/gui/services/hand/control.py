"""Minimal CAN hand control helpers for the unified Arm + Hand page."""

from __future__ import annotations

import json
import logging
import subprocess
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Literal


_log = logging.getLogger("tkinter")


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
        _log.info("[hand] shutdown called")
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
        _log.debug("[hand] list_pose_files: model=%s side=%s", model, side)
        directory = self.pose_dir(model, side)
        if not directory.is_dir():
            _log.info("[hand] list_pose_files: directory not found: %s", directory)
            return []
        if model == "o6":
            files = sorted(path for path in directory.glob("*.json") if path.is_file())
        else:
            files = sorted(directory.glob("pose_*.json"))
        _log.info("[hand] list_pose_files: found %d poses in %s", len(files), directory)
        return files

    def save_pose(self, config: HandConfig, angles: list[float], note: str | None) -> str:
        _log.info("[hand] save_pose: side=%s model=%s angles=%s note=%s", config.side, config.model, angles[:6] if angles else None, note)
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
        _log.info("[hand] save_pose: saved %s", out_path.name)
        return out_path.name

    def load_pose(self, path: Path, model: HandModel) -> list[float]:
        _log.debug("[hand] load_pose: path=%s model=%s", path, model)
        pose = HandPoseFile.load(path, self.hand_dof(model))
        result = [float(value) for value in pose.angles]
        _log.info("[hand] load_pose: loaded %s (%d angles)", path.name, len(result))
        return result

    def delete_pose(self, path: Path) -> str:
        _log.info("[hand] delete_pose: path=%s", path)
        if not path.exists():
            _log.error("[hand] delete_pose: pose file not found: %s", path.name)
            raise RuntimeError(f"pose file not found: {path.name}")
        path.unlink()
        _log.info("[hand] delete_pose: deleted %s", path.name)
        return path.name

    def connect(self, config: HandConfig) -> str:
        if self._hand is not None:
            _log.info("[hand] connect: already connected")
            return "already connected"
        _log.info("[hand] connect: side=%s model=%s iface=%s", config.side, config.model, config.iface)
        ok, err = self._ensure_can_ready(config.iface)
        if not ok:
            _log.error("[hand] connect: CAN not ready: %s", err)
            raise RuntimeError(err)
        hand_cls = self._load_hand_cls(config.model)
        try:
            self._hand = hand_cls(side=config.side, interface_name=config.iface)
            self._hand.__enter__()
            self._connected_side = config.side
            self._model = config.model
            _log.info("[hand] connect: success (%s, %s)", config.iface, config.side)
            return f"connected ({config.iface}, {config.side})"
        except Exception as exc:
            self._hand = None
            self._connected_side = None
            self._model = None
            _log.error("[hand] connect: failed: %s", exc)
            raise

    def disconnect(self) -> str:
        if self._hand is None:
            _log.info("[hand] disconnect: already disconnected")
            return "disconnected"
        _log.info("[hand] disconnect: side=%s model=%s", self._connected_side, self._model)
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
        _log.info("[hand] disconnect: done")
        return "disconnected"

    def apply_angles(self, config: HandConfig, angles: list[float]) -> str:
        hand = self._require_hand(config)
        _log.debug("[hand] apply_angles: side=%s model=%s angles=%s", config.side, config.model, angles[:6] if angles else None)
        self._bus_quiet_begin(hand)
        try:
            self._send_torque_preset(config, hand)
            hand.angle.set_angles([clamp(value) for value in angles])
            settle = max(0.0, float(config.settle_ms)) / 1000.0
            if settle > 0:
                time.sleep(settle)
        except Exception as exc:
            _log.error("[hand] apply_angles: failed: %s", exc)
            raise
        finally:
            self._bus_quiet_end(config.model, hand)
        _log.info("[hand] apply_angles: ok (%d joints)", len(angles) if angles else 0)
        return "applied"

    def readback_angles(self, config: HandConfig) -> list[float]:
        hand = self._require_hand(config)
        _log.debug("[hand] readback_angles: timeout_ms=%.0f", config.timeout_ms)
        self._bus_quiet_begin(hand)
        try:
            data = hand.angle.get_blocking(timeout_ms=max(1.0, float(config.timeout_ms)))
        except Exception as exc:
            _log.error("[hand] readback_angles: failed: %s", exc)
            raise
        finally:
            self._bus_quiet_end(config.model, hand)
        result = [clamp(float(value)) for value in data.angles.to_list()]
        _log.info("[hand] readback_angles: ok angles=%s", result[:6] if result else None)
        return result

    def save_pose(self, config: HandConfig, angles: list[float], note: str | None) -> str:
        _log.info("[hand] save_pose: side=%s model=%s angles=%s note=%s", config.side, config.model, angles[:6] if angles else None, note)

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

    def _can_up(self, iface: str) -> bool:
        """Return True if CAN interface is up."""
        try:
            result = subprocess.run(
                ["ip", "-details", "link", "show", iface],
                capture_output=True, text=True, check=False,
            )
            return " state UP " in ((result.stdout or "") + (result.stderr or ""))
        except Exception:
            return False

    def _ensure_can_ready(self, iface: str) -> tuple[bool, str]:
        """Configure CAN interface with one pkexec prompt. Returns (True, "") on success."""
        if self._can_up(iface):
            return True, ""
        script = "\n".join([
            f"ip link set {iface} down || true",
            f"ip link set {iface} type can bitrate 1000000 restart-ms 100 berr-reporting on loopback off listen-only off one-shot off || true",
            f"ip link set {iface} type can bitrate 1000000 || true",
            f"ip link set {iface} txqueuelen 1000 || true",
            f"ip link set {iface} up",
        ])
        try:
            r = subprocess.run(
                ["pkexec", "bash", "-c", script],
                capture_output=True, text=True, check=False,
            )
        except Exception as ex:
            return False, f"pkexec failed: {ex}"
        if self._can_up(iface):
            return True, ""
        return False, (
            f"CAN interface {iface} setup failed (pkexec cancelled or wrong password).\n"
            f"Run manually: sudo ip link set {iface} up"
        )
