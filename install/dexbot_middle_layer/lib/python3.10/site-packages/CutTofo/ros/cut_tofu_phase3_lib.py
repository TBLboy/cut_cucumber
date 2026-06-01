#!/usr/bin/env python3
"""阶段三切割：刀序表加载、mask 顶面与监控节点可调用的执行器。"""

from __future__ import annotations

import json
import os
import time
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Optional, Protocol, Tuple

import numpy as np

from dexbot_middle_layer.vision.pipeline.vision_utils import _align_mask_to_depth, _mask_to_bool

LogFn = Callable[[str], None]


class Phase3MotionHost(Protocol):
    """由 xcore_monitor_handle_sequence_node 实现的薄接口。"""

    def get_tcp_pose(self) -> Tuple[Optional[np.ndarray], Optional[Tuple[float, float, float, float]]]:
        ...

    def publish_target_wait(
        self,
        p: np.ndarray,
        q: Tuple[float, float, float, float],
        *,
        label: str,
    ) -> bool:
        ...

    def set_height_stream(self, enabled: bool) -> None:
        ...

    def get_mask_top_y_m(self) -> Optional[float]:
        ...

    def mask_top_valid(self) -> bool:
        ...


def default_sequence_json_path() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.normpath(
        os.path.join(here, "..", "config", "cut_tofu_phase3_sequence.json")
    )


def load_phase3_sequence(path: str) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict):
        raise ValueError("phase3 sequence root must be object")
    return data


def compute_mask_top_y_base(
    mask: np.ndarray,
    depth_image: np.ndarray,
    K: np.ndarray,
    T_base_cam: np.ndarray,
    depth_scale: float = 1.0,
) -> Optional[float]:
    """mask 有效像素投影到基座系，取最小 Y（+Y 向下时的顶面）。"""
    try:
        mask_bool = _align_mask_to_depth(mask, depth_image)
    except ValueError:
        return None
    ys, xs = np.where(mask_bool)
    if len(xs) < 10:
        return None
    fx, fy = float(K[0, 0]), float(K[1, 1])
    cx, cy = float(K[0, 2]), float(K[1, 2])
    dh, dw = depth_image.shape[0], depth_image.shape[1]
    inb = (ys >= 0) & (ys < dh) & (xs >= 0) & (xs < dw)
    ys, xs = ys[inb], xs[inb]
    if len(xs) < 10:
        return None
    depths = depth_image[ys, xs].astype(np.float64) * float(depth_scale)
    if np.median(depths) > 20.0:
        depths = depths / 1000.0
    valid = (depths > 0.05) & (depths < 2.5)
    if int(np.sum(valid)) < 10:
        return None
    ys, xs, depths = ys[valid], xs[valid], depths[valid]
    x_c = (xs - cx) * depths / fx
    y_c = (ys - cy) * depths / fy
    z_c = depths
    ones = np.ones(len(depths))
    pts = np.stack([x_c, y_c, z_c, ones], axis=0)
    pts_b = (T_base_cam @ pts)[:3, :].T
    return float(np.min(pts_b[:, 1]))


def compute_stroke_dy_m(tcp_y: float, tofu_center_y_m: float) -> float:
    """下切量：0.5×(豆腐 y − 当前 tcp y)，+Y 为下。"""
    dy = 0.5 * (float(tofu_center_y_m) - float(tcp_y))
    return max(0.002, float(dy))


def _axis_delta(axis: str, sign: int, dist_m: float) -> np.ndarray:
    d = np.zeros(3, dtype=np.float64)
    ax = axis.lower()
    if ax == "x":
        d[0] = sign * dist_m
    elif ax == "y":
        d[1] = sign * dist_m
    elif ax == "z":
        d[2] = sign * dist_m
    else:
        raise ValueError(f"unknown axis {axis!r}")
    return d


