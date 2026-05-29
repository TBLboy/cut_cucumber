#!/usr/bin/env python3
"""
MuJoCo simulation for AR5 dual arm robot.

Quick start:
    python3 simulate.py                    # Launch interactive viewer
    python3 simulate.py --headless 1.0     # Run 1 second headless, print state

In the viewer:
    - Left-drag: rotate view
    - Right-drag: pan
    - Scroll: zoom
    - CTRL+Left-drag on body: apply force
    - CTRL+Right-drag on joint: move joint (most useful!)
    - Double-click body: follow
    - ESC: quit
    - P: print joint positions to console

For programmatic control, see example_trajectory.py
"""

import os
import sys
import time
import argparse
import threading
import mujoco
import mujoco.viewer
import numpy as np

URDF_PATH = os.path.join(os.path.dirname(__file__), "AR5_dual_W4C1C1.urdf")

RIGHT_JOINTS = [
    "AR5-5_07R-W4C1C1_joint_1", "AR5-5_07R-W4C1C1_joint_2",
    "AR5-5_07R-W4C1C1_joint_3", "AR5-5_07R-W4C1C1_joint_4",
    "AR5-5_07R-W4C1C1_joint_5", "AR5-5_07R-W4C1C1_joint_6",
    "AR5-5_07R-W4C1C1_joint_7",
]

LEFT_JOINTS = [
    "AR5-5_07L-W4C1C1_joint_1", "AR5-5_07L-W4C1C1_joint_2",
    "AR5-5_07L-W4C1C1_joint_3", "AR5-5_07L-W4C1C1_joint_4",
    "AR5-5_07L-W4C1C1_joint_5", "AR5-5_07L-W4C1C1_joint_6",
    "AR5-5_07L-W4C1C1_joint_7",
]

ALL_JOINT_NAMES = RIGHT_JOINTS + LEFT_JOINTS


