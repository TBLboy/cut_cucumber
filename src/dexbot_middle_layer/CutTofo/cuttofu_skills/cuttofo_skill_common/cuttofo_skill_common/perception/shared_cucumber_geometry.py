"""Publish hold-locked cucumber ObjectState for prepare to reuse (TRANSIENT_LOCAL)."""

from __future__ import annotations

from dexbot_interfaces_mid.msg import ObjectState, ObjectStateArray
from rclpy.node import Node
from rclpy.publisher import Publisher

from cuttofo_skill_common.perception.topics import SHARED_CUCUMBER_GEOMETRY_TOPIC


def publish_shared_cucumber_geometry(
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
            f"Published shared cucumber geometry -> {SHARED_CUCUMBER_GEOMETRY_TOPIC} "
            f"class={obj.class_id!r} center=({obj.pose.position.x:.4f}, "
            f"{obj.pose.position.y:.4f}, {obj.pose.position.z:.4f})"
        )


def create_shared_cucumber_geometry_publisher(node: Node) -> Publisher:
    from rclpy.qos import DurabilityPolicy, HistoryPolicy, QoSProfile, ReliabilityPolicy

    qos = QoSProfile(
        depth=1,
        durability=DurabilityPolicy.TRANSIENT_LOCAL,
        reliability=ReliabilityPolicy.RELIABLE,
        history=HistoryPolicy.KEEP_LAST,
    )
    return node.create_publisher(ObjectStateArray, SHARED_CUCUMBER_GEOMETRY_TOPIC, qos)
