"""In-process tofu vision state (replaces /tofu_state subscription in prepare)."""

from __future__ import annotations

from dataclasses import dataclass, field

from geometry_msgs.msg import Point, Vector3


@dataclass
class PrepareVisionState:
    top_corners: list = field(default_factory=list)
    edge_dir: Vector3 = field(default_factory=Vector3)
    tcp_target: Point = field(default_factory=Point)
    principal_axis: Vector3 = field(default_factory=Vector3)
    length_m: float = 0.0
    is_valid: bool = False
