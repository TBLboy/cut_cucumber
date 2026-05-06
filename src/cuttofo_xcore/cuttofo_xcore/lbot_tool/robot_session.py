"""Thread-safe access to LbotRobot (arm_api facade)."""

from __future__ import annotations

import threading
from concurrent.futures import Future, ThreadPoolExecutor
from typing import Any, Callable, List, Optional, Tuple

_LbotRobot: Any = None
_LbotArm: Any = None


def _lazy_import():
    global _LbotRobot, _LbotArm
    if _LbotRobot is None:
        from lbot.lbot_robot import LbotArm, LbotRobot

        _LbotRobot = LbotRobot
        _LbotArm = LbotArm


class RobotSession:
    """Single-worker executor: all robot I/O runs off the GUI thread."""

    def __init__(self) -> None:
        _lazy_import()
        self._LbotRobot = _LbotRobot
        self._LbotArm = _LbotArm
        self._executor = ThreadPoolExecutor(max_workers=1, thread_name_prefix="lbot")
        self._robot: Any = None
        self._lock = threading.Lock()

    def shutdown(self) -> None:
        def _close() -> None:
            with self._lock:
                if self._robot is not None:
                    try:
                        self._robot.disconnect()
                    except Exception:
                        pass
                    self._robot = None

        try:
            self._executor.submit(_close).result(timeout=12.0)
        except Exception:
            pass
        self._executor.shutdown(wait=True, cancel_futures=True)

    def submit(self, fn: Callable[[], Any], on_ok: Callable[[Any], None], on_err: Callable[[BaseException], None]) -> Future:
        def _run() -> Any:
            return fn()

        fut = self._executor.submit(_run)

        def _done(f: Future) -> None:
            try:
                r = f.result()
                on_ok(r)
            except BaseException as e:
                on_err(e)

        fut.add_done_callback(lambda f: _done(f))
        return fut

    def connect(self, host: str, on_ok: Callable[[bool], None], on_err: Callable[[BaseException], None]) -> None:
        def _fn() -> bool:
            with self._lock:
                if self._robot is not None:
                    try:
                        self._robot.disconnect()
                    except Exception:
                        pass
                    self._robot = None
                bot = self._LbotRobot(host)
                ok = bot.connect(timeout=15.0)
                if not ok:
                    try:
                        bot.disconnect()
                    except Exception:
                        pass
                    self._robot = None
                    return False
                self._robot = bot
                return True

        self.submit(_fn, on_ok, on_err)

    def disconnect(self, on_ok: Callable[[None], None], on_err: Callable[[BaseException], None]) -> None:
        def _fn() -> None:
            with self._lock:
                if self._robot is not None:
                    self._robot.disconnect()
                    self._robot = None

        self.submit(_fn, lambda _: on_ok(None), on_err)

    def with_robot(self, fn: Callable[[Any], Any], on_ok: Callable[[Any], None], on_err: Callable[[BaseException], None]) -> None:
        def _fn() -> Any:
            with self._lock:
                if self._robot is None or not self._robot.is_connected():
                    raise RuntimeError("机械臂未连接")
                return fn(self._robot)

        self.submit(_fn, on_ok, on_err)

    def arm_enum(self, side: str):
        return self._LbotArm.LEFT_ARM if side == "left" else self._LbotArm.RIGHT_ARM

    @property
    def lbot_arm_cls(self) -> Any:
        return self._LbotArm
