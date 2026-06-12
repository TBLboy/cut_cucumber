from __future__ import annotations

import argparse
import threading
import time

import numpy as np
import rclpy
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node
from scipy.spatial.transform import Rotation as R

from cuttofo_skill_common.arm.xcore_arm_adapter import XcoreArmAdapter
from cuttofo_skill_common.arm.xcore_direct_executor import XcoreDirectExecutor
from cuttofo_skill_common.config.loader import get_arm_config
from cuttofo_skill_common.trajectory.cut_trajectory import matrix16_to_pose, pose6_to_matrix16
from cuttofo_skill_tofu_second_cross_cut.left_handoff_pose import (
    left_handoff_ros_move_pose_from_selection,
    select_left_handoff_target,
)
from cuttofo_skill_tofu_second_cross_cut.tofu_second_cross_cut_config import workflow_defaults


def _parse_args(argv: list[str] | None) -> argparse.Namespace:
    defaults = workflow_defaults().get("left_handoff", {})
    parser = argparse.ArgumentParser(
        description="Standalone right-to-left handoff debug entrypoint for tofu second cross cut"
    )
    parser.add_argument("--move-speed", type=float, default=float(defaults.get("move_speed", 0.12)))
    parser.add_argument("--timeout-s", type=float, default=float(defaults.get("timeout_s", 120.0)))
    parser.add_argument("--label", default=str(defaults.get("label", "left_handoff_debug")))
    parser.add_argument("--dry-run", action="store_true", default=False)
    parser.add_argument("--rt-settle-delay-s", type=float, default=1.0)
    parser.add_argument("--service-timeout-s", type=float, default=10.0)
    return parser.parse_args(argv)


def _build_left_handoff_executor(node: Node, left_handoff_cfg: dict) -> XcoreDirectExecutor:
    robot_ip = str(left_handoff_cfg.get("robot_ip", "192.168.2.160")).strip()
    if not robot_ip:
        raise ValueError("left_handoff.robot_ip is empty")
    move_speed = max(0.02, float(left_handoff_cfg.get("move_speed", 0.12)))
    tcp_offset = list(left_handoff_cfg.get("tcp_offset", [0.0, 0.0, 0.0]))
    return XcoreDirectExecutor(
        robot_ip=robot_ip,
        arm_type="left",
        xcore_sdk_root=str(left_handoff_cfg.get("xcore_sdk_root", "")).strip(),
        xcore_local_ip=str(left_handoff_cfg.get("xcore_local_ip", "")).strip(),
        xcore_robot_class=str(left_handoff_cfg.get("xcore_robot_class", "")).strip(),
        linkerbot_sdk_src=str(left_handoff_cfg.get("linkerbot_sdk_src", "")).strip(),
        tool_frame_name="cut_tofo_tcp",
        tool_offset_x=float(tcp_offset[0]),
        tool_offset_y=float(tcp_offset[1]),
        tool_offset_z=float(tcp_offset[2]),
        tool_offset_roll=0.0,
        tool_offset_pitch=0.0,
        tool_offset_yaw=0.0,
        use_tool0_only=False,
        vel_scale=move_speed,
        accel_scale=move_speed,
        ik_pos_tol_m=float(left_handoff_cfg.get("ik_pos_tol_m", 0.012)),
        logger=node.get_logger(),
    )


