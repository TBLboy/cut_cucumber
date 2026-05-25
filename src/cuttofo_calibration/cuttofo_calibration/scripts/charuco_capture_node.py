#!/usr/bin/env python3
"""Capture ChArUco hand-eye observations.

Interactive tool:
- subscribes to RGB + camera_info
- detects ChArUco board continuously
- reads xCore TCP pose/joints on capture
- captures multiple valid frames for each robot pose
- writes observations.json + raw images + per-frame detections under a run dir

Controls:
    SPACE -> capture one sample (N valid frames at current robot pose)
    s     -> save observations.json
    q/ESC -> quit
"""

from __future__ import annotations

import argparse
import logging
import os
import time

import cv2
import numpy as np
import rclpy
from cv_bridge import CvBridge
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node
from sensor_msgs.msg import CameraInfo, Image

from cuttofo_calibration.business.board_config import load_board_config, get_default_board_path
from cuttofo_calibration.business.charuco_detector import CharucoDetector
from cuttofo_calibration.business.observation_models import SampleEnvelope, save_observations_json
from cuttofo_calibration.business.run_manager import RunManager
from cuttofo_calibration.business.xcore_drag_controller import XcoreDragController

logger = logging.getLogger(__name__)


class CharucoHandeyeCaptureNode(Node):
    def __init__(self, args):
        super().__init__("charuco_handeye_capture")
        self._args = args
        self._bridge = CvBridge()
        self._board_cfg = load_board_config(args.board or get_default_board_path())
        self._detector = CharucoDetector(self._board_cfg)

        self._arm = XcoreDragController(host=args.arm_ip, arm=args.arm_side)
        self._arm.connect()

        self._run = RunManager(runs_root=args.output_dir)
        self._run_dir = self._run.start_run(
            description="charuco_handeye_capture",
            arm_side=args.arm_side,
            arm_ip=args.arm_ip,
        )
        self._run.save_board_snapshot(self._board_cfg)

        self._latest_image: np.ndarray | None = None
        self._latest_vis: np.ndarray | None = None
        self._latest_obs = None
        self._camera_matrix: np.ndarray | None = None
        self._dist_coeffs: np.ndarray | None = None
        self._samples: list[SampleEnvelope] = []
        self._frame_counter = 0

        self._sub_img = self.create_subscription(Image, args.image_topic, self._on_image, 10)
        self._sub_info = self.create_subscription(CameraInfo, args.camera_info_topic, self._on_info, 10)

        self.get_logger().info("ChArUco hand-eye capture started")
        self.get_logger().info("Output run dir: %s", self._run_dir)

    @property
    def latest_vis(self):
        return self._latest_vis

    def _on_info(self, msg: CameraInfo):
        if self._camera_matrix is None:
            self._camera_matrix = np.array(msg.k, dtype=float).reshape(3, 3)
            self._dist_coeffs = np.array(msg.d, dtype=float).ravel()
            self._detector.set_intrinsics(self._camera_matrix, self._dist_coeffs)
            self._run.save_camera_intrinsics(
                self._camera_matrix.tolist(),
                self._dist_coeffs.tolist(),
                reprojection_error_px=0.0,
            )
            self.get_logger().info("Camera info received and detector initialized")

    def _on_image(self, msg: Image):
        try:
            img = self._bridge.imgmsg_to_cv2(msg, desired_encoding="bgr8")
            self._latest_image = img
            if not self._detector.is_ready():
                vis = img.copy()
                cv2.putText(vis, "WAITING CAMERA INFO", (20, 40),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 165, 255), 2)
                self._latest_vis = vis
                return
            obs = self._detector.detect(img)
            self._latest_obs = obs
            self._latest_vis = self._detector.draw_detections(img, obs)
        except Exception as e:
            self.get_logger().error(f"image callback failed: {e}")

    def capture_sample(self) -> bool:
        if self._latest_image is None or not self._detector.is_ready():
            self.get_logger().warning("No image or camera info yet")
            return False

        pose = self._arm.get_pose()
        if pose is None:
            self.get_logger().warning("Cannot read TCP pose")
            return False
        tcp_pos, tcp_rpy = pose
        joints = self._arm.get_joints() or ()

        sample_index = len(self._samples) + 1
        frames = []
        frames_total = 0
        started = time.monotonic()

        self.get_logger().info(
            "Capturing sample %d: target valid frames=%d, timeout=%.1fs",
            sample_index,
            self._args.frames_per_sample,
            self._args.capture_timeout_s,
        )

        while len(frames) < self._args.frames_per_sample:
            if time.monotonic() - started > self._args.capture_timeout_s:
                break
            img = None if self._latest_image is None else self._latest_image.copy()
            if img is None:
                time.sleep(0.03)
                continue
            frames_total += 1
            obs = self._detector.detect(img)
            obs.frame_index = self._frame_counter
            self._frame_counter += 1
            if (
                obs.num_charuco_corners >= self._board_cfg.min_charuco_corners_per_frame
                and obs.T_cam_board is not None
                and (obs.pnp_reprojection_error_px < 0
                     or obs.pnp_reprojection_error_px <= self._board_cfg.max_pnp_reprojection_error_px)
            ):
                frame_idx = len(frames)
                frames.append(obs)
                raw_path = os.path.join(
                    self._run_dir,
                    "raw_images",
                    f"S{sample_index:03d}_F{frame_idx:03d}.png",
                )
                cv2.imwrite(raw_path, img)
                self._run.save_frame_detection(sample_index, frame_idx, obs.to_dict())
            time.sleep(1.0 / max(1.0, self._args.capture_fps_limit))

        envelope = SampleEnvelope(
            sample_index=sample_index,
            tcp_position=tuple(float(x) for x in tcp_pos),
            tcp_rpy=tuple(float(x) for x in tcp_rpy),
            joint_angles=tuple(float(x) for x in joints),
            frames=frames,
            frames_total=frames_total,
            frames_used=len(frames),
        )

        if len(frames) < self._args.min_valid_frames:
            self.get_logger().warning(
                "Sample %d rejected: valid_frames=%d < %d",
                sample_index,
                len(frames),
                self._args.min_valid_frames,
            )
            return False

        self._samples.append(envelope)
        self._run.save_robot_pose(
            sample_index,
            list(envelope.tcp_position),
            list(envelope.tcp_rpy),
            list(envelope.joint_angles),
        )
        self.save_observations()
        mean_reproj = np.mean([f.pnp_reprojection_error_px for f in frames if f.pnp_reprojection_error_px >= 0])
        self.get_logger().info(
            "Sample %d accepted: frames=%d/%d mean_reproj=%.3f px",
            sample_index,
            len(frames),
            frames_total,
            mean_reproj,
        )
        return True

    def save_observations(self):
        path = os.path.join(self._run_dir, "observations.json")
        save_observations_json(path, self._samples)
        self.get_logger().info("Observations saved: %s samples=%d", path, len(self._samples))


