#!/usr/bin/env python3
"""
Capture flange motion by dragging the robot arm.

Usage:
    python3 capture_flange_motion.py [--name MOTION_NAME] [--hz HZ] [--output OUTPUT_DIR]

Workflow:
    1. Press Enter to enable drag mode (buffers 1s before recording)
    2. Drag the arm to perform the motion
    3. Press 'q' to stop recording and disable drag
    4. Raw flange poses saved as YAML
"""

import argparse
import os
import sys
import threading
import time
import math
import json
from pathlib import Path

import yaml
import numpy as np

# Add parent project to path for sdk_support import
_SCRIPT_DIR = Path(__file__).resolve().parent
_CUTTOFO_ROOT = _SCRIPT_DIR.parent.parent
sys.path.insert(0, str(_CUTTOFO_ROOT))

# The sdk_support module lives in the high_layer slice_cucumber package
_HIGH_LAYER_ROOT = Path(
    "/home/tbl/Project/cucumber/dexbot_ros2_ws/src/dexbot_high_layer"
)
sys.path.insert(0, str(_HIGH_LAYER_ROOT))

from dexbot_high_layer.slice_cucumber.sdk_support import (
    connect_robot,
    DEFAULT_ROBOT_IP,
    DEFAULT_LOCAL_IP,
    xCoreSDK_python,
)


def open_drag(robot, ec: dict) -> bool:
    """Enable drag mode. Returns True on success."""
    robot.setMotionControlMode(xCoreSDK_python.MotionControlMode.NrtCommandMode, ec)
    robot.setOperateMode(xCoreSDK_python.OperateMode.manual, ec)
    robot.setPowerState(False, ec)
    rc = robot.moveReset(ec)
    print(f"  moveReset rc={rc}")
    time.sleep(0.5)

    candidates = [
        (xCoreSDK_python.DragParameterSpace.cartesianSpace, xCoreSDK_python.DragParameterType.freely, True),
        (xCoreSDK_python.DragParameterSpace.cartesianSpace, xCoreSDK_python.DragParameterType.freely, False),
        (xCoreSDK_python.DragParameterSpace.jointSpace, xCoreSDK_python.DragParameterType.freely, True),
        (xCoreSDK_python.DragParameterSpace.jointSpace, xCoreSDK_python.DragParameterType.freely, False),
    ]
    for space, drag_type, enable_btn in candidates:
        tmp_ec = {}
        robot.enableDrag(space, drag_type, tmp_ec, enable_btn)
        print(f"  enableDrag(space={space}, type={drag_type}, btn={enable_btn}) -> ec={tmp_ec.get('ec', -1)}")
        if tmp_ec.get("ec", -1) == 0:
            ec.clear()
            ec.update(tmp_ec)
            return True
    return False


def close_drag(robot, ec) -> None:
    robot.disableDrag(ec)


def sample_loop(
    robot,
    ec,
    CoordinateType,
    hz: float,
    stop_event: threading.Event,
    out: list,
    lock: threading.Lock,
    lost_count: list,
):
    """High-frequency flange pose sampling thread."""
    interval = 1.0 / hz
    while not stop_event.is_set():
        t_start = time.perf_counter()
        try:
            pose6 = robot.posture(CoordinateType.flangeInBase, ec)
            ts = time.time()
            with lock:
                out.append({"ts": ts, "pose6": list(pose6)})
        except Exception as e:
            lost_count[0] += 1
        elapsed = time.perf_counter() - t_start
        if elapsed < interval:
            time.sleep(interval - elapsed)


def save_yaml(filepath: Path, data: dict) -> None:
    filepath.parent.mkdir(parents=True, exist_ok=True)
    with open(filepath, "w") as f:
        yaml.dump(data, f, default_flow_style=False, allow_unicode=True, sort_keys=False)
    print(f"  Saved: {filepath}")


def main():
    parser = argparse.ArgumentParser(description="Capture flange motion via drag")
    parser.add_argument("--name", default="motion", help="Motion name")
    parser.add_argument("--hz", type=float, default=80.0, help="Sampling rate (Hz)")
    parser.add_argument("--output", default=None, help="Output directory (default: ./recordings)")
    parser.add_argument("--robot-ip", default=None, help=f"Robot IP (default: {DEFAULT_ROBOT_IP})")
    parser.add_argument("--local-ip", default=None, help=f"Local IP (default: {DEFAULT_LOCAL_IP})")
    parser.add_argument(
        "--robot-class",
        default="xMateErProRobot",
        choices=["xMateErProRobot", "xMateRobot", "xMateCr5Robot"],
        help="Robot class name",
    )
    args = parser.parse_args()

    robot_ip = args.robot_ip or DEFAULT_ROBOT_IP
    local_ip = args.local_ip or DEFAULT_LOCAL_IP
    output_dir = Path(args.output) if args.output else _SCRIPT_DIR / "recordings"

    # Connect
    print("=" * 60)
    print("Flange Motion Capture")
    print("=" * 60)
    print(f"  Robot IP : {robot_ip}")
    print(f"  Local IP : {local_ip}")
    print(f"  Rate     : {args.hz} Hz")
    print(f"  Output   : {output_dir}")
    print()

    print("Connecting to robot...")
    ec: dict = {}
    robot = connect_robot(robot_ip, local_ip, args.robot_class)
    print("  Connected.")

    samples: list = []
    lock = threading.Lock()
    stop_event = threading.Event()
    lost_count = [0]
    sample_thread = None

    try:
        # Read initial pose
        init_pose6 = list(robot.posture(xCoreSDK_python.CoordinateType.flangeInBase, ec))
        print(f"  Initial flange pose: [{', '.join(f'{v:.4f}' for v in init_pose6)}]")

        print()
        print("Press ENTER to enable drag and start recording...")
        input()

        # Enable drag
        print("Enabling drag mode...")
        if not open_drag(robot, ec):
            print("ERROR: Failed to enable drag mode.")
            return 1
        print("Drag enabled. Buffering 1s before recording...")
        time.sleep(1.0)

        # Start sampling
        print(f"RECORDING (sampling at {args.hz} Hz). Press 'q' + Enter to stop.")
        sample_thread = threading.Thread(
            target=sample_loop,
            args=(
                robot,
                ec,
                xCoreSDK_python.CoordinateType,
                args.hz,
                stop_event,
                samples,
                lock,
                lost_count,
            ),
            daemon=True,
        )
        sample_thread.start()

        # Wait for quit
        while True:
            cmd = input()
            if cmd.strip().lower() == "q":
                break

        stop_event.set()
        sample_thread.join(timeout=2.0)
        print(f"\nRecording stopped. Collected {len(samples)} samples.")
        if lost_count[0] > 0:
            print(f"  (Dropped frames: {lost_count[0]})")

    finally:
        close_drag(robot, ec)
        print("Drag disabled.")

        # Save raw data
        ts_str = time.strftime("%Y%m%d_%H%M%S")
        filename = f"{args.name}_{ts_str}_raw.yaml"

        data = {
            "motion_name": args.name,
            "timestamp": ts_str,
            "sample_rate_hz": args.hz,
            "coordinate_system": "flangeInBase",
            "initial_pose6": init_pose6,
            "sample_count": len(samples),
            "lost_frames": lost_count[0],
            "waypoints": samples,
        }
        save_yaml(output_dir / filename, data)

        # Also save as JSON for faster loading
        json_path = output_dir / filename.replace(".yaml", ".json")
        json_path.parent.mkdir(parents=True, exist_ok=True)
        with open(json_path, "w") as f:
            json.dump(data, f, indent=2, default=str)
        print(f"  Saved: {json_path}")

    print("Done.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
