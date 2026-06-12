#!/usr/bin/env python3
"""
Capture flange motion by dragging the robot arm (direct xCore SDK).

Prerequisite: stop the xcore controller node for this arm before running,
to avoid SDK connection conflicts.

Usage:
    python3 capture_flange_motion.py [--name MOTION_NAME] [--hz HZ] [--output OUTPUT_DIR]

Workflow:
    1. Press Enter to enable drag mode (buffers 1s before recording)
    2. Drag the arm to perform the motion
    3. Press 'q' to stop recording and disable drag
    4. Raw flange poses saved as YAML (+ JSON)
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import yaml

_SCRIPT_DIR = Path(__file__).resolve().parent
if str(_SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPT_DIR))

from capture_session import run_capture_session
from process_flange_motion import save_yaml
from sdk_robot import DEFAULT_LOCAL_IP, DEFAULT_ROBOT_IP, connect_robot_for_capture


def main() -> int:
    parser = argparse.ArgumentParser(description="Capture flange motion via drag (SDK)")
    parser.add_argument("--name", default="motion", help="Motion name")
    parser.add_argument("--hz", type=float, default=80.0, help="Sampling rate (Hz)")
    parser.add_argument("--output", default=None, help="Output directory (default: ./recordings)")
    parser.add_argument("--robot-ip", default=None, help=f"Robot IP (default: env or {DEFAULT_ROBOT_IP})")
    parser.add_argument("--local-ip", default=None, help=f"Local IP (default: env or auto-detect)")
    parser.add_argument(
        "--robot-class",
        default="xMateErProRobot",
        choices=["xMateErProRobot", "xMateRobot", "xMateCr5Robot"],
        help="Robot class name",
    )
    parser.add_argument(
        "--buffer-s",
        type=float,
        default=1.0,
        help="Seconds to wait after drag enable before recording",
    )
    args = parser.parse_args()

    robot_ip = args.robot_ip or DEFAULT_ROBOT_IP
    local_ip = args.local_ip or DEFAULT_LOCAL_IP
    output_dir = Path(args.output) if args.output else _SCRIPT_DIR / "recordings"

    print("=" * 60)
    print("Flange Motion Capture (SDK)")
    print("=" * 60)
    print("  NOTE: Stop xcore controller node for this arm before capture.")
    print(f"  Robot IP : {robot_ip}")
    print(f"  Local IP : {local_ip or '(auto)'}")
    print(f"  Rate     : {args.hz} Hz")
    print(f"  Output   : {output_dir}")
    print()

    print("Connecting to robot...")
    robot = connect_robot_for_capture(robot_ip, local_ip, args.robot_class)
    print("  Connected.")

    capture = run_capture_session(
        robot,
        sample_hz=args.hz,
        buffer_s=args.buffer_s,
        verbose=True,
    )

    if capture.error and capture.aborted and not capture.samples:
        print(f"ERROR: {capture.error}")
        return 1

    if len(capture.samples) < 2:
        print("ERROR: Too few samples captured (need at least 2).")
        return 1

    ts_str = time.strftime("%Y%m%d_%H%M%S")
    filename = f"{args.name}_{ts_str}_raw.yaml"
    data = {
        "motion_name": args.name,
        "timestamp": ts_str,
        "sample_rate_hz": args.hz,
        "coordinate_system": "flangeInBase",
        "initial_pose6": capture.init_pose6,
        "sample_count": len(capture.samples),
        "lost_frames": capture.lost_frames,
        "waypoints": capture.samples,
    }
    save_yaml(output_dir / filename, data)

    json_path = output_dir / filename.replace(".yaml", ".json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, default=str)
    print(f"  Saved: {json_path}")

    if capture.error:
        print(f"Warning: {capture.error}")

    print("Done.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