def build_model(kp=100.0):
    """Load URDF, add position-servo actuators, compile to MjModel."""
    with open(URDF_PATH, "r") as f:
        urdf_str = f.read()

    spec = mujoco.MjSpec.from_string(urdf_str)

    for j in spec.joints:
        if j.type == mujoco.mjtJoint.mjJNT_HINGE:
            spec.add_actuator(
                name=j.name + "_act",
                target=j.name,
                trntype=mujoco.mjtTrn.mjTRN_JOINT,
                gear=[1, 0, 0, 0, 0, 0],
                gaintype=mujoco.mjtGain.mjGAIN_AFFINE,
                gainprm=[kp, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                biastype=mujoco.mjtBias.mjBIAS_AFFINE,
                biasprm=[0, -kp, 0, 0, 0, 0, 0, 0, 0, 0],
                ctrllimited=True,
                ctrlrange=[-3.14, 3.14],
            )

    return spec.compile()


def build_joint_maps(model):
    """Return (name->joint_id, name->qpos_adr, name->actuator_id) maps."""
    name_to_jid = {}
    name_to_qadr = {}
    for j in range(model.njnt):
        addr = model.name_jntadr[j]
        name = model.names[addr:].decode("utf-8").split("\x00")[0]
        name_to_jid[name] = j
        name_to_qadr[name] = model.jnt_qposadr[j]

    name_to_act = {}
    for a in range(model.nu):
        addr = model.name_actuatoradr[a]
        name = model.names[addr:].decode("utf-8").split("\x00")[0]
        # Strip "_act" suffix to get joint name
        jname = name.replace("_act", "")
        name_to_act[jname] = a

    return name_to_jid, name_to_qadr, name_to_act


def get_joint_positions(data, qpos_adr_map, joint_names):
    """Get joint positions as a list."""
    return [float(data.qpos[qpos_adr_map[name]]) for name in joint_names]


def set_joint_targets(data, act_map, joint_names, positions):
    """Set position servo targets for given joints."""
    for name, pos in zip(joint_names, positions):
        if name in act_map:
            data.ctrl[act_map[name]] = pos


def print_state(data, qpos_adr_map):
    """Print all joint positions."""
    print("\n" + "=" * 50)
    print("Right arm positions:")
    right = get_joint_positions(data, qpos_adr_map, RIGHT_JOINTS)
    for name, val in zip(RIGHT_JOINTS, right):
        print(f"  {name.split('_', 1)[1]}: {val:+.6f}")
    print(f"  # right_joint_positions = {[f'{v:.6f}' for v in right]}")

    print("Left arm positions:")
    left = get_joint_positions(data, qpos_adr_map, LEFT_JOINTS)
    for name, val in zip(LEFT_JOINTS, left):
        print(f"  {name.split('_', 1)[1]}: {val:+.6f}")
    print(f"  # left_joint_positions = {[f'{v:.6f}' for v in left]}")
    print("=" * 50 + "\n")


def main():
    parser = argparse.ArgumentParser(
        description="AR5 Dual Arm MuJoCo Simulation",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 simulate.py                  # Interactive viewer
  python3 simulate.py --headless 2.0   # Run 2 seconds headless
  python3 simulate.py --kp 200         # Stiffer position control
  python3 simulate.py --timestep 0.001 # Finer timestep
        """,
    )
    parser.add_argument("--headless", type=float, const=5.0, nargs="?",
                        metavar="SECONDS", help="Run headless (default 5s if no value)")
    parser.add_argument("--timestep", type=float, default=0.002)
    parser.add_argument("--kp", type=float, default=100.0,
                        help="Position servo gain (default 100)")
    parser.add_argument("--gravity", type=float, default=9.81,
                        help="Gravity magnitude, Z-down (default 9.81, use 0 for no gravity)")
    args = parser.parse_args()

    if not os.path.exists(URDF_PATH):
        print(f"ERROR: URDF not found: {URDF_PATH}")
        sys.exit(1)

    print("Building model...")
    model = build_model(kp=args.kp)
    data = mujoco.MjData(model)

    model.opt.timestep = args.timestep
    model.opt.gravity[:] = [0, 0, -args.gravity]

    name_to_jid, name_to_qadr, name_to_act = build_joint_maps(model)

    print(f"AR5 Dual Arm: {model.nbody} bodies, {model.njnt} joints, "
          f"{model.nu} actuators, dt={model.opt.timestep}s")
    print(f"Gravity: {model.opt.gravity}, kp={args.kp}")

    if args.headless is not None:
        duration = args.headless
        print(f"Running headless for {duration}s...")
        steps = int(duration / model.opt.timestep)
        t0 = time.time()
        for _ in range(steps):
            mujoco.mj_step(model, data)
        elapsed = time.time() - t0
        rt_factor = steps * model.opt.timestep / elapsed
        print(f"  {steps} steps in {elapsed:.2f}s (RT factor: {rt_factor:.1f}x)")
        print_state(data, name_to_qadr)
        return

    print("\nLaunching viewer...")
    print("  CTRL+Right-drag on a link to move its joint")
    print("  Press P to print joint state, ESC to quit\n")

    # Shared flag for P key
    state = {"print_requested": False, "running": True}

    def on_key(keycode):
        if keycode == 80:  # 'P' key
            state["print_requested"] = True
        elif keycode == 256:  # ESC
            state["running"] = False

    with mujoco.viewer.launch_passive(model, data, key_callback=on_key) as viewer:
        mujoco.mj_resetData(model, data)

        while viewer.is_running() and state["running"]:
            step_start = time.time()

            if state["print_requested"]:
                state["print_requested"] = False
                print_state(data, name_to_qadr)

            mujoco.mj_step(model, data)
            viewer.sync()

            elapsed = time.time() - step_start
            if elapsed < 1.0 / 60.0:
                time.sleep(1.0 / 60.0 - elapsed)

    print("Simulation ended.")


if __name__ == "__main__":
    main()
