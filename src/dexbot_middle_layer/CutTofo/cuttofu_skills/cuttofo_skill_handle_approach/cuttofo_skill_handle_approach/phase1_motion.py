"""Backward-compatible re-exports (see cuttofo_skill_common.arm.xcore_direct_motion)."""

from cuttofo_skill_common.arm.xcore_direct_motion import (
    move_tcp_fixed_orientation,
    quat_to_euler_xyz,
    run_follow_sequence,
    tcp_position_error_m,
)

__all__ = [
    "move_tcp_fixed_orientation",
    "quat_to_euler_xyz",
    "run_follow_sequence",
    "tcp_position_error_m",
]
