#!/usr/bin/env python3

import argparse
import os
import sys
from pathlib import Path

# Add script's own directory to path so offline_urdf_kinematics can be imported.
_script_dir = Path(__file__).resolve().parent
if str(_script_dir) not in sys.path:
    sys.path.insert(0, str(_script_dir))

import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as R

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState

from offline_urdf_kinematics import OfflineURDFKinematics


URDF_PATH = (
    "/home/tbl/Project/dexbot_ros2_ws/src/"
    "ar5_07r_w4c1c1_description/urdf/AR5-5_07R-W4C1C1.urdf"
)

ACTIVE_JOINT_NAMES = [
    "AR5-5_07R-W4C1C1_joint_1",
    "AR5-5_07R-W4C1C1_joint_2",
    "AR5-5_07R-W4C1C1_joint_3",
    "AR5-5_07R-W4C1C1_joint_4",
    "AR5-5_07R-W4C1C1_joint_5",
    "AR5-5_07R-W4C1C1_joint_6",
    "AR5-5_07R-W4C1C1_joint_7",
]


def build_target_rotation_from_constraints(plane_angle_deg=90.0, in_plane_axis_sign=1.0):
    """
    Current interpretation of user's constraints:

    x_flange parallel to +base_X:
        x_flange = [1, 0, 0]

    z_flange forms a line-plane angle with base XZ plane:
        angle(z_flange, base XZ plane) = plane_angle_deg

    base +Y is physically downward on this right-arm setup.
    plane_angle_deg = 90 makes z_flange = base +Y, i.e. flange Z points down.
    """
    angle_rad = np.deg2rad(plane_angle_deg)

    x_axis = np.array([1.0, 0.0, 0.0])
    base_y = np.array([0.0, 1.0, 0.0])
    in_plane_dir = np.array([0.0, 0.0, float(in_plane_axis_sign)])

    z_axis = np.sin(angle_rad) * base_y + np.cos(angle_rad) * in_plane_dir
    z_axis = z_axis / np.linalg.norm(z_axis)

    # Build a right-handed flange frame: X fixed, Z constrained, Y follows.
    y_axis = np.cross(z_axis, x_axis)
    y_axis = y_axis / np.linalg.norm(y_axis)

    return np.column_stack([x_axis, y_axis, z_axis])


def make_residual_func(kin, target_pos, target_R, q_seed):
    def residual(q):
        T = kin.fk_matrix(q)
        pos = T[:3, 3]
        R_now = T[:3, :3]

        pos_err = pos - target_pos

        # Rotation error from target orientation to current orientation.
        rot_err = R.from_matrix(target_R.T @ R_now).as_rotvec()

        # Redundancy regularization selects a reasonable 7-DOF solution.
        reg_err = q - q_seed

        return np.concatenate(
            [
                10.0 * pos_err,
                2.0 * rot_err,
                0.03 * reg_err,
            ]
        )

    return residual


def solve_ik(kin, target_pos, target_R, seed=None, random_seed_count=20):
    lower, upper = kin.joint_bounds()

    if seed is None:
        seed = np.zeros(len(ACTIVE_JOINT_NAMES), dtype=float)

    seed = np.clip(seed, lower, upper)

    seeds = [seed]

    rng = np.random.default_rng(0)
    for _ in range(random_seed_count):
        seeds.append(rng.uniform(lower, upper))

    best = None

    for idx, q_seed in enumerate(seeds):
        residual = make_residual_func(kin, target_pos, target_R, q_seed)

        result = least_squares(
            residual,
            q_seed,
            bounds=(lower, upper),
            max_nfev=2000,
            xtol=1e-10,
            ftol=1e-10,
            gtol=1e-10,
            verbose=0,
        )

        q = result.x
        T = kin.fk_matrix(q)
        pos_now = T[:3, 3]
        R_now = T[:3, :3]

        pos_error_m = np.linalg.norm(pos_now - target_pos)
        rot_error_rad = np.linalg.norm(
            R.from_matrix(target_R.T @ R_now).as_rotvec()
        )

        score = 10.0 * pos_error_m + 2.0 * rot_error_rad

        item = {
            "idx": idx,
            "q": q,
            "success": result.success,
            "cost": result.cost,
            "score": score,
            "pos_error_m": pos_error_m,
            "rot_error_rad": rot_error_rad,
            "message": result.message,
        }

        if best is None or item["score"] < best["score"]:
            best = item

    return best


class StaticJointStatePublisher(Node):
    def __init__(self, joint_names, q):
        super().__init__("offline_ik_joint_state_publisher")
        self.joint_names = joint_names
        self.q = list(map(float, q))
        self.pub = self.create_publisher(JointState, "/joint_states", 10)
        self.timer = self.create_timer(0.05, self.publish_once)

    def publish_once(self):
        msg = JointState()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.name = self.joint_names
        msg.position = self.q
        self.pub.publish(msg)


