#!/usr/bin/env python3
"""
ChArUco calibration board generator.

Generates a high-resolution PNG image of a ChArUco board that can be
printed on A3 paper (7×10) or A4 paper (5×7). Print at 100% scale,
NO fit-to-page, NO auto-scaling.

Usage:
    # Generate 7×10 board (ideal, needs A3 paper)
    python3 generate_board.py --size large

    # Generate 5×7 board (compact, fits A4 paper)
    python3 generate_board.py --size small

    # Custom
    python3 generate_board.py --squares-x 5 --squares-y 7 \\
        --square-length 0.038 --marker-length 0.030 \\
        --dict DICT_4X4_50 --dpi 300

Output:
    output/charuco_board_{size}.png
    output/charuco_board_{size}_info.txt

After printing:
    1. Measure 5 consecutive square edges with calipers.
    2. Verify print_scale_error_percent < 1.0%.
    3. Paste result on rigid flat backing (matte, no glare).
"""

import argparse
import os
import sys
from datetime import datetime

import cv2
import cv2.aruco as aruco
import numpy as np


# ---------------------------------------------------------------------------
# Presets
# ---------------------------------------------------------------------------

PRESETS = {
    "large": {
        "desc": "7×10 ChArUco, 38 mm squares, 30 mm markers — IDEAL, needs A3 (≥ 270×385 mm)",
        "squares_x": 7,
        "squares_y": 10,
        "square_length_m": 0.038,
        "marker_length_m": 0.030,
        "dictionary": "DICT_4X4_50",
        "dpi": 300,
        "paper": "A3",
    },
    "small": {
        "desc": "5×7 ChArUco, 35 mm squares, 28 mm markers — fits A4 (≤ 190×275 mm)",
        "squares_x": 5,
        "squares_y": 7,
        "square_length_m": 0.035,
        "marker_length_m": 0.028,
        "dictionary": "DICT_4X4_50",
        "dpi": 300,
        "paper": "A4",
    },
}


# ---------------------------------------------------------------------------
# Board generation
# ---------------------------------------------------------------------------

DICT_NAMES = {k: v for k, v in vars(aruco).items() if k.startswith("DICT_")}


def create_board(squares_x, squares_y, square_m, marker_m, dict_name):
    dict_id = DICT_NAMES[dict_name]
    dictionary = aruco.getPredefinedDictionary(dict_id)
    if hasattr(aruco, "CharucoBoard"):
        return aruco.CharucoBoard(
            (squares_x, squares_y), square_m, marker_m, dictionary,
        )
    return aruco.CharucoBoard_create(
        squares_x, squares_y, square_m, marker_m, dictionary,
    )


def meter_to_px(m, dpi):
    """Convert metres to pixels at a given DPI."""
    inch = m / 0.0254
    return int(round(inch * dpi))


def draw_board(board, squares_x, squares_y, square_m, marker_m, dpi=300,
               margin_m=0.008, border_bits=1):
    """Draw a ChArUco board at a given DPI, return (BGR image, width_m, height_m)."""

    board_width_m = squares_x * square_m + 2 * margin_m
    board_height_m = squares_y * square_m + 2 * margin_m

    img_w = meter_to_px(board_width_m, dpi)
    img_h = meter_to_px(board_height_m, dpi)

    # margin in pixels
    margin_px = meter_to_px(margin_m, dpi)

    # Use OpenCV's drawPlanarBoard (available in 4.5.x)
    if hasattr(aruco, "drawPlanarBoard"):
        img = aruco.drawPlanarBoard(
            board, (img_w, img_h), margin_px, border_bits,
        )
    else:
        img = board.draw((img_w, img_h), margin_px, border_bits)

    # Convert grayscale to white-background B&W (better for printing)
    if len(img.shape) == 3:
        return img, board_width_m, board_height_m

    rgb = np.zeros((img_h, img_w, 3), dtype=np.uint8)
    rgb[:] = 255
    rgb[img < 128] = 0
    return rgb, board_width_m, board_height_m


# ---------------------------------------------------------------------------
# Info / metadata
# ---------------------------------------------------------------------------

