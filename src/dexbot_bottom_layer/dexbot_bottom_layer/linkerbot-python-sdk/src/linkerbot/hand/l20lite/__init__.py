"""L20Lite robotic hand control package.

This package provides the L20Lite interface for controlling the L20Lite robotic hand
via CAN bus communication.
"""

from __future__ import annotations

from importlib import import_module
from typing import TYPE_CHECKING, Any

__all__ = [
    "L20lite",
    # Managers
    "ForceSensorManager",
    "TemperatureManager",
    "FaultManager",
    "VersionManager",
    # Data containers
    "AngleData",
    "SpeedData",
    "TorqueData",
    "ForceSensorData",
    "AllFingersData",
    "TemperatureData",
    "FaultData",
    "DeviceInfo",
    "L20liteSnapshot",
    # Event types
    "AngleEvent",
    "SpeedEvent",
    "TorqueEvent",
    "TemperatureEvent",
    "ForceSensorEvent",
    "SensorEvent",
    "SensorSource",
    # Type classes
    "L20liteAngle",
    "L20liteSpeed",
    "L20liteTorque",
    "L20liteTemperature",
    "L20liteFault",
    "FaultCode",
    "Version",
]

_EXPORTS: dict[str, tuple[str, str]] = {
    "L20lite": (".l20lite", "L20lite"),
    "ForceSensorManager": (".force_sensor", "ForceSensorManager"),
    "TemperatureManager": (".temperature", "TemperatureManager"),
    "FaultManager": (".fault", "FaultManager"),
    "VersionManager": (".version", "VersionManager"),
    "AngleData": (".angle", "AngleData"),
    "SpeedData": (".speed", "SpeedData"),
    "TorqueData": (".torque", "TorqueData"),
    "ForceSensorData": (".force_sensor", "ForceSensorData"),
    "AllFingersData": (".force_sensor", "AllFingersData"),
    "TemperatureData": (".temperature", "TemperatureData"),
    "FaultData": (".fault", "FaultData"),
    "DeviceInfo": (".version", "DeviceInfo"),
    "L20liteSnapshot": (".events", "L20liteSnapshot"),
    "AngleEvent": (".events", "AngleEvent"),
    "SpeedEvent": (".events", "SpeedEvent"),
    "TorqueEvent": (".events", "TorqueEvent"),
    "TemperatureEvent": (".events", "TemperatureEvent"),
    "ForceSensorEvent": (".events", "ForceSensorEvent"),
    "SensorEvent": (".events", "SensorEvent"),
    "SensorSource": (".events", "SensorSource"),
    "L20liteAngle": (".angle", "L20liteAngle"),
    "L20liteSpeed": (".speed", "L20liteSpeed"),
    "L20liteTorque": (".torque", "L20liteTorque"),
    "L20liteTemperature": (".temperature", "L20liteTemperature"),
    "L20liteFault": (".fault", "L20liteFault"),
    "FaultCode": (".fault", "FaultCode"),
    "Version": (".version", "Version"),
}

if TYPE_CHECKING:
    from .angle import AngleData, L20liteAngle
    from .events import (
        AngleEvent,
        ForceSensorEvent,
        L20liteSnapshot,
        SensorEvent,
        SensorSource,
        SpeedEvent,
        TemperatureEvent,
        TorqueEvent,
    )
    from .fault import FaultCode, FaultData, FaultManager, L20liteFault
    from .force_sensor import AllFingersData, ForceSensorData, ForceSensorManager
    from .l20lite import L20lite
    from .speed import L20liteSpeed, SpeedData
    from .temperature import L20liteTemperature, TemperatureData, TemperatureManager
    from .torque import L20liteTorque, TorqueData
    from .version import DeviceInfo, Version, VersionManager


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
