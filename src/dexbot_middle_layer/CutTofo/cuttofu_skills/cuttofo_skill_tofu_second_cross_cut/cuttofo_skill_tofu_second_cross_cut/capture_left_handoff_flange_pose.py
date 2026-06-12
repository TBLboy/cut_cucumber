from __future__ import annotations

import argparse
import os
import re
import sys
import threading

import numpy as np
import rclpy
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node
from scipy.spatial.transform import Rotation as R

from dexbot_bottom_layer.lbot_catch.arm_api.Python.lbot.lbot_api import LbotArm
from dexbot_bottom_layer.lbot_catch.arm_api.Python.lbot.lbot_robot_xcore import XCoreLbotRobot

from cuttofo_skill_common.config.loader import get_arm_config
from cuttofo_skill_common.arm.xcore_arm_adapter import XcoreArmAdapter
from cuttofo_skill_tofu_second_cross_cut.left_handoff_pose import (
    compute_left_handoff_tcp_target,
    derive_right_flange_target_offset_absolute,
)
from cuttofo_skill_tofu_second_cross_cut.tofu_second_cross_cut_config import (
    left_flange_pose_candidates_file_path,
    workflow_defaults,
)

try:
    from ruamel.yaml import YAML

    _HAS_RUAMEL = True
except ImportError:
    import yaml as _yaml

    _HAS_RUAMEL = False


def _parse_args(argv: list[str] | None) -> argparse.Namespace:
    left_handoff = workflow_defaults().get("left_handoff", {})
    parser = argparse.ArgumentParser(
        description=(
            "Interactive capture of left-arm handoff flange poses and "
            "right-flange offset samples into config/left_flange_pose_candidates.yaml"
        )
    )
    parser.add_argument(
        "--config-path",
        default=left_flange_pose_candidates_file_path(),
        help="Path to left_flange_pose_candidates.yaml",
    )
    parser.add_argument(
        "--once",
        action="store_true",
        help="Capture one pose and exit (non-interactive)",
    )
    parser.add_argument(
        "--label",
        default="",
        help="Label for --once mode only (default: auto capture_N)",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="List existing flange_pose_candidates and exit",
    )
    parser.add_argument(
        "--remove",
        type=int,
        default=-1,
        help="Remove candidate at index (0-based) and exit",
    )
    parser.add_argument(
        "--robot-ip",
        default=str(left_handoff.get("robot_ip", "192.168.2.160")),
        help="Left arm xCore robot IP for raw flange pose capture",
    )
    parser.add_argument(
        "--xcore-sdk-root",
        default=str(left_handoff.get("xcore_sdk_root", "")),
        help="Optional xCore SDK root override",
    )
    parser.add_argument(
        "--xcore-local-ip",
        default=str(left_handoff.get("xcore_local_ip", "")),
        help="Optional local source IP override",
    )
    parser.add_argument(
        "--xcore-robot-class",
        default=str(left_handoff.get("xcore_robot_class", "")),
        help="Optional xCore robot class override",
    )
    parser.add_argument(
        "--service-timeout-s",
        type=float,
        default=10.0,
        help="ROS service timeout for reading current TCP states",
    )
    return parser.parse_args(argv)


def _load_config(path: str) -> dict:
    if _HAS_RUAMEL:
        yaml = YAML(typ="rt")
        yaml.allow_unicode = True
        yaml.sort_base_mapping_type_on_output = False
        with open(path, "r", encoding="utf-8") as f:
            return yaml.load(f) or {}
    with open(path, "r", encoding="utf-8") as f:
        return _yaml.safe_load(f) or {}


def _save_config(path: str, cfg: dict) -> None:
    if _HAS_RUAMEL:
        yaml = YAML(typ="rt")
        yaml.allow_unicode = True
        yaml.sort_base_mapping_type_on_output = False
        with open(path, "w", encoding="utf-8") as f:
            yaml.dump(cfg, f)
        return
    with open(path, "w", encoding="utf-8") as f:
        _yaml.safe_dump(cfg, f, allow_unicode=True, sort_keys=False)


def _ensure_candidates(cfg: dict) -> list:
    candidates = cfg.get("flange_pose_candidates")
    if not isinstance(candidates, list):
        candidates = []
        cfg["flange_pose_candidates"] = candidates
    return candidates


def _ensure_offset_samples(cfg: dict) -> list:
    samples = cfg.get("right_flange_target_offset_samples")
    if not isinstance(samples, list):
        samples = []
        cfg["right_flange_target_offset_samples"] = samples
    return samples


def _round_vec3(values) -> list[float]:
    arr = np.asarray(values, dtype=float).reshape(3)
    return [round(float(arr[0]), 6), round(float(arr[1]), 6), round(float(arr[2]), 6)]


