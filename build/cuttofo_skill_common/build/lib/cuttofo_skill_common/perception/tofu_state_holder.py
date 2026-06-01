from __future__ import annotations

import threading
import time

from cuttofo_lbot_interfaces.msg import TofuState


class TofuStateHolder:
    """Thread-safe cache of the latest valid /tofu_state message."""

    def __init__(self):
        self._lock = threading.Lock()
        self._state: TofuState | None = None
        self._event = threading.Event()

    def update(self, msg: TofuState) -> None:
        with self._lock:
            self._state = msg
        self._event.set()

    def wait_valid(self, timeout_s: float) -> TofuState | None:
        deadline = time.time() + timeout_s
        while time.time() < deadline:
            with self._lock:
                state = self._state
            if state is not None and state.is_valid and len(state.top_corners) >= 2:
                return state
            self._event.clear()
            remaining = deadline - time.time()
            if remaining <= 0:
                break
            self._event.wait(timeout=min(remaining, 0.5))
        return None
