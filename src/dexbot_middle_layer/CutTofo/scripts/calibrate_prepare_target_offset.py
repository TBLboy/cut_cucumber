#!/usr/bin/env python3

from __future__ import annotations

import argparse
import math
import os
import sys
from dataclasses import dataclass
from pathlib import Path

import numpy as np


STEP_TO_PROFILE = {
    "step1": "first_cut",
    "step2": "after_rotation_1",
}

STEP_VISION_OVERRIDE = {
    "step1": None,
    "step2": "phase6",
}


SCRIPT_DIR = Path(__file__).resolve().parent
CUTTOFO_ROOT = SCRIPT_DIR.parent
WS_ROOT = CUTTOFO_ROOT.parent.parent.parent
WS_SRC_ROOT = WS_ROOT / "src"
for candidate in (
    CUTTOFO_ROOT,
    CUTTOFO_ROOT / "cuttofu_skills" / "cuttofo_skill_common",
    CUTTOFO_ROOT / "cuttofu_skills" / "cuttofo_skill_tofu_prepare",
    CUTTOFO_ROOT / "cuttofu_skills" / "cuttofo_skill_interfaces",
):
    candidate_str = str(candidate)
    if candidate_str not in sys.path:
        sys.path.insert(0, candidate_str)


def _setup_lbot_python_path() -> None:
    candidates: list[Path] = []

    env_override = os.environ.get("LBOT_PYTHON_API_DIR", "").strip()
    if env_override:
        candidates.append(Path(env_override))

    candidates.append(
        WS_SRC_ROOT
        / "dexbot_bottom_layer"
        / "dexbot_bottom_layer"
        / "lbot_catch"
        / "arm_api"
        / "Python"
    )

    for candidate in candidates:
        if candidate.is_dir():
            candidate_str = str(candidate)
            if candidate_str not in sys.path:
                sys.path.insert(0, candidate_str)
            return

    raise RuntimeError("未找到 lbot Python API 路径，请设置环境变量 LBOT_PYTHON_API_DIR")


_setup_lbot_python_path()

import rclpy  # noqa: E402
from rclpy.action import ActionClient  # noqa: E402
from rclpy.node import Node  # noqa: E402

from cuttofo_skill_interfaces.action import ExecuteTofuPrepare  # noqa: E402
from cuttofo_skill_tofu_perception.tofu_perception_config import runtime_override as tofu_perception_runtime_override  # noqa: E402
from cuttofo_skill_tofu_prepare.tofu_prepare_config import get_prepare_profile  # noqa: E402
from lbot.lbot_robot import LbotArm, LbotRobot  # noqa: E402


@dataclass
class Sample:
    flange_pos: np.ndarray
    flange_rpy: np.ndarray
    flange_rot: np.ndarray


@dataclass
class PrepareOutcome:
    success: bool
    message: str
    error_code: int
    error_tag: str
    stage_path: str


