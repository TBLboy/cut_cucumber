#!/usr/bin/env python3
"""
Example: programmatic joint control for AR5 dual arm in MuJoCo.

This shows how to:
    1. Load the AR5 model with position-servo actuators
    2. Send joint position targets each timestep
    3. Run the simulation headlessly or with a viewer

You can also import `Ar5Sim` from this file and use it in your own scripts:

    from example_trajectory import Ar5Sim

    sim = Ar5Sim()
    for _ in range(1000):
        sim.set_joint_targets(right=[0.1, 0.2, ...], left=[...])
        sim.step()
    sim.print_state()
"""

import os
import sys
import time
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


class Ar5Sim:
    """
    Convenience wrapper around MuJoCo for the AR5 dual arm.

    Usage:
        sim = Ar5Sim(kp=100, timestep=0.002, gravity=9.81)
        sim.set_joint_targets(right=[0, 0, 0, 0, 0, 0, 0],
                              left=[0, 0, 0, 0, 0, 0, 0])
        for _ in range(500):
            sim.step()
        right, left = sim.get_joint_positions()
        sim.print_state()
    """

    def __init__(self, kp=100.0, timestep=0.002, gravity=9.81):
        self.kp = kp
        self.timestep = timestep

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

        self.model = spec.compile()
        self.data = mujoco.MjData(self.model)

        self.model.opt.timestep = timestep
        self.model.opt.gravity[:] = [0, 0, -gravity]

        self._act_map = {}
        for a in range(self.model.nu):
            addr = self.model.name_actuatoradr[a]
            name = self.model.names[addr:].decode("utf-8").split("\x00")[0]
            jname = name.replace("_act", "")
            self._act_map[jname] = a

        self._qpos_adr = {}
        for j in range(self.model.njnt):
            addr = self.model.name_jntadr[j]
            name = self.model.names[addr:].decode("utf-8").split("\x00")[0]
            self._qpos_adr[name] = self.model.jnt_qposadr[j]

        self._step_count = 0

    def step(self):
        """Advance simulation by one timestep."""
        mujoco.mj_step(self.model, self.data)
        self._step_count += 1

    def step_n(self, n):
        """Advance simulation by n timesteps."""
        for _ in range(n):
            mujoco.mj_step(self.model, self.data)
        self._step_count += n

    def reset(self):
        """Reset simulation to initial state."""
        mujoco.mj_resetData(self.model, self.data)
        self._step_count = 0

    @property
    def sim_time(self):
        return self._step_count * self.model.opt.timestep

    def set_joint_targets(self, right=None, left=None, all_joints=None):
        """
        Set position-servo targets.

        Can specify right/left separately, or all_joints as a 14-element list
        (right arm 7 joints first, then left arm 7 joints).
        """
        if all_joints is not None:
            for i, name in enumerate(RIGHT_JOINTS + LEFT_JOINTS):
                if name in self._act_map:
                    self.data.ctrl[self._act_map[name]] = all_joints[i]
            return

        if right is not None:
            for name, val in zip(RIGHT_JOINTS, right):
                if name in self._act_map:
                    self.data.ctrl[self._act_map[name]] = val

        if left is not None:
            for name, val in zip(LEFT_JOINTS, left):
                if name in self._act_map:
                    self.data.ctrl[self._act_map[name]] = val

    def get_joint_positions(self):
        """Return (right_positions, left_positions) each as 7-element lists."""
        right = [float(self.data.qpos[self._qpos_adr[n]]) for n in RIGHT_JOINTS]
        left = [float(self.data.qpos[self._qpos_adr[n]]) for n in LEFT_JOINTS]
        return right, left

    def print_state(self):
        """Print current joint positions."""
        right, left = self.get_joint_positions()
        print(f"\nTime: {self.sim_time:.3f}s  (step {self._step_count})")
        print("Right arm:", " ".join(f"{v:+.6f}" for v in right))
        print("Left arm: ", " ".join(f"{v:+.6f}" for v in left))

    def close(self):
        """Clean up (no-op, included for context-manager compatibility)."""
        pass

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.close()


