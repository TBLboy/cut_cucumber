"""Isolated rclpy contexts for in-process subscription relay threads."""

from __future__ import annotations

import rclpy
from rclpy.context import Context


def init_relay_context(ctx: Context, node_name: str) -> None:
    """Initialize a relay context without inheriting launch remaps from sys.argv.

    Skill nodes are often launched with ``__node:=<skill_name>``. Secondary
    ``rclpy.init(context=ctx)`` defaults to ``sys.argv``, so relay threads would
    all register under the parent node name (e.g. three ``/tofu_prepare_node``).
    """
    rclpy.init(
        args=["--ros-args", "-r", f"__node:={node_name}"],
        context=ctx,
    )