class PrepareClientNode(Node):
    def __init__(self) -> None:
        super().__init__("prepare_target_offset_calibrator")
        self._client = ActionClient(self, ExecuteTofuPrepare, "/tofu_prepare/execute")

    def wait_for_server(self, timeout_s: float) -> bool:
        return bool(self._client.wait_for_server(timeout_sec=timeout_s))

    def send_prepare_goal(self, profile: str, timeout_s: float) -> PrepareOutcome:
        goal = ExecuteTofuPrepare.Goal()
        goal.profile = profile
        goal.use_vision = True
        goal.timeout_s = float(timeout_s)

        self.get_logger().info(
            f"sending prepare goal profile={profile} timeout_s={timeout_s:.1f}"
        )
        send_future = self._client.send_goal_async(goal, feedback_callback=self._on_feedback)
        rclpy.spin_until_future_complete(self, send_future)
        goal_handle = send_future.result()
        if goal_handle is None:
            return PrepareOutcome(
                success=False,
                message="prepare goal send failed",
                error_code=-1,
                error_tag="send_goal_failed",
                stage_path="prepare:send_goal",
            )
        if not goal_handle.accepted:
            return PrepareOutcome(
                success=False,
                message="prepare goal rejected",
                error_code=-1,
                error_tag="goal_rejected",
                stage_path="prepare:goal_rejected",
            )

        result_future = goal_handle.get_result_async()
        rclpy.spin_until_future_complete(self, result_future)
        wrapped = result_future.result()
        if wrapped is None:
            return PrepareOutcome(
                success=False,
                message="prepare result unavailable",
                error_code=-1,
                error_tag="result_unavailable",
                stage_path="prepare:get_result",
            )

        result = wrapped.result
        return PrepareOutcome(
            success=bool(result.success),
            message=str(result.message),
            error_code=int(result.error_code),
            error_tag=str(result.error_tag),
            stage_path=str(result.stage_path),
        )

    def _on_feedback(self, feedback_msg) -> None:
        feedback = feedback_msg.feedback
        joints = list(feedback.current_joints)
        joints_text = ""
        if joints:
            joints_text = " joints=[" + ", ".join(f"{v:.3f}" for v in joints) + "]"
        self.get_logger().info(
            f"prepare feedback stage={feedback.current_stage} progress={float(feedback.progress):.2f}{joints_text}"
        )


def apply_perception_override(
    node: Node,
    vision_override: str,
    perception_node_name: str = "tofu_perception_node",
    server_timeout_s: float = 5.0,
) -> bool:
    from rcl_interfaces.msg import Parameter, ParameterType, ParameterValue
    from rcl_interfaces.srv import SetParameters

    def _parameter_value(value):
        msg = ParameterValue()
        if isinstance(value, bool):
            msg.type = ParameterType.PARAMETER_BOOL
            msg.bool_value = value
        elif isinstance(value, int) and not isinstance(value, bool):
            msg.type = ParameterType.PARAMETER_INTEGER
            msg.integer_value = int(value)
        elif isinstance(value, float):
            msg.type = ParameterType.PARAMETER_DOUBLE
            msg.double_value = float(value)
        else:
            msg.type = ParameterType.PARAMETER_STRING
            msg.string_value = str(value)
        return msg

    try:
        override_params = tofu_perception_runtime_override(vision_override)
    except KeyError:
        node.get_logger().warn(f"Unknown vision_override={vision_override!r}, skipping")
        return False

    node_name = perception_node_name.strip()
    if not node_name.startswith("/"):
        node_name = f"/{node_name}"
    client = node.create_client(SetParameters, f"{node_name}/set_parameters")
    if not client.wait_for_service(server_timeout_s):
        node.get_logger().warn(
            f"perception node {node_name} not available for override, skipping"
        )
        return False

    params = []
    for name, value in override_params.items():
        param = Parameter()
        param.name = str(name)
        param.value = _parameter_value(value)
        params.append(param)

    req = SetParameters.Request()
    req.parameters = params
    future = client.call_async(req)
    rclpy.spin_until_future_complete(node, future)
    resp = future.result()
    if resp is None:
        node.get_logger().warn("perception override: empty response")
        return False
    failures = [r for r in resp.results if not r.successful]
    if failures:
        node.get_logger().warn(
            f"perception override: {len(failures)}/{len(resp.results)} params failed"
        )
        return False
    node.get_logger().info(
        f"applied {vision_override!r} override ({len(params)} params) to {node_name}"
    )
    return True


def arm_from_side(side: str) -> LbotArm:
    return LbotArm.LEFT_ARM if side.strip().lower() == "left" else LbotArm.RIGHT_ARM


def rpy_to_rot(roll: float, pitch: float, yaw: float) -> np.ndarray:
    cr, sr = math.cos(roll), math.sin(roll)
    cp, sp = math.cos(pitch), math.sin(pitch)
    cy, sy = math.cos(yaw), math.sin(yaw)
    return np.array(
        [
            [cy * cp, cy * sp * sr - sy * cr, cy * sp * cr + sy * sr],
            [sy * cp, sy * sp * sr + cy * cr, sy * sp * cr - cy * sr],
            [-sp, cp * sr, cp * cr],
        ],
        dtype=float,
    )


