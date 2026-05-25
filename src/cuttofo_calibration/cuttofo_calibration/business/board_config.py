"""
ChArUco / calibration board configuration.

Loads from a YAML file (default: config/board.yaml) and exposes
the effective board parameters, preferring caliper-measured values
over nominal design values for precision-critical computations.
"""

from __future__ import annotations

import logging
import os
from dataclasses import dataclass

import yaml

logger = logging.getLogger(__name__)

# CV2 dict name → cv2.aruco.DICT_* id mapping (populated lazily).
_DICT_NAME_TO_ID: dict[str, int] | None = None


def _get_chessboard_corners(board):
    """Return (N,3) ndarray of chessboard corners, compatible with
    OpenCV 4.5.x (attribute) and 4.7+ (method)."""
    if hasattr(board, 'getChessboardCorners'):
        return board.getChessboardCorners()
    return board.chessboardCorners


def _dict_name_to_id(name: str) -> int:
    """Convert a string like 'DICT_4X4_50' to the cv2.aruco enum id."""
    global _DICT_NAME_TO_ID
    if _DICT_NAME_TO_ID is None:
        import cv2.aruco as aruco
        _DICT_NAME_TO_ID = {
            k: v
            for k, v in vars(aruco).items()
            if k.startswith("DICT_")
        }
    id_ = _DICT_NAME_TO_ID.get(name.upper())
    if id_ is None:
        raise ValueError(f"Unknown ArUco dictionary: {name}")
    return id_


_CORNER_REFINE_MAP: dict[str, int] = {
    "NONE": 0,
    "SUBPIX": 1,
    "CONTOUR": 2,
    "APRILTAG": 3,
}


