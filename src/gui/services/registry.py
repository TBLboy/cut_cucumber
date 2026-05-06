"""Shared service adapters for the new GUI shell."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any


def _find_ws_root(start: Path) -> Path | None:
    current = start.resolve()
    for _ in range(10):
        if (current / "src" / "dexbot_toolbox").is_dir():
            return current
        current = current.parent
    return None


@dataclass(frozen=True)
class LayerPaths:
    ws_root: Path
    bottom_layer: Path
    middle_layer: Path
    high_layer: Path
    toolbox: Path


class ServiceRegistry:
    """Lazy access to shared services and package locations."""

    def __init__(self, start_path: Path, side: str = "right") -> None:
        ws_root = _find_ws_root(start_path)
        if ws_root is None:
            raise RuntimeError("Unable to locate dexbot workspace root from src/gui")
        src_root = ws_root / "src"
        self.paths = LayerPaths(
            ws_root=ws_root,
            bottom_layer=src_root / "dexbot_bottom_layer",
            middle_layer=src_root / "dexbot_middle_layer",
            high_layer=src_root / "dexbot_high_layer",
            toolbox=src_root / "dexbot_toolbox",
        )
        self._ros_bridge: Any | None = None
        self._side = side

    def get_ros_bridge(self):
        if self._ros_bridge is None:
            from dexbot_toolbox.gui.arm_hand_gui import RosServiceBridge

            namespace = f"arm_{self._side[0].lower()}"
            self._ros_bridge = RosServiceBridge(node_name="dexbot_gui_shell_client", namespace=namespace)
        return self._ros_bridge

    def shutdown(self) -> None:
        if self._ros_bridge is None:
            return
        try:
            self._ros_bridge.shutdown()
        finally:
            self._ros_bridge = None
