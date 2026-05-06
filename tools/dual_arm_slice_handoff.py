#!/usr/bin/env python3
"""tools/dual_arm_slice_handoff.py

双臂协作 hand-off：左臂在 GUI 里跑 Slice Cycle，到第 N 圈刚抬刀的瞬间，
立即让右臂依次执行混合序列（手 pose + 右臂关节 + 手 pose），默认是
``pose_005, arm:8, pose_007``，speed=0.70。

通信完全走 ROS2，不修改两个 GUI 的本地业务逻辑：

  - **anchor_0 来源**：默认 `--anchor-source=topic`，订阅左臂 GUI 在按 Slice Start 那一刻
    广播的 ``/<left_side>/slice/anchor`` (PoseStamped) —— 这是 GUI 自己用来生成切片路径
    的真实起点，**绝对真值**，不会跟 bank 漂移。同时 GUI 还会广播
    ``/<left_side>/slice/params`` (JSON, 含 ``step_z_m``/``depth_y_m`` 等) 与
    ``/<left_side>/slice/state``，本脚本自动同步切片参数 + 仅在 ``state="started"`` 后
    才开始计 cycle。
    备选：``--anchor-source=bank`` (旧行为，从 bank cartesian 读)；``--anchor-source=xyz``
    (用 ``--anchor-xyz X,Y,Z`` 手填)。
  - 订阅左臂 ``/arm_l/robot/cartesian_pose``（PoseStamped, flangeInBase 系）做实时进度估计。
  - 每帧根据 ``dz = pose.z - anchor_0.z`` 估计 ``cycle_idx = round(dz/step_z_m)``
    （step_z 在 topic 模式下会被 GUI 自动覆盖到与 GUI 一致）。
  - 触发条件（一次性，加去抖）：
        ``cycle_idx >= trigger_anchor_index`` 且 ``|Δy| < depth_y * y_tol_frac``
    即"已走到第 N 个 anchor 且 Y 方向已抬回 anchor 高度"。
  - 触发后按 ``--right-poses`` 给定的 sequence 顺序执行：
       * ``pose_xxx`` / ``hand:xxx``        → publish 到 ``/<right_hand_side>/hand/exec_pose``
         由右臂 GUI 进程读自己的 hand pose 文件并通过它已经持有的 CAN 通道执行；
         脚本订阅 ``/<right_hand_side>/hand/exec_status`` 等 ``OK <name>`` 反馈。
         （这是为什么不能从外部脚本独立打开 CAN 控手——会和右臂 GUI 抢 CAN。）
       * ``arm:N``（或纯数字 N）          → 调 ``/arm_r/robot/move_joints``，
         joints 取 ``--right-bank`` 里 key=N 的 ``joint_positions``。

工作流（推荐，topic 模式）：
  1. 双臂控制器 + 两个 GUI 都已起来：``./tools/start_dual_arm_hand_gui_all.sh --tmux``。
     **GUI 必须是新版本**（带 ``/<side>/slice/{anchor,params,state}`` 广播），
     可用 ``ros2 topic list | grep slice`` 验证。
  2. 左臂 GUI MoveJ 到切片起点；右臂 GUI 已 Connect 灵巧手。
  3. 启动本脚本（**先于** Slice Start）：``python3 tools/dual_arm_slice_handoff.py ...``。
  4. 在左臂 GUI 点 Slice Start —— 脚本会立即收到 anchor + params + state="started"，
     自动同步并开始监控 cycle。
  5. 到达 trigger 后按混合 sequence 调度右臂。

最常用命令（推荐 topic 模式，让 GUI 自动同步 anchor 与参数）：
  source install/setup.bash
  python3 tools/dual_arm_slice_handoff.py \\
      --trigger-after-cycle 30 \\
      --right-poses 'pose_005,arm:8,pose_007' \\
      --right-speed 0.70
  # ↑ topic 模式下 step_z_mm / depth_y_mm 会被 GUI 广播自动覆盖；命令里写不写都行。

旧 bank 模式（手动保证 anchor 与参数对齐时使用）：
  python3 tools/dual_arm_slice_handoff.py \\
      --anchor-source bank \\
      --left-anchor-key 2 \\
      --step-z-mm -3.0 --depth-y-mm 40.0 \\
      --right-poses 'pose_005,arm:8,pose_007' --right-speed 0.70

可选：
  --anchor-source topic|bank|xyz  默认 topic（推荐）。
  --left-side left                左臂 GUI 的 DEXBOT_HAND_SIDE，决定 /<left_side>/slice/* topic 命名空间。
  --slice-topic-timeout 180       topic 模式下等待 GUI 广播的最大秒数。
  --left-bank ...                 bank 模式用：左臂 bank 文件（默认 joint_pose_bank_left.json）。
  --left-anchor-key 2             bank 模式用：从 left bank 取这条 cartesian_pose 作 anchor_0。
  --anchor-xyz X,Y,Z              xyz 模式用：手填 anchor，单位 m。
  --anchor-tol-mm 5.0             bank/xyz 模式启动时校验距离阈值。
  --no-anchor-check               bank/xyz 模式下跳过校验。
  --y-tol-frac 0.5                |Δy| < depth_y * 0.5 才算"抬到 anchor 高度"。
  --confirm-frames 2              连续 N 帧满足才触发，去抖。
  --right-hand-side right         右臂 GUI 的 DEXBOT_HAND_SIDE。
  --hand-timeout 8.0              每个 hand pose 等待 OK 的超时秒。
  --left-pose-topic /arm_l/robot/cartesian_pose
  --right-movej-srv  /arm_r/robot/move_joints
  --dry-run                       只打印调度，不真发右臂动作。
"""

