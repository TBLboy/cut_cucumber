"""Page registry for the new GUI."""

from __future__ import annotations

from tkinter import ttk

from config.modes import AppMode
from pages.arm_hand import ArmHandPage
from pages.dual_arm import DualArmPage
from pages.legacy import LegacyPage
from pages.migration import MigrationPlanPage
from services.registry import ServiceRegistry


def build_pages(parent: ttk.Notebook, services: ServiceRegistry, mode: AppMode) -> list[tuple[str, ttk.Frame]]:
    return [
        ("Arm + Hand", ArmHandPage(parent, services, mode)),
        ("Dual Arm", DualArmPage(parent, services, mode)),
        ("Migration Plan", MigrationPlanPage(parent, mode)),
        ("Legacy Boundary", LegacyPage(parent)),
    ]
