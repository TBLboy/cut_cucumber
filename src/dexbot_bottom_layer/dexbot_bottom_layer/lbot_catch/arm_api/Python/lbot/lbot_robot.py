"""LbotRobot backend facade.

Default backend is xCore SDK. To switch backend:
- `DEXBOT_ARM_BACKEND=xcore`  : use xCoreSDK_python
- `DEXBOT_ARM_BACKEND=lbot` : use original lbot_api backend
- `DEXBOT_ARM_BACKEND=auto`   : try xCore first, fallback to lbot
"""

from __future__ import annotations

import os
from typing import Any

from .lbot_api import LbotArm, LbotEuler, LbotMoveType, LbotOrientation, LbotPosition
from .lbot_robot_xcore import XCoreLbotRobot


class LbotRobot:
    """Facade class that dispatches to xCore or lbot backend."""

    def __init__(self, tcp_host: str = "127.0.0.1"):
        backend = os.environ.get("DEXBOT_ARM_BACKEND", "xcore").strip().lower()
        if backend not in {"xcore", "lbot", "auto"}:
            backend = "xcore"

        self._backend_mode = backend
        self._backend = self._make_backend(backend, tcp_host)
        self.backend_name = getattr(self._backend, "backend_name", backend)

    @staticmethod
    def _make_backend(backend: str, tcp_host: str):
        if backend == "lbot":
            from .lbot_robot_lbot import LbotRobot
            return LbotRobot(tcp_host)
        return XCoreLbotRobot(tcp_host) 

    def _fallback_to_lbot(self, tcp_host: str):
        from .lbot_robot_lbot import LbotRobot
        self._backend = LbotRobot(tcp_host)
        self.backend_name = "lbot"

    def connect(self, timeout: float = 10.0) -> bool:
        ok = self._backend.connect(timeout=timeout)
        if ok:
            self.backend_name = getattr(self._backend, "backend_name", self.backend_name)
            return True

        if self._backend_mode == "auto" and self.backend_name != "lbot":
            tcp_host = getattr(self._backend, "tcp_host", "127.0.0.1")
            self._fallback_to_lbot(tcp_host)
            return self._backend.connect(timeout=timeout)
        return False

    def __getattr__(self, name: str) -> Any:
        return getattr(self._backend, name)


__all__ = [
    "LbotRobot",
    "LbotArm",
    "LbotMoveType",
    "LbotPosition",
    "LbotEuler",
    "LbotOrientation",
]
