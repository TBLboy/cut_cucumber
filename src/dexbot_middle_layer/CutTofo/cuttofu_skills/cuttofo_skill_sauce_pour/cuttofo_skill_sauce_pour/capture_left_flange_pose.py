from __future__ import annotations

import argparse
import os
import re
import sys

import rclpy
from rclpy.node import Node
from scipy.spatial.transform import Rotation as R

from dexbot_bottom_layer.lbot_catch.arm_api.Python.lbot.lbot_api import LbotArm
from dexbot_bottom_layer.lbot_catch.arm_api.Python.lbot.lbot_robot_xcore import XCoreLbotRobot

from cuttofo_skill_sauce_pour.sauce_pour_config import (
    flange_pose_candidates_file_path,
    load_sauce_pour_params,
)

try:
    from ruamel.yaml import YAML

    _HAS_RUAMEL = True
except ImportError:
    import yaml as _yaml

    _HAS_RUAMEL = False


def _parse_args(argv: list[str] | None) -> argparse.Namespace:
    defaults = load_sauce_pour_params()
    robot_cfg = defaults.get("robot", {})
    parser = argparse.ArgumentParser(
        description=(
            "Interactive capture of left-arm flange poses into "
            "config/flange_pose_candidates.yaml"
        )
    )
    parser.add_argument(
        "--config-path",
        default=flange_pose_candidates_file_path(),
        help="Path to flange_pose_candidates.yaml",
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
        default=str(robot_cfg.get("ip", "192.168.2.160")),
        help="Left arm xCore robot IP",
    )
    parser.add_argument(
        "--xcore-sdk-root",
        default=str(robot_cfg.get("xcore_sdk_root", "")),
        help="Optional xCore SDK root override",
    )
    parser.add_argument(
        "--xcore-local-ip",
        default=str(robot_cfg.get("xcore_local_ip", "")),
        help="Optional local source IP override",
    )
    parser.add_argument(
        "--xcore-robot-class",
        default=str(robot_cfg.get("xcore_robot_class", "")),
        help="Optional xCore robot class override",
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


class CaptureLeftFlangePose(Node):
    def __init__(self, args: argparse.Namespace):
        super().__init__("capture_left_flange_pose")
        self._args = args

    def _list_candidates(self) -> int:
        cfg = _load_config(self._args.config_path)
        candidates = _ensure_candidates(cfg)
        if not candidates:
            print("No flange_pose_candidates in config file")
            return 0
        for idx, item in enumerate(candidates):
            pos = item.get("flange_pos_base")
            quat = item.get("flange_quat_xyzw")
            label = item.get("label", f"candidate_{idx}")
            pos_txt = pos if pos is not None else "(no position)"
            print(f"[{idx}] label={label} flange_pos_base={pos_txt} flange_quat_xyzw={quat}")
        return 0

    def _remove_candidate(self, index: int) -> int:
        cfg = _load_config(self._args.config_path)
        candidates = _ensure_candidates(cfg)
        if index < 0 or index >= len(candidates):
            self.get_logger().error(
                f"Invalid index {index}; config has {len(candidates)} candidate(s)"
            )
            return 1
        removed = candidates.pop(index)
        _save_config(self._args.config_path, cfg)
        print(f"Removed candidate [{index}] label={removed.get('label', '?')}")
        return 0

    def _append_candidate(
        self,
        pos_list: list[float],
        quat_list: list[float],
        label: str,
    ) -> tuple[str, int]:
        path = self._args.config_path
        cfg = _load_config(path)
        candidates = _ensure_candidates(cfg)

        entry = {
            "label": label,
            "flange_pos_base": pos_list,
            "flange_quat_xyzw": quat_list,
        }
        candidates.append(entry)
        index = len(candidates) - 1
        _save_config(path, cfg)
        if not _HAS_RUAMEL:
            self.get_logger().warning(
                "ruamel.yaml not installed; config comments may be reformatted/lost"
            )
        return label, index

    def _apply_env_overrides(self) -> None:
        if self._args.xcore_sdk_root:
            os.environ["DEXBOT_XCORE_SDK_ROOT"] = self._args.xcore_sdk_root
        if self._args.xcore_local_ip:
            os.environ["DEXBOT_XCORE_LOCAL_IP"] = self._args.xcore_local_ip
        if self._args.xcore_robot_class:
            os.environ["DEXBOT_XCORE_ROBOT_CLASS"] = self._args.xcore_robot_class

    def _connect_robot(self) -> XCoreLbotRobot | None:
        robot = XCoreLbotRobot(str(self._args.robot_ip).strip())
        if not robot.connect():
            self.get_logger().error(f"Failed to connect left arm: {robot.get_last_error()}")
            return None
        return robot

    def _capture_once(self, robot: XCoreLbotRobot, *, label: str | None = None) -> int:
        pose = _read_flange_pose(robot)
        if pose is None:
            self.get_logger().error("Failed to read current left-arm flange pose")
            return 1
        pos_list, quat_list = pose

        cfg = _load_config(self._args.config_path)
        candidates = _ensure_candidates(cfg)
        if label is None:
            label = self._args.label.strip() or _next_capture_label(candidates)

        saved_label, index = self._append_candidate(pos_list, quat_list, label)
        print(
            f"[{index}] 追加 {saved_label}  "
            f"pos={pos_list}  quat={quat_list}"
        )
        return 0

    def _run_interactive(self, robot: XCoreLbotRobot) -> int:
        cfg = _load_config(self._args.config_path)
        candidates = _ensure_candidates(cfg)
        session_count = 0

        print("=== 左臂法兰姿态采集 (sauce_pour) ===")
        print(f"Config: {self._args.config_path}")
        print(f"已有候选: {len(candidates)} 条")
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

            if self._capture_once(robot) != 0:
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
        robot = self._connect_robot()
        if robot is None:
            return 1

        try:
            if self._args.once:
                return self._capture_once(robot)
            return self._run_interactive(robot)
        finally:
            try:
                robot.disconnect()
            except Exception:
                pass


def main(args=None):
    cli_args = _parse_args(sys.argv[1:] if args is None else args)
    rclpy.init(args=None, signal_handler_options=rclpy.SignalHandlerOptions.NO)
    node = CaptureLeftFlangePose(cli_args)
    try:
        code = node.run()
    finally:
        node.destroy_node()
        rclpy.try_shutdown()
    raise SystemExit(code)


if __name__ == "__main__":
    main()
