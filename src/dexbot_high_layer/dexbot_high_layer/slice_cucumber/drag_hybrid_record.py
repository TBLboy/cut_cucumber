"""
Single-process hybrid record for narrow-gap extraction and keyframes.

Why this exists:
- Running drag_example.py and record_joint_pose.py concurrently can crash native SDK.
- Here we keep ONE robot connection to handle: drag, controller path record, keyframe sampling, save JSON.

Controls:
  d : enable drag
  k : disable drag
  h : set HOME (jointPos) - extraction start posture
  a : startRecordPath (controller continuous path)
  e : stopRecordPath + saveRecordPath(PATH_NAME)  (end continuous segment)
  r : record keyframe jointPos (sparse points after continuous segment)
  p : save JSON (HOME + path_name + keyframes) and exit
  q : exit (no save)
"""

from __future__ import annotations

import argparse
import json
import threading
import time
from datetime import datetime

from . import setup_path  # noqa: F401
from .log import print_log, print_separator
from .sdk_support import DEFAULT_LOCAL_IP, DEFAULT_ROBOT_IP, connect_robot, xCoreSDK_python


def _now_iso() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def _read_joint7(robot, ec: dict) -> list[float] | None:
    ec.clear()
    joints = robot.jointPos(ec)
    if ec.get("ec", 0) != 0:
        print(f"[err] jointPos failed: ec={ec}")
        return None
    if not isinstance(joints, (list, tuple)) or len(joints) < 7:
        print(f"[err] unexpected jointPos: {joints}")
        return None
    return [float(x) for x in list(joints)[:7]]


def _max_abs_delta(a: list[float], b: list[float]) -> float:
    return max(abs(a[i] - b[i]) for i in range(min(len(a), len(b))))


def _sample_loop(robot, *, hz: float, stop_evt: threading.Event, out: list[dict]) -> None:
    ec: dict = {}
    dt = 1.0 / max(1.0, float(hz))
    next_t = time.time()
    while not stop_evt.is_set():
        now = time.time()
        if now < next_t:
            time.sleep(min(0.01, next_t - now))
            continue
        next_t = now + dt
        q = _read_joint7(robot, ec)
        if q is None:
            continue
        out.append({"t": _now_iso(), "q": q})


def _reduce_samples_to_keyframes(samples: list[dict], *, min_delta_rad: float) -> list[dict]:
    if not samples:
        return []
    kept: list[dict] = [samples[0]]
    last_q = samples[0]["q"]
    for sample in samples[1:]:
        q = sample["q"]
        if _max_abs_delta(q, last_q) >= float(min_delta_rad):
            kept.append(sample)
            last_q = q
    if kept[-1] is not samples[-1]:
        kept.append(samples[-1])
    return kept


def open_drag(robot, ec: dict) -> None:
    robot.setMotionControlMode(xCoreSDK_python.MotionControlMode.NrtCommandMode, ec)
    print_log("setMotionControlMode", ec)
    robot.setOperateMode(xCoreSDK_python.OperateMode.manual, ec)
    print_log("setOperateMode", ec)
    robot.setPowerState(False, ec)
    print_log("setPowerState", ec)
    robot.moveReset(ec)
    print_log("moveReset", ec)

    trials = [
        (xCoreSDK_python.DragParameterSpace.cartesianSpace, xCoreSDK_python.DragParameterType.freely, True),
        (xCoreSDK_python.DragParameterSpace.cartesianSpace, xCoreSDK_python.DragParameterType.freely, False),
        (xCoreSDK_python.DragParameterSpace.jointSpace, xCoreSDK_python.DragParameterType.freely, True),
        (xCoreSDK_python.DragParameterSpace.jointSpace, xCoreSDK_python.DragParameterType.freely, False),
    ]
    for space, drag_type, enable_btn in trials:
        tmp_ec = {}
        robot.enableDrag(space, drag_type, tmp_ec, enable_btn)
        if tmp_ec.get("ec", -1) == 0:
            ec.clear()
            ec.update(tmp_ec)
            print_log("enableDrag", ec, f"space={space}, type={drag_type}, enable_drag_button={enable_btn}")
            return
    print("[err] enableDrag failed for all trial combinations")


