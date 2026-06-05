"""
5-stage sauce pouring workflow for left arm.

Stages:
  A. Grasp bottle (replay teach trajectory)
  B-a. Lift vertically (Cartesian move along base Y-)
  B-b. Move to pouring pose (live plate center + SDK IK + MoveJ)
  C. Squeeze sauce (O6 periodic squeeze-release cycles)
  D. Return bottle (reverse replay teach trajectory + release)
  E. Retreat along base -X, lift again (repeat B-a), then return to prepare/home pose
"""

import json
import logging
import time
from typing import Optional, Tuple

from dexbot_bottom_layer.lbot_catch.arm_api.Python.lbot.lbot_api import LbotPosition, LbotEuler

import numpy as np

from cuttofo_skill_common.arm.xcore_direct_executor import XcoreDirectExecutor
from cuttofo_skill_common.geometry.dual_arm_transform import right_base_point_to_left
from cuttofo_skill_common.config.loader import get_arm_config
from cuttofo_skill_pick_place.pick_place_perception import PlatePerceptionLock

from cuttofo_skill_sauce_pour.sauce_pour_hand import apply_o6_pose

from cuttofo_skill_sauce_pour.flange_pose_candidates import (
    parse_flange_pose_candidates,
    select_pour_flange_pose,
)

logger = logging.getLogger(__name__)


def _valid_hand6(values) -> bool:
    return isinstance(values, (list, tuple)) and len(values) == 6


def _vec3(val, default):
    """Convert config value to 3-element numpy array."""
    if val is None or not val:
        return np.array(default, dtype=float)
    return np.array(val[:3], dtype=float)


