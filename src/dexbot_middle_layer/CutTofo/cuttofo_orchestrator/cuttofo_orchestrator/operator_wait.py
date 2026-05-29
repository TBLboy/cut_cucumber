from __future__ import annotations

import json
import os
import sys
import time
from typing import Any

# GUI 轮询此文件以弹出确认框；continue_file 由 GUI 或终端 touch/回车 触发
OPERATOR_WAIT_STATE_FILE = "/tmp/cuttofo_operator_wait.json"


def _write_wait_state(profile: str, message: str, continue_file: str) -> None:
    payload = {
        "profile": profile,
        "message": message,
        "continue_file": continue_file,
        "ts": time.time(),
    }
    with open(OPERATOR_WAIT_STATE_FILE, "w", encoding="utf-8") as handle:
        json.dump(payload, handle, ensure_ascii=False)


def _clear_wait_state() -> None:
    try:
        os.unlink(OPERATOR_WAIT_STATE_FILE)
    except OSError:
        pass


def wait_for_operator(node, profile: str, wait_cfg: dict[str, Any]) -> tuple[bool, str]:
    if not wait_cfg.get("wait_for_enter", True):
        return True, ""

    prompt = str(
        wait_cfg.get("message")
        or wait_cfg.get("prompt")
        or f"[orchestrator/{profile}] Press Enter to continue..."
    ).strip()
    if not prompt.endswith(" "):
        prompt = prompt + " "

    continue_file = str(
        wait_cfg.get("wait_continue_file") or f"/tmp/cuttofo_{profile}_continue"
    )
    try:
        if os.path.exists(continue_file):
            os.unlink(continue_file)
    except OSError as exc:
        return False, f"clear_continue_file_failed: {exc}"

    node.get_logger().info(
        f"{prompt.rstrip()} (Enter in terminal, GUI confirm, or: touch {continue_file})"
    )
    _write_wait_state(profile, prompt.rstrip(), continue_file)
    try:
        # Import orchestrator's exit flag for graceful shutdown.
        from cuttofo_orchestrator.tofu_task_orchestrator import g_exit_requested

        def _should_stop() -> bool:
            return g_exit_requested

    except ImportError:
        _should_stop = lambda: False

    try:
        use_stdin = sys.stdin is not None and sys.stdin.isatty()
        if use_stdin:
            import select

            while True:
                if _should_stop() or os.path.exists(continue_file):
                    break
                try:
                    ready, _, _ = select.select([sys.stdin], [], [], 0.2)
                except (ValueError, OSError):
                    ready = []
                if ready:
                    sys.stdin.readline()
                    break
        else:
            while not _should_stop() and not os.path.exists(continue_file):
                time.sleep(0.2)
        if _should_stop():
            return False, "interrupted_by_exit_request"
    except KeyboardInterrupt:
        return False, "interrupted_while_waiting_for_operator"
    finally:
        _clear_wait_state()
        try:
            if os.path.exists(continue_file):
                os.unlink(continue_file)
        except OSError as exc:
            return False, f"clear_continue_file_failed: {exc}"
    return True, ""
