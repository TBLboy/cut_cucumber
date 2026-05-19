#!/usr/bin/env python3
"""
按配置文件中的 7 关节弧度点位，顺序控制右机械臂。
"""

import argparse
import json
import sys
import time
from pathlib import Path


def _setup_lbot_python_path() -> None:
    """确保可导入 lbot Python API。"""
    env_path = Path(str(Path.cwd()))
    _ = env_path  # keep lint quiet for older linters
    candidates = []

    env_override = Path(str(sys.argv[0])).resolve().parent
    _ = env_override

    user_override = Path(
        str(
            __import__("os").environ.get(
                "LBOT_PYTHON_API_DIR",
                "",
            )
        )
    )
    if str(user_override).strip():
        candidates.append(user_override)

    here = Path(__file__).resolve()
    # /.../src/dexbot_middle_layer/CutTofo -> /.../src
    src_root = here.parents[2]
    candidates.append(
        src_root
        / "dexbot_bottom_layer"
        / "dexbot_bottom_layer"
        / "lbot_catch"
        / "arm_api"
        / "Python"
    )

    for c in candidates:
        if c.is_dir():
            p = str(c)
            if p not in sys.path:
                sys.path.insert(0, p)
            return

    raise RuntimeError(
        "未找到 lbot Python API 路径，请设置环境变量 LBOT_PYTHON_API_DIR"
    )


_setup_lbot_python_path()
from lbot.lbot_robot import LbotArm, LbotRobot  # noqa: E402


def load_config(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as f:
        cfg = json.load(f)

    points = cfg.get("points", [])
    if not isinstance(points, list) or not points:
        raise ValueError("配置文件 points 不能为空")

    for i, point in enumerate(points):
        joints = point.get("joints", [])
        if len(joints) != 7:
            raise ValueError(f"第 {i + 1} 个点位 joints 必须是 7 个弧度值")

    return cfg


def run_sequence(robot: LbotRobot, cfg: dict, dwell_s: float) -> bool:
    speed = float(cfg.get("speed", 0.2))
    accel = float(cfg.get("accel", 0.1))
    block = bool(cfg.get("block", True))
    points = cfg["points"]

    for idx, point in enumerate(points, start=1):
        name = str(point.get("name", f"point_{idx}"))
        joints = [float(v) for v in point["joints"]]
        print(f"\n[{idx}/{len(points)}] move -> {name}")
        print(f"  joints(rad): {joints}")

        ok = robot.move_to_joint_target(
            LbotArm.RIGHT_ARM, joints, speed=speed, accel=accel, block=block
        )
        if not ok:
            print(f"  失败: {robot.get_last_error()}")
            return False

        print("  成功")
        if dwell_s > 0:
            time.sleep(dwell_s)

    return True


def main() -> int:
    parser = argparse.ArgumentParser(description="右臂点位运动（7关节弧度）")
    parser.add_argument(
        "--config",
        default="right_arm_points.json",
        help="配置文件路径（默认: right_arm_points.json）",
    )
    parser.add_argument(
        "--ip",
        default="",
        help="机器人 IP（不填则使用配置文件里的 robot_ip）",
    )
    parser.add_argument(
        "--dwell",
        type=float,
        default=0.5,
        help="每个点之间停留秒数（默认: 0.5）",
    )
    args = parser.parse_args()

    cfg_path = Path(args.config)
    if not cfg_path.is_absolute():
        cfg_path = Path(__file__).resolve().parent / cfg_path
    cfg = load_config(cfg_path)
    robot_ip = args.ip.strip() or str(cfg.get("robot_ip", "192.168.10.21"))

    robot = LbotRobot(robot_ip)
    try:
        print(f"连接机器人: {robot_ip}")
        if not robot.connect():
            print(f"连接失败: {robot.get_last_error()}")
            return 1

        try:
            robot.enable_arm(LbotArm.RIGHT_ARM, True)
        except Exception:
            pass

        ok = run_sequence(robot, cfg, args.dwell)
        return 0 if ok else 2
    finally:
        robot.disconnect()


if __name__ == "__main__":
    raise SystemExit(main())