from __future__ import annotations

import argparse
import json
import threading
import time
from pathlib import Path

import rclpy
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node

from geometry_msgs.msg import PoseStamped
from std_msgs.msg import String
from dexbot_interfaces_low.srv import MoveJoints


DEFAULT_LEFT_POSE_TOPIC = "/arm_l/robot/cartesian_pose"
DEFAULT_RIGHT_MOVEJ_SRV = "/arm_r/robot/move_joints"
DEFAULT_RIGHT_HAND_SIDE = "right"
DEFAULT_LEFT_SIDE = "left"


def load_bank(path: Path) -> dict:
    if not path.is_file():
        raise SystemExit(f"bank file not found: {path}")
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict):
        raise SystemExit(f"bank {path} is not a JSON object")
    return {str(k): v for k, v in data.items()}


def parse_sequence(raw: str) -> list[tuple[str, str]]:
    """把 'pose_005,arm:8,pose_007' 解析成 [('hand','pose_005'),('arm','8'),('hand','pose_007')].

    规则：
      - 以 'arm:' 开头 → arm
      - 以 'hand:' 开头 → hand
      - 纯整数        → arm（兼容『右臂 bank key』直填）
      - 其它         → hand（按 hand pose 文件名）
    """
    out: list[tuple[str, str]] = []
    for raw_tok in (raw or "").split(","):
        tok = raw_tok.strip()
        if not tok:
            continue
        low = tok.lower()
        if low.startswith("arm:"):
            out.append(("arm", tok[4:].strip()))
            continue
        if low.startswith("hand:"):
            out.append(("hand", tok[5:].strip()))
            continue
        try:
            int(tok)
            out.append(("arm", tok))
            continue
        except ValueError:
            pass
        out.append(("hand", tok))
    return out


def resolve_arm_bank_key(bank: dict, token: str) -> str:
    """支持 'pose_005' / '005' / '5' → bank key (右臂 bank key 通常是 '5'/'8' 这类)。"""
    t = str(token).strip()
    cand: list[str] = [t]
    if t.lstrip("0"):
        cand.append(t.lstrip("0"))
    low = t.lower()
    if low.startswith("pose_") or low.startswith("pose-"):
        tail = t[5:]
        cand.append(tail)
        if tail.lstrip("0"):
            cand.append(tail.lstrip("0"))
    for k in cand:
        if k in bank:
            return k
    raise SystemExit(
        f"arm bank token {token!r} not in bank, tried={cand}, available={list(bank.keys())}"
    )