class DebugLeftHandoffNode(Node):
    def __init__(self, args: argparse.Namespace):
        super().__init__("debug_left_handoff")
        self._args = args

    def run(self) -> int:
        left_handoff_cfg = dict(workflow_defaults().get("left_handoff", {}))
        if not bool(left_handoff_cfg.get("enabled", False)):
            self.get_logger().error("left_handoff.enabled is false")
            return 1

        right_arm_cfg = get_arm_config("right")
        left_arm_cfg = get_arm_config("left")
        right_arm = XcoreArmAdapter(self, namespace=right_arm_cfg["namespace"], arm_side=right_arm_cfg["side"])
        left_arm = XcoreArmAdapter(self, namespace=left_arm_cfg["namespace"], arm_side=left_arm_cfg["side"])
        try:
            left_handoff_executor = _build_left_handoff_executor(self, left_handoff_cfg)
        except ValueError as exc:
            self.get_logger().error(str(exc))
            return 1

        if not right_arm.connect(timeout=float(self._args.service_timeout_s)):
            self.get_logger().error("Failed to connect right arm xCore services")
            return 1
        if not left_arm.connect(timeout=float(self._args.service_timeout_s)):
            self.get_logger().error("Failed to connect left arm xCore services")
            return 1
        if not left_handoff_executor.connect():
            self.get_logger().error("Failed to connect left handoff IK executor")
            return 1

        try:
            if not self._args.dry_run and not left_arm.enable_arm(True):
                self.get_logger().error("Failed to enable left arm")
                return 1
            if self._args.rt_settle_delay_s > 0:
                time.sleep(float(self._args.rt_settle_delay_s))

            right_tcp_pos, _right_tcp_quat = right_arm.get_tcp_pose()
            if right_tcp_pos is None:
                self.get_logger().error("Failed to read current right TCP pose")
                return 1
            right_flange_pos, right_flange_eul = right_arm.get_flange_pose()
            if right_flange_pos is None or right_flange_eul is None:
                self.get_logger().error("Failed to read current right flange pose")
                return 1

            right_flange_rot = R.from_euler("xyz", np.asarray(right_flange_eul, dtype=float)).as_matrix()
            try:
                handoff_point_right, selection = select_left_handoff_target(
                    left_handoff_executor,
                    np.asarray(right_tcp_pos, dtype=float),
                    right_flange_rot,
                    left_handoff_cfg,
                    label_prefix=str(self._args.label),
                )
            except (FileNotFoundError, ValueError) as exc:
                self.get_logger().error(str(exc))
                return 1

            try:
                target_pose6 = left_handoff_ros_move_pose_from_selection(
                    selection,
                    left_handoff_cfg,
                )
            except ValueError as exc:
                self.get_logger().error(str(exc))
                return 1
            left_target_pose = matrix16_to_pose(pose6_to_matrix16(target_pose6))

            cand_offset = selection.candidate.derived_right_flange_target_offset
            right_flange_offset = np.asarray(
                cand_offset if cand_offset is not None else [0.0, 0.0, 0.0],
                dtype=float,
            )
            left_tcp_offset = np.asarray(left_handoff_cfg.get("tcp_offset", [0.0, 0.0, 0.0]), dtype=float)
            self.get_logger().info(
                "left_handoff test candidate=%s right_tcp=(%.4f, %.4f, %.4f) right_flange_offset=(%.4f, %.4f, %.4f) handoff_right=(%.4f, %.4f, %.4f) left_tcp=(%.4f, %.4f, %.4f) left_flange=(%.4f, %.4f, %.4f) left_tcp_offset=(%.4f, %.4f, %.4f) flange_quat=(%.6f, %.6f, %.6f, %.6f) diag=%s"
                % (
                    selection.candidate.label,
                    float(right_tcp_pos[0]),
                    float(right_tcp_pos[1]),
                    float(right_tcp_pos[2]),
                    float(right_flange_offset[0]),
                    float(right_flange_offset[1]),
                    float(right_flange_offset[2]),
                    float(handoff_point_right[0]),
                    float(handoff_point_right[1]),
                    float(handoff_point_right[2]),
                    float(selection.tcp_target[0]),
                    float(selection.tcp_target[1]),
                    float(selection.tcp_target[2]),
                    float(selection.flange_target[0]),
                    float(selection.flange_target[1]),
                    float(selection.flange_target[2]),
                    float(left_tcp_offset[0]),
                    float(left_tcp_offset[1]),
                    float(left_tcp_offset[2]),
                    float(selection.flange_quat_xyzw[0]),
                    float(selection.flange_quat_xyzw[1]),
                    float(selection.flange_quat_xyzw[2]),
                    float(selection.flange_quat_xyzw[3]),
                    selection.diag,
                )
            )

            if self._args.dry_run:
                self.get_logger().info("Dry run enabled; skipping left arm motion execution")
                return 0

            ok = left_arm.move_cartesian(
                left_target_pose,
                speed=float(self._args.move_speed),
                use_orientation=True,
                label=str(self._args.label),
                timeout_s=float(self._args.timeout_s),
                target_is_flange=True,
            )
            if not ok:
                self.get_logger().error("Left handoff move_cartesian failed")
                return 1

            if self._args.rt_settle_delay_s > 0:
                time.sleep(float(self._args.rt_settle_delay_s))
            left_tcp_after, _ = left_arm.get_tcp_pose()
            if left_tcp_after is not None:
                err_mm = float(np.linalg.norm(left_tcp_after - selection.tcp_target)) * 1000.0
                self.get_logger().info(
                    "Left handoff arrival left_tcp=(%.4f, %.4f, %.4f) target=(%.4f, %.4f, %.4f) err=%.1fmm"
                    % (
                        float(left_tcp_after[0]),
                        float(left_tcp_after[1]),
                        float(left_tcp_after[2]),
                        float(selection.tcp_target[0]),
                        float(selection.tcp_target[1]),
                        float(selection.tcp_target[2]),
                        err_mm,
                    )
                )

            self.get_logger().info("Left handoff move complete")
            return 0
        finally:
            left_handoff_executor.disconnect()


def main(args=None):
    cli_args = _parse_args(args)
    rclpy.init(args=args)
    node = DebugLeftHandoffNode(cli_args)
    executor = MultiThreadedExecutor()
    executor.add_node(node)
    spin_thread = threading.Thread(target=executor.spin, daemon=True)
    spin_thread.start()
    try:
        exit_code = node.run()
    finally:
        executor.shutdown()
        spin_thread.join(timeout=2.0)
        executor.remove_node(node)
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
    raise SystemExit(exit_code)
