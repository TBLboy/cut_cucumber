#!/usr/bin/env python3
"""Launcher for MuJoCo bridge node — adds mujoco_sim to path and runs."""

import os
import sys


def main(args=None):
    # Find mujoco_sim directory
    share_dir = os.path.join(
        os.environ.get("COLCON_PREFIX_PATH", "").split(":")[0],
        "share", "cuttofo_skill_cucumber_hold", "mujoco_sim",
    )

    # Also try relative path from source
    pkg_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    candidates = [
        os.path.join(pkg_dir, "..", "toolbox", "ar5_dual_arm_bringup", "mujoco_sim"),
        share_dir,
        os.path.join(os.path.dirname(__file__), "..", "toolbox", "ar5_dual_arm_bringup", "mujoco_sim"),
    ]

    mujoco_sim_dir = None
    for d in candidates:
        d = os.path.normpath(d)
        if os.path.exists(os.path.join(d, "mujoco_bridge_node.py")):
            mujoco_sim_dir = d
            break

    if mujoco_sim_dir is None:
        # Last resort: use find_ws_root
        from cuttofo_skill_common.config.paths import find_ws_root
        ws = find_ws_root()
        for root, dirs, files in os.walk(os.path.join(ws, "src")):
            if "mujoco_bridge_node.py" in files and "mujoco_sim" in root:
                mujoco_sim_dir = root
                break

    if mujoco_sim_dir is None:
        print("ERROR: Cannot find mujoco_bridge_node.py", file=sys.stderr)
        sys.exit(1)

    sys.path.insert(0, mujoco_sim_dir)
    os.chdir(mujoco_sim_dir)

    from mujoco_bridge_node import main as bridge_main
    bridge_main(args=args)


if __name__ == "__main__":
    main()
