"""
ChArUco board detector.

Detects a ChArUco board in a camera image, interpolates chessboard corners,
estimates PnP pose, and returns a FrameObservation.

Compatible with OpenCV 4.5.x (old API) and 4.7+ (new API).
"""

from __future__ import annotations

import logging
import time
from typing import List, Optional, Tuple

import cv2
import cv2.aruco as aruco
import numpy as np

from cuttofo_calibration.business.board_config import BoardConfig
from cuttofo_calibration.business.observation_models import FrameObservation

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# API compatibility helpers
# ---------------------------------------------------------------------------

_OPENCV_NEW_API = hasattr(aruco, "ArucoDetector")


def _detect_markers(gray, dictionary, params):
    """Detect ArUco markers, compatible with 4.5.x and 4.7+."""
    if _OPENCV_NEW_API:
        detector = aruco.ArucoDetector(dictionary, params)
        corners, ids, rejected = detector.detectMarkers(gray)
    else:
        corners, ids, rejected = aruco.detectMarkers(
            gray, dictionary, parameters=params)
    return corners, ids, rejected


def _estimate_pose_charuco(
    charuco_corners, charuco_ids, board, K, dist,
) -> tuple[bool, np.ndarray, np.ndarray]:
    """Estimate ChArUco board pose. Returns (success, rvec, tvec)."""
    if len(charuco_corners) < 4:
        return False, np.zeros(3), np.zeros(3)

    cc_f32 = np.asarray(charuco_corners, dtype=np.float32).reshape(-1, 2)
    ci_i32 = np.asarray(charuco_ids, dtype=np.int32).ravel()

    # Try multiple API variants (OpenCV 4.5.x vs 4.7+)
    for rv_init, tv_init in [
        (None, None),
        (np.zeros((1, 3), dtype=np.float64), np.zeros((1, 3), dtype=np.float64)),
    ]:
        try:
            if rv_init is None:
                ret, rvec, tvec = cv2.aruco.estimatePoseCharucoBoard(
                    cc_f32, ci_i32, board, K, dist, None, None)
            else:
                ret, rvec, tvec = cv2.aruco.estimatePoseCharucoBoard(
                    cc_f32, ci_i32, board, K, dist, rv_init, tv_init)
            if ret is True or (isinstance(ret, (int, float)) and ret > 0):
                return True, rvec.flatten(), tvec.flatten()
        except Exception:
            continue

    # Fallback: solvePnP
    try:
        obj_pts = board.chessboardCorners
        flags = cv2.SOLVEPNP_IPPE_SQUARE if len(ci_i32) == 4 else cv2.SOLVEPNP_ITERATIVE
        ret2, rv, tv = cv2.solvePnP(
            np.asarray([obj_pts[int(i)] for i in ci_i32], dtype=np.float32),
            cc_f32,
            K, dist,
            flags=flags,
        )
        if ret2:
            return True, rv.flatten(), tv.flatten()
    except Exception:
        pass
    return False, np.zeros(3), np.zeros(3)
    # OpenCV 4.5.x and 4.7+ both accept this call form
    ret, rvec, tvec = cv2.aruco.estimatePoseCharucoBoard(
        np.asarray(charuco_corners, dtype=np.float32),
        np.asarray(charuco_ids, dtype=np.int32),
        board,
        K,
        dist,
        np.empty(1),
        np.empty(1),
    )
    if isinstance(ret, bool) and ret:
        return True, rvec.flatten(), tvec.flatten()
    if isinstance(ret, (int, float)) and ret > 0:
        return True, rvec.flatten(), tvec.flatten()
    # Fallback: try single-frame PnP only if flags are accepted
    try:
        obj_pts = board.chessboardCorners
        img_pts = np.asarray(charuco_corners, dtype=np.float32)
        ret2, rv, tv = cv2.solvePnP(
            np.asarray([obj_pts[int(i)] for i in charuco_ids], dtype=np.float32),
            img_pts,
            K, dist,
            flags=cv2.SOLVEPNP_IPPE_SQUARE,
        )
        if ret2:
            return True, rv.flatten(), tv.flatten()
    except Exception:
        pass
    return False, np.zeros(3), np.zeros(3)


# ---------------------------------------------------------------------------
# CharucoDetector
# ---------------------------------------------------------------------------

