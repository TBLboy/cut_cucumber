"""Unified logging configuration for dexbot GUI.

Log directory : ~/Project/cucumber/dexbot_ros2_ws/src/gui/logs/
Retention      : 30 days
Format         : [LEVEL|YYYY-MM-DD HH:MM:SS.mmm] [module] message
"""

from __future__ import annotations

import logging
import os
import sys
from datetime import datetime, timedelta
from logging.handlers import TimedRotatingFileHandler
from pathlib import Path


LOG_DIR = Path(__file__).parent.parent / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

RETENTION_DAYS = 30


def _cleanup_old_logs(log_dir: Path, days: int = RETENTION_DAYS) -> None:
    """Delete log files older than `days` in log_dir."""
    cutoff = datetime.now() - timedelta(days=days)
    for f in log_dir.glob("*.log"):
        try:
            mtime = datetime.fromtimestamp(f.stat().st_mtime)
            if mtime < cutoff:
                f.unlink()
        except OSError:
            pass


def setup_logger(
    name: str,
    log_file: Path | None = None,
    level: int = logging.DEBUG,
    format_template: str = "[{levelname}|{asctime}] [{name}] {message}",
) -> logging.Logger:
    """Create (or return existing) logger with file + console handlers.

    Args:
        name: logger name (e.g. "tkinter", "web")
        log_file: path to log file. If None, no file handler is added.
        level: minimum log level.
        format_template: custom format string.

    Returns:
        configured Logger instance.
    """
    logger = logging.getLogger(name)
    if logger.hasHandlers():
        return logger
    logger.setLevel(level)

    formatter = logging.Formatter(
        fmt=format_template,
        datefmt="%Y-%m-%d %H:%M:%S.%f",
        style="{",
    )

    console_handler = logging.StreamHandler(sys.stderr)
    console_handler.setLevel(level)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    if log_file is not None:
        log_file.parent.mkdir(parents=True, exist_ok=True)
        file_handler = TimedRotatingFileHandler(
            filename=str(log_file),
            when="midnight",
            interval=1,
            backupCount=0,
            encoding="utf-8",
        )
        file_handler.setLevel(level)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    _cleanup_old_logs(LOG_DIR, RETENTION_DAYS)

    return logger


def tkinter_logger() -> logging.Logger:
    """Logger for Tkinter GUI."""
    today = datetime.now().strftime("%Y-%m-%d")
    log_file = LOG_DIR / f"tkinter_{today}.log"
    return setup_logger("tkinter", log_file=log_file)


def web_logger() -> logging.Logger:
    """Logger for Web GUI."""
    today = datetime.now().strftime("%Y-%m-%d")
    log_file = LOG_DIR / f"web_{today}.log"
    return setup_logger("web", log_file=log_file)
