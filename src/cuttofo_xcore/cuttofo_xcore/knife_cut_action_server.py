from __future__ import annotations

import logging
import time

from rclpy.action import ActionServer, CancelResponse, GoalResponse
from rclpy.node import Node

from cuttofo_lbot_interfaces.action import ExecuteKnifeCut
from cuttofo_xcore.config_loader import get_arm_config
from cuttofo_xcore.cut_trajectory import (
    CutTrajectoryConfig,
    build_cut_waypoints,
    matrix16_to_pose,
    pose6_to_matrix16,
)
from cuttofo_xcore.xcore_arm_adapter import XcoreArmAdapter

logger = logging.getLogger(__name__)


def _phase_config(config: dict, phase_name: str) -> dict:
    cutting = config.get("cutting", {})
    return dict(cutting.get(phase_name, {}))


class KnifeCutActionServer(Node):
    def __init__(self):
        super().__init__("knife_cut_action_server")

        arm_cfg = get_arm_config()
        self._arm_side = arm_cfg["side"]
        self._arm_namespace = arm_cfg["namespace"]
        self._config = arm_cfg.get("config", {})

        self.declare_parameter("arm_namespace", self._arm_namespace)
        self.declare_parameter("phase3_name", "phase3_first_cut")
        self.declare_parameter("phase4_name", "phase4_return_to_prepare")
        self.declare_parameter("phase5_name", "phase5_second_cut")
        self.declare_parameter("service_timeout_s", 120.0)

        self._arm: XcoreArmAdapter | None = None

        self._action_server = ActionServer(
            self,
            ExecuteKnifeCut,
            "/execute_knife_cut",
            execute_callback=self._execute_callback,
            goal_callback=self._goal_callback,
            cancel_callback=self._cancel_callback,
        )

        self.get_logger().info("KnifeCutActionServer ready")

    def _goal_callback(self, goal_request):
        return GoalResponse.ACCEPT

    def _cancel_callback(self, goal_handle):
        return CancelResponse.ACCEPT

    def _get_arm(self) -> XcoreArmAdapter | None:
        if self._arm is not None and self._arm.connected:
            return self._arm
        ns = self.get_parameter("arm_namespace").value
        self._arm = XcoreArmAdapter(self, namespace=ns, arm_side=self._arm_side)
        if not self._arm.connect():
            self._arm = None
            return None
        return self._arm

    def _current_phase_cfg(self, phase_name: str) -> dict:
        if phase_name == "PHASE_4_ROTATE_TOFU":
            return _phase_config(self._config, self.get_parameter("phase4_name").value)
        if phase_name == "PHASE_5_SECOND_CUT":
            phase_cfg = _phase_config(self._config, self.get_parameter("phase5_name").value)
            reuse_phase = str(phase_cfg.get("reuse_phase", "")).strip()
            if reuse_phase:
                reused = _phase_config(self._config, reuse_phase)
                reused.update({k: v for k, v in phase_cfg.items() if k in (
                    "prefer_rt_impedance",
                    "fallback_to_rt_position",
                    "stiffness",
                )})
                return reused
            return phase_cfg
        return _phase_config(self._config, self.get_parameter("phase3_name").value)

    def _phase4_waypoints(self, anchor_mat: list[float], phase_cfg: dict) -> list:
        source_phase = str(phase_cfg.get("source_phase", "phase3_first_cut"))
        source_cfg = _phase_config(self._config, source_phase)
        cycles = max(1, int(source_cfg.get("cycles", 1)))
        dx = -float(cycles - 1) * float(source_cfg.get("step_x", 0.0))
        dy = -float(cycles - 1) * float(source_cfg.get("step_y", 0.0))
        dz = -float(cycles - 1) * float(source_cfg.get("step_z", 0.0))

        target = list(anchor_mat)
        target[3] += dx
        target[7] += dy
        target[11] += dz
        self.get_logger().info(
            "Phase4 return-to-prepare: source=%s cycles=%d offset=(%.4f, %.4f, %.4f)m",
            source_phase,
            cycles,
            dx,
            dy,
            dz,
        )
        return [matrix16_to_pose(target)]

    def _build_cfg(self, phase_cfg: dict, use_impedance: bool) -> CutTrajectoryConfig:
        stiffness = list(phase_cfg.get("stiffness", [])) if use_impedance else []
        if use_impedance and not stiffness:
            stiffness = [3000.0, 3000.0, 3000.0, 300.0, 300.0, 300.0]
        return CutTrajectoryConfig(
            cycles=int(phase_cfg.get("cycles", 1)),
            cut_direction=str(phase_cfg.get("cut_direction", "base_y")),
            cut_move_m=float(phase_cfg.get("cut_move", 0.02)),
            cut_drag_x_m=float(phase_cfg.get("cut_drag_x", 0.0)),
            cut_drag_mode=str(phase_cfg.get("cut_drag_mode", "linear")),
            cut_drag_osc_m=float(phase_cfg.get("cut_drag_osc", 0.0)),
            cut_drag_osc_cycles=int(phase_cfg.get("cut_drag_osc_cycles", 0)),
            press_normal_m=float(phase_cfg.get("press_normal", 0.0)),
            press_normal_duration_s=float(phase_cfg.get("press_normal_duration_s", 0.35)),
            retract_normal_duration_s=float(phase_cfg.get("retract_normal_duration_s", 0.35)),
            cut_duration_s=float(phase_cfg.get("cut_duration_s", 0.30)),
            return_duration_s=float(phase_cfg.get("return_duration_s", 0.30)),
            step_x_m=float(phase_cfg.get("step_x", 0.0)),
            step_y_m=float(phase_cfg.get("step_y", 0.0)),
            step_z_m=float(phase_cfg.get("step_z", 0.0)),
            step_duration_s=float(phase_cfg.get("step_duration_s", 1.0)),
            between_s=float(phase_cfg.get("between_s", 0.0)),
            end_hold_s=float(phase_cfg.get("end_hold_s", 0.0)),
            duration_s=float(phase_cfg.get("duration_s", 0.0)),
            speed_scale=float(phase_cfg.get("speed_scale", 1.0)),
            max_linear_velocity=float(phase_cfg.get("max_linear_velocity", 0.05)),
            max_acceleration=float(phase_cfg.get("max_acceleration", 0.35)),
            max_angular_velocity=float(phase_cfg.get("max_angular_velocity", 0.5)),
            use_impedance=use_impedance,
            stiffness=stiffness,
        )

    def _rt_params(self, phase_cfg: dict, use_impedance: bool) -> dict:
        stiffness = list(phase_cfg.get("stiffness", [])) if use_impedance else []
        if use_impedance and not stiffness:
            stiffness = [3000.0, 3000.0, 3000.0, 300.0, 300.0, 300.0]
        return {
            "duration_s": float(phase_cfg.get("duration_s", 0.0)),
            "speed_scale": float(phase_cfg.get("speed_scale", 1.0)),
            "max_linear_velocity": float(phase_cfg.get("max_linear_velocity", 0.05)),
            "max_acceleration": float(phase_cfg.get("max_acceleration", 0.35)),
            "max_angular_velocity": float(phase_cfg.get("max_angular_velocity", 0.5)),
            "stiffness": stiffness,
        }

    def _execute_once(self, arm: XcoreArmAdapter, phase_name: str, use_impedance: bool, goal_handle, feedback):
        phase_cfg = self._current_phase_cfg(phase_name)
        flange_pos, flange_eul = arm.get_flange_pose() or (None, None)
        if flange_pos is None or flange_eul is None:
            return False, "Failed to read current flange pose", 0, 0.0

        anchor_mat = pose6_to_matrix16([
            float(flange_pos[0]),
            float(flange_pos[1]),
            float(flange_pos[2]),
            float(flange_eul[0]),
            float(flange_eul[1]),
            float(flange_eul[2]),
        ])
        if phase_name == "PHASE_4_ROTATE_TOFU":
            waypoints = self._phase4_waypoints(anchor_mat, phase_cfg)
            rt_params = self._rt_params(phase_cfg, use_impedance=use_impedance)
        else:
            cfg = self._build_cfg(phase_cfg, use_impedance=use_impedance)
            waypoints16 = build_cut_waypoints(anchor_mat, cfg)
            waypoints = [matrix16_to_pose(m) for m in waypoints16]
            rt_params = {
                "duration_s": cfg.duration_s,
                "speed_scale": cfg.speed_scale,
                "max_linear_velocity": cfg.max_linear_velocity,
                "max_acceleration": cfg.max_acceleration,
                "max_angular_velocity": cfg.max_angular_velocity,
                "stiffness": cfg.stiffness,
            }

        feedback.waypoint_index = 0
        feedback.waypoint_count = len(waypoints)
        goal_handle.publish_feedback(feedback)

        start = time.time()
        resp = arm.move_rt_cartesian_path(
            waypoints,
            duration_s=rt_params["duration_s"],
            speed_scale=rt_params["speed_scale"],
            max_linear_velocity=rt_params["max_linear_velocity"],
            max_acceleration=rt_params["max_acceleration"],
            max_angular_velocity=rt_params["max_angular_velocity"],
            use_impedance=use_impedance,
            stiffness=rt_params["stiffness"],
            timeout_s=float(self.get_parameter("service_timeout_s").value),
        )
        elapsed = time.time() - start
        feedback.waypoint_index = len(waypoints)
        feedback.waypoint_count = len(waypoints)
        feedback.progress = 1.0 if resp is not None and resp.success else feedback.progress
        goal_handle.publish_feedback(feedback)
        if resp is None:
            return False, "move_rt_cartesian_path timed out", len(waypoints), elapsed
        if not resp.success:
            return False, resp.message, resp.executed_steps, elapsed
        return True, resp.message or "Success", resp.executed_steps, elapsed

    def _execute_callback(self, goal_handle):
        goal = goal_handle.request
        result = ExecuteKnifeCut.Result()
        feedback = ExecuteKnifeCut.Feedback()

        arm = self._get_arm()
        if arm is None:
            result.success = False
            result.message = "Failed to connect to xCore services"
            goal_handle.abort()
            return result

        phase_name = goal.phase_name.strip()
        if phase_name not in ("PHASE_3_FIRST_CUT", "PHASE_4_ROTATE_TOFU", "PHASE_5_SECOND_CUT"):
            result.success = False
            result.message = f"Unsupported phase: {phase_name}"
            goal_handle.abort()
            return result

        if not arm.enable_arm(True):
            result.success = False
            result.message = "Failed to enable arm"
            goal_handle.abort()
            return result

        feedback.current_phase = phase_name
        feedback.progress = 0.05
        feedback.waypoint_index = 0
        goal_handle.publish_feedback(feedback)

        phase_cfg = self._current_phase_cfg(phase_name)
        prefer_impedance = bool(phase_cfg.get("prefer_rt_impedance", True))
        fallback_to_position = bool(phase_cfg.get("fallback_to_rt_position", True))

        attempts = [True, False] if prefer_impedance and fallback_to_position else [prefer_impedance]
        last_msg = ""
        last_count = 0
        last_elapsed = 0.0
        for use_impedance in attempts:
            feedback.current_phase = f"{phase_name}:{'impedance' if use_impedance else 'position'}"
            feedback.progress = 0.15 if use_impedance else 0.65
            goal_handle.publish_feedback(feedback)
            ok, msg, count, elapsed = self._execute_once(arm, phase_name, use_impedance, goal_handle, feedback)
            last_msg, last_count, last_elapsed = msg, count, elapsed
            if ok:
                result.success = True
                result.message = msg
                result.executed_waypoints = count
                result.elapsed_s = elapsed
                goal_handle.succeed()
                return result

        result.success = False
        result.message = last_msg or "Knife cut failed"
        result.executed_waypoints = last_count
        result.elapsed_s = last_elapsed
        goal_handle.abort()
        return result


def main(args=None):
    import rclpy

    rclpy.init(args=args)
    node = KnifeCutActionServer()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
