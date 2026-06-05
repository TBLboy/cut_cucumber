"""O6 hand control helpers for sauce_pour skill (kept inside this package)."""

from __future__ import annotations

import time
from typing import Sequence

from cuttofo_skill_common.arm.xcore_direct_executor import XcoreDirectExecutor


def _valid6(values: Sequence[float]) -> bool:
    return isinstance(values, (list, tuple)) and len(values) == 6


def apply_o6_pose(
    executor: XcoreDirectExecutor,
    angles: Sequence[float],
    torques: Sequence[float] | None = None,
    *,
    settle_sec: float = 0.0,
) -> bool:
    """Set O6 joint angles and optional torques."""
    if not _valid6(angles):
        return False
    csv = ",".join(str(float(v)) for v in angles)
    if not executor.close_o6(csv):
        return False
    if torques is not None and _valid6(torques):
        if not _set_o6_torques(executor, torques):
            return False
    if settle_sec > 0.0:
        time.sleep(settle_sec)
    return True


def _set_o6_torques(executor: XcoreDirectExecutor, torques: Sequence[float]) -> bool:
    if not executor._hand_o6_enable:  # noqa: SLF001 — intentional SDK access within skill
        return True
    with executor._lock:  # noqa: SLF001
        if not executor._ensure_o6():  # noqa: SLF001
            return False
        try:
            executor._o6_hand.torque.set_torques([float(v) for v in torques])  # noqa: SLF001
            return True
        except Exception as exc:
            executor._error(f"O6 set_torques failed: {exc}")  # noqa: SLF001
            return False