def rotation_angle_deg(r_a: np.ndarray, r_b: np.ndarray) -> float:
    r_rel = r_a.T @ r_b
    cos_theta = (np.trace(r_rel) - 1.0) / 2.0
    cos_theta = float(np.clip(cos_theta, -1.0, 1.0))
    return math.degrees(math.acos(cos_theta))


def read_sample(robot: LbotRobot, arm: LbotArm) -> Sample:
    pose = robot.get_cartesian_pose(arm)
    if not pose:
        raise RuntimeError(f"读取法兰位姿失败: {robot.get_last_error()}")
    pos, eul = pose
    flange_pos = np.array([float(pos.x), float(pos.y), float(pos.z)], dtype=float)
    flange_rpy = np.array([float(eul.x), float(eul.y), float(eul.z)], dtype=float)
    return Sample(
        flange_pos=flange_pos,
        flange_rpy=flange_rpy,
        flange_rot=rpy_to_rot(*flange_rpy),
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="标定 prepare 的 target_offset_m")
    parser.add_argument("--step", required=True, choices=sorted(STEP_TO_PROFILE))
    parser.add_argument("--ip", default=os.environ.get("DEXBOT_ROBOT_IP", "192.168.2.161"))
    parser.add_argument("--arm-side", default="right", choices=["right", "left"])
    parser.add_argument("--prepare-timeout-s", type=float, default=15.0)
    parser.add_argument("--server-timeout-s", type=float, default=10.0)
    parser.add_argument("--orientation-warn-deg", type=float, default=5.0)
    parser.add_argument("--perception-node-name", default="tofu_perception_node")
    parser.add_argument("--skip-enable-arm", action="store_true")
    return parser.parse_args()


def resolve_step_profile(step: str) -> str:
    return STEP_TO_PROFILE[step]


def vec3_from_profile(profile: dict) -> np.ndarray:
    raw = profile.get("target_offset_m", [0.0, 0.0, 0.0])
    values = list(raw) if raw is not None else [0.0, 0.0, 0.0]
    if len(values) < 3:
        values = values + [0.0] * (3 - len(values))
    return np.array([float(values[0]), float(values[1]), float(values[2])], dtype=float)


def wait_for_enter(prompt: str) -> None:
    answer = input(prompt).strip().lower()
    if answer in {"q", "quit", "exit"}:
        raise KeyboardInterrupt


def compute_recommended_offset(
    initial_offset: np.ndarray,
    before: Sample,
    after: Sample,
) -> dict[str, object]:
    delta = after.flange_pos - before.flange_pos
    final_offset = initial_offset + delta
    orientation_change_deg = rotation_angle_deg(before.flange_rot, after.flange_rot)
    return {
        "delta": delta,
        "final_offset": final_offset,
        "orientation_change_deg": orientation_change_deg,
    }


def fmt_vec(vec: np.ndarray) -> str:
    return f"[{vec[0]:+.5f}, {vec[1]:+.5f}, {vec[2]:+.5f}]"


def print_sample(title: str, sample: Sample) -> None:
    rpy_deg = np.rad2deg(sample.flange_rpy)
    print(
        f"{title}: flange_xyz={fmt_vec(sample.flange_pos)} m  "
        f"rpy_deg=[{rpy_deg[0]:+.2f}, {rpy_deg[1]:+.2f}, {rpy_deg[2]:+.2f}]"
    )


