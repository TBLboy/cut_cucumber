"""Tofu/plate top-surface geometry helpers for sauce_pour and related skills."""

from __future__ import annotations

import numpy as np
from dexbot_interfaces_mid.msg import ObjectState, ObjectStateArray
from rclpy.node import Node
from rclpy.publisher import Publisher

from cuttofo_skill_common.perception.topics import SHARED_TOFU_GEOMETRY_TOPIC


def compute_top_surface_center_from_corners(corners_4: np.ndarray) -> np.ndarray:
    """Top-surface 4 corners (Nx3) -> center point in the same frame."""
    corners = np.asarray(corners_4, dtype=float)
    if corners.ndim != 2 or corners.shape[1] != 3:
        raise ValueError(f"corners_4 must be Nx3, got shape {corners.shape}")
    if corners.shape[0] < 4:
        raise ValueError(f"Need at least 4 corners, got {corners.shape[0]}")
    return np.mean(corners[:4], axis=0)


def publish_shared_tofu_geometry(
    publisher: Publisher,
    obj: ObjectState,
    *,
    logger=None,
) -> None:
    msg = ObjectStateArray()
    msg.objects = [obj]
    publisher.publish(msg)
    if logger is not None:
        logger.info(
            f"Published shared tofu geometry -> {SHARED_TOFU_GEOMETRY_TOPIC} "
            f"class={obj.class_id!r} center=({obj.pose.position.x:.4f}, "
            f"{obj.pose.position.y:.4f}, {obj.pose.position.z:.4f})"
        )


def create_shared_tofu_geometry_publisher(node: Node) -> Publisher:
    from rclpy.qos import DurabilityPolicy, HistoryPolicy, QoSProfile, ReliabilityPolicy

    qos = QoSProfile(
        depth=1,
        durability=DurabilityPolicy.TRANSIENT_LOCAL,
        reliability=ReliabilityPolicy.RELIABLE,
        history=HistoryPolicy.KEEP_LAST,
    )
    return node.create_publisher(ObjectStateArray, SHARED_TOFU_GEOMETRY_TOPIC, qos)