def print_constraint_check(kin, q, target_pos, target_R, target_plane_angle_deg=None):
    T = kin.fk_matrix(q)
    pos = T[:3, 3]
    R_now = T[:3, :3]

    x_axis = R_now[:, 0]
    y_axis = R_now[:, 1]
    z_axis = R_now[:, 2]

    base_x = np.array([1.0, 0.0, 0.0])
    base_y = np.array([0.0, 1.0, 0.0])
    base_z = np.array([0.0, 0.0, 1.0])

    pos_error_mm = np.linalg.norm(pos - target_pos) * 1000.0
    rot_error_deg = (
        np.linalg.norm(R.from_matrix(target_R.T @ R_now).as_rotvec())
        * 180.0
        / np.pi
    )

    print("")
    print("========== IK RESULT ==========")
    print("q rad:")
    print(q)
    print("")
    print("q deg:")
    print(np.rad2deg(q))
    print("")
    print("FK position:")
    print(pos)
    print("")
    print(f"position error: {pos_error_mm:.6f} mm")
    print(f"rotation error: {rot_error_deg:.6f} deg")
    print("")
    print("flange x axis:", x_axis)
    print("flange y axis:", y_axis)
    print("flange z axis:", z_axis)
    print("")
    print("constraint check:")
    print("x_flange dot base_X =", float(np.dot(x_axis, base_x)))
    print("z_flange dot base_X =", float(np.dot(z_axis, base_x)))
    print("z_flange dot base_Z =", float(np.dot(z_axis, base_z)))
    print("z_flange dot base_Y =", float(np.dot(z_axis, base_y)))
    line_plane_angle_deg = np.rad2deg(
        np.arcsin(np.clip(float(np.dot(z_axis, base_y)), -1.0, 1.0))
    )
    print("z_flange vs base XZ plane angle =", float(line_plane_angle_deg))
    if target_plane_angle_deg is not None:
        print("target line-plane angle =", float(target_plane_angle_deg))
    print("================================")
    print("")


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("--x", type=float, default=0.35)
    parser.add_argument("--y", type=float, default=0.10)
    parser.add_argument("--z", type=float, default=0.40)

    parser.add_argument("--base-link", type=str, default=None)
    parser.add_argument("--tip-link", type=str, default=None)
    parser.add_argument(
        "--plane-angle-deg",
        type=float,
        default=90.0,
        help="Line-plane angle between flange Z axis and base XZ plane. 90 keeps flange Z along base +Y/downward.",
    )
    parser.add_argument(
        "--in-plane-axis-sign",
        type=float,
        choices=(-1.0, 1.0),
        default=1.0,
        help="When plane angle is not 90, choose whether flange Z tilts toward base +Z or -Z.",
    )

    parser.add_argument("--list-joints", action="store_true")
    parser.add_argument("--no-rviz", action="store_true")
    parser.add_argument("--publish-once", action="store_true")
    parser.add_argument("--random-seed-count", type=int, default=20)

    args = parser.parse_args()

    kin = OfflineURDFKinematics(
        urdf_path=URDF_PATH,
        active_joint_names=ACTIVE_JOINT_NAMES,
        base_link=args.base_link,
        tip_link=args.tip_link,
    )

    if args.list_joints:
        kin.print_all_joints()
        return

    target_pos = np.array([args.x, args.y, args.z], dtype=float)
    target_R = build_target_rotation_from_constraints(
        plane_angle_deg=args.plane_angle_deg,
        in_plane_axis_sign=args.in_plane_axis_sign,
    )

    result = solve_ik(
        kin=kin,
        target_pos=target_pos,
        target_R=target_R,
        seed=np.zeros(7),
        random_seed_count=args.random_seed_count,
    )

    q = result["q"]

    print("Best seed index:", result["idx"])
    print("Optimizer success:", result["success"])
    print("Optimizer message:", result["message"])
    print("Optimizer cost:", result["cost"])

    print_constraint_check(
        kin,
        q,
        target_pos,
        target_R,
        target_plane_angle_deg=args.plane_angle_deg,
    )

    if result["pos_error_m"] > 0.005:
        print(
            "[WARN] Position error > 5 mm. "
            "Target may be unreachable, tip_link may be wrong, or FK chain may be incomplete."
        )

    if result["rot_error_rad"] > np.deg2rad(2.0):
        print(
            "[WARN] Rotation error > 2 deg. "
            "Check orientation convention or target constraint definition."
        )

    if args.no_rviz:
        return

    rclpy.init()
    node = StaticJointStatePublisher(ACTIVE_JOINT_NAMES, q)
    print("Publishing /joint_states. Open RViz RobotModel to see the pose.")
    try:
        if args.publish_once:
            rclpy.spin_once(node, timeout_sec=0.2)
        else:
            rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
