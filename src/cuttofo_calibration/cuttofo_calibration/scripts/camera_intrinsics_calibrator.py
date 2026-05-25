#!/usr/bin/env python3
"""
ChArUco camera intrinsic calibrator.

Interactive ROS2 node:
- subscribes to RGB image + camera_info
- detects ChArUco corners
- captures frames on SPACE
- calibrates intrinsics with cv2.aruco.calibrateCameraCharuco
- saves results to a timestamped run directory

Controls:
    SPACE  -> capture current valid frame
    c      -> calibrate
    s      -> save current run data
    q / ESC -> quit
"""

from __future__ import annotations

import argparse
import logging
import os
import time
from dataclasses import asdict

import cv2
import cv2.aruco as aruco
import numpy as np
import rclpy
from cv_bridge import CvBridge
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node
from sensor_msgs.msg import CameraInfo, Image

from cuttofo_calibration.business.board_config import BoardConfig, load_board_config, get_default_board_path
from cuttofo_calibration.business.observation_models import (
    FrameObservation,
    SampleEnvelope,
    save_observations_json,
)
from cuttofo_calibration.business.run_manager import RunManager

logger = logging.getLogger(__name__)


class CameraIntrinsicsCalibrator(Node):
    def __init__(self, board_cfg: BoardConfig, image_topic: str, camera_info_topic: str, output_dir: str):
        super().__init__("camera_intrinsics_calibrator")
        self._bridge = CvBridge()
        self._board_cfg = board_cfg
        self._board = board_cfg.cv_board
        self._run = RunManager(runs_root=output_dir)
        self._run_dir = self._run.start_run(
            description="camera_intrinsics_calibration",
            arm_side="right",
            arm_ip="",
        )
        self._run.save_board_snapshot(board_cfg)

        self._latest_image: np.ndarray | None = None
        self._latest_info: CameraInfo | None = None
        self._latest_vis: np.ndarray | None = None
        self._camera_matrix: np.ndarray | None = None
        self._dist_coeffs: np.ndarray | None = None
        self._captured_corners: list[np.ndarray] = []
        self._captured_ids: list[np.ndarray] = []
        self._captured_sizes: list[tuple[int, int]] = []
        self._captured_frames: list[FrameObservation] = []
        self._last_calibration: dict | None = None

        self._detector_params = aruco.DetectorParameters_create()
        self._detector_params.cornerRefinementMethod = board_cfg.cv_corner_refinement

        # subscriptions
        self._sub_img = self.create_subscription(Image, image_topic, self._on_image, 10)
        self._sub_info = self.create_subscription(CameraInfo, camera_info_topic, self._on_info, 10)

        self.get_logger().info("camera_intrinsics_calibrator started")
        self.get_logger().info("Board: %s", board_cfg.summary())
        self.get_logger().info("Output run dir: %s", self._run_dir)

    def _on_info(self, msg: CameraInfo):
        if self._camera_matrix is None:
            self._camera_matrix = np.array(msg.k, dtype=float).reshape(3, 3)
            self._dist_coeffs = np.array(msg.d, dtype=float).ravel()
            self._latest_info = msg
            self.get_logger().info("Camera info received")

    def _detect_charuco(self, image: np.ndarray) -> tuple[np.ndarray | None, np.ndarray | None, float]:
        if self._camera_matrix is None:
            return None, None, -1.0

        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

        dictionary = self._board.dictionary if hasattr(self._board, "dictionary") else None
        if dictionary is None:
            dictionary = aruco.getPredefinedDictionary(aruco.DICT_4X4_50)

        corners, ids, _ = aruco.detectMarkers(gray, dictionary, parameters=self._detector_params)
        if ids is None or len(ids) == 0:
            return None, None, -1.0

        ret, charuco_corners, charuco_ids = aruco.interpolateCornersCharuco(
            corners, ids, gray, self._board, cameraMatrix=self._camera_matrix, distCoeffs=self._dist_coeffs
        )

        if charuco_corners is None or charuco_ids is None or len(charuco_ids) < self._board_cfg.min_charuco_corners_per_frame:
            return None, None, -1.0

        cc = np.asarray(charuco_corners, dtype=np.float32).reshape(-1, 2)
        ci = np.asarray(charuco_ids, dtype=np.int32).ravel()

        # reprojection is not available until we estimate pose; use fallback to save raw obs anyway
        return cc, ci, float(len(ci))

    def _on_image(self, msg: Image):
        try:
            self._latest_image = self._bridge.imgmsg_to_cv2(msg, desired_encoding="bgr8")
            cc, ci, score = self._detect_charuco(self._latest_image)
            vis = self._latest_image.copy()

            if cc is not None and ci is not None:
                for pt in cc.astype(int):
                    cv2.circle(vis, tuple(pt), 3, (0, 255, 0), -1)
                cv2.putText(vis, f"ChArUco corners: {len(ci)}", (20, 30),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            else:
                cv2.putText(vis, "NO CHARUCO", (20, 30),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

            self._latest_vis = vis
        except Exception as e:
            self.get_logger().error(f"image callback failed: {e}")

    def add_current_frame(self) -> bool:
        if self._latest_image is None or self._camera_matrix is None:
            self.get_logger().warning("No image or camera info yet")
            return False

        gray = cv2.cvtColor(self._latest_image, cv2.COLOR_BGR2GRAY)
        dictionary = self._board.dictionary if hasattr(self._board, "dictionary") else aruco.getPredefinedDictionary(aruco.DICT_4X4_50)
        corners, ids, _ = aruco.detectMarkers(gray, dictionary, parameters=self._detector_params)
        if ids is None or len(ids) == 0:
            self.get_logger().warning("No ArUco markers detected")
            return False

        ret, charuco_corners, charuco_ids = aruco.interpolateCornersCharuco(
            corners, ids, gray, self._board,
            cameraMatrix=self._camera_matrix, distCoeffs=self._dist_coeffs,
        )
        if charuco_corners is None or charuco_ids is None:
            self.get_logger().warning("No ChArUco corners interpolated")
            return False

        cc = np.asarray(charuco_corners, dtype=np.float32).reshape(-1, 2)
        ci = np.asarray(charuco_ids, dtype=np.int32).ravel()
        if len(ci) < self._board_cfg.min_charuco_corners_per_frame:
            self.get_logger().warning(
                "Too few corners: %d < %d",
                len(ci), self._board_cfg.min_charuco_corners_per_frame,
            )
            return False

        success, rvec, tvec = self._estimate_pose(cc, ci)
        reproj = self._compute_reprojection(cc, ci, rvec, tvec) if success else -1.0

        obs = FrameObservation(
            frame_index=len(self._captured_frames),
            timestamp_sec=time.time(),
            num_charuco_corners=len(ci),
            corner_ids=ci.tolist(),
            corner_pixels=cc.tolist(),
            pnp_reprojection_error_px=float(reproj),
            T_cam_board=(self._rvec_tvec_to_T(rvec, tvec).tolist() if success else None),
        )

        self._captured_frames.append(obs)
        self._captured_corners.append(cc)
        self._captured_ids.append(ci)
        self._captured_sizes.append(self._latest_image.shape[:2])

        frame_path = os.path.join(self._run_dir, "raw_images", f"frame_{len(self._captured_frames)-1:04d}.png")
        cv2.imwrite(frame_path, self._latest_image)

        det_path = self._run.save_frame_detection(
            0, len(self._captured_frames)-1,
            obs.to_dict(),
        )
        self.get_logger().info(
            "Captured frame %d: corners=%d reproj=%.3f px saved=%s",
            len(self._captured_frames)-1, len(ci), reproj, det_path,
        )
        return True

    def _estimate_pose(self, corners: np.ndarray, ids: np.ndarray):
        obj_pts = np.asarray(self._board.chessboardCorners, dtype=np.float32)
        obj = np.asarray([obj_pts[int(i)] for i in ids], dtype=np.float32)
        if len(ids) == 4:
            ret, rvec, tvec = cv2.solvePnP(obj, corners, self._camera_matrix, self._dist_coeffs,
                                           flags=cv2.SOLVEPNP_IPPE_SQUARE)
        else:
            ret, rvec, tvec = cv2.solvePnP(obj, corners, self._camera_matrix, self._dist_coeffs,
                                           flags=cv2.SOLVEPNP_ITERATIVE)
        return ret, rvec, tvec

    def _compute_reprojection(self, corners, ids, rvec, tvec) -> float:
        obj_pts = np.asarray(self._board.chessboardCorners, dtype=np.float32)
        obj = np.asarray([obj_pts[int(i)] for i in ids], dtype=np.float32)
        proj, _ = cv2.projectPoints(obj, rvec, tvec, self._camera_matrix, self._dist_coeffs)
        proj = proj.reshape(-1, 2)
        return float(np.sqrt(np.mean(np.sum((corners - proj) ** 2, axis=1))))

    @staticmethod
    def _rvec_tvec_to_T(rvec, tvec):
        R, _ = cv2.Rodrigues(rvec)
        T = np.eye(4)
        T[:3, :3] = R
        T[:3, 3] = tvec.flatten()
        return T

    def save_results(self):
        obs_path = os.path.join(self._run_dir, "observations.json")
        samples: list[SampleEnvelope] = []
        for i, obs in enumerate(self._captured_frames):
            samples.append(
                SampleEnvelope(
                    sample_index=i,
                    frames=[obs],
                    frames_total=1,
                    frames_used=1,
                )
            )
        save_observations_json(obs_path, samples)

        # save camera intrinsics snapshot if available
        if self._camera_matrix is not None and self._dist_coeffs is not None:
            self._run.save_camera_intrinsics(
                self._camera_matrix.tolist(),
                self._dist_coeffs.tolist(),
                reprojection_error_px=float(self._last_calibration.get("reprojection_error_px", 0.0))
                if self._last_calibration else 0.0,
            )

        if self._last_calibration:
            self._run.save_validation_report(
                {
                    "summary": self._last_calibration,
                }
            )

    def calibrate_intrinsics(self) -> dict | None:
        if len(self._captured_corners) < 8:
            self.get_logger().warning("Need at least 8 captured frames before calibration")
            return None

        # Use latest captured image size as calibration image size
        h, w = self._captured_sizes[-1]
        image_size = (w, h)

        # OpenCV expects list[np.ndarray] for corners and ids
        corners = [np.asarray(c, dtype=np.float32).reshape(-1, 1, 2) for c in self._captured_corners]
        ids = [np.asarray(i, dtype=np.int32).reshape(-1, 1) for i in self._captured_ids]

        flags = 0
        if self._camera_matrix is not None and self._dist_coeffs is not None:
            camera_matrix_init = self._camera_matrix.copy()
            dist_init = self._dist_coeffs.copy()
            flags |= cv2.CALIB_USE_INTRINSIC_GUESS
        else:
            fx_guess = image_size[0]
            fy_guess = image_size[0]
            camera_matrix_init = np.array(
                [[fx_guess, 0, image_size[0] / 2.0],
                 [0, fy_guess, image_size[1] / 2.0],
                 [0, 0, 1]],
                dtype=np.float64,
            )
            dist_init = np.zeros(5, dtype=np.float64)

        try:
            retval, K, dist, rvecs, tvecs = cv2.aruco.calibrateCameraCharuco(
                charucoCorners=corners,
                charucoIds=ids,
                board=self._board,
                imageSize=image_size,
                cameraMatrix=camera_matrix_init,
                distCoeffs=dist_init,
                flags=flags,
            )
        except TypeError:
            retval, K, dist, rvecs, tvecs = cv2.aruco.calibrateCameraCharuco(
                corners,
                ids,
                self._board,
                image_size,
                camera_matrix_init,
                dist_init,
                flags=flags,
            )

        self._camera_matrix = np.asarray(K, dtype=float).reshape(3, 3)
        self._dist_coeffs = np.asarray(dist, dtype=float).ravel()

        self._last_calibration = {
            "reprojection_error_px": float(retval),
            "frames_total": len(self._captured_corners),
            "frames_used": len(self._captured_corners),
            "image_width": int(image_size[0]),
            "image_height": int(image_size[1]),
            "camera_matrix": self._camera_matrix.tolist(),
            "distortion_coefficients": self._dist_coeffs.tolist(),
        }
        self.get_logger().info(
            "Intrinsic calibration done: reprojection_error=%.4f px, frames=%d",
            retval,
            len(self._captured_corners),
        )
        self._run.save_camera_intrinsics(
            self._camera_matrix.tolist(),
            self._dist_coeffs.tolist(),
            reprojection_error_px=float(retval),
        )
        return self._last_calibration

    def spin_once_gui(self) -> np.ndarray | None:
        return self._latest_vis

    @property
    def latest_vis(self):
        return self._latest_vis


def main(args=None):
    parser = argparse.ArgumentParser(description="ChArUco camera intrinsic calibrator")
    parser.add_argument("--board", default=None, help="Path to board.yaml")
    parser.add_argument("--image-topic", default="/camera/camera/color/image_raw")
    parser.add_argument("--camera-info-topic", default="/camera/camera/color/camera_info")
    parser.add_argument("--output-dir", default="runs")
    parsed = parser.parse_args(args=args)

    rclpy.init(args=args)
    node = None
    try:
        board_path = parsed.board or get_default_board_path()
        board_cfg = load_board_config(board_path)
        node = CameraIntrinsicsCalibrator(
            board_cfg,
            image_topic=parsed.image_topic,
            camera_info_topic=parsed.camera_info_topic,
            output_dir=parsed.output_dir,
        )

        executor = MultiThreadedExecutor()
        executor.add_node(node)
        import threading
        spin_thread = threading.Thread(target=executor.spin, daemon=True)
        spin_thread.start()

        cv2.namedWindow("charuco_intrinsics", cv2.WINDOW_NORMAL)
        cv2.resizeWindow("charuco_intrinsics", 960, 720)

        print("Controls: SPACE=capture, c=calibrate, s=save, q/ESC=quit")
        while rclpy.ok():
            vis = node.latest_vis
            if vis is not None:
                cv2.imshow("charuco_intrinsics", vis)
            key = cv2.waitKey(20) & 0xFF
            if key in (ord('q'), 27):
                break
            elif key == ord(' '):
                node.add_current_frame()
            elif key == ord('c'):
                result = node.calibrate_intrinsics()
                if result:
                    print(
                        f"Calibration OK: reproj={result['reprojection_error_px']:.4f}px, "
                        f"frames={result['frames_used']}"
                    )
            elif key == ord('s'):
                node.save_results()
                print(f"Saved to {node._run_dir}")

        node.save_results()
    finally:
        cv2.destroyAllWindows()
        if node is not None:
            node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    main()
