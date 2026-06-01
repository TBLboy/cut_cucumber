#!/usr/bin/env python3
"""Republish cuttofu perception topics on legacy names for older nodes.

Bridges new cuttofu topic namespace to legacy topic names.
Includes dedup guard to prevent bidirectional forwarding loops.
"""

from __future__ import annotations

import hashlib
import time

import rclpy
from dexbot_interfaces_mid.msg import ObjectStateArray
from rclpy.node import Node
from std_msgs.msg import String

from cuttofu_vision.topics import (
    DETECTED_OBJECTS_TOPIC,
    LEGACY_DETECTED_OBJECTS_TOPIC,
    LEGACY_OBJECTS_WITH_POSE_TOPIC,
    LEGACY_TEXT_PROMPT_TOPIC,
    OBJECTS_WITH_POSE_TOPIC,
    TEXT_PROMPT_TOPIC,
)

_DEDUP_MAX_SIZE = 32
_DEDUP_TTL_SEC = 2.0


class LegacyTopicRelayNode(Node):
    def __init__(self) -> None:
        super().__init__("cuttofu_legacy_topic_relay")
        self._prompt_pub = self.create_publisher(String, LEGACY_TEXT_PROMPT_TOPIC, 10)
        self._cuttofu_prompt_pub = self.create_publisher(String, TEXT_PROMPT_TOPIC, 10)
        self._detected_pub = self.create_publisher(
            ObjectStateArray, LEGACY_DETECTED_OBJECTS_TOPIC, 10
        )
        self._pose_pub = self.create_publisher(
            ObjectStateArray, LEGACY_OBJECTS_WITH_POSE_TOPIC, 10
        )
        self.create_subscription(String, TEXT_PROMPT_TOPIC, self._on_cuttofu_prompt, 10)
        self.create_subscription(String, LEGACY_TEXT_PROMPT_TOPIC, self._on_legacy_prompt, 10)
        self.create_subscription(
            ObjectStateArray, DETECTED_OBJECTS_TOPIC, self._on_detected, 10
        )
        self.create_subscription(
            ObjectStateArray, OBJECTS_WITH_POSE_TOPIC, self._on_pose, 10
        )
        self._dedup: dict[str, float] = {}
        self.get_logger().info(
            "Legacy relay active: "
            f"{TEXT_PROMPT_TOPIC} -> {LEGACY_TEXT_PROMPT_TOPIC}, "
            f"{DETECTED_OBJECTS_TOPIC} -> {LEGACY_DETECTED_OBJECTS_TOPIC}, "
            f"{OBJECTS_WITH_POSE_TOPIC} -> {LEGACY_OBJECTS_WITH_POSE_TOPIC}"
        )

    def _dedup_check(self, content: str) -> bool:
        """Return True if this content was recently forwarded (skip to avoid loop)."""
        now = time.time()
        key = hashlib.md5(content.encode("utf-8", errors="replace")).hexdigest()
        if key in self._dedup and now - self._dedup[key] < _DEDUP_TTL_SEC:
            return True
        self._dedup[key] = now
        if len(self._dedup) > _DEDUP_MAX_SIZE:
            stale = [k for k, t in self._dedup.items() if now - t >= _DEDUP_TTL_SEC]
            for k in stale:
                del self._dedup[k]
        return False

    def _on_cuttofu_prompt(self, msg: String) -> None:
        if self._dedup_check(msg.data):
            return
        self._prompt_pub.publish(msg)

    def _on_legacy_prompt(self, msg: String) -> None:
        if self._dedup_check(msg.data):
            return
        self._cuttofu_prompt_pub.publish(msg)

    def _on_detected(self, msg: ObjectStateArray) -> None:
        self._detected_pub.publish(msg)

    def _on_pose(self, msg: ObjectStateArray) -> None:
        self._pose_pub.publish(msg)


def main(args=None) -> None:
    rclpy.init(args=args)
    node = LegacyTopicRelayNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