def write_info_txt(path, board_width_m, board_height_m, squares_x, squares_y,
                   square_m, marker_m, dict_name, dpi, paper):
    lines = [
        f"ChArUco Calibration Board",
        f"=========================",
        f"Generated: {datetime.now().isoformat()}",
        f"",
        f"Board:",
        f"  grid          = {squares_x} x {squares_y}",
        f"  square_len    = {square_m * 1000:.1f} mm",
        f"  marker_len    = {marker_m * 1000:.1f} mm",
        f"  dictionary    = {dict_name}",
        f"  board_size    = {board_width_m * 1000:.1f} x {board_height_m * 1000:.1f} mm",
        f"  paper         = {paper}",
        f"  dpi           = {dpi}",
        f"",
        f"Pixels:",
        f"  image_size    = {meter_to_px(board_width_m, dpi)} x {meter_to_px(board_height_m, dpi)} px",
        f"  square_px     = {meter_to_px(square_m, dpi)} px",
        f"  marker_px     = {meter_to_px(marker_m, dpi)} px",
        f"",
        f"PRINT INSTRUCTIONS (CRITICAL):",
        f"  1. Open the PNG in an image viewer, NOT a browser.",
        f"  2. Print at 100% scale (NO fit-to-page, NO auto-scaling).",
        f"  3. Printer settings: disable 'scale to fit', set scale = 100%.",
        f"  4. Use matte paper, preferably on rigid backing.",
        f"",
        f"VERIFICATION (after printing):",
        f"  1. Use calipers to measure 5 consecutive square edges.",
        f"  2. Expected total: {5 * square_m * 1000:.1f} mm.",
        f"  3. If off by >0.5%, reprint or measure and fill 'measured_square_length_m' in board.yaml.",
        f"  4. Check board flatness — no curling or warping.",
    ]
    with open(path, "w") as f:
        f.write("\n".join(lines) + "\n")
    print(f"Info saved to: {path}")
    for line in lines:
        print(f"  {line}")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="Generate a printable ChArUco calibration board.",
    )
    parser.add_argument("--size", choices=["large", "small"],
                        help="Preset size (large=A3 ideal, small=A4 safe)")
    parser.add_argument("--squares-x", type=int, help="Chessboard squares along X")
    parser.add_argument("--squares-y", type=int, help="Chessboard squares along Y")
    parser.add_argument("--square-length", type=float,
                        help="Square side length in metres")
    parser.add_argument("--marker-length", type=float,
                        help="ArUco marker side length in metres")
    parser.add_argument("--dict", dest="dictionary",
                        help="ArUco dictionary name, e.g. DICT_4X4_50")
    parser.add_argument("--dpi", type=int, default=300,
                        help="Output image DPI (default 300)")
    parser.add_argument("--output-dir", default="output",
                        help="Output directory (default: output/)")

    args = parser.parse_args()

    if args.size:
        preset = PRESETS[args.size]
        squares_x = preset["squares_x"]
        squares_y = preset["squares_y"]
        square_m = preset["square_length_m"]
        marker_m = preset["marker_length_m"]
        dict_name = preset["dictionary"]
        dpi = preset["dpi"]
        paper = preset["paper"]
        tag = args.size
    elif args.squares_x and args.squares_y and args.square_length and args.marker_length:
        squares_x = args.squares_x
        squares_y = args.squares_y
        square_m = args.square_length
        marker_m = args.marker_length
        dict_name = args.dictionary or "DICT_4X4_50"
        dpi = args.dpi
        paper = "custom"
        tag = "custom"
    else:
        parser.print_help()
        print("\nUse --size large (7×10 A3) or --size small (5×7 A4)")
        sys.exit(1)

    if dict_name not in DICT_NAMES:
        print(f"Unknown dictionary: {dict_name}")
        print(f"Available: {sorted(DICT_NAMES.keys())}")
        sys.exit(1)

    os.makedirs(args.output_dir, exist_ok=True)

    board = create_board(squares_x, squares_y, square_m, marker_m, dict_name)
    img, bw_m, bh_m = draw_board(board, squares_x, squares_y, square_m, marker_m,
                                 dpi=dpi)

    png_path = os.path.join(args.output_dir, f"charuco_board_{tag}.png")
    cv2.imwrite(png_path, img)
    print(f"Board image saved to: {png_path}")
    print(f"  Image size: {img.shape[1]} x {img.shape[0]} px")
    print(f"  Board size: {bw_m * 1000:.1f} x {bh_m * 1000:.1f} mm")
    print()

    info_path = os.path.join(args.output_dir, f"charuco_board_{tag}_info.txt")
    write_info_txt(info_path, bw_m, bh_m, squares_x, squares_y,
                   square_m, marker_m, dict_name, dpi, paper)


if __name__ == "__main__":
    main()
