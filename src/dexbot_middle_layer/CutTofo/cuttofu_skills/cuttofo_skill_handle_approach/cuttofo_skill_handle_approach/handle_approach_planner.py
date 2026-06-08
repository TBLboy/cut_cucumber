"""Pure geometry: handle center → five-step approach waypoints + post-grasp targets."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Tuple

import numpy as np
from scipy.spatial.transform import Rotation as R


@dataclass
class ApproachGeometryParams:
    arm_type: str = "right"
    y_before_handle_m: float = 0.13
    z_before_handle_m: float = 0.05
    y_step_after_z_m: float = 0.11
    z_clearance_above_table_m: float = 0.05
    target_x_compensation_m: float = -0.03
    target_y_compensation_m: float = 0.0
    target_z_compensation_m: float = 0.01
    sequence_inter_sleep_sec: float = 0.05
    cartesian_interp_enabled: bool = True
    cartesian_interp_step_m: float = 0.1
    cartesian_interp_max_steps: int = 48
    verify_movej: bool = True
    prefer_joint_ik: bool | None = None
    post_grasp_tcp_plus_y_m: float = 0.35
    pre_grasp_o6_enable: bool = True
    pre_grasp_o6_degrees_csv: str = "100,70,100,100,100,100"
    pre_grasp_joint_preplace_enable: bool = True
    pre_grasp_joint_preplace_rad_csv: str = (
        "-0.22213919337152588,0.33632828380015317,0,1.3820335193641196,"
        "3.0757748110405787,0.26847204443678657,-0.1158356829832069"
    )
    hand_o6_close_degrees_csv: str = "0,70,0,0,0,0"
    post_grasp_joint_home_rad_csv: str = (
        "0.6771874035628581,1.457569969100333,-1.8302559944183567,"
        "1.502017901325063,1.335380130230057,0.3556589584147424,0.7204762615021582"
    )
    post_sequence_o6_grasp_enable: bool = True
    post_grasp_joint_home_enable: bool = True
    table_z_m: float | None = None


@dataclass
class ApproachWaypoint:
    position: np.ndarray
    label: str


@dataclass
class HandleApproachPlan:
    q_fix: Tuple[float, float, float, float]
    waypoints: List[ApproachWaypoint] = field(default_factory=list)
    sequence_spec: Dict[str, Any] = field(default_factory=dict)
    params: ApproachGeometryParams = field(default_factory=ApproachGeometryParams)


def normalize_arm_type(arm_type: str) -> str:
    s = (arm_type or "").strip().lower()
    return "right" if s in ("right", "r", "1") else "left"


def approach_y_line(yh: float, params: ApproachGeometryParams) -> Tuple[float, float]:
    y_before = max(0.0, float(params.y_before_handle_m))
    y_step = max(0.0, float(params.y_step_after_z_m))
    if normalize_arm_type(params.arm_type) == "right":
        y_ap = float(yh) + y_before
        y_step_pos = y_ap - y_step
    else:
        y_ap = float(yh) - y_before
        y_step_pos = y_ap + y_step
    return y_ap, y_step_pos


def post_grasp_tcp_y_axis_label(arm_type: str) -> str:
    return "TCP−Y" if normalize_arm_type(arm_type) == "right" else "TCP+Y"


def post_grasp_tcp_y_signed_distance_m(arm_type: str, distance_m: float) -> float:
    sign = -1.0 if normalize_arm_type(arm_type) == "right" else 1.0
    return sign * max(0.0, float(distance_m))


def compensate_xyz(
    x: float, y: float, z: float, params: ApproachGeometryParams
) -> Tuple[float, float, float]:
    return (
        float(x) + float(params.target_x_compensation_m),
        float(y) + float(params.target_y_compensation_m),
        float(z) + float(params.target_z_compensation_m),
    )


def tcp_y_delta_world(q_xyzw: np.ndarray, signed_y_distance_m: float) -> np.ndarray:
    v_tcp = np.array([0.0, float(signed_y_distance_m), 0.0], dtype=np.float64)
    rot = R.from_quat(
        [
            float(q_xyzw[0]),
            float(q_xyzw[1]),
            float(q_xyzw[2]),
            float(q_xyzw[3]),
        ]
    )
    return rot.apply(v_tcp).astype(np.float64)


def plan_handle_approach(
    xh: float,
    yh: float,
    zh: float,
    tcp_pos: np.ndarray,
    tcp_quat: np.ndarray,
    params: ApproachGeometryParams,
) -> HandleApproachPlan:
    q_fix = (
        float(tcp_quat[0]),
        float(tcp_quat[1]),
        float(tcp_quat[2]),
        float(tcp_quat[3]),
    )
    if params.table_z_m is None:
        z_floor = float("-inf")
    else:
        z_floor = float(params.table_z_m) + max(0.0, float(params.z_clearance_above_table_m))

    x0, y0, z0 = float(tcp_pos[0]), float(tcp_pos[1]), float(tcp_pos[2])
    z0c = max(z0, z_floor)
    y_ap, y_step = approach_y_line(yh, params)
    z_before = max(0.0, float(params.z_before_handle_m))

    p1 = np.array([x0, y_ap, z0c], dtype=np.float64)
    p2 = np.array([xh, y_ap, z0c], dtype=np.float64)
    z_mid = max(zh - z_before, z_floor)
    p4 = np.array([xh, y_ap, z_mid], dtype=np.float64)
    p5 = np.array([xh, y_step, z_mid], dtype=np.float64)
    p6 = np.array([xh, yh, max(zh, z_floor)], dtype=np.float64)

    if normalize_arm_type(params.arm_type) == "right":
        labels = (
            "1/5 Y→(x0,yh+y_before,z0)",
            "2/5 X→(xh,yh+y_before,z0)",
            "3/5 Z→(xh,yh+y_before,zh−z_before)",
            "4/5 −Y step",
            "5/5 handle center",
        )
    else:
        labels = (
            "1/5 Y→(x0,yh−y_before,z0)",
            "2/5 X→(xh,yh−y_before,z0)",
            "3/5 Z→(xh,yh−y_before,zh−z_before)",
            "4/5 +Y step",
            "5/5 handle center",
        )

    raw_steps = [(p1, labels[0]), (p2, labels[1]), (p4, labels[2]), (p5, labels[3]), (p6, labels[4])]
    waypoints: List[ApproachWaypoint] = []
    spec_wps: List[Dict[str, Any]] = []
    for p, label in raw_steps:
        cx, cy, cz = compensate_xyz(float(p[0]), float(p[1]), float(p[2]), params)
        waypoints.append(ApproachWaypoint(position=np.array([cx, cy, cz]), label=label))
        spec_wps.append({"x": cx, "y": cy, "z": cz, "label": label})

    sequence_spec = {
        "schema": "xcore_follow_sequence_v1",
        "quat": [q_fix[0], q_fix[1], q_fix[2], q_fix[3]],
        "inter_sleep_sec": float(params.sequence_inter_sleep_sec),
        "cartesian_interp_enabled": bool(params.cartesian_interp_enabled),
        "cartesian_interp_step_m": float(params.cartesian_interp_step_m),
        "cartesian_interp_max_steps": int(params.cartesian_interp_max_steps),
        "verify_movej": bool(params.verify_movej),
        "waypoints": spec_wps,
    }
    if params.prefer_joint_ik is not None:
        sequence_spec["prefer_joint_ik"] = bool(params.prefer_joint_ik)
    return HandleApproachPlan(q_fix=q_fix, waypoints=waypoints, sequence_spec=sequence_spec, params=params)


def plan_post_grasp_tcp_target(
    tcp_pos: np.ndarray,
    tcp_quat: np.ndarray,
    params: ApproachGeometryParams,
) -> np.ndarray | None:
    if params.post_grasp_tcp_plus_y_m <= 0.0:
        return None
    dy = post_grasp_tcp_y_signed_distance_m(params.arm_type, params.post_grasp_tcp_plus_y_m)
    return tcp_pos + tcp_y_delta_world(tcp_quat, dy)