def close_drag(robot, ec: dict) -> None:
    robot.disableDrag(ec)
    print_log("disableDrag", ec)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--robot-ip", default=DEFAULT_ROBOT_IP)
    ap.add_argument("--local-ip", default=DEFAULT_LOCAL_IP)
    ap.add_argument(
        "--robot-class",
        default="xMateErProRobot",
        choices=["xMateErProRobot", "xMateRobot", "xMateCr5Robot"],
    )
    ap.add_argument("--out", default="left_cut_trajectory.jason")
    ap.add_argument("--path-name", default="left_extract_path")
    ap.add_argument("--sample-hz", type=float, default=50.0, help="高频采样频率（Hz），用于替代 startRecordPath")
    ap.add_argument(
        "--sample-min-delta-rad",
        type=float,
        default=0.01,
        help="采样段自动筛点阈值：当任一关节变化超过该值(rad)才保留为关键点",
    )
    args = ap.parse_args()

    robot = connect_robot(args.robot_ip, args.local_ip, args.robot_class)
    ec: dict = {}

    print_separator("drag_hybrid_record", length=110)
    print("commands: d/k (drag)  h(home)  a(start sample)  e(end sample)  r(keyframe)  p(save&exit)  q(exit)")

    drag_enabled = False
    recording = False
    home_q: list[float] | None = None
    path_saved = False
    keyframes: list[dict] = []
    sampling = False
    sample_stop = threading.Event()
    sample_thread: threading.Thread | None = None
    sample_buf: list[dict] = []

    robot.setMotionControlMode(xCoreSDK_python.MotionControlMode.NrtCommandMode, ec)
    robot.setPowerState(False, ec)
    robot.setOperateMode(xCoreSDK_python.OperateMode.manual, ec)
    robot.moveReset(ec)

    while True:
        try:
            cmd = input("> ").strip().lower()
        except KeyboardInterrupt:
            cmd = "q"

        if cmd == "d":
            open_drag(robot, ec)
            drag_enabled = True
        elif cmd == "k":
            close_drag(robot, ec)
            drag_enabled = False
        elif cmd == "h":
            q = _read_joint7(robot, ec)
            if q is not None:
                home_q = q
                print(f"[ok] HOME set q(rad)={home_q}")
        elif cmd == "a":
            if sampling:
                print("[warn] 已在采样中")
                continue
            sample_buf.clear()
            sample_stop.clear()
            sampling = True
            sample_thread = threading.Thread(
                target=_sample_loop,
                kwargs={"robot": robot, "hz": args.sample_hz, "stop_evt": sample_stop, "out": sample_buf},
                daemon=True,
            )
            sample_thread.start()
            print(f"[ok] sampling started at {args.sample_hz} Hz. Drag through narrow gap now. Press 'e' to end sample.")
        elif cmd == "e":
            if sampling:
                sample_stop.set()
                if sample_thread is not None:
                    sample_thread.join(timeout=2.0)
                sampling = False
                reduced = _reduce_samples_to_keyframes(sample_buf, min_delta_rad=args.sample_min_delta_rad)
                keyframes.extend(reduced)
                path_saved = True
                print(f"[ok] sampling ended. raw={len(sample_buf)} reduced_keyframes={len(reduced)}")
                print("[ok] now record sparse keyframes with 'r' to reach ready-to-cut posture.")
                continue
            print("[warn] 当前未处于采样中（先按 a 开始采样）")
        elif cmd == "r":
            q = _read_joint7(robot, ec)
            if q is not None:
                keyframes.append({"t": _now_iso(), "q": q})
                print(f"[ok] keyframe #{len(keyframes)} q(rad)={q}")
        elif cmd == "p":
            if home_q is None:
                print("[warn] HOME 未设置（先拖到抽刀起始姿态按 h）")
                continue
            if not path_saved:
                print("[warn] 未完成抽刀初段采样（先按 a 开始采样，拖动后按 e 结束采样）")
                continue
            if not keyframes:
                print("[warn] 未记录关键点（至少按一次 r）")
                continue
            payload = {
                "schema": "left_cut_hybrid_v2",
                "created_at": _now_iso(),
                "robot": {
                    "robot_ip": args.robot_ip,
                    "local_ip": args.local_ip,
                    "robot_class": args.robot_class,
                },
                "units": "rad",
                "home_q": home_q,
                "extraction_segment": {
                    "type": "highfreq_joint_samples_reduced",
                    "sample_hz": args.sample_hz,
                    "min_delta_rad": args.sample_min_delta_rad,
                },
                "keyframes": keyframes,
            }
            with open(args.out, "w", encoding="utf-8") as f:
                json.dump(payload, f, ensure_ascii=False, indent=2)
            print(f"[done] saved to {args.out}")
            return 0
        elif cmd == "q":
            break
        else:
            print("commands: d k h a e r p q")

    try:
        if recording:
            robot.cancelRecordPath(ec)
    except Exception:
        pass
    try:
        if sampling:
            sample_stop.set()
            if sample_thread is not None:
                sample_thread.join(timeout=1.0)
    except Exception:
        pass
    try:
        if drag_enabled:
            close_drag(robot, ec)
    except Exception:
        pass
    try:
        robot.stop(ec)
    except Exception:
        pass
    time.sleep(0.2)
    try:
        robot.setPowerState(False, ec)
    except Exception:
        pass
    print("[exit] quit")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