class CharucoDetector:
    """Detects a ChArUco board in images and returns FrameObservations."""

    def __init__(self, board_cfg: BoardConfig):
        self._cfg = board_cfg
        self._board = board_cfg.cv_board
        self._dict_id = board_cfg.cv_board.getDictionary() if hasattr(board_cfg.cv_board, 'getDictionary') else board_cfg.cv_board.dictionary
        if hasattr(self._dict_id, 'bytesList'):
            # old API — extract getPredefinedDictionary's dict
            import cv2.aruco as _a
            self._dict_obj = _a.getPredefinedDictionary(
                getattr(_a, board_cfg.dictionary))
        else:
            self._dict_obj = self._dict_id

        self._K: np.ndarray | None = None
        self._dist: np.ndarray | None = None

        self._detector_params = aruco.DetectorParameters_create()
        refine = board_cfg.cv_corner_refinement
        if refine > 0:
            self._detector_params.cornerRefinementMethod = refine

        logger.info(
            "CharucoDetector: %s | corners=%d | refine=%s",
            board_cfg.summary(),
            len(board_cfg.cv_board.chessboardCorners),
            board_cfg.corner_refinement,
        )

    # ---- intrinsics ----
    def set_intrinsics(self, K: np.ndarray, dist: np.ndarray | None = None):
        self._K = np.asarray(K, dtype=float).reshape(3, 3)
        self._dist = (
            np.asarray(dist, dtype=float).ravel()
            if dist is not None else np.zeros(5, dtype=float)
        )

    def is_ready(self) -> bool:
        return self._K is not None

    # ---- detection ----
    def detect(self, image: np.ndarray) -> FrameObservation:
        """Detect ChArUco board in a BGR image. Always returns a FrameObservation."""
        obs = FrameObservation()
        if self._K is None:
            return obs

        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        corners, ids, _ = _detect_markers(gray, self._dict_obj, self._detector_params)

        if ids is None or len(ids) == 0:
            return obs

        ret, charuco_corners, charuco_ids = cv2.aruco.interpolateCornersCharuco(
            corners, ids, gray, self._board,
            cameraMatrix=self._K, distCoeffs=self._dist,
        )

        if charuco_corners is None or len(charuco_corners) < self._cfg.min_charuco_corners_per_frame:
            return obs

        cc = np.asarray(charuco_corners, dtype=float).reshape(-1, 2)
        ci = np.asarray(charuco_ids, dtype=int).ravel()
        n = len(ci)

        success, rvec, tvec = _estimate_pose_charuco(
            cc, ci, self._board, self._K, self._dist,
        )

        # compute reprojection error
        reproj = -1.0
        if success and n >= 4:
            obj_pts = self._board.chessboardCorners
            proj, _ = cv2.projectPoints(
                np.asarray([obj_pts[int(i)] for i in ci], dtype=np.float32),
                rvec.reshape(3, 1), tvec.reshape(3, 1),
                self._K, self._dist,
            )
            proj = proj.reshape(-1, 2)
            reproj = float(np.sqrt(np.mean(np.sum((cc - proj) ** 2, axis=1))))

        T_cam = None
        if success:
            R, _ = cv2.Rodrigues(rvec)
            T_cam = np.eye(4, dtype=float)
            T_cam[:3, :3] = R
            T_cam[:3, 3] = tvec.flatten()

        obs.frame_index = 0
        obs.timestamp_sec = time.time()
        obs.num_charuco_corners = n
        obs.corner_ids = ci.tolist()
        obs.corner_pixels = cc.tolist()
        obs.pnp_reprojection_error_px = reproj
        obs.T_cam_board = T_cam.tolist() if T_cam is not None else None
        return obs

    # ---- batch ----
    def detect_frames(
        self, images: list[np.ndarray], min_valid_frames: int = 10,
    ) -> list[FrameObservation]:
        """Detect board in a batch of images, returning valid frames only."""
        frames = [self.detect(img) for img in images]
        return [
            f for f in frames
            if f.num_charuco_corners >= self._cfg.min_charuco_corners_per_frame
            and (f.pnp_reprojection_error_px < 0
                 or f.pnp_reprojection_error_px <= self._cfg.max_pnp_reprojection_error_px)
        ]

    # ---- debug drawing ----
    def draw_detections(self, image: np.ndarray, obs: FrameObservation) -> np.ndarray:
        """Draw detected board on the image (BGR)."""
        out = image.copy()
        if obs.num_charuco_corners == 0:
            cv2.putText(out, "NO CHARUCO", (20, 40),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
            return out

        cc = obs.corners_np
        for pt in cc.astype(int):
            cv2.circle(out, tuple(pt), 3, (0, 255, 0), -1)

        cv2.putText(out, f"CORNERS: {obs.num_charuco_corners}",
                    (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        if obs.pnp_reprojection_error_px > 0:
            cv2.putText(out, f"REPROJ: {obs.pnp_reprojection_error_px:.2f}px",
                        (20, 70), cv2.FONT_HERSHEY_SIMPLEX, 0.6,
                        (0, 255, 0) if obs.pnp_reprojection_error_px <= 0.5 else (0, 165, 255),
                        2)
        return out


# ---------------------------------------------------------------------------
# Quick smoke test
# ---------------------------------------------------------------------------

def _smoke_test(image_path: str | None = None):
    """Verify detector works end-to-end (use the generated board image)."""
    from cuttofo_calibration.business.board_config import load_board_config, get_default_board_path

    if image_path is None:
        import os
        pkg = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        image_path = os.path.join(pkg, "output", "charuco_board_4x4_14mm.png")
        if not os.path.exists(image_path):
            image_path = os.path.join(pkg, "output", "charuco_board_large.png")

    cfg = load_board_config(get_default_board_path())
    detector = CharucoDetector(cfg)

    # synthetic K (640x480, 60° HFOV, 0.5m distance puts board at ~200px)
    fx = 640 / (2 * np.tan(np.deg2rad(60) / 2))
    K = np.array([[fx, 0, 320], [0, fx, 240], [0, 0, 1]], dtype=float)
    detector.set_intrinsics(K)

    img = cv2.imread(image_path)
    if img is None:
        print(f"Image not found: {image_path}")
        return

    obs = detector.detect(img)
    print(f"Detected: corners={obs.num_charuco_corners}, "
          f"reproj={obs.pnp_reprojection_error_px:.3f}px, "
          f"has_pose={obs.T_cam_board is not None}")

    debug = detector.draw_detections(img, obs)
    out = os.path.join(os.path.dirname(image_path), "smoke_test_charuco.png")
    cv2.imwrite(out, debug)
    print(f"Debug image: {out}")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    _smoke_test()
