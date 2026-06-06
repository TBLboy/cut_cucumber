#!/usr/bin/env python3
"""Per-user WebSocket worker subprocess with debug output."""

import json, logging, os, sys, traceback
from datetime import datetime
from pathlib import Path


def _setup_worker_log() -> logging.Logger:
    logger = logging.getLogger("dexbot.worker")
    if logger.hasHandlers():
        return logger
    logger.setLevel(logging.DEBUG)
    formatter = logging.Formatter(
        fmt="[WORKER|%(levelname)s|%(asctime)s.%(msecs)03d] %(message)s",
        datefmt="%H:%M:%S",
    )
    ch = logging.StreamHandler(sys.stderr)
    ch.setLevel(logging.DEBUG)
    ch.setFormatter(formatter)
    logger.addHandler(ch)
    return logger


_log = _setup_worker_log()

_WEB_DIR = Path(__file__).parent
_GUI_DIR = _WEB_DIR.parent
sys.path.insert(0, str(_GUI_DIR))

from services.arm.control import ArmControlService, WorldJogConfig, ServoConfig, ComfortParams
from services.hand.control import HandControlService, HandConfig
from services.registry import ServiceRegistry


def log_method(method: str, args, kwargs) -> None:
    _log.debug("[arm] %s args=%r kwargs=%r", method, args, kwargs)


def log_result(method: str, result) -> None:
    r_str = str(result)[:200]
    _log.debug("[arm] %s → %r", method, r_str)


def log_error(method: str, exc) -> None:
    _log.error("[arm] %s raised %s: %s", method, type(exc).__name__, exc)


def log_hand(method: str, kwargs) -> None:
    _log.debug("[hand] %s kwargs=%r", method, kwargs)


def log_hand_result(method: str, result) -> None:
    r_str = str(result)[:200]
    _log.debug("[hand] %s → %r", method, r_str)


def log_hand_error(method: str, exc) -> None:
    _log.error("[hand] %s raised %s: %s", method, type(exc).__name__, exc)


def _build_world_jog(kwargs: dict):
    return WorldJogConfig(
        step_mm=float(kwargs.get("step_mm", 1.0)),
        speed_scale=float(kwargs.get("scale", 0.35)),
        max_linear_velocity=float(kwargs.get("max_linear_velocity", 50.0)),
        max_angular_velocity=float(kwargs.get("max_angular_velocity", 20.0)),
        use_impedance=bool(kwargs.get("use_impedance", False)),
    )


def _build_servo_config(kwargs: dict):
    stiffness = kwargs.get("stiffness")
    return ServoConfig(
        speed_scale=float(kwargs.get("speed", 50)) / 100.0,
        max_linear_velocity=float(kwargs.get("max_linear_velocity", 50)),
        max_angular_velocity=float(kwargs.get("max_angular_velocity", 20)),
        max_acceleration=float(kwargs.get("max_accel", 100)),
        use_impedance=bool(kwargs.get("use_impedance", False)),
        stiffness=list(stiffness) if stiffness else [3000.0, 3000.0, 1500.0, 200.0, 200.0, 200.0],
    )


def _build_comfort(kwargs: dict):
    margins = kwargs.get("margins_deg")
    if isinstance(margins, list):
        margins_deg = [float(x) for x in margins]
    else:
        margin = float(kwargs.get("margin", 0.1))
        margins_deg = [margin] * 7
    return ComfortParams(
        margins_deg=margins_deg,
        max_iterations=int(kwargs.get("max_iterations", 50)),
        learning_rate=float(kwargs.get("learning_rate", 0.01)),
        weight_limit=float(kwargs.get("weight_limit", 0.5)),
        weight_mid=float(kwargs.get("weight_mid", 0.3)),
        weight_smooth=float(kwargs.get("weight_smooth", 0.1)),
        pose_tolerance_m=float(kwargs.get("pose_tolerance_m", 0.005)),
        pose_tolerance_rad=float(kwargs.get("pose_tolerance_rad", 0.05)),
        speed=float(kwargs.get("speed", 50)),
        zone_mm=float(kwargs.get("zone_mm", 5)),
    )


def _build_hand_config(kwargs: dict, side: str, model: str, iface: str):
    return HandConfig(
        model=model or "o6",
        side=side or "right",
        iface=iface or "can0",
        timeout_ms=float(kwargs.get("timeout_ms", kwargs.get("timeout", 5000))),
        settle_ms=float(kwargs.get("settle_ms", kwargs.get("settle", 500))),
        torque_limit=float(kwargs.get("torque_limit", kwargs.get("torque", 500))),
        send_torque_before_apply=bool(kwargs.get("send_torque_first", False)),
    )


UNIMPLEMENTED_ARM_METHODS = frozenset([
    "drag_on", "drag_off", "rec_start", "rec_stop",
    "drag_save", "drag_cancel",
])