# ---------------------------------------------------------------------------
# Demo: sine wave trajectory
# ---------------------------------------------------------------------------
def demo_sine_wave():
    """Run a short demo: move each joint with a sine wave."""
    sim = Ar5Sim(kp=200, timestep=0.002)

    print("Running sine-wave trajectory demo (headless)...")
    print("Joint limits from URDF:")
    for name in RIGHT_JOINTS:
        adr = sim._qpos_adr[name]
        jid = sim._act_map[name]  # act index = joint index in our setup

    total_time = 5.0
    steps = int(total_time / sim.timestep)
    t0 = time.time()

    for step in range(steps):
        t = step * sim.timestep

        # Assign different sine waves to each joint
        right_targets = [
            0.3 * np.sin(2 * np.pi * 0.5 * t),       # j1: 0.5 Hz
            0.3 * np.sin(2 * np.pi * 0.3 * t + 1.0),  # j2: 0.3 Hz
            0.5 * np.sin(2 * np.pi * 0.4 * t + 2.0),  # j3: 0.4 Hz
            0.3 * np.sin(2 * np.pi * 0.6 * t + 0.5),  # j4: 0.6 Hz
            0.8 * np.sin(2 * np.pi * 0.35 * t + 1.5), # j5: 0.35 Hz
            0.3 * np.sin(2 * np.pi * 0.45 * t + 3.0), # j6: 0.45 Hz
            0.3 * np.sin(2 * np.pi * 0.25 * t + 2.5), # j7: 0.25 Hz
        ]

        left_targets = [
            0.3 * np.sin(2 * np.pi * 0.5 * t + np.pi),
            0.3 * np.sin(2 * np.pi * 0.3 * t + 4.0),
            0.5 * np.sin(2 * np.pi * 0.4 * t + 5.0),
            0.3 * np.sin(2 * np.pi * 0.6 * t + 3.5),
            0.8 * np.sin(2 * np.pi * 0.35 * t + 4.5),
            0.3 * np.sin(2 * np.pi * 0.45 * t + 0.0),
            0.3 * np.sin(2 * np.pi * 0.25 * t + 5.5),
        ]

        sim.set_joint_targets(right=right_targets, left=left_targets)
        sim.step()

    elapsed = time.time() - t0
    rt_factor = steps * sim.timestep / elapsed
    print(f"  {steps} steps in {elapsed:.2f}s (RT factor: {rt_factor:.1f}x)")
    sim.print_state()


def demo_viewer():
    """Run interactive viewer with sine wave targets."""
    sim = Ar5Sim(kp=200, timestep=0.002)

    print("Launching viewer with sine-wave trajectory...")
    print("CTRL+Right-drag to manually move joints, ESC to quit")

    with mujoco.viewer.launch_passive(sim.model, sim.data) as viewer:
        mujoco.mj_resetData(sim.model, sim.data)

        while viewer.is_running():
            step_start = time.time()
            t = sim.sim_time

            right_targets = [
                0.3 * np.sin(2 * np.pi * 0.5 * t),
                0.3 * np.sin(2 * np.pi * 0.3 * t + 1.0),
                0.5 * np.sin(2 * np.pi * 0.4 * t + 2.0),
                0.3 * np.sin(2 * np.pi * 0.6 * t + 0.5),
                0.8 * np.sin(2 * np.pi * 0.35 * t + 1.5),
                0.3 * np.sin(2 * np.pi * 0.45 * t + 3.0),
                0.3 * np.sin(2 * np.pi * 0.25 * t + 2.5),
            ]
            left_targets = [
                0.3 * np.sin(2 * np.pi * 0.5 * t + np.pi),
                0.3 * np.sin(2 * np.pi * 0.3 * t + 4.0),
                0.5 * np.sin(2 * np.pi * 0.4 * t + 5.0),
                0.3 * np.sin(2 * np.pi * 0.6 * t + 3.5),
                0.8 * np.sin(2 * np.pi * 0.35 * t + 4.5),
                0.3 * np.sin(2 * np.pi * 0.45 * t),
                0.3 * np.sin(2 * np.pi * 0.25 * t + 5.5),
            ]

            sim.set_joint_targets(right=right_targets, left=left_targets)
            sim.step()
            viewer.sync()

            elapsed = time.time() - step_start
            if elapsed < 1.0 / 60.0:
                time.sleep(1.0 / 60.0 - elapsed)

    print("Done.")


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser(description="AR5 trajectory control examples")
    p.add_argument("--viewer", action="store_true", help="Run with viewer")
    args = p.parse_args()

    if args.viewer:
        demo_viewer()
    else:
        demo_sine_wave()