@dataclass
class Phase3RunConfig:
    upper_cuts: int = 5
    lower_cuts: int = 4
    inter_cut_dx_m: float = -0.005
    cut5_retract_dy_m: float = -0.02
    region_shift_dy_factor: float = 0.5
    push_upper_step_m: float = 0.005
    push_upper_sign: int = 1
    push_upper_step_sleep_sec: float = 0.35
    push_upper_monitor_mask_top: bool = True
    push_upper_max_steps: int = 80
    push_lower_pre_dy_m: float = 0.01
    push_lower_step_m: float = 0.005
    push_lower_sign: int = -1
    push_lower_max_steps: int = 40
    push_lower_step_sleep_sec: float = 0.35
    finish_retreat_dy_m: float = -0.10
    mask_top_height_delta_stop_m: float = 0.015
    mask_top_fall_delta_stop_m: float = 0.02
    mask_top_wait_settle_sec: float = 0.25

    @classmethod
    def from_sequence_dict(cls, d: Dict[str, Any]) -> "Phase3RunConfig":
        pu = d.get("push_upper") or {}
        pl = d.get("push_lower") or {}
        return cls(
            upper_cuts=int(d.get("upper_cuts", 5)),
            lower_cuts=int(d.get("lower_cuts", 4)),
            inter_cut_dx_m=float(d.get("inter_cut_dx_m", -0.005)),
            cut5_retract_dy_m=float(d.get("cut5_retract_dy_m", -0.02)),
            region_shift_dy_factor=float(d.get("region_shift_dy_factor", 0.5)),
            push_upper_step_m=float(pu.get("step_m", 0.005)),
            push_upper_sign=int(pu.get("sign", 1)),
            push_upper_step_sleep_sec=float(pu.get("step_sleep_sec", 0.35)),
            push_upper_monitor_mask_top=bool(pu.get("monitor_mask_top", True)),
            push_upper_max_steps=int(pu.get("max_steps", 80)),
            push_lower_pre_dy_m=float(pl.get("pre_dy_m", 0.01)),
            push_lower_step_m=float(pl.get("step_m", 0.005)),
            push_lower_sign=int(pl.get("sign", -1)),
            push_lower_max_steps=int(pl.get("max_steps", 40)),
            push_lower_step_sleep_sec=float(pl.get("step_sleep_sec", 0.35)),
            finish_retreat_dy_m=float(d.get("finish_retreat_dy_m", -0.10)),
        )


@dataclass
class Phase3Context:
    bundle: Dict[str, Any]
    cfg: Phase3RunConfig
    tofu_center_y_m: float
    q_fix: Tuple[float, float, float, float]
    pos: np.ndarray = field(default_factory=lambda: np.zeros(3))
    push_path: List[np.ndarray] = field(default_factory=list)
    upper_end_pos: Optional[np.ndarray] = None


def _parse_bundle(bundle: Dict[str, Any]) -> Tuple[float, Tuple[float, float, float, float]]:
    td = bundle["tofu"]
    pos = td["position"]
    ori = td["orientation"]
    q = (
        float(ori["x"]),
        float(ori["y"]),
        float(ori["z"]),
        float(ori["w"]),
    )
    if "tofu_center_y_m" in bundle:
        tofu_y = float(bundle["tofu_center_y_m"])
    elif "tofu_perception" in bundle and isinstance(bundle["tofu_perception"], dict):
        tofu_y = float(bundle["tofu_perception"]["y"])
    else:
        tofu_y = float(pos["y"])
    return tofu_y, q


def _move_dy(
    host: Phase3MotionHost,
    ctx: Phase3Context,
    dy: float,
    *,
    label: str,
    log: LogFn,
) -> bool:
    if abs(dy) < 1e-6:
        return True
    p = ctx.pos.copy()
    p[1] += float(dy)
    if not host.publish_target_wait(p, ctx.q_fix, label=label):
        log(f"阶段三失败: {label}")
        return False
    ctx.pos = p
    return True


def _move_delta(
    host: Phase3MotionHost,
    ctx: Phase3Context,
    delta: np.ndarray,
    *,
    label: str,
    log: LogFn,
) -> bool:
    if float(np.linalg.norm(delta)) < 1e-6:
        return True
    p = ctx.pos + delta
    if not host.publish_target_wait(p, ctx.q_fix, label=label):
        log(f"阶段三失败: {label}")
        return False
    ctx.pos = p
    return True