class Worker:
    def __init__(self, services: ServiceRegistry, side: str = "right"):
        _log.debug("Worker.__init__: starting side=%s", side)
        self.services = services
        self.arm = ArmControlService(services, side=side)
        _log.debug("Worker.__init__: ArmControlService created")
        self.hand = HandControlService(ws_root=services.paths.ws_root)
        _log.debug("Worker.__init__: HandControlService created")
        self._hand_config_cache: dict = {}
        _log.debug("Worker.__init__: done")

    def send(self, msg: dict) -> None:
        line = json.dumps(msg) + "\n"
        sys.stdout.write(line)
        sys.stdout.flush()
        t = msg.get("type", "?")
        if t == "response":
            _log.debug("OUT → %s response: %r", msg.get("id"), str(msg.get("result", ""))[:150])
        elif t == "error":
            _log.debug("OUT → %s ERROR: %s", msg.get("id"), msg.get("error", ""))
        else:
            _log.debug("OUT → %s", msg)

    def _hand_config(self, kwargs: dict) -> HandConfig | None:
        side = kwargs.get("side")
        model = kwargs.get("model")
        iface = kwargs.get("iface")
        if side and model and iface:
            self._hand_config_cache = dict(side=side, model=model, iface=iface)
            _log.debug("_hand_config: cached new config side=%s model=%s iface=%s", side, model, iface)
        elif not side and not model and not iface:
            side = self._hand_config_cache.get("side")
            model = self._hand_config_cache.get("model")
            iface = self._hand_config_cache.get("iface")
            _log.debug("_hand_config: reused cached side=%s model=%s iface=%s", side, model, iface)
        else:
            side = side or self._hand_config_cache.get("side", "right")
            model = model or self._hand_config_cache.get("model", "o6")
            iface = iface or self._hand_config_cache.get("iface", "can0")
            _log.debug("_hand_config: merged side=%s model=%s iface=%s", side, model, iface)
        return _build_hand_config(kwargs, side, model, iface)

    def _pose_list_to_dict(self, files: list[Path], model: str) -> list[dict]:
        result = []
        for p in files:
            try:
                idx = int(p.stem.split("_", 1)[1])
            except (IndexError, ValueError):
                idx = len(result)
            result.append({"id": str(idx), "name": p.name})
        return result

    def _resolve_hand_pose_id(self, pose_id: str, model: str, side: str) -> Path | None:
        directory = self.hand.pose_dir(model, side)
        if not directory.is_dir():
            _log.debug("_resolve_hand_pose_id: directory not found: %s", directory)
            return None
        try:
            idx = int(pose_id)
        except ValueError:
            _log.debug("_resolve_hand_pose_id: invalid pose_id %r", pose_id)
            return None
        for p in sorted(directory.glob("pose_*.json")):
            try:
                if int(p.stem.split("_", 1)[1]) == idx:
                    _log.debug("_resolve_hand_pose_id: found %s", p)
                    return p
            except (IndexError, ValueError):
                continue
        _log.debug("_resolve_hand_pose_id: pose id=%s not found in %s", idx, directory)
        return None

    def _get_current_pose6(self) -> list[float]:
        _log.debug("_get_current_pose6: fetching current robot pose")
        snap = self.arm.refresh_state()
        if snap.pose6 and len(snap.pose6) == 6:
            _log.debug("_get_current_pose6: got pose6=%s", snap.pose6)
            return snap.pose6
        raise RuntimeError(f"could not read current robot pose (pose6={snap.pose6!r})")

    def _send_error(self, msg_id, error: str) -> None:
        _log.debug("_send_error id=%s: %s", msg_id, error)
        self.send({"type": "error", "id": msg_id, "error": error})

    def _send_result(self, msg_id, result) -> None:
        self.send({"type": "response", "id": msg_id, "result": result})

    def handle_command(self, cmd: str, params: dict) -> None:
        msg_id = params.get("id")
        _log.debug("handle_command: cmd=%r id=%s params_keys=%s", cmd, msg_id, list(params.keys()))
        try:
            if cmd == "arm.call":
                method = params.get("method")
                args = params.get("args", [])
                kwargs = params.get("kwargs", {})
                _log.debug("arm.call: method=%r args=%r kwargs_keys=%s", method, args, list(kwargs.keys()))

                if method in UNIMPLEMENTED_ARM_METHODS:
                    _log.debug("arm.%s: returning 'not implemented'", method)
                    self._send_result(msg_id, "not implemented")
                    return

                if method == "servo_move_segment":
                    _log.debug("arm.servo_move_segment: building config from kwargs")
                    target_pose6 = self._get_current_pose6()
                    config = _build_servo_config(kwargs)
                    _log.debug("arm.servo_move_segment: calling with pose6=%s", target_pose6)
                    result = self.arm.servo_move_segment(target_pose6, config)
                    _log.debug("arm.servo_move_segment: → %s", result)
                    self._send_result(msg_id, result)
                    return

                if method == "optimize_joint_comfort":
                    _log.debug("arm.optimize_joint_comfort: building params from kwargs")
                    params_obj = _build_comfort(kwargs)
                    _log.debug("arm.optimize_joint_comfort: calling with margins_deg=%s", params_obj.margins_deg)
                    result = self.arm.optimize_joint_comfort(params_obj)
                    _log.debug("arm.optimize_joint_comfort: → %s", result)
                    self._send_result(msg_id, result)
                    return

                if method == "rt_follow_start":
                    _log.debug("arm.rt_follow_start: normalizing kwargs")
                    fixed_kwargs = {
                        "seq": str(kwargs.get("seq", "0")),
                        "hz": float(kwargs.get("hz", 125)),
                        "segment_s": float(kwargs.get("seg_s", kwargs.get("segment_s", 0.1))),
                        "state_ms": float(kwargs.get("state_ms", 100)),
                        "speed": float(kwargs.get("speed_pct", kwargs.get("speed", 50))) / 100.0,
                    }
                    _log.debug("arm.rt_follow_start: calling with %s", fixed_kwargs)
                    result = self.arm.rt_follow_start(**fixed_kwargs)
                    _log.debug("arm.rt_follow_start: → %s", result)
                    self._send_result(msg_id, result)
                    return

                if method == "world_jog":
                    _log.debug("arm.world_jog: building WorldJogConfig")
                    config = _build_world_jog(kwargs)
                    _log.debug("arm.world_jog: calling world_jog(%s, config=%s)", args, config)
                    result = self.arm.world_jog(*args, config=config)
                    _log.debug("arm.world_jog: → %s", str(result)[:200])
                    self._send_result(msg_id, result)
                    return

                _log.debug("arm.%s: calling with args=%r kwargs=%r", method, args, kwargs)
                result = getattr(self.arm, method)(*args, **kwargs)
                _log.debug("arm.%s: → %s", method, str(result)[:200])
                self._send_result(msg_id, result)

            elif cmd == "hand.call":
                method = params.get("method")
                args = params.get("args", [])
                kwargs = params.get("kwargs", {})
                _log.debug("hand.call: method=%r args=%r kwargs_keys=%s", method, args, list(kwargs.keys()))

                if method in ("apply_angles", "readback_angles", "save_pose", "connect"):
                    cfg = self._hand_config(kwargs)
                    if cfg:
                        _log.debug("hand.%s: HandConfig side=%s model=%s iface=%s timeout=%.0fms", method, cfg.side, cfg.model, cfg.iface, cfg.timeout_ms)
                        self._hand_config_cache = dict(side=cfg.side, model=cfg.model, iface=cfg.iface)

                if method == "list_pose_files":
                    model = kwargs.get("model") or self._hand_config_cache.get("model", "o6")
                    side = kwargs.get("side") or self._hand_config_cache.get("side", "right")
                    _log.debug("hand.list_pose_files: model=%s side=%s", model, side)
                    files = self.hand.list_pose_files(model, side)
                    result = self._pose_list_to_dict(files, model)
                    _log.debug("hand.list_pose_files: found %d poses", len(result))
                    self._send_result(msg_id, result)

                elif method == "load_pose":
                    model = kwargs.get("model") or self._hand_config_cache.get("model", "o6")
                    side = kwargs.get("side") or self._hand_config_cache.get("side", "right")
                    pose_id = kwargs.get("id")
                    _log.debug("hand.load_pose: id=%s model=%s side=%s", pose_id, model, side)
                    path = self._resolve_hand_pose_id(str(pose_id), model, side) if pose_id else None
                    if not path:
                        _log.debug("hand.load_pose: pose not found")
                        self._send_error(msg_id, f"pose not found: {pose_id}")
                        return
                    _log.debug("hand.load_pose: loading from %s", path)
                    angles = self.hand.load_pose(path, model)
                    _log.debug("hand.load_pose: got %d angles", len(angles))
                    self._send_result(msg_id, {"angles": angles})

                elif method == "delete_pose":
                    model = kwargs.get("model") or self._hand_config_cache.get("model", "o6")
                    side = kwargs.get("side") or self._hand_config_cache.get("side", "right")
                    pose_id = kwargs.get("id")
                    _log.debug("hand.delete_pose: id=%s model=%s side=%s", pose_id, model, side)
                    path = self._resolve_hand_pose_id(str(pose_id), model, side) if pose_id else None
                    if not path:
                        _log.debug("hand.delete_pose: pose not found")
                        self._send_error(msg_id, f"pose not found: {pose_id}")
                        return
                    _log.debug("hand.delete_pose: deleting %s", path)
                    result = self.hand.delete_pose(path)
                    _log.debug("hand.delete_pose: → %s", result)
                    self._send_result(msg_id, result)

                elif method == "seq_run":
                    _log.debug("hand.seq_run: not implemented")
                    self._send_result(msg_id, "no sequence engine implemented")

                elif method in ("apply_angles", "readback_angles", "save_pose"):
                    cfg = self._hand_config(kwargs)
                    angles = kwargs.get("angles", [])
                    note = kwargs.get("note")
                    _log.debug("hand.%s: angles=%s note=%r", method, angles[:6] if angles else None, note)
                    result = getattr(self.hand, method)(cfg, angles, note)
                    _log.debug("hand.%s: → %s", method, str(result)[:200])
                    self._send_result(msg_id, result)

                elif method == "connect":
                    cfg = self._hand_config(kwargs)
                    _log.debug("hand.connect: calling HandControlService.connect with side=%s model=%s iface=%s", cfg.side, cfg.model, cfg.iface)
                    result = self.hand.connect(cfg)
                    _log.debug("hand.connect: → %r", result)
                    self._send_result(msg_id, result)

                elif method == "disconnect":
                    _log.debug("hand.disconnect: calling HandControlService.disconnect")
                    result = self.hand.disconnect()
                    self._hand_config_cache = {}
                    _log.debug("hand.disconnect: → %r", result)
                    self._send_result(msg_id, result)

                elif method == "open":
                    cfg = self._hand_config(kwargs)
                    angles = [100.0] * self.hand.hand_dof(cfg.model)
                    _log.debug("hand.open: applying all-100 angles (%d joints)", len(angles))
                    result = self.hand.apply_angles(cfg, angles)
                    _log.debug("hand.open: → %r", result)
                    self._send_result(msg_id, result)

                elif method == "close":
                    cfg = self._hand_config(kwargs)
                    angles = [0.0] * self.hand.hand_dof(cfg.model)
                    _log.debug("hand.close: applying all-0 angles (%d joints)", len(angles))
                    result = self.hand.apply_angles(cfg, angles)
                    _log.debug("hand.close: → %r", result)
                    self._send_result(msg_id, result)

                else:
                    _log.debug("hand.%s: falling through to getattr with args=%r kwargs=%r", method, args, kwargs)
                    result = getattr(self.hand, method)(*args, **kwargs)
                    _log.debug("hand.%s: → %s", method, str(result)[:200])
                    self._send_result(msg_id, result)

            elif cmd == "ping":
                _log.debug("ping: replying pong")
                self.send({"type": "pong"})
            else:
                _log.debug("Unknown command: %r", cmd)
                self._send_error(msg_id, f"Unknown command: {cmd!r}")
        except Exception as e:
            tb = traceback.format_exc()
            sys.stderr.write(tb)
            sys.stderr.flush()
            _log.error("EXCEPTION cmd=%r %s: %s\n%s", cmd, type(e).__name__, e, tb)
            self._send_error(msg_id, str(e))

    def run(self) -> None:
        _log.debug("run: worker loop started")
        for line in sys.stdin:
            line = line.strip()
            if not line:
                continue
            _log.debug("IN  ← %r", line[:300])
            try:
                msg = json.loads(line)
            except json.JSONDecodeError as ex:
                _log.debug("INVALID JSON: %r — %s", line, ex)
                continue
            cmd = msg.get("cmd", "")
            params = msg.get("params", {})
            self.handle_command(cmd, params)

    def shutdown(self) -> None:
        _log.debug("shutdown: called")
        try:
            self.arm.shutdown()
        except Exception:
            pass
        try:
            self.hand.shutdown()
        except Exception:
            pass


if __name__ == "__main__":
    side = os.environ.get("DEXBOT_ARM_SIDE", "right")
    _log.debug("main: side=%r", side)
    try:
        _log.debug("main: starting ServiceRegistry init with __file__=%r side=%r", __file__, side)
        registry = ServiceRegistry(start_path=Path(__file__))
        _log.debug("main: ServiceRegistry created (side=%s)", side)
    except Exception as ex:
        _log.error("FATAL: ServiceRegistry init failed: %s", ex)
        traceback.print_exc()
        sys.exit(1)

    try:
        _log.debug("main: creating Worker")
        worker = Worker(services=registry, side=side)
        _log.debug("main: Worker created")
    except Exception as ex:
        _log.error("FATAL: Worker init failed: %s", ex)
        traceback.print_exc()
        sys.exit(1)

    try:
        _log.debug("main: entering run loop")
        worker.run()
    finally:
        _log.debug("main: shutting down")
        worker.shutdown()
