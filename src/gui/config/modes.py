"""Shared mode definitions for the new GUI."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AppMode:
    key: str
    title: str
    description: str


XCORE_MODE = AppMode(
    key="xcore",
    title="xCore",
    description="Prefer ROS and layered dexbot packages over direct SDK calls.",
)

LBOT_MODE = AppMode(
    key="lbot",
    title="Lbot",
    description="Keep room for the Lbot-backed workflow without mixing it into xCore pages.",
)