class HandoffNode(Node):
    def __init__(
        self,
        args: argparse.Namespace,
        anchor_xyz: tuple[float, float, float] | None,
        anchor_source_label: str,
    ) -> None:
        super().__init__("dual_arm_slice_handoff")
        self.args = args
        self._trigger_event = threading.Event()

        self._state_lock = threading.Lock()
        self._anchor: tuple[float, float, float] | None = anchor_xyz
        self._anchor_label = anchor_source_label
        self._anchor_from_topic = False
        self._anchor_validated = False
        self._anchor_validation_event = threading.Event()
        self._anchor_validation_ok = False
        self._anchor_validation_msg = ""
        self._anchor_tol_m = abs(float(args.anchor_tol_mm)) / 1000.0
        self._skip_anchor_check = bool(args.no_anchor_check)

        self._step_z_m = float(args.step_z_mm) / 1000.0
        self._depth_y_m = float(args.depth_y_mm) / 1000.0
        self._trigger_anchor_index = max(0, int(args.trigger_after_cycle) - 1)
        self._confirm_needed = max(1, int(args.confirm_frames))
        self._y_tol_frac = float(args.y_tol_frac)
        self._consecutive_ok = 0
        self._frame_count = 0
        self._slice_started = False
        self._slice_started_event = threading.Event()
        # 当 anchor 源自 topic 时，等待 GUI 发 state="started" 之后再开始计 cycle，
        # 防止 GUI 还没真正下指令前的"残余漂移"被误算。
        self._require_started_state = (
            str(args.anchor_source).lower() == "topic"
        )

        if abs(self._step_z_m) < 1e-6:
            raise SystemExit("--step-z-mm 不能为 0；它就是左臂 slice 厚度")

        right_side = (args.right_hand_side or DEFAULT_RIGHT_HAND_SIDE).strip().lower()
        self._hand_exec_topic = f"/{right_side}/hand/exec_pose"
        self._hand_status_topic = f"/{right_side}/hand/exec_status"

        left_side = (args.left_side or DEFAULT_LEFT_SIDE).strip().lower()
        self._slice_anchor_topic = f"/{left_side}/slice/anchor"
        self._slice_params_topic = f"/{left_side}/slice/params"
        self._slice_state_topic = f"/{left_side}/slice/state"

        cb = ReentrantCallbackGroup()
        self._sub = self.create_subscription(
            PoseStamped, args.left_pose_topic, self._on_pose, 50,
            callback_group=cb,
        )
        self._cli = self.create_client(
            MoveJoints, args.right_movej_srv, callback_group=cb,
        )
        self._hand_pub = self.create_publisher(
            String, self._hand_exec_topic, 10
        )
        self._hand_status_lock = threading.Lock()
        self._hand_status_msgs: list[str] = []
        self._hand_status_evt = threading.Event()
        self._hand_status_sub = self.create_subscription(
            String, self._hand_status_topic, self._on_hand_status, 50,
            callback_group=cb,
        )
        # 订阅 GUI 的 slice 广播：anchor / params / state，自动同步触发逻辑。
        self._slice_anchor_sub = self.create_subscription(
            PoseStamped, self._slice_anchor_topic, self._on_slice_anchor, 10,
            callback_group=cb,
        )
        self._slice_params_sub = self.create_subscription(
            String, self._slice_params_topic, self._on_slice_params, 10,
            callback_group=cb,
        )
        self._slice_state_sub = self.create_subscription(
            String, self._slice_state_topic, self._on_slice_state, 10,
            callback_group=cb,
        )

        if self._anchor is not None:
            ax, ay, az = self._anchor
            anchor_str = f"x={ax:+.4f} y={ay:+.4f} z={az:+.4f}"
        else:
            anchor_str = "<pending /slice/anchor from GUI>"
        self.get_logger().info(
            f"sub : {args.left_pose_topic}\n"
            f"cli : {args.right_movej_srv}\n"
            f"hand: pub={self._hand_exec_topic} sub={self._hand_status_topic}\n"
            f"slice broadcast sub: {self._slice_anchor_topic} | "
            f"{self._slice_params_topic} | {self._slice_state_topic}\n"
            f"anchor source: {self._anchor_label}\n"
            f"anchor_0     : {anchor_str} "
            f"(validate_tol={self._anchor_tol_m * 1000:.1f}mm, "
            f"{'SKIPPED' if self._skip_anchor_check else 'enforced'})\n"
            f"cfg : trigger_after_cycle={args.trigger_after_cycle} "
            f"(anchor_idx={self._trigger_anchor_index}) "
            f"step_z={self._step_z_m * 1000:+.2f}mm "
            f"depth_y={self._depth_y_m * 1000:+.2f}mm "
            f"y_tol_frac={self._y_tol_frac:.2f} "
            f"confirm_frames={self._confirm_needed} "
            f"require_started={self._require_started_state} "
            f"dry_run={bool(args.dry_run)}"
        )

    @property
    def _y_tol(self) -> float:
        v = abs(self._depth_y_m) * self._y_tol_frac
        return v if v >= 1e-4 else 1e-3

    def _on_slice_anchor(self, msg: PoseStamped) -> None:
        p = msg.pose.position
        new_anchor = (float(p.x), float(p.y), float(p.z))
        with self._state_lock:
            old = self._anchor
            self._anchor = new_anchor
            self._anchor_label = self._slice_anchor_topic
            self._anchor_from_topic = True
            # topic 来的 anchor 即 GUI 自身的真值，校验天然通过。
            self._anchor_validation_ok = True
            self._anchor_validation_msg = (
                f"anchor from {self._slice_anchor_topic}"
            )
            self._anchor_validated = True
            # 重置 cycle 计数与触发去抖
            self._consecutive_ok = 0
            self._frame_count = 0
        self._anchor_validation_event.set()
        if old is None:
            self.get_logger().warn(
                f"[slice/anchor] received initial anchor: "
                f"x={new_anchor[0]:+.4f} y={new_anchor[1]:+.4f} z={new_anchor[2]:+.4f}"
            )
        else:
            d = (
                (new_anchor[0] - old[0]) ** 2
                + (new_anchor[1] - old[1]) ** 2
                + (new_anchor[2] - old[2]) ** 2
            ) ** 0.5
            self.get_logger().warn(
                f"[slice/anchor] anchor updated by GUI: "
                f"x={new_anchor[0]:+.4f} y={new_anchor[1]:+.4f} z={new_anchor[2]:+.4f} "
                f"(Δ vs prev = {d * 1000:.1f}mm)"
            )

    def _on_slice_params(self, msg: String) -> None:
        text = (getattr(msg, "data", "") or "").strip()
        if not text:
            return
        try:
            obj = json.loads(text)
        except Exception as e:
            self.get_logger().warn(f"[slice/params] bad JSON: {e}; raw={text!r}")
            return
        changed: list[str] = []
        try:
            if "step_z_m" in obj:
                new_step = float(obj["step_z_m"])
                if abs(new_step - self._step_z_m) > 1e-9:
                    changed.append(
                        f"step_z {self._step_z_m * 1000:+.2f}mm "
                        f"-> {new_step * 1000:+.2f}mm"
                    )
                    self._step_z_m = new_step
            if "depth_y_m" in obj:
                new_depth = float(obj["depth_y_m"])
                if abs(new_depth - self._depth_y_m) > 1e-9:
                    changed.append(
                        f"depth_y {self._depth_y_m * 1000:+.2f}mm "
                        f"-> {new_depth * 1000:+.2f}mm"
                    )
                    self._depth_y_m = new_depth
        except Exception as e:
            self.get_logger().warn(f"[slice/params] update failed: {e}")
            return
        if changed:
            self.get_logger().warn(
                "[slice/params] auto-synced from GUI: " + " | ".join(changed)
                + f"  (now y_tol={self._y_tol * 1000:.2f}mm)"
            )
        else:
            self.get_logger().info(
                "[slice/params] received (no override needed): "
                f"step_z={self._step_z_m * 1000:+.2f}mm "
                f"depth_y={self._depth_y_m * 1000:+.2f}mm"
            )

    def _on_slice_state(self, msg: String) -> None:
        text = (getattr(msg, "data", "") or "").strip().lower()
        if not text:
            return
        if text == "started":
            self._slice_started = True
            self._slice_started_event.set()
            self.get_logger().warn("[slice/state] GUI reports started")
        elif text in ("done", "aborted", "stopped"):
            self.get_logger().warn(f"[slice/state] GUI reports {text}")

    def _on_pose(self, msg: PoseStamped) -> None:
        p = msg.pose.position

        with self._state_lock:
            anchor = self._anchor
            anchor_from_topic = self._anchor_from_topic

        # anchor 还没到位（topic 模式且 GUI 还没点 Slice Start）：不做校验也不计 cycle
        if anchor is None:
            return
        ax, ay, az = anchor

        # 第一帧：安全校验 + 标记 anchor 已验证（anchor 来自 topic 时已经通过）
        if not self._anchor_validated:
            if anchor_from_topic or self._skip_anchor_check:
                self._anchor_validation_ok = True
                self._anchor_validation_msg = (
                    "anchor from topic (no distance check)"
                    if anchor_from_topic else "skipped"
                )
            else:
                d = ((p.x - ax) ** 2 + (p.y - ay) ** 2 + (p.z - az) ** 2) ** 0.5
                if d <= self._anchor_tol_m:
                    self._anchor_validation_ok = True
                    self._anchor_validation_msg = (
                        f"|Δ|={d * 1000:.2f}mm <= {self._anchor_tol_m * 1000:.1f}mm"
                    )
                else:
                    self._anchor_validation_ok = False
                    self._anchor_validation_msg = (
                        f"|Δ|={d * 1000:.2f}mm > {self._anchor_tol_m * 1000:.1f}mm; "
                        f"current=(x={p.x:+.4f}, y={p.y:+.4f}, z={p.z:+.4f}) "
                        f"anchor=(x={ax:+.4f}, y={ay:+.4f}, z={az:+.4f}). "
                        f"先 MoveJ 到 anchor 点再启动脚本，或用 --anchor-source topic 由 GUI 自动同步。"
                    )
            self._anchor_validated = True
            self._anchor_validation_event.set()
            if not self._anchor_validation_ok:
                return

        if self._trigger_event.is_set():
            return
        # topic 模式下，必须等 GUI 发 state="started" 后才开始计 cycle
        if self._require_started_state and not self._slice_started:
            return
        dz = p.z - az
        dy_abs = abs(p.y - ay)
        cycle_idx_f = dz / self._step_z_m
        cycle_idx = int(round(cycle_idx_f))

        ok = (cycle_idx >= self._trigger_anchor_index) and (dy_abs <= self._y_tol)
        if ok:
            self._consecutive_ok += 1
        else:
            self._consecutive_ok = 0

        self._frame_count += 1
        if (self._frame_count % 25) == 0:
            self.get_logger().info(
                f"progress: cycle_idx={cycle_idx} (frac={cycle_idx_f:+.2f}) "
                f"dz={dz * 1000:+.1f}mm |dy|={dy_abs * 1000:.1f}mm "
                f"ok_run={self._consecutive_ok}/{self._confirm_needed}"
            )

        if self._consecutive_ok >= self._confirm_needed:
            self.get_logger().warn(
                f"TRIGGER at cycle_idx={cycle_idx} "
                f"dz={dz * 1000:+.1f}mm |dy|={dy_abs * 1000:.1f}mm"
            )
            self._trigger_event.set()

    def _on_hand_status(self, msg: String) -> None:
        text = (getattr(msg, "data", "") or "").strip()
        if not text:
            return
        with self._hand_status_lock:
            self._hand_status_msgs.append(text)
            self._hand_status_evt.set()

    def wait_hand_status(
        self, expect_name: str, *, timeout_s: float
    ) -> tuple[bool, str]:
        """阻塞等右臂 GUI 回 'OK <stem>' 或 'ERR <name>:...'，匹配本次 expect_name。"""
        deadline = time.time() + float(timeout_s)
        seen_lines: list[str] = []
        target_ok_prefix = f"OK "
        target_err_prefix = f"ERR {expect_name}"
        while time.time() < deadline:
            triggered = self._hand_status_evt.wait(
                timeout=max(0.0, deadline - time.time())
            )
            if not triggered:
                break
            with self._hand_status_lock:
                pending = list(self._hand_status_msgs)
                self._hand_status_msgs.clear()
                self._hand_status_evt.clear()
            for line in pending:
                seen_lines.append(line)
                if line.startswith(target_ok_prefix):
                    stem = line[len(target_ok_prefix):].strip()
                    # OK 的 stem 可能是 'pose_005' 而 expect_name='pose_005' or '5'；
                    # 只要 stem 包含 expect 的 tail 就接受
                    expect_tail = expect_name
                    if expect_tail.startswith("pose_"):
                        expect_tail = expect_tail[5:]
                    if (
                        stem == expect_name
                        or stem.endswith(f"_{expect_tail.lstrip('0') or expect_tail}")
                        or stem == f"pose_{expect_tail}"
                        or stem.endswith(expect_tail)
                    ):
                        return True, line
                if line.startswith(target_err_prefix):
                    return False, line
        return False, f"timeout, seen={seen_lines!r}"


