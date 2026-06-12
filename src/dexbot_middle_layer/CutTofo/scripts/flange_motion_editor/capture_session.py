"""Shared interactive flange motion capture session (SDK direct)."""

from __future__ import annotations

import threading
import time
from dataclasses import dataclass, field
from typing import List, Optional

from sdk_robot import close_drag, open_drag, read_flange_pose6, sample_loop


@dataclass
class CaptureResult:
    samples: List[dict] = field(default_factory=list)
    init_pose6: Optional[List[float]] = None
    lost_frames: int = 0
    drag_was_enabled: bool = False
    aborted: bool = False
    error: Optional[str] = None


def run_capture_session(
    robot,
    *,
    sample_hz: float,
    buffer_s: float = 1.0,
    verbose: bool = True,
) -> CaptureResult:
    """Interactive capture: Enter → drag → buffer → record until 'q'."""
    result = CaptureResult()
    samples: list = []
    lock = threading.Lock()
    stop_event = threading.Event()
    lost_count = [0]
    sample_thread: Optional[threading.Thread] = None
    drag_open = False

    def _log(msg: str) -> None:
        if verbose:
            print(msg)

    try:
        result.init_pose6 = read_flange_pose6(robot)
        _log(
            f"  Initial flange pose: "
            f"[{', '.join(f'{v:.4f}' for v in result.init_pose6)}]"
        )

        _log("")
        _log("Press ENTER to enable drag and start recording...")
        input()

        _log("Enabling drag mode...")
        if not open_drag(robot, verbose=verbose):
            result.error = "Failed to enable drag mode"
            result.aborted = True
            return result
        drag_open = True
        result.drag_was_enabled = True

        _log(f"Drag enabled. Buffering {buffer_s:.1f}s before recording...")
        time.sleep(max(0.0, float(buffer_s)))

        _log(f"RECORDING (target {sample_hz:.0f} Hz). Press 'q' + Enter to stop.")
        sample_thread = threading.Thread(
            target=sample_loop,
            args=(robot, sample_hz, stop_event, samples, lock, lost_count),
            daemon=True,
        )
        sample_thread.start()

        while True:
            cmd = input()
            if cmd.strip().lower() == "q":
                break

        stop_event.set()
        if sample_thread is not None:
            sample_thread.join(timeout=2.0)

        result.samples = list(samples)
        result.lost_frames = int(lost_count[0])
        _log(f"\nRecording stopped. Collected {len(result.samples)} samples.")
        if result.lost_frames > 0:
            _log(f"  (Dropped frames: {result.lost_frames})")

    except KeyboardInterrupt:
        result.aborted = True
        result.error = "Interrupted by user"
        stop_event.set()
        if sample_thread is not None:
            sample_thread.join(timeout=1.0)
        result.samples = list(samples)
        result.lost_frames = int(lost_count[0])
    except Exception as exc:
        result.aborted = True
        result.error = str(exc)
        stop_event.set()
        if sample_thread is not None:
            sample_thread.join(timeout=1.0)
        result.samples = list(samples)
        result.lost_frames = int(lost_count[0])
    finally:
        if drag_open:
            close_drag(robot, verbose=verbose)
            _log("Drag disabled.")

    return result