def print_report(
    *,
    step: str,
    profile_name: str,
    initial_offset: np.ndarray,
    before: Sample,
    after: Sample,
    result: dict[str, object],
    orientation_warn_deg: float,
) -> None:
    delta = np.asarray(result["delta"], dtype=float)
    final_offset = np.asarray(result["final_offset"], dtype=float)
    orientation_change_deg = float(result["orientation_change_deg"])

    print("\n=== 标定结果 ===")
    print(f"step alias: {step}")
    print(f"prepare profile: {profile_name}")
    print(f"initial target_offset_m: {fmt_vec(initial_offset)}")
    print(f"before flange_xyz:      {fmt_vec(before.flange_pos)} m")
    print(f"after flange_xyz:       {fmt_vec(after.flange_pos)} m")
    print(f"delta_m:                {fmt_vec(delta)}")
    print(f"recommended target_offset_m: {fmt_vec(final_offset)}")
    print(f"orientation change: {orientation_change_deg:.3f} deg")
    if orientation_change_deg > orientation_warn_deg:
        print(
            "警告: 本次拖动前后姿态变化较大，当前算法默认主要修正平移误差，"
            "建议检查这次拖动是否引入了明显转动。"
        )


def main() -> int:
    args = parse_args()
    step = args.step
    profile_name = resolve_step_profile(step)
    profile = get_prepare_profile(profile_name)
    initial_offset = vec3_from_profile(profile)
    arm = arm_from_side(args.arm_side)
    robot = LbotRobot(args.ip)

    print(f"连接机器人: {args.ip} arm={args.arm_side}")
    if not robot.connect():
        print(f"连接失败: {robot.get_last_error()}")
        return 1

    rclpy.init(args=None)
    node = PrepareClientNode()

    try:
        if not args.skip_enable_arm:
            try:
                robot.enable_arm(arm, True)
            except Exception:
                pass

        print("\n操作说明:")
        print(f"- 目标 step: {step} -> {profile_name}")
        print(f"- 当前初始 target_offset_m: {fmt_vec(initial_offset)}")
        print("- 脚本会先自动触发一次 prepare")
        print("- prepare 成功后会记录拖动前法兰位姿")
        print("- 然后请你用自己的 GUI 手动拖动机械臂，把刀刃中心拖到理想目标点")
        print("- 完成后回到本终端按回车，脚本会记录拖动后法兰位姿并给出最终推荐 target_offset_m")
        print("- 任意输入阶段都可以输入 q 退出")

        if not node.wait_for_server(args.server_timeout_s):
            print(
                f"未在 {args.server_timeout_s:.1f}s 内等到 /tofu_prepare/execute，"
                "请先启动 prepare server。"
            )
            return 2

        vision_override = STEP_VISION_OVERRIDE.get(step)
        if vision_override:
            print(f"\n应用 perception override: {vision_override}")
            apply_perception_override(
                node,
                vision_override,
                perception_node_name=args.perception_node_name,
            )

        wait_for_enter("\n按回车开始执行 prepare... ")
        prepare_outcome = node.send_prepare_goal(profile_name, args.prepare_timeout_s)
        if not prepare_outcome.success:
            print("prepare 执行失败:")
            print(f"  message: {prepare_outcome.message}")
            print(f"  error_code: {prepare_outcome.error_code}")
            print(f"  error_tag: {prepare_outcome.error_tag}")
            print(f"  stage_path: {prepare_outcome.stage_path}")
            return 3

        print("prepare 执行成功，开始采集拖动前法兰位姿。")
        before = read_sample(robot, arm)
        print_sample("before", before)

        wait_for_enter("\n请手动拖动到理想目标点，完成后按回车采集 after... ")
        after = read_sample(robot, arm)
        print_sample("after", after)

        result = compute_recommended_offset(initial_offset, before, after)
        print_report(
            step=step,
            profile_name=profile_name,
            initial_offset=initial_offset,
            before=before,
            after=after,
            result=result,
            orientation_warn_deg=float(args.orientation_warn_deg),
        )
        return 0
    except KeyboardInterrupt:
        print("\n已退出。")
        return 130
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
        robot.disconnect()


if __name__ == "__main__":
    raise SystemExit(main())
