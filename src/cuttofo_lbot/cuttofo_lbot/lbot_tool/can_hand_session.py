"""Optional Linkerbot CAN hand (linkerbot.hand.L6 / L25) — runs on worker thread."""

from __future__ import annotations

import threading
from concurrent.futures import ThreadPoolExecutor
from typing import Any, Callable, List, Literal, Optional

HandKind = Literal["L6", "L25"]


class CanHandSession:
    def __init__(self) -> None:
        self._executor = ThreadPoolExecutor(max_workers=1, thread_name_prefix="canhand")
        self._hand: Any = None
        self._kind: Optional[HandKind] = None
        self._lock = threading.Lock()

    @property
    def is_open(self) -> bool:
        return self._hand is not None

    @property
    def current_kind(self) -> Optional[str]:
        return self._kind

    def shutdown(self) -> None:
        def _close() -> None:
            with self._lock:
                if self._hand is not None:
                    try:
                        self._hand.__exit__(None, None, None)
                    except Exception:
                        try:
                            self._hand.close()
                        except Exception:
                            pass
                    self._hand = None
                self._kind = None

        try:
            fut = self._executor.submit(_close)
            fut.result(timeout=5.0)
        except Exception:
            pass
        self._executor.shutdown(wait=False, cancel_futures=True)

    def open_hand(
        self,
        kind: HandKind,
        side: str,
        interface_name: str,
        on_ok: Callable[[None], None],
        on_err: Callable[[BaseException], None],
    ) -> None:
        def _fn() -> None:
            from linkerbot.hand import L25, L6

            with self._lock:
                if self._hand is not None:
                    try:
                        self._hand.__exit__(None, None, None)
                    except Exception:
                        pass
                    self._hand = None
                ctx = L6(side=side, interface_name=interface_name) if kind == "L6" else L25(side=side, interface_name=interface_name)
                self._hand = ctx.__enter__()
                self._kind = kind

        fut = self._executor.submit(_fn)

        def _done(_f) -> None:
            try:
                _f.result()
                on_ok(None)
            except BaseException as e:
                on_err(e)

        fut.add_done_callback(_done)

    def close_hand(self, on_ok: Callable[[None], None], on_err: Callable[[BaseException], None]) -> None:
        def _fn() -> None:
            with self._lock:
                if self._hand is not None:
                    try:
                        self._hand.__exit__(None, None, None)
                    except Exception:
                        pass
                    self._hand = None
                self._kind = None

        fut = self._executor.submit(_fn)
        fut.add_done_callback(lambda f: (on_ok(None) if f.exception() is None else on_err(f.exception())))

    def set_angles_percent(self, angles_percent: List[float], on_ok: Callable[[None], None], on_err: Callable[[BaseException], None]) -> None:
        """angles_percent: 0–100 per joint (L6: 6, L25: 16)."""

        def _fn() -> None:
            with self._lock:
                if self._hand is None:
                    raise RuntimeError("CAN 手未连接")
                self._hand.angle.set_angles(angles_percent)

        fut = self._executor.submit(_fn)
        fut.add_done_callback(lambda f: (on_ok(None) if f.exception() is None else on_err(f.exception())))

    def set_torques_percent(self, torques_percent: List[float], on_ok: Callable[[None], None], on_err: Callable[[BaseException], None]) -> None:
        def _fn() -> None:
            with self._lock:
                if self._hand is None:
                    raise RuntimeError("CAN 手未连接")
                self._hand.torque.set_torques(torques_percent)

        fut = self._executor.submit(_fn)
        fut.add_done_callback(lambda f: (on_ok(None) if f.exception() is None else on_err(f.exception())))

    def apply_angles_and_torques(
        self,
        angles_percent: List[float],
        torques_percent: List[float],
        on_ok: Callable[[None], None],
        on_err: Callable[[BaseException], None],
    ) -> None:
        """Set angles then torques in one worker call (same as UI apply order)."""

        def _fn() -> None:
            with self._lock:
                if self._hand is None:
                    raise RuntimeError("CAN 手未连接")
                self._hand.angle.set_angles(angles_percent)
                self._hand.torque.set_torques(torques_percent)

        fut = self._executor.submit(_fn)
        fut.add_done_callback(lambda f: (on_ok(None) if f.exception() is None else on_err(f.exception())))
