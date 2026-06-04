from __future__ import annotations

import json
import os
import sys
import time
from typing import Any, IO

# GUI 轮询此文件以弹出确认框；continue_file 由 GUI、touch、service 或 launch 终端回车触发
OPERATOR_WAIT_STATE_FILE = "/tmp/cuttofo_operator_wait.json"


def operator_wait_continue_file(profile: str, wait_cfg: dict[str, Any]) -> str:
    return str(
        wait_cfg.get("wait_continue_file") or f"/tmp/cuttofo_{profile}_continue"
    )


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


def _attach_launch_tty(node) -> str:
    """Non-blocking Enter from ros2 launch terminal via /dev/tty when stdin is not a TTY."""
    _close_launch_tty(node)
    stream: IO[str] | None = None
    label = ""
    if sys.stdin is not None and sys.stdin.isatty():
        stream, label = sys.stdin, "stdin"
    else:
        try:
            tty = open("/dev/tty", "r", encoding="utf-8", errors="replace")
            if tty.isatty():
                stream, label = tty, "/dev/tty (launch terminal)"
            else:
                tty.close()
        except OSError:
            pass
    node._operator_tty_stream = stream
    node._operator_tty_label = label
    return label


def _close_launch_tty(node) -> None:
    stream = getattr(node, "_operator_tty_stream", None)
    if stream is not None and stream is not sys.stdin:
        try:
            stream.close()
        except OSError:
            pass
    node._operator_tty_stream = None
    node._operator_tty_label = ""


def _poll_launch_tty_enter(node) -> bool:
    stream = getattr(node, "_operator_tty_stream", None)
    if stream is None:
        return False
    import select

    try:
        ready, _, _ = select.select([stream], [], [], 0)
    except (ValueError, OSError):
        return False
    if not ready:
        return False
    stream.readline()
    # 清掉误触方向键等残留（避免 ^[[A 等转义序列干扰后续终端）
    while True:
        try:
            more, _, _ = select.select([stream], [], [], 0)
        except (ValueError, OSError):
            break
        if not more:
            break
        stream.readline()
    return True


def operator_wait_begin(
    node, profile: str, wait_cfg: dict[str, Any]
) -> tuple[str | None, str]:
    """Prepare operator checkpoint. Returns (continue_file, error_message)."""
    if not wait_cfg.get("wait_for_enter", True):
        return None, ""

    prompt = str(
        wait_cfg.get("message")
        or wait_cfg.get("prompt")
        or f"[orchestrator/{profile}] Press Enter to continue..."
    ).strip()
    if not prompt.endswith(" "):
        prompt = prompt + " "

    continue_file = operator_wait_continue_file(profile, wait_cfg)
    try:
        if os.path.exists(continue_file):
            os.unlink(continue_file)
            node.get_logger().info(
                f"Cleared stale continue file (touch again after prompt): {continue_file}"
            )
    except OSError as exc:
        return None, f"clear_continue_file_failed: {exc}"

    setattr(node, "_operator_continue_requested", False)
    tty_label = _attach_launch_tty(node)
    if tty_label:
        hint = (
            f"Press Enter in launch terminal ({tty_label}), touch {continue_file}, OR: "
            "ros2 service call /cuttofo_operator/continue std_srvs/srv/Trigger"
        )
    else:
        hint = (
            f"touch {continue_file} OR: "
            "ros2 service call /cuttofo_operator/continue std_srvs/srv/Trigger"
        )
    node.get_logger().info(f"{prompt.rstrip()} ({hint})")
    _write_wait_state(profile, prompt.rstrip(), continue_file)
    return continue_file, ""


def operator_wait_poll(node, continue_file: str) -> bool:
    if os.path.exists(continue_file):
        return True
    if getattr(node, "_operator_continue_requested", False):
        return True
    if _poll_launch_tty_enter(node):
        setattr(node, "_operator_enter_pressed", True)
        return True
    return False


def operator_wait_ack_source(node, continue_file: str) -> str:
    if getattr(node, "_operator_enter_pressed", False):
        label = getattr(node, "_operator_tty_label", "") or "launch terminal"
        return f"enter:{label}"
    if os.path.exists(continue_file):
        return f"file:{continue_file}"
    if getattr(node, "_operator_continue_requested", False):
        return "service:/cuttofo_operator/continue"
    return ""


def operator_wait_end(node, continue_file: str) -> tuple[bool, str]:
    _clear_wait_state()
    _close_launch_tty(node)
    setattr(node, "_operator_enter_pressed", False)
    try:
        if os.path.exists(continue_file):
            os.unlink(continue_file)
    except OSError as exc:
        return False, f"clear_continue_file_failed: {exc}"
    return True, ""


def operator_wait_prompt(profile: str, wait_cfg: dict[str, Any]) -> str:
    return str(
        wait_cfg.get("message")
        or wait_cfg.get("prompt")
        or f"[orchestrator/{profile}]"
    ).strip()
