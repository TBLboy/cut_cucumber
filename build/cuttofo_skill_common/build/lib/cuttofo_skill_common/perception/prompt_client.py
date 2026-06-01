"""Publish detection prompts to the global CutTofo vision topic."""

from __future__ import annotations

import time
from typing import TYPE_CHECKING

from cuttofo_skill_common.perception.topics import TEXT_PROMPT_TOPIC
from std_msgs.msg import String

if TYPE_CHECKING:
    from rclpy.node import Node


class VisionPromptClient:
    """Publish SAM3 text prompts on ``/cuttofu/vision/text_prompt``."""

    def __init__(
        self,
        node: Node,
        *,
        topic: str = TEXT_PROMPT_TOPIC,
        wait_for_subscriber_sec: float = 3.0,
        republish_count: int = 2,
        republish_interval_sec: float = 0.15,
    ) -> None:
        self._node = node
        self._topic = topic
        self._wait_for_subscriber_sec = max(0.0, float(wait_for_subscriber_sec))
        self._republish_count = max(1, int(republish_count))
        self._republish_interval_sec = max(0.0, float(republish_interval_sec))
        self._pub = node.create_publisher(String, topic, 10)
        self._logger = node.get_logger()

    @property
    def topic(self) -> str:
        return self._topic

    def publish_prompt(self, text_prompt: str, *, source: str = "") -> bool:
        """Publish prompt; optionally wait for at least one subscriber."""
        raw = (text_prompt or "").strip()
        if not raw:
            self._logger.warn("publish_prompt: empty text_prompt ignored")
            return False

        if self._wait_for_subscriber_sec > 0.0:
            deadline = time.monotonic() + self._wait_for_subscriber_sec
            while time.monotonic() < deadline:
                try:
                    if int(self._node.count_subscribers(self._topic)) > 0:
                        break
                except AttributeError:
                    break
                time.sleep(0.05)
            else:
                self._logger.warn(
                    f"publish_prompt: no subscriber on {self._topic!r} after "
                    f"{self._wait_for_subscriber_sec:.1f}s; publishing anyway"
                )

        msg = String()
        msg.data = raw
        label = f" ({source})" if source else ""
        for i in range(self._republish_count):
            self._pub.publish(msg)
            if i + 1 < self._republish_count and self._republish_interval_sec > 0.0:
                time.sleep(self._republish_interval_sec)
        self._logger.info(f"vision text_prompt{label}: {raw!r} -> {self._topic}")
        return True


def schedule_startup_prompt(
    node: Node,
    text_prompt: str,
    *,
    source: str,
    delay_sec: float = 1.0,
    wait_for_subscriber_sec: float = 5.0,
) -> VisionPromptClient:
    """Publish once after ``delay_sec`` when the skill node comes up (waits for SAM3 subscriber)."""
    client = VisionPromptClient(
        node, wait_for_subscriber_sec=max(0.0, float(wait_for_subscriber_sec))
    )
    prompt = (text_prompt or "").strip()
    if not prompt:
        node.get_logger().warn(f"schedule_startup_prompt({source}): empty text_prompt, skipped")
        return client

    fired = {"done": False}

    def _on_timer() -> None:
        if fired["done"]:
            return
        fired["done"] = True
        timer.cancel()
        client.publish_prompt(prompt, source=f"{source}:startup")

    delay = max(0.1, float(delay_sec))
    timer = node.create_timer(delay, _on_timer)
    node.get_logger().info(
        f"Scheduled vision startup prompt in {delay:.1f}s for {source!r}: {prompt!r}"
    )
    return client