def _round_quat(values) -> list[float]:
    arr = np.asarray(values, dtype=float).reshape(4)
    return [round(float(arr[0]), 10), round(float(arr[1]), 10), round(float(arr[2]), 10), round(float(arr[3]), 10)]


def _next_capture_label(candidates: list) -> str:
    max_n = -1
    for item in candidates:
        label = str(item.get("label", ""))
        match = re.match(r"^capture_(\d+)$", label)
        if match:
            max_n = max(max_n, int(match.group(1)))
    return f"capture_{max_n + 1}"


def _read_flange_pose(robot: XCoreLbotRobot) -> tuple[list[float], list[float]] | None:
    pose = robot.get_cartesian_pose(LbotArm.LEFT_ARM)
    if pose is None:
        return None
    pos, euler = pose
    quat = R.from_euler("xyz", [float(euler.x), float(euler.y), float(euler.z)]).as_quat()
    pos_list = [round(float(pos.x), 6), round(float(pos.y), 6), round(float(pos.z), 6)]
    quat_list = [round(float(v), 10) for v in quat]
    return pos_list, quat_list


class CaptureLeftHandoffFlangePose(Node):
    def __init__(self, args: argparse.Namespace):
        super().__init__("capture_left_handoff_flange_pose")
        self._args = args
        self._left_handoff_cfg = dict(workflow_defaults().get("left_handoff", {}))
        right_arm_cfg = get_arm_config("right")
        left_arm_cfg = get_arm_config("left")
        self._right_arm = XcoreArmAdapter(
            self,
            namespace=right_arm_cfg["namespace"],
            arm_side=right_arm_cfg["side"],
        )
        self._left_arm = XcoreArmAdapter(
            self,
            namespace=left_arm_cfg["namespace"],
            arm_side=left_arm_cfg["side"],
        )
        handoff_tcp_offset = np.asarray(
            self._left_handoff_cfg.get("tcp_offset", left_arm_cfg.get("tcp_offset", [0.0, 0.0, 0.0])),
            dtype=float,
        ).reshape(3)
        self._left_arm._tcp_offset = handoff_tcp_offset
        self.get_logger().info(
            "left TCP read uses left_handoff.tcp_offset=(%.5f, %.5f, %.5f)"
            % (float(handoff_tcp_offset[0]), float(handoff_tcp_offset[1]), float(handoff_tcp_offset[2]))
        )

    def _list_candidates(self) -> int:
        cfg = _load_config(self._args.config_path)
        candidates = _ensure_candidates(cfg)
        samples = _ensure_offset_samples(cfg)
        mean_offset = cfg.get("derived_right_flange_target_offset_mean", [0.0, 0.0, 0.0])
        if not candidates:
            print("No flange_pose_candidates in config file")
        else:
            for idx, item in enumerate(candidates):
                pos = item.get("flange_pos_base")
                quat = item.get("flange_quat_xyzw")
                left_target = item.get("left_target_tcp_base")
                left_actual = item.get("left_actual_tcp_base")
                offset = item.get("derived_right_flange_target_offset")
                label = item.get("label", f"candidate_{idx}")
                pos_txt = pos if pos is not None else "(no position)"
                offset_txt = offset if offset is not None else "(MISSING — runtime will skip)"
                print(
                    f"[{idx}] label={label}\n"
                    f"      runtime_offset={offset_txt}\n"
                    f"      flange_pos_base={pos_txt} flange_quat_xyzw={quat}\n"
                    f"      left_target_tcp_base={left_target} left_actual_tcp_base={left_actual}"
                )
        print(
            f"candidate count={len(candidates)}  "
            f"offset sample count={len(samples)}  "
            f"mean(reference only)={mean_offset}"
        )
        return 0

    def _remove_candidate(self, index: int) -> int:
        cfg = _load_config(self._args.config_path)
        candidates = _ensure_candidates(cfg)
        samples = _ensure_offset_samples(cfg)
        if index < 0 or index >= len(candidates):
            self.get_logger().error(
                f"Invalid index {index}; config has {len(candidates)} candidate(s)"
            )
            return 1
        removed = candidates.pop(index)
        if index < len(samples):
            samples.pop(index)
        self._recompute_offset_mean(cfg)
        _save_config(self._args.config_path, cfg)
        print(f"Removed candidate [{index}] label={removed.get('label', '?')}")
        return 0

    def _recompute_offset_mean(self, cfg: dict) -> list[float]:
        samples = _ensure_offset_samples(cfg)
        vecs = []
        for item in samples:
            if not isinstance(item, dict):
                continue
            raw = item.get("derived_right_flange_target_offset")
            if raw is None or len(raw) < 3:
                continue
            vecs.append(np.asarray(raw, dtype=float).reshape(3))
        if vecs:
            mean = np.mean(np.stack(vecs, axis=0), axis=0)
            mean_list = _round_vec3(mean)
        else:
            mean_list = [0.0, 0.0, 0.0]
        cfg["derived_right_flange_target_offset_mean"] = mean_list
        return mean_list

    def _append_capture_record(
        self,
        *,
        label: str,
        flange_pos_base: list[float],
        flange_quat_xyzw: list[float],
        left_target_tcp_base: list[float],
        left_actual_tcp_base: list[float],
        right_tcp_in_right_base: list[float],
        right_flange_quat_xyzw: list[float],
        derived_right_flange_target_offset: list[float],
    ) -> tuple[int, list[float]]:
        if len(derived_right_flange_target_offset) < 3:
            raise ValueError("derived_right_flange_target_offset must have 3 elements")
        cfg = _load_config(self._args.config_path)
        candidates = _ensure_candidates(cfg)
        samples = _ensure_offset_samples(cfg)

        candidate_entry = {
            "label": label,
            "flange_pos_base": flange_pos_base,
            "flange_quat_xyzw": flange_quat_xyzw,
            "left_target_tcp_base": left_target_tcp_base,
            "left_actual_tcp_base": left_actual_tcp_base,
            "right_tcp_in_right_base": right_tcp_in_right_base,
            "right_flange_quat_xyzw": right_flange_quat_xyzw,
            "derived_right_flange_target_offset": derived_right_flange_target_offset,
        }
        candidates.append(candidate_entry)
        samples.append(
            {
                "label": label,
                "derived_right_flange_target_offset": derived_right_flange_target_offset,
                "right_tcp_in_right_base": right_tcp_in_right_base,
                "right_flange_quat_xyzw": right_flange_quat_xyzw,
                "left_target_tcp_base": left_target_tcp_base,
                "left_actual_tcp_base": left_actual_tcp_base,
            }
        )
        mean_offset = self._recompute_offset_mean(cfg)
        _save_config(self._args.config_path, cfg)
        if not _HAS_RUAMEL:
            self.get_logger().warning(
                "ruamel.yaml not installed; config comments may be reformatted/lost"
            )
        return len(candidates) - 1, mean_offset

    def _apply_env_overrides(self) -> None:
        if self._args.xcore_sdk_root:
            os.environ["DEXBOT_XCORE_SDK_ROOT"] = self._args.xcore_sdk_root
        if self._args.xcore_local_ip:
            os.environ["DEXBOT_XCORE_LOCAL_IP"] = self._args.xcore_local_ip
        if self._args.xcore_robot_class:
            os.environ["DEXBOT_XCORE_ROBOT_CLASS"] = self._args.xcore_robot_class

    def _connect_flange_robot(self) -> XCoreLbotRobot | None:
        robot = XCoreLbotRobot(str(self._args.robot_ip).strip())
        if not robot.connect():
            self.get_logger().error(f"Failed to connect left arm: {robot.get_last_error()}")
            return None
        return robot

    def _connect_arm_adapters(self) -> bool:
        timeout = float(self._args.service_timeout_s)
        if not self._right_arm.connect(timeout=timeout):
            self.get_logger().error("Failed to connect right arm xCore services")
            return False
        if not self._left_arm.connect(timeout=timeout):
            self.get_logger().error("Failed to connect left arm xCore services")
            return False
        return True

    def _capture_once(self, flange_robot: XCoreLbotRobot, *, label: str | None = None) -> int:
        flange_pose = _read_flange_pose(flange_robot)
        if flange_pose is None:
            self.get_logger().error("Failed to read current left-arm flange pose")
            return 1
        flange_pos_base, flange_quat_xyzw = flange_pose

        right_tcp_pos, _right_tcp_quat = self._right_arm.get_tcp_pose()
        if right_tcp_pos is None:
            self.get_logger().error("Failed to read current right TCP pose")
            return 1
        right_flange_pos, right_flange_eul = self._right_arm.get_flange_pose()
        if right_flange_pos is None or right_flange_eul is None:
            self.get_logger().error("Failed to read current right flange pose")
            return 1
        left_tcp_pos, _left_tcp_quat = self._left_arm.get_tcp_pose()
        if left_tcp_pos is None:
            self.get_logger().error("Failed to read current left TCP pose")
            return 1

        cfg = _load_config(self._args.config_path)
        candidates = _ensure_candidates(cfg)
        if label is None:
            label = self._args.label.strip() or _next_capture_label(candidates)

        right_flange_rot = R.from_euler("xyz", np.asarray(right_flange_eul, dtype=float)).as_matrix()
        right_flange_quat_xyzw = _round_quat(R.from_matrix(right_flange_rot).as_quat())
        cfg_zero_offset = dict(self._left_handoff_cfg)
        _, left_nominal_tcp = compute_left_handoff_tcp_target(
            np.asarray(right_tcp_pos, dtype=float),
            right_flange_rot,
            cfg_zero_offset,
            right_flange_offset=[0.0, 0.0, 0.0],
        )
        derived_offset = derive_right_flange_target_offset_absolute(
            right_flange_rot,
            np.asarray(right_tcp_pos, dtype=float),
            np.asarray(left_tcp_pos, dtype=float),
            self._left_handoff_cfg,
        )

        left_target_tcp_base = _round_vec3(left_nominal_tcp)
        left_actual_tcp_base = _round_vec3(left_tcp_pos)
        right_tcp_in_right_base = _round_vec3(right_tcp_pos)
        derived_right_flange_target_offset = _round_vec3(derived_offset)

        index, mean_offset = self._append_capture_record(
            label=label,
            flange_pos_base=flange_pos_base,
            flange_quat_xyzw=flange_quat_xyzw,
            left_target_tcp_base=left_target_tcp_base,
            left_actual_tcp_base=left_actual_tcp_base,
            right_tcp_in_right_base=right_tcp_in_right_base,
            right_flange_quat_xyzw=right_flange_quat_xyzw,
            derived_right_flange_target_offset=derived_right_flange_target_offset,
        )
        print(
            f"[{index}] 追加 {label}  flange_pos={flange_pos_base}  flange_quat={flange_quat_xyzw}"
        )
        print(
            f"    left_target_tcp_base={left_target_tcp_base} left_actual_tcp_base={left_actual_tcp_base}"
        )
        print(
            f"    right_tcp_in_right_base={right_tcp_in_right_base} right_flange_quat_xyzw={right_flange_quat_xyzw}"
        )
        print(
            f"    derived_right_flange_target_offset={derived_right_flange_target_offset} "
            f"(runtime uses this per-candidate offset; session mean={mean_offset} reference only)"
        )
        return 0

    def _run_interactive(self, flange_robot: XCoreLbotRobot) -> int:
        cfg = _load_config(self._args.config_path)
        candidates = _ensure_candidates(cfg)
        samples = _ensure_offset_samples(cfg)
        mean_offset = cfg.get("derived_right_flange_target_offset_mean", [0.0, 0.0, 0.0])
        session_count = 0

        print("=== 左臂交接法兰候选姿态与 offset 采集 (second_cross_cut) ===")
        print(f"Config: {self._args.config_path}")
        print(f"已有候选: {len(candidates)} 条（每条含独立 runtime offset）")
        print(f"已有 offset 样本: {len(samples)} 条  会话均值(仅参考): {mean_offset}")
        print("操作: [Enter] 采集并追加  |  [q] 退出")
        print()

        while True:
            try:
                line = input("> ").strip().lower()
            except (EOFError, KeyboardInterrupt):
                print()
                break

            if line in ("q", "quit", "exit"):
                break
            if line not in ("", "c", "capture"):
                print("未知命令，按 Enter 采集，按 q 退出")
                continue

            if self._capture_once(flange_robot) != 0:
                return 1
            session_count += 1

        print(f"已采集 {session_count} 条，退出。")
        return 0

    def run(self) -> int:
        if self._args.list:
            return self._list_candidates()
        if self._args.remove >= 0:
            return self._remove_candidate(self._args.remove)

        self._apply_env_overrides()
        if not self._connect_arm_adapters():
            return 1
        flange_robot = self._connect_flange_robot()
        if flange_robot is None:
            return 1

        try:
            if self._args.once:
                return self._capture_once(flange_robot)
            return self._run_interactive(flange_robot)
        finally:
            try:
                flange_robot.disconnect()
            except Exception:
                pass


def main(args=None):
    cli_args = _parse_args(sys.argv[1:] if args is None else args)
    rclpy.init(args=None, signal_handler_options=rclpy.SignalHandlerOptions.NO)
    node = CaptureLeftHandoffFlangePose(cli_args)
    executor = MultiThreadedExecutor()
    executor.add_node(node)
    spin_thread = threading.Thread(target=executor.spin, daemon=True)
    spin_thread.start()
    try:
        code = node.run()
    finally:
        executor.remove_node(node)
        executor.shutdown()
        node.destroy_node()
        rclpy.try_shutdown()
        spin_thread.join(timeout=1.0)
    raise SystemExit(code)


if __name__ == "__main__":
    main()
