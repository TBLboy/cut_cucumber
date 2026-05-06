"""Linkerhand Python SDK for dexterous hand and robotic arm control."""

from __future__ import annotations

from importlib import import_module
from typing import TYPE_CHECKING, Any

__all__ = [
    "LinkerbotError",
    "TimeoutError",
    "CANError",
    "ValidationError",
    "StateError",
    "L6",
    "L20lite",
    "O6",
    "L25",
    "A7",
    "A7lite",
    "Pose",
    "ControlMode",
]

_EXPORTS: dict[str, tuple[str, str]] = {
    "LinkerbotError": (".exceptions", "LinkerbotError"),
    "TimeoutError": (".exceptions", "TimeoutError"),
    "CANError": (".exceptions", "CANError"),
    "ValidationError": (".exceptions", "ValidationError"),
    "StateError": (".exceptions", "StateError"),
    "L6": (".hand", "L6"),
    "L20lite": (".hand", "L20lite"),
    "O6": (".hand", "O6"),
    "L25": (".hand", "L25"),
    "A7": (".arm", "A7"),
    "A7lite": (".arm", "A7lite"),
    "Pose": (".arm", "Pose"),
    "ControlMode": (".arm", "ControlMode"),
}

if TYPE_CHECKING:
    from .arm import A7, A7lite, ControlMode, Pose
    from .exceptions import (
        CANError,
        LinkerbotError,
        StateError,
        TimeoutError,
        ValidationError,
    )
    from .hand import L6, L20lite, L25, O6


def __getattr__(name: str) -> Any:
    target = _EXPORTS.get(name)
    if target is None:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    module_name, attr_name = target
    module = import_module(module_name, __name__)
    value = getattr(module, attr_name)
    globals()[name] = value
    return value


def __dir__() -> list[str]:
    return sorted(set(globals()) | set(__all__))
