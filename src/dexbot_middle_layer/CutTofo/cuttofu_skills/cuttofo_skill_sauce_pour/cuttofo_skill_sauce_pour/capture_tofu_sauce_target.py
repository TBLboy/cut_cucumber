"""
Capture real tofu detection → compute sauce TCP target → save JSON.

Usage:
    ros2 run cuttofo_skill_sauce_pour capture_tofu_sauce_target --timeout 20
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from datetime import datetime
from typing import Any

import numpy as np
import rclpy
from rclpy.node import Node

from cuttofo_skill_common.geometry.dual_arm_transform import right_base_point_to_left
from cuttofo_skill_common.perception import (
    VisionGeometryTracker,
    VisionPromptClient,
)
from cuttofo_skill_common.perception.shared_tofu_geometry import (
    compute_top_surface_center_from_corners,
)
from cuttofo_skill_sauce_pour.sauce_pour_config import config_file_path, load_sauce_pour_params


def _parse_args(argv: list[str] | None) -> argparse.Namespace:
    defaults = load_sauce_pour_params()
    parser = argparse.ArgumentParser(
        description="Capture tofu top-surface center from vision → compute sauce TCP target → save JSON"
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=20.0,
        help="Vision detection timeout (seconds)",
    )
    parser.add_argument(
        "--output",
        type=str,
        default="tofu_sauce_target.json",
        help="Output JSON file path",
    )
    parser.add_argument(
        "--config-path",
        type=str,
        default="",
        help="Path to sauce_pour_params.yaml (auto-resolve if empty)",
    )
    parser.add_argument(
        "--calib-file",
        type=str,
        default="",
        help="Left-arm calibration file (optional, read from config if empty)",
    )
    parser.add_argument(
        "--text-prompt",
        type=str,
        default="tofu",
        help="SAM text prompt for vision detection",
    )
    parser.add_argument(
        "--class-filter",
        type=str,
        default="tofu",
        help="Vision class filter",
    )
    return parser.parse_args(argv)


class CaptureNode(Node):
    def __init__(self, args: argparse.Namespace):
        super().__init__("capture_tofu_sauce_target")
        self._args = args
        self._config = load_sauce_pour_params(
            args.config_path if args.config_path else None
        )

        # 1) Vision prompt client
        self._prompt_client = VisionPromptClient(
            self, wait_for_subscriber_sec=5.0
        )

        # 2) Vision geometry tracker
        self._tracker = VisionGeometryTracker(
            self,
            class_filter=args.class_filter,
            offset_a=0.03,  # 不影响上表面中心计算，仅用于 tcp_target
            vertical_offset=0.03,
            offset_x=0.0,
            buffer_size=30,
            jump_threshold=0.05,
            min_buffer_frames=5,
        )

        self.get_logger().info(
            f"CaptureNode initialized: timeout={args.timeout:.1f}s, "
            f"prompt={args.text_prompt!r}, output={args.output}"
        )

    def run(self) -> int:
        """Main capture workflow."""
        try:
            # Step 1: 发 SAM prompt 启动视觉检测
            self.get_logger().info(
                f"Publishing SAM prompt: {self._args.text_prompt!r} …"
            )
            if not self._prompt_client.publish_prompt(
                self._args.text_prompt, source="capture_tofu_sauce_target"
            ):
                self.get_logger().error("Failed to publish vision prompt")
                return 1

            # Wait for vision system to warm up
            settle_sec = 2.0
            self.get_logger().info(f"Waiting {settle_sec:.1f}s for vision to settle …")
            time.sleep(settle_sec)

            # Step 2: 等待视觉检测豆腐
            self.get_logger().info(
                f"Waiting for tofu detection (timeout={self._args.timeout:.1f}s) …"
            )
            state = self._tracker.wait_valid(self._args.timeout)
            if state is None or not state.is_valid:
                self.get_logger().error(
                    f"Vision detection timeout or invalid state after {self._args.timeout:.1f}s"
                )
                return 1

            # Step 3: 计算上表面中心（右臂 base 坐标系）
            corners_4 = np.array(
                [[p.x, p.y, p.z] for p in state.top_corners], dtype=float
            )
            if corners_4.shape[0] < 4:
                self.get_logger().error(
                    f"Insufficient top corners: {corners_4.shape[0]} < 4"
                )
                return 1

            tofu_center_right = compute_top_surface_center_from_corners(corners_4)
            self.get_logger().info(
                f"Tofu top-surface center (right base): "
                f"({tofu_center_right[0]:.4f}, {tofu_center_right[1]:.4f}, {tofu_center_right[2]:.4f})"
            )

            # Step 4: 转换到左臂 base 坐标系
            calib_file = (
                self._args.calib_file
                if self._args.calib_file
                else self._config.get("transform", {}).get("left_calibration_file", "")
            )
            if calib_file:
                self.get_logger().info(f"Using calibration file: {calib_file}")
            else:
                self.get_logger().info(
                    "No calibration file specified, using default transform (diag[1,-1,-1], t=[0,0,-0.20])"
                )

            tofu_center_left = right_base_point_to_left(
                tofu_center_right, calib_path=calib_file if calib_file else None
            )
            self.get_logger().info(
                f"Tofu top-surface center (left base): "
                f"({tofu_center_left[0]:.4f}, {tofu_center_left[1]:.4f}, {tofu_center_left[2]:.4f})"
            )

            # Step 5: 计算 TCP 目标点（加上 sauce_pour_params.yaml 中的 tcp_target_offset）
            cfg_b_b = self._config.get("phase_b_b", {})
            tcp_offset_cfg = cfg_b_b.get("tcp_target_offset", {})
            tcp_offset = np.array(
                [
                    float(tcp_offset_cfg.get("x", 0.0)),
                    float(tcp_offset_cfg.get("y", 0.0)),
                    float(tcp_offset_cfg.get("z", 0.0)),
                ],
                dtype=float,
            )
            tcp_target = tofu_center_left + tcp_offset
            self.get_logger().info(
                f"TCP target (left base + offset): "
                f"({tcp_target[0]:.4f}, {tcp_target[1]:.4f}, {tcp_target[2]:.4f})"
            )
            self.get_logger().info(
                f"TCP offset applied: ({tcp_offset[0]:.4f}, {tcp_offset[1]:.4f}, {tcp_offset[2]:.4f})"
            )

            # Step 6: 保存 JSON
            output_data: dict[str, Any] = {
                "tofu_center_right_base": tofu_center_right.tolist(),
                "tofu_center_left_base": tofu_center_left.tolist(),
                "tcp_target": tcp_target.tolist(),
                "tcp_target_offset": {
                    "x": float(tcp_offset[0]),
                    "y": float(tcp_offset[1]),
                    "z": float(tcp_offset[2]),
                },
                "timestamp": datetime.now().isoformat(),
                "config_file": self._args.config_path or config_file_path(),
                "calibration_file": calib_file if calib_file else "default",
                "class_filter": self._args.class_filter,
                "text_prompt": self._args.text_prompt,
            }

            output_path = os.path.abspath(self._args.output)
            with open(output_path, "w", encoding="utf-8") as fh:
                json.dump(output_data, fh, indent=2, ensure_ascii=False)
            self.get_logger().info(f"✓ Saved to: {output_path}")

            # Step 7: 输出模拟指令提示
            self.get_logger().info("\n" + "=" * 60)
            self.get_logger().info("To simulate tofu geometry for testing, run:")
            self.get_logger().info(
                f"  ros2 topic pub --once /cuttofu/perception/shared_tofu_geometry \\\n"
                f"    dexbot_interfaces_mid/msg/ObjectStateArray \\\n"
                f"    \"{{objects: [{{class_id: '{self._args.class_filter}', confidence: 1.0, "
                f"pose: {{position: {{x: {tofu_center_right[0]:.6f}, y: {tofu_center_right[1]:.6f}, "
                f"z: {tofu_center_right[2]:.6f}}}, orientation: {{w: 1.0}}}}}}]}}\""
            )
            self.get_logger().info("=" * 60 + "\n")

            return 0

        except Exception as exc:
            self.get_logger().error(f"Capture failed: {exc}")
            import traceback

            self.get_logger().error(traceback.format_exc())
            return 1

        finally:
            self._tracker.shutdown()


def main(argv: list[str] | None = None) -> int:
    args = _parse_args(argv)
    rclpy.init(args=None)
    node = CaptureNode(args)
    try:
        return node.run()
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    sys.exit(main())