@dataclass
class BoardConfig:
    """ChArUco board configuration used for detection and calibration."""

    board_type: str = "charuco"
    squares_x: int = 7
    squares_y: int = 10
    square_length_m: float = 0.038
    marker_length_m: float = 0.030
    dictionary: str = "DICT_4X4_50"

    # Caliper-measured values (0 = fall back to nominal).
    measured_square_length_m: float = 0.0
    measured_marker_length_m: float = 0.0

    # Detection parameters.
    corner_refinement: str = "SUBPIX"    # NONE | SUBPIX | CONTOUR | APRILTAG
    min_charuco_corners_per_frame: int = 12
    preferred_charuco_corners_per_frame: int = 20
    max_pnp_reprojection_error_px: float = 0.60
    preferred_pnp_reprojection_error_px: float = 0.35

    # Print quality notes.
    print_scale_error_percent: float = 0.0
    board_flatness_comment: str = ""
    backing_material: str = ""

    # ---- computed / cached ----
    # OpenCV CharucoBoard object (lazy).
    _cv_board: object | None = None

    @property
    def effective_square_length(self) -> float:
        """Measured value if available, otherwise nominal."""
        return self.measured_square_length_m or self.square_length_m

    @property
    def effective_marker_length(self) -> float:
        return self.measured_marker_length_m or self.marker_length_m

    @property
    def num_cells(self) -> int:
        return self.squares_x * self.squares_y

    @property
    def total_width_m(self) -> float:
        return self.squares_x * self.effective_square_length

    @property
    def total_height_m(self) -> float:
        return self.squares_y * self.effective_square_length

    @property
    def cv_board(self) -> object:
        """OpenCV cv2.aruco.CharucoBoard object (lazy construction)."""
        if self._cv_board is None:
            import cv2.aruco as aruco
            dict_id = _dict_name_to_id(self.dictionary)
            dictionary = aruco.getPredefinedDictionary(dict_id)
            if hasattr(aruco, 'CharucoBoard'):
                self._cv_board = aruco.CharucoBoard(
                    (self.squares_x, self.squares_y),
                    self.effective_square_length,
                    self.effective_marker_length,
                    dictionary,
                )
            else:
                self._cv_board = aruco.CharucoBoard_create(
                    self.squares_x, self.squares_y,
                    self.effective_square_length,
                    self.effective_marker_length,
                    dictionary,
                )
        return self._cv_board

    @property
    def cv_corner_refinement(self) -> int:
        """OpenCV corner refinement method constant."""
        return _CORNER_REFINE_MAP.get(self.corner_refinement.upper(), 1)

    # ---- board 3D keypoints (for PnP / BA) ----
    @property
    def board_obj_points(self) -> tuple[list[list[float]], list[int]]:
        """Return (obj_points, ids) for all chessboard corners.

        Returns:
            obj_points: list of [x, y, 0.0] in board frame (units: metre)
            ids: list of int, one per corner (0..num_cells-1)
        """
        board = self.cv_board
        pts = _get_chessboard_corners(board)
        ids_list = list(range(pts.shape[0]))
        return pts.tolist(), ids_list

    def get_charuco_obj_points(
        self, corner_ids: list[int],
    ) -> list[list[float]]:
        """Return 3D object points for given ChArUco corner ids."""
        board = self.cv_board
        pts = _get_chessboard_corners(board)
        return [pts[int(i)].tolist() for i in corner_ids]

    # ---- serialisation ----
    def to_yaml(self, filepath: str) -> None:
        os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)
        data = {
            "board_type": self.board_type,
            "dictionary": self.dictionary,
            "squares_x": self.squares_x,
            "squares_y": self.squares_y,
            "square_length_m": self.square_length_m,
            "marker_length_m": self.marker_length_m,
            "measured_square_length_m": self.measured_square_length_m,
            "measured_marker_length_m": self.measured_marker_length_m,
            "corner_refinement": self.corner_refinement,
            "min_charuco_corners_per_frame": self.min_charuco_corners_per_frame,
            "preferred_charuco_corners_per_frame": self.preferred_charuco_corners_per_frame,
            "max_pnp_reprojection_error_px": self.max_pnp_reprojection_error_px,
            "preferred_pnp_reprojection_error_px": self.preferred_pnp_reprojection_error_px,
            "print_scale_error_percent": self.print_scale_error_percent,
            "board_flatness_comment": self.board_flatness_comment,
            "backing_material": self.backing_material,
        }
        with open(filepath, "w") as f:
            yaml.safe_dump(data, f, default_flow_style=False, allow_unicode=True)
        logger.info("Board config saved to %s", filepath)

    def summary(self) -> str:
        return (
            f"BoardConfig(type={self.board_type}, "
            f"grid={self.squares_x}x{self.squares_y}, "
            f"sq={self.effective_square_length:.4f}m, "
            f"mk={self.effective_marker_length:.4f}m, "
            f"dict={self.dictionary}, "
            f"refine={self.corner_refinement}, "
            f"min_corners={self.min_charuco_corners_per_frame})"
        )


def load_board_config(path: str) -> BoardConfig:
    """Load BoardConfig from a YAML file."""
    with open(path, "r") as f:
        raw = yaml.safe_load(f) or {}
    cfg = BoardConfig()
    for attr in (
        "board_type", "squares_x", "squares_y",
        "square_length_m", "marker_length_m",
        "measured_square_length_m", "measured_marker_length_m",
        "dictionary", "corner_refinement",
        "min_charuco_corners_per_frame", "preferred_charuco_corners_per_frame",
        "max_pnp_reprojection_error_px", "preferred_pnp_reprojection_error_px",
        "print_scale_error_percent", "board_flatness_comment", "backing_material",
    ):
        if attr in raw and raw[attr] is not None:
            setattr(cfg, attr, raw[attr])
    # invalidate cached cv_board so a different dictionary is used
    cfg._cv_board = None
    logger.info("board_config loaded: %s", cfg.summary())
    return cfg


# ---------- convenience ----------

def get_default_board_path(pkg_root: str | None = None) -> str:
    """Return the default board.yaml path relative to the package root."""
    if pkg_root is None:
        # __file__ = .../cuttofo_calibration/cuttofo_calibration/business/board_config.py
        # dirname*3 = .../cuttofo_calibration/  (ROS2 package root)
        pkg_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    return os.path.join(pkg_root, "config", "board.yaml")
