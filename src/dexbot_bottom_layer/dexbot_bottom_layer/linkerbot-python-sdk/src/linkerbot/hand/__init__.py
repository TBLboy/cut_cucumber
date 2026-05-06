from __future__ import annotations

from importlib import import_module
from typing import TYPE_CHECKING, Any

__all__ = ["L6", "O6", "L20lite", "L25"]

_EXPORTS: dict[str, tuple[str, str]] = {
    "L6": (".l6", "L6"),
    "O6": (".o6", "O6"),
    "L20lite": (".l20lite", "L20lite"),
    "L25": (".l25", "L25"),
}

if TYPE_CHECKING:
    from .l20lite import L20lite
    from .l25 import L25
    from .l6 import L6
    from .o6 import O6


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