def _read_mask_top_baseline(host: Phase3MotionHost, settle_sec: float) -> Optional[float]:
    time.sleep(max(0.0, settle_sec))
    if not host.mask_top_valid():
        return host.get_mask_top_y_m()
    return host.get_mask_top_y_m()


def _mask_top_changed(
    baseline: Optional[float],
    current: Optional[float],
    threshold_m: float,
) -> bool:
    if baseline is None or current is None:
        return False
    if not (np.isfinite(baseline) and np.isfinite(current)):
        return False
    return abs(float(current) - float(baseline)) >= float(threshold_m)


def run_phase3_cutting(
    host: Phase3MotionHost,
    bundle: Dict[str, Any],
    seq: Dict[str, Any],
    *,
    mask_top_height_delta_stop_m: float,
    mask_top_fall_delta_stop_m: float,
    log_info: LogFn,
    log_warn: LogFn,
    log_error: LogFn,
) -> bool:
    cfg = Phase3RunConfig.from_sequence_dict(seq)
    cfg.mask_top_height_delta_stop_m = float(mask_top_height_delta_stop_m)
    cfg.mask_top_fall_delta_stop_m = float(mask_top_fall_delta_stop_m)

    try:
        tofu_y, q_fix = _parse_bundle(bundle)
    except (KeyError, TypeError, ValueError) as e:
        log_error(f"阶段三：phase2 bundle 无效: {e}")
        return False

    p0, q0 = host.get_tcp_pose()
    if p0 is None:
        log_error("阶段三：无当前 TCP")
        return False
    if q0 is not None:
        q_fix = q0

    ctx = Phase3Context(
        bundle=bundle,
        cfg=cfg,
        tofu_center_y_m=tofu_y,
        q_fix=q_fix,
        pos=np.array(p0, dtype=np.float64),
    )
    stroke = compute_stroke_dy_m(ctx.pos[1], ctx.tofu_center_y_m)
    log_info(
        f"阶段三开始: tcp=({ctx.pos[0]:.4f},{ctx.pos[1]:.4f},{ctx.pos[2]:.4f}), "
        f"tofu_y={ctx.tofu_center_y_m:.4f}, stroke_dy={stroke:.4f}"
    )

    # --- 上半区 ---
    for i in range(1, cfg.upper_cuts + 1):
        if i == cfg.upper_cuts:
            host.set_height_stream(True)
            time.sleep(cfg.mask_top_wait_settle_sec)
        if not _move_dy(host, ctx, stroke, label=f"上区第{i}刀下切+Y", log=log_error):
            host.set_height_stream(False)
            return False
        if i == cfg.upper_cuts:
            if not _move_dy(
                host,
                ctx,
                cfg.cut5_retract_dy_m,
                label="上区第5刀回刀−Y0.02m",
                log=log_error,
            ):
                host.set_height_stream(False)
                return False
        else:
            if not _move_dy(host, ctx, -stroke, label=f"上区第{i}刀回刀−Y", log=log_error):
                host.set_height_stream(False)
                return False
        if i < cfg.upper_cuts:
            dx = _axis_delta("x", 1, cfg.inter_cut_dx_m)
            if not _move_delta(host, ctx, dx, label=f"上区第{i}刀后移X", log=log_error):
                host.set_height_stream(False)
                return False

    push_start = ctx.pos.copy()
    push_baseline = _read_mask_top_baseline(host, cfg.mask_top_wait_settle_sec)
    ctx.push_path = [push_start.copy()]

    # --- 上区推刀 (+X) ---
    step = _axis_delta("x", cfg.push_upper_sign, cfg.push_upper_step_m)
    push_stop = False
    for si in range(1, cfg.push_upper_max_steps + 1):
        if not _move_delta(host, ctx, step, label=f"上区推刀步{si}", log=log_error):
            host.set_height_stream(False)
            return False
        ctx.push_path.append(ctx.pos.copy())
        time.sleep(cfg.push_upper_step_sleep_sec)
        if cfg.push_upper_monitor_mask_top:
            cur = host.get_mask_top_y_m()
            if _mask_top_changed(
                push_baseline, cur, cfg.mask_top_height_delta_stop_m
            ):
                log_warn(
                    f"上区推刀：mask顶面变化 |Δy|≥{cfg.mask_top_height_delta_stop_m:.3f} m，停止推刀"
                )
                push_stop = True
                break
    if not push_stop:
        log_info("上区推刀：达到最大步数或完成")

    # 沿推刀路径原路退回
    for j, p in enumerate(reversed(ctx.push_path[:-1])):
        if not host.publish_target_wait(
            p, ctx.q_fix, label=f"上区推刀退回{j + 1}/{len(ctx.push_path) - 1}"
        ):
            host.set_height_stream(False)
            return False
        ctx.pos = p.copy()
    ctx.upper_end_pos = ctx.pos.copy()
    host.set_height_stream(False)
    log_info(
        f"上区结束点 upper_end=({ctx.upper_end_pos[0]:.4f},"
        f"{ctx.upper_end_pos[1]:.4f},{ctx.upper_end_pos[2]:.4f})"
    )

    # --- 半区之间：+stroke/2 ---
    region_dy = cfg.region_shift_dy_factor * stroke
    if not _move_dy(host, ctx, region_dy, label="下半区就位+Y半刀深", log=log_error):
        return False

    # --- 下半区 4 刀 + 倒伏监测 ---
    host.set_height_stream(True)
    time.sleep(cfg.mask_top_wait_settle_sec)
    lower_baseline = _read_mask_top_baseline(host, 0.0)
    for i in range(1, cfg.lower_cuts + 1):
        cur = host.get_mask_top_y_m()
        if _mask_top_changed(lower_baseline, cur, cfg.mask_top_fall_delta_stop_m):
            log_warn(
                f"下半区：mask顶面变化过大，疑已倒伏，停止切割（第{i}刀前）"
            )
            host.set_height_stream(False)
            return True
        if not _move_dy(host, ctx, stroke, label=f"下区第{i}刀下切+Y", log=log_error):
            host.set_height_stream(False)
            return False
        cur = host.get_mask_top_y_m()
        if _mask_top_changed(lower_baseline, cur, cfg.mask_top_fall_delta_stop_m):
            log_warn(f"下半区：第{i}刀下切后顶面突变，停止")
            host.set_height_stream(False)
            return True
        if not _move_dy(host, ctx, -stroke, label=f"下区第{i}刀回刀−Y", log=log_error):
            host.set_height_stream(False)
            return False
        if i < cfg.lower_cuts:
            dx = _axis_delta("x", 1, cfg.inter_cut_dx_m)
            if not _move_delta(host, ctx, dx, label=f"下区第{i}刀后移X", log=log_error):
                host.set_height_stream(False)
                return False
    host.set_height_stream(False)

    # --- 回到 upper_end ---
    if ctx.upper_end_pos is not None:
        if not host.publish_target_wait(
            ctx.upper_end_pos, ctx.q_fix, label="回到上区结束点"
        ):
            return False
        ctx.pos = ctx.upper_end_pos.copy()

    # --- 第二次推刀 ---
    if not _move_dy(
        host,
        ctx,
        cfg.push_lower_pre_dy_m,
        label="第二次推刀预备+Y",
        log=log_error,
    ):
        return False
    step2 = _axis_delta("x", cfg.push_lower_sign, cfg.push_lower_step_m)
    for si in range(1, cfg.push_lower_max_steps + 1):
        if not _move_delta(host, ctx, step2, label=f"下区推刀步{si}", log=log_error):
            return False
        time.sleep(cfg.push_lower_step_sleep_sec)

    # --- 结束：−Y 10 cm ---
    if not _move_dy(
        host,
        ctx,
        cfg.finish_retreat_dy_m,
        label="全程结束退刀−Y",
        log=log_error,
    ):
        return False

    log_info(
        f"阶段三完成，终点=({ctx.pos[0]:.4f},{ctx.pos[1]:.4f},{ctx.pos[2]:.4f})"
    )
    return True