def run_right_sequence(
    node: HandoffNode,
    args: argparse.Namespace,
    bank: dict,
    sequence: list[tuple[str, str]],
) -> bool:
    log = node.get_logger()
    if args.dry_run:
        log.warn(
            f"[DRY RUN] would execute mixed seq on right side: {sequence}"
        )
        return True

    overall_ok = True
    for kind, value in sequence:
        if kind == "arm":
            key = resolve_arm_bank_key(bank, value)
            rec = bank.get(key) or {}
            joints = rec.get("joint_positions") or rec.get("joints")
            if not isinstance(joints, list) or len(joints) != 7:
                log.error(f"right bank entry {key!r} missing joint_positions[7], skip")
                overall_ok = False
                continue
            if not node._cli.wait_for_service(timeout_sec=5.0):
                log.error(
                    f"service {args.right_movej_srv} not available within 5s; abort"
                )
                return False
            req = MoveJoints.Request()
            req.target_joints = [float(x) for x in joints]
            req.speed = float(args.right_speed)
            req.label = f"slice_handoff:right:arm:{key}"
            log.warn(f"right ARM MoveJ -> bank_key={key} speed={req.speed:.2f}")
            future = node._cli.call_async(req)
            t0 = time.time()
            timeout_s = float(args.right_movej_timeout)
            while not future.done():
                if time.time() - t0 > timeout_s:
                    log.error(f"right MoveJ key={key} timeout after {timeout_s:.1f}s")
                    future.cancel()
                    return False
                time.sleep(0.01)
            resp = future.result()
            if resp is None or not getattr(resp, "success", False):
                msg = (
                    getattr(resp, "message", "no response") if resp else "no response"
                )
                log.error(f"right MoveJ key={key} failed: {msg}")
                return False
            log.info(f"right MoveJ key={key} done in {time.time() - t0:.2f}s")
            continue

        if kind == "hand":
            stem = value.strip()
            if not stem:
                log.error("empty hand token, skip")
                overall_ok = False
                continue
            log.warn(
                f"right HAND publish -> {node._hand_exec_topic}: {stem}"
            )
            msg = String()
            msg.data = stem
            node._hand_pub.publish(msg)
            t0 = time.time()
            ok, info = node.wait_hand_status(
                stem, timeout_s=float(args.hand_timeout)
            )
            if not ok:
                log.error(
                    f"hand pose '{stem}' failed/timeout: {info}; "
                    f"check right GUI: hand connected? pose file exists in poses/poses_o6/?"
                )
                return False
            log.info(
                f"hand pose '{stem}' applied via remote in "
                f"{time.time() - t0:.2f}s; resp={info}"
            )
            continue

        log.error(f"unknown sequence kind={kind!r} value={value!r}")
        overall_ok = False

    return overall_ok


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        description="Dual-arm slice hand-off coordinator (mixed hand+arm sequence).",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    p.add_argument(
        "--trigger-after-cycle", type=int, default=30,
        help="左臂第 N 圈刚抬刀时触发 (1-based, 默认 30)。内部换算 anchor_idx=N-1。",
    )
    p.add_argument(
        "--step-z-mm", type=float, default=-3.0,
        help="必须等于左臂 GUI 中『切片厚度 mm (Base.Z, 有符号)』",
    )
    p.add_argument(
        "--depth-y-mm", type=float, default=60.0,
        help="必须等于左臂 GUI 中『下切高度 mm (Base.Y, 有符号)』",
    )
    p.add_argument(
        "--y-tol-frac", type=float, default=0.5,
        help="|Δy| < depth_y * frac 才认为已抬回 anchor 高度",
    )
    p.add_argument(
        "--confirm-frames", type=int, default=2,
        help="连续 N 帧满足条件才触发，去抖",
    )
    p.add_argument(
        "--left-bank", type=str, default="joint_pose_bank_left.json",
        help="左臂 arm bank 文件路径（默认相对当前目录），用于读 anchor_0 的 cartesian_pose",
    )
    p.add_argument(
        "--left-anchor-key", type=str, default="2",
        help="从左臂 bank 取这条记录的 cartesian_pose 当 anchor_0（默认 '2'）",
    )
    p.add_argument(
        "--anchor-xyz", type=str, default="",
        help=(
            "手填 anchor，格式 'X,Y,Z' (m)；指定时优先级最高，覆盖从 bank 取的值"
        ),
    )
    p.add_argument(
        "--anchor-tol-mm", type=float, default=5.0,
        help="启动时实测左臂 cartesian 与 anchor 距离必须 < 此 mm，否则报错退出",
    )
    p.add_argument(
        "--no-anchor-check", action="store_true",
        help="跳过 anchor 校验（仅在你确认机器人就在 anchor 时使用）",
    )
    p.add_argument(
        "--right-bank", type=str, default="joint_pose_bank_right.json",
        help="右臂 arm bank 文件路径（默认相对当前目录）",
    )
    p.add_argument(
        "--right-poses", type=str, default="pose_005,arm:8,pose_007",
        help=(
            "混合 sequence。用 'arm:N' 表示 arm bank key，'pose_xxx'/'hand:xxx' 表示"
            "灵巧手 pose 文件名（不带 .json）。纯整数等价 'arm:N'。"
        ),
    )
    p.add_argument(
        "--right-speed", type=float, default=0.70,
        help="MoveJoints.speed (0~1)，对应 GUI 输入 70 → 0.70",
    )
    p.add_argument(
        "--right-movej-timeout", type=float, default=120.0,
        help="单次右臂 MoveJoints 服务 future 等待上限秒",
    )
    p.add_argument(
        "--right-hand-side", type=str, default=DEFAULT_RIGHT_HAND_SIDE,
        help="右臂 GUI 的 DEXBOT_HAND_SIDE（决定 hand topic 命名空间），默认 right",
    )
    p.add_argument(
        "--left-side", type=str, default=DEFAULT_LEFT_SIDE,
        help=(
            "左臂 GUI 的 DEXBOT_HAND_SIDE（决定 /<side>/slice/* 话题），默认 left"
        ),
    )
    p.add_argument(
        "--anchor-source", type=str, default="topic",
        choices=["topic", "bank", "xyz"],
        help=(
            "anchor_0 来源：topic=订阅 GUI /<left_side>/slice/anchor (推荐, 自动同步参数)；"
            "bank=从 left bank 读 (旧行为, 启动需校验距离)；xyz=用 --anchor-xyz。默认 topic。"
        ),
    )
    p.add_argument(
        "--slice-topic-timeout", type=float, default=180.0,
        help="topic 模式下，等待 GUI 发布 /<left_side>/slice/anchor 的最大秒数",
    )
    p.add_argument(
        "--hand-timeout", type=float, default=8.0,
        help="每个 hand pose 等待 'OK <name>' 反馈的超时秒",
    )
    p.add_argument(
        "--left-pose-topic", type=str, default=DEFAULT_LEFT_POSE_TOPIC,
    )
    p.add_argument(
        "--right-movej-srv", type=str, default=DEFAULT_RIGHT_MOVEJ_SRV,
    )
    p.add_argument(
        "--dry-run", action="store_true",
        help="只打印调度计划，不真的触发右臂动作。先空载验证再实跑。",
    )
    args = p.parse_args(argv)

    sequence = parse_sequence(args.right_poses)
    if not sequence:
        raise SystemExit("--right-poses 解析为空")

    bank_path = Path(args.right_bank).expanduser().resolve()
    bank = load_bank(bank_path)
    for kind, value in sequence:
        if kind == "arm":
            resolve_arm_bank_key(bank, value)

    # 解析 anchor_0：根据 --anchor-source 决定来源
    anchor_xyz: tuple[float, float, float] | None = None
    anchor_label = ""
    src = str(args.anchor_source).lower()
    if src == "xyz":
        if not args.anchor_xyz.strip():
            raise SystemExit("--anchor-source=xyz 但未提供 --anchor-xyz")
        try:
            parts = [float(s.strip()) for s in args.anchor_xyz.split(",")]
        except Exception as e:
            raise SystemExit(f"--anchor-xyz parse error: {e}")
        if len(parts) != 3:
            raise SystemExit("--anchor-xyz 需要 'X,Y,Z' 三个值")
        anchor_xyz = (parts[0], parts[1], parts[2])
        anchor_label = f"--anchor-xyz {parts}"
    elif src == "bank":
        left_bank_path = Path(args.left_bank).expanduser().resolve()
        left_bank = load_bank(left_bank_path)
        key = str(args.left_anchor_key)
        if key not in left_bank:
            raise SystemExit(
                f"left bank {left_bank_path} 没有 key={key!r}; "
                f"available={list(left_bank.keys())}"
            )
        rec = left_bank[key]
        cp = rec.get("cartesian_pose") if isinstance(rec, dict) else None
        if not isinstance(cp, dict):
            raise SystemExit(
                f"left bank {left_bank_path}[{key!r}] 缺 cartesian_pose；"
                f"该条目是手工导入的（仅 joints）？请先在 GUI 里 MoveJ 到该点然后 "
                f"'Record from current' 重存。"
            )
        pos = cp.get("position") or {}
        try:
            anchor_xyz = (float(pos["x"]), float(pos["y"]), float(pos["z"]))
        except Exception as e:
            raise SystemExit(
                f"left bank {left_bank_path}[{key!r}].cartesian_pose.position 解析失败: {e}"
            )
        frame = str(rec.get("cartesian_pose_frame") or "")
        anchor_label = f"left_bank[{key!r}] (frame={frame})"
        print(
            f"[handoff] anchor_0 from {anchor_label}: "
            f"x={anchor_xyz[0]:+.4f} y={anchor_xyz[1]:+.4f} z={anchor_xyz[2]:+.4f}",
            flush=True,
        )
    else:
        # topic：anchor 来自 GUI 广播；启动时不预设
        anchor_xyz = None
        anchor_label = (
            f"/<left_side>/slice/anchor (waiting GUI to publish; left_side={args.left_side})"
        )
        print(
            f"[handoff] anchor source = topic; "
            f"will wait for /{(args.left_side or DEFAULT_LEFT_SIDE).strip().lower()}/slice/anchor "
            f"published by GUI when you press Slice Start.",
            flush=True,
        )

    print(
        f"[handoff] right bank: {bank_path} (keys={list(bank.keys())})\n"
        f"[handoff] sequence  : {sequence}",
        flush=True,
    )

    rclpy.init()
    node = HandoffNode(args, anchor_xyz=anchor_xyz, anchor_source_label=anchor_label)
    executor = MultiThreadedExecutor(num_threads=2)
    executor.add_node(node)
    spin_thread = threading.Thread(target=executor.spin, daemon=True)
    spin_thread.start()

    if src == "topic":
        node.get_logger().info(
            f"waiting for GUI broadcast on {node._slice_anchor_topic} "
            f"(timeout={args.slice_topic_timeout:.0f}s) — 现在去左臂 GUI 点 Slice Start ..."
        )
        if not node._anchor_validation_event.wait(timeout=float(args.slice_topic_timeout)):
            node.get_logger().error(
                f"{args.slice_topic_timeout:.0f}s 内未收到 {node._slice_anchor_topic}; "
                f"确认左臂 GUI 已重启过（带 slice 广播功能）+ 已点 Slice Start。"
            )
            return 1
        node.get_logger().info(
            f"anchor synced from GUI: {node._anchor_validation_msg}; "
            f"now monitoring slice progress (Ctrl-C to abort) ..."
        )
    else:
        node.get_logger().info(
            f"waiting for left-arm cartesian topic ({args.left_pose_topic}) "
            f"to validate anchor ..."
        )
        if not node._anchor_validation_event.wait(timeout=5.0):
            node.get_logger().error(
                f"5s 内没有收到 {args.left_pose_topic}；左臂 controller 还没起？"
            )
            return 1
        if not node._anchor_validation_ok:
            node.get_logger().error(
                f"anchor 校验失败：{node._anchor_validation_msg}"
            )
            return 3
        node.get_logger().info(
            f"anchor validated: {node._anchor_validation_msg}; "
            f"now waiting for left-arm slice progress (Ctrl-C to abort) ..."
        )

    try:
        while not node._trigger_event.wait(timeout=0.2):
            if not rclpy.ok():
                node.get_logger().error("rclpy not ok, exiting")
                return 1
        ok = run_right_sequence(node, args, bank, sequence)
        if ok:
            node.get_logger().info("handoff done.")
            ret = 0
        else:
            node.get_logger().error("handoff finished with errors.")
            ret = 2
        time.sleep(0.2)
        return ret
    except KeyboardInterrupt:
        node.get_logger().info("KeyboardInterrupt, shutting down.")
        return 130
    finally:
        try:
            executor.shutdown()
        except Exception:
            pass
        try:
            node.destroy_node()
        except Exception:
            pass
        try:
            rclpy.shutdown()
        except Exception:
            pass


if __name__ == "__main__":
    raise SystemExit(main())