def main(args=None):
    parser = argparse.ArgumentParser(description="Capture ChArUco hand-eye observations")
    parser.add_argument("--board", default=None)
    parser.add_argument("--image-topic", default="/camera/camera/color/image_raw")
    parser.add_argument("--camera-info-topic", default="/camera/camera/color/camera_info")
    parser.add_argument("--arm-ip", default="192.168.2.161")
    parser.add_argument("--arm-side", default="right", choices=["right", "left"])
    parser.add_argument("--output-dir", default="runs")
    parser.add_argument("--frames-per-sample", type=int, default=20)
    parser.add_argument("--min-valid-frames", type=int, default=10)
    parser.add_argument("--capture-timeout-s", type=float, default=4.0)
    parser.add_argument("--capture-fps-limit", type=float, default=15.0)
    parsed = parser.parse_args(args=args)

    rclpy.init(args=args)
    node = None
    try:
        node = CharucoHandeyeCaptureNode(parsed)
        executor = MultiThreadedExecutor()
        executor.add_node(node)
        import threading
        spin_thread = threading.Thread(target=executor.spin, daemon=True)
        spin_thread.start()

        cv2.namedWindow("charuco_capture", cv2.WINDOW_NORMAL)
        cv2.resizeWindow("charuco_capture", 960, 720)
        print("Controls: SPACE=capture sample, s=save, q/ESC=quit")
        while rclpy.ok():
            vis = node.latest_vis
            if vis is not None:
                cv2.imshow("charuco_capture", vis)
            key = cv2.waitKey(20) & 0xFF
            if key in (ord('q'), 27):
                break
            elif key == ord(' '):
                node.capture_sample()
            elif key == ord('s'):
                node.save_observations()
    finally:
        cv2.destroyAllWindows()
        if node is not None:
            node.save_observations()
            node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    main()