class SaucePourWorkflow:
    """5-stage sauce pouring workflow."""

    def __init__(
        self,
        executor: XcoreDirectExecutor,
        plate_perception: PlatePerceptionLock,
        config: dict,
        arm_side: str = "left",
    ):
        self.executor = executor
        self.plate_perception = plate_perception
        self.config = config
        self.arm_side = arm_side
        self.arm_cfg = get_arm_config(arm_side)
        self._joints_at_lift_height: Optional[np.ndarray] = None

    def _log_info(self, msg: str) -> None:
        log = getattr(self.executor, "_log", None)
        if log is not None:
            log.info(msg)
        else:
            logger.info(msg)

    def _log_error(self, msg: str) -> None:
        log = getattr(self.executor, "_log", None)
        if log is not None:
            log.error(msg)
        else:
            logger.error(msg)

    def _log_step(self, stage: str, msg: str) -> None:
        self._log_info(f"[{stage}] {msg}")

    @staticmethod
    def _load_arm_waypoints(config: dict) -> list:
        cfg_a = config.get("phase_a", {})
        traj_cfg = cfg_a.get("arm_trajectory", {})
        if traj_cfg.get("source") == "file":
            file_path = str(traj_cfg.get("file_path", "")).strip()
            if file_path:
                with open(file_path, "r", encoding="utf-8") as fh:
                    traj_data = json.load(fh)
                waypoints = traj_data.get("waypoints", [])
                if waypoints:
                    return waypoints
        return list(traj_cfg.get("waypoints", []) or [])

    def stage_a_grasp_bottle(self, use_teach_trajectory=True) -> Tuple[bool, str]:
        """
        Stage A: Grasp bottle via teach trajectory replay.

        Returns:
            (success, detail_message)
        """
        try:
            cfg_a = self.config.get("phase_a", {})
            traj_cfg = cfg_a.get("arm_trajectory", {})
            waypoints = self._load_arm_waypoints(self.config)

            if not waypoints:
                return False, "No teach trajectory waypoints found"

            hand_cfg = self.config.get("hand", {})
            settle = float(hand_cfg.get("settle_sec", 0.3))

            self._log_step("A", f"start grasp replay ({len(waypoints)} waypoints)")

            # 1) 回放前先让灵巧手到准备抓取姿态
            prepare_angle = hand_cfg.get("prepare_angle", [])
            prepare_torque = hand_cfg.get("prepare_torque", [])
            if prepare_angle and len(prepare_angle) == 6:
                self._log_step("A", "O6 → prepare pose")
                if not apply_o6_pose(
                    self.executor, prepare_angle, prepare_torque, settle_sec=settle
                ):
                    detail = self.executor.last_error or "O6 set_angles failed"
                    return False, f"Failed to set O6 prepare pose before replay ({detail})"

            # 2) 回放机械臂轨迹到抓取点
            joint_vel = float(traj_cfg.get("joint_velocity", 0.3))
            for idx, wp in enumerate(waypoints):
                self._log_step("A", f"MoveJ waypoint {idx + 1}/{len(waypoints)}")
                target_joints = np.array(wp, dtype=float)
                if not self.executor.move_to_joints(target_joints, speed=joint_vel):
                    detail = self.executor.last_error or "move_to_joints failed"
                    return False, f"Trajectory replay failed at waypoint {idx + 1}: {detail}"
                time.sleep(0.05)

            # 3) 到达抓取点：轻力闭合（力矩 10，不再在此加大）
            grasp_angle = hand_cfg.get("grasp_angle", [])
            grasp_torque = hand_cfg.get("grasp_torque", [])

            if grasp_angle and len(grasp_angle) == 6:
                self._log_step("A", "O6 → grasp (light close)")
                if not apply_o6_pose(
                    self.executor, grasp_angle, grasp_torque, settle_sec=settle
                ):
                    return False, "Failed to set O6 grasp pose"

            self._log_step("A", "done — bottle grasped")
            return True, "Bottle grasped successfully"

        except Exception as e:
            logger.error(f"Stage A error: {e}")
            return False, str(e)

    def stage_b_a_lift(self) -> Tuple[bool, str]:
        """
        Stage B-a: Lift vertically along base Y-.

        Returns:
            (success, detail_message)
        """
        try:
            cfg_b_a = self.config.get("phase_b_a", {})
            lift_dist = float(cfg_b_a.get("lift_distance_m", 0.10))
            lift_speed = float(cfg_b_a.get("lift_speed", 0.1))

            flange_pos, flange_eul = self.executor.get_flange_pose(force_fresh=True)
            if flange_pos is None or flange_eul is None:
                return False, "Failed to read current flange pose"

            target_pos = np.array(flange_pos, dtype=float)
            target_pos[1] -= lift_dist
            self._log_step(
                "B-a",
                f"flange lift base Y- {lift_dist * 1000:.0f}mm: "
                f"({flange_pos[0]:.4f},{flange_pos[1]:.4f},{flange_pos[2]:.4f}) → "
                f"({target_pos[0]:.4f},{target_pos[1]:.4f},{target_pos[2]:.4f}) "
                f"speed={lift_speed}",
            )

            if not self.executor._robot.move_to_pose_target(
                self.executor._arm,
                LbotPosition(float(target_pos[0]), float(target_pos[1]), float(target_pos[2])),
                LbotEuler(float(flange_eul[0]), float(flange_eul[1]), float(flange_eul[2])),
                speed=lift_speed,
            ):
                detail = self.executor.last_error or "move_to_pose_target failed"
                return False, f"Lift movement failed: {detail}"

            joints_after = self.executor.get_joints(force_fresh=True)
            if joints_after is not None:
                self._joints_at_lift_height = np.array(joints_after, dtype=float)

            self._log_step("B-a", f"done — lifted {lift_dist * 1000:.1f}mm along base Y-")
            return True, f"Lifted {lift_dist * 1000:.1f}mm"

        except Exception as e:
            logger.error(f"Stage B-a error: {e}")
            return False, str(e)

    def _move_flange_in_base(
        self,
        dx: float,
        dy: float,
        dz: float,
        *,
        speed: float,
    ) -> Tuple[bool, str]:
        """Move flange by a delta in left-arm base frame (keeping orientation)."""
        flange_pos, flange_eul = self.executor.get_flange_pose(force_fresh=True)
        if flange_pos is None or flange_eul is None:
            return False, "Failed to read current flange pose"

        target_pos = np.array(flange_pos, dtype=float) + np.array([dx, dy, dz], dtype=float)
        if not self.executor._robot.move_to_pose_target(
            self.executor._arm,
            LbotPosition(float(target_pos[0]), float(target_pos[1]), float(target_pos[2])),
            LbotEuler(float(flange_eul[0]), float(flange_eul[1]), float(flange_eul[2])),
            speed=speed,
        ):
            return False, "Flange base-frame move failed"

        return True, (
            f"Moved flange by base delta "
            f"[{dx:.4f}, {dy:.4f}, {dz:.4f}] m"
        )

    def stage_e_retreat_back(self) -> Tuple[bool, str]:
        """Stage E pre-step: retreat hand along base -X before lift."""
        try:
            cfg_e = self.config.get("phase_e", {})
            retreat_dist = float(cfg_e.get("retreat_distance_m", 0.10))
            retreat_speed = float(cfg_e.get("retreat_speed", cfg_e.get("joint_speed", 0.3)))
            ok, detail = self._move_flange_in_base(
                -retreat_dist, 0.0, 0.0, speed=retreat_speed
            )
            if not ok:
                return False, detail
            return True, f"Retreated {retreat_dist * 1000:.1f}mm along base -X"
        except Exception as e:
            logger.error(f"Stage E retreat error: {e}")
            return False, str(e)

    def stage_b_b_pour_pose(self, use_vision=True) -> Tuple[bool, str]:
        """
        Stage B-b: Move to pouring pose (live plate center + IK solve flange target).

        Returns:
            (success, detail_message)
        """
        try:
            cfg_b_b = self.config.get("phase_b_b", {})
            perception_cfg = self.config.get("perception", {})
            timeout = float(perception_cfg.get("timeout_s", 15.0)) if use_vision else 0.1

            if use_vision:
                keywords = str(
                    perception_cfg.get(
                        "plate_class_keywords",
                        "white dinner plate,plate,dinner plate",
                    )
                )
                topic = str(
                    perception_cfg.get(
                        "objects_with_pose_topic",
                        "/cuttofu/perception/objects_with_pose",
                    )
                )
                self._log_step(
                    "B-b",
                    f"waiting for plate lock on {topic!r} keywords={keywords!r} "
                    f"timeout={timeout:.1f}s",
                )
                plate_xyz = self.plate_perception.wait_locked(timeout)
                if plate_xyz is None:
                    diag = self.plate_perception.diagnostics_summary()
                    return False, f"Plate vision lock failed ({diag})"
                plate_center_right = np.array(plate_xyz, dtype=float)
                self._log_step(
                    "B-b",
                    "plate locked right_base="
                    f"({plate_center_right[0]:.4f}, {plate_center_right[1]:.4f}, "
                    f"{plate_center_right[2]:.4f})",
                )

                calib_file = self.config.get("transform", {}).get("left_calibration_file", "")
                plate_center_left = right_base_point_to_left(
                    plate_center_right, calib_path=calib_file if calib_file else None
                )
            else:
                return False, (
                    "Plate vision required for B-b stage "
                    "(send use_vision:=true or run full flow without replay_only)"
                )

            # TCP target = plate center + offset
            tcp_offset_cfg = cfg_b_b.get("tcp_target_offset", {})
            tcp_target = plate_center_left + np.array(
                [tcp_offset_cfg.get("x", 0.0), tcp_offset_cfg.get("y", 0.0), tcp_offset_cfg.get("z", 0.0)],
                dtype=float,
            )
            self._log_info(
                "B-b plate center left="
                f"[{plate_center_left[0]:.4f}, {plate_center_left[1]:.4f}, {plate_center_left[2]:.4f}] "
                f"tcp_target=[{tcp_target[0]:.4f}, {tcp_target[1]:.4f}, {tcp_target[2]:.4f}]"
            )

            # Flange target rotation constraint — from taught flange pose candidates
            candidates = parse_flange_pose_candidates(cfg_b_b)
            if not candidates:
                msg = "No flange_pose_candidates configured for B-b (run capture_left_flange_pose)"
                self._log_error(msg)
                return False, msg

            self._log_info(
                f"B-b selecting flange pose from {len(candidates)} candidate(s) …"
            )
            quat, diag, chosen = select_pour_flange_pose(
                executor=self.executor,
                tcp_target=tcp_target,
                candidates=candidates,
            )
            if quat is None:
                return False, f"All flange pose candidates unreachable: {diag}"

            chosen_label = chosen.label if chosen is not None else "unknown"
            self._log_info(f"B-b chosen flange pose: {chosen_label} ({diag})")

            joint_speed = float(cfg_b_b.get("joint_speed", 0.3))
            self._log_step(
                "B-b",
                f"moving to pour pose tcp=[{tcp_target[0]:.4f},{tcp_target[1]:.4f},{tcp_target[2]:.4f}] "
                f"candidate={chosen_label} speed={joint_speed}",
            )
            if not self.executor.move_to_approach_with_orientation(
                float(tcp_target[0]),
                float(tcp_target[1]),
                float(tcp_target[2]),
                quat,
                speed=joint_speed,
            ):
                detail = self.executor.last_error or "move_to_approach_with_orientation failed"
                return False, f"Move to pouring pose failed: {detail}"

            self._log_step("B-b", "done — pouring pose reached")
            return True, "Pouring pose reached"

        except Exception as e:
            logger.error(f"Stage B-b error: {e}")
            return False, str(e)

    def stage_c_squeeze(self) -> Tuple[bool, str]:
        """
        Stage C: Periodic squeeze-release on O6 hand.

        Uses squeeze_angle + pour_tight_torque for tighten,
        squeeze_release_angle + grasp_torque for release.
        """
        try:
            hand_cfg = self.config.get("hand", {})
            cycles = int(hand_cfg.get("squeeze_cycles", 3))
            interval = float(hand_cfg.get("squeeze_cycle_interval_sec", 0.5))
            settle = float(hand_cfg.get("settle_sec", 0.3))

            tight_angle = hand_cfg.get("squeeze_angle", [])
            release_angle = hand_cfg.get("squeeze_release_angle") or hand_cfg.get("grasp_angle", [])
            squeeze_torque = hand_cfg.get("pour_tight_torque", [])
            release_torque = hand_cfg.get("grasp_torque", [])

            if not (
                _valid_hand6(tight_angle)
                and _valid_hand6(release_angle)
                and _valid_hand6(squeeze_torque)
                and _valid_hand6(release_torque)
            ):
                return False, (
                    "Missing squeeze_angle / squeeze_release_angle / "
                    "pour_tight_torque / grasp_torque for squeeze cycle"
                )

            self._log_step("C", f"start squeeze ({cycles} cycles)")
            for i in range(cycles):
                self._log_step("C", f"cycle {i + 1}/{cycles} tighten")
                if not apply_o6_pose(self.executor, tight_angle, squeeze_torque, settle_sec=settle):
                    return False, f"Squeeze tighten failed at cycle {i + 1}/{cycles}"
                time.sleep(interval)

                self._log_step("C", f"cycle {i + 1}/{cycles} release")
                if not apply_o6_pose(self.executor, release_angle, release_torque, settle_sec=settle):
                    return False, f"Squeeze release failed at cycle {i + 1}/{cycles}"
                time.sleep(interval)

            self._log_step("C", "done — squeeze complete")
            return True, f"Squeezed {cycles} cycles"

        except Exception as e:
            logger.error(f"Stage C error: {e}")
            return False, str(e)

    def stage_d_return(self) -> Tuple[bool, str]:
        """
        Stage D: Return bottle — lift height → last grasp waypoint → release hand.

        1. MoveJ back to B-a lift height (saved after stage B-a)
        2. MoveJ to last teach waypoint (table grasp pose)
        3. O6 back to prepare pose (release bottle on table)
        """
        try:
            waypoints = self._load_arm_waypoints(self.config)
            if not waypoints:
                return False, "No teach trajectory waypoints for return"

            cfg_a = self.config.get("phase_a", {})
            traj_cfg = cfg_a.get("arm_trajectory", {})
            joint_vel = float(traj_cfg.get("joint_velocity", 0.3))
            hand_cfg = self.config.get("hand", {})
            settle = float(hand_cfg.get("settle_sec", 0.3))

            if self._joints_at_lift_height is None:
                return False, "B-a lift joints not recorded; run stage B-a before return"

            self._log_step("D", "MoveJ → B-a lift height")
            if not self.executor.move_to_joints(self._joints_at_lift_height, speed=joint_vel):
                return False, "Failed to return to B-a lift height"

            grasp_wp = np.array(waypoints[-1], dtype=float)
            self._log_step("D", "MoveJ → table grasp pose")
            if not self.executor.move_to_joints(grasp_wp, speed=joint_vel):
                return False, "Failed to move to table grasp pose"

            prepare_angle = hand_cfg.get("prepare_angle", [])
            prepare_torque = hand_cfg.get("prepare_torque", [])
            if not _valid_hand6(prepare_angle):
                return False, "Missing prepare_angle for bottle release"

            self._log_step("D", "O6 → prepare (release bottle)")
            if not apply_o6_pose(
                self.executor,
                prepare_angle,
                prepare_torque if _valid_hand6(prepare_torque) else None,
                settle_sec=settle,
            ):
                return False, "Failed to release bottle (prepare hand pose)"

            self._log_step("D", "done — bottle returned")
            return True, "Bottle returned and released"

        except Exception as e:
            logger.error(f"Stage D error: {e}")
            return False, str(e)

    def stage_e_home(self) -> Tuple[bool, str]:
        """
        Stage E: Retreat, lift clear of the bottle, then return to prepare/home pose.

        After stage D the arm is at the table grasp pose with the hand open.
        1. Retreat along base -X (clear the bottle horizontally)
        2. Re-use B-a vertical lift
        3. MoveJ to prepare/home
        """
        try:
            cfg_e = self.config.get("phase_e", {})
            if bool(cfg_e.get("retreat_before_lift", True)):
                retreat_dist = float(cfg_e.get("retreat_distance_m", 0.10))
                self._log_info(
                    f"E: retreating {retreat_dist * 1000:.0f}mm along base -X before lift …"
                )
                success_retreat, msg_retreat = self.stage_e_retreat_back()
                if not success_retreat:
                    return False, f"Pre-home retreat failed: {msg_retreat}"

            if bool(cfg_e.get("lift_before_home", True)):
                self._log_info("E: lifting arm before prepare (repeat B-a) …")
                success_lift, msg_lift = self.stage_b_a_lift()
                if not success_lift:
                    return False, f"Pre-home lift failed: {msg_lift}"

            home_joints_deg = cfg_e.get("home_joint_positions_deg", [])

            if not home_joints_deg or len(home_joints_deg) != 7:
                return False, "Invalid home joint positions"

            home_joints = np.deg2rad(np.array(home_joints_deg, dtype=float))
            joint_speed = float(cfg_e.get("joint_speed", 0.3))

            if not self.executor.move_to_joints(home_joints, speed=joint_speed):
                return False, "Return to home failed"

            return True, "Home pose reached"

        except Exception as e:
            logger.error(f"Stage E error: {e}")
            return False, str(e)
