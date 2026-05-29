import cv2

# ===== 板参数 =====
squares_x = 7
squares_y = 10

# 用于打印的高分辨率像素尺寸
square_length_px = 300

# 38mm 方格，30mm marker
marker_length_px = int(square_length_px * 30 / 38)

dictionary = cv2.aruco.getPredefinedDictionary(
    cv2.aruco.DICT_4X4_50
)

board = cv2.aruco.CharucoBoard(
    (squares_x, squares_y),
    square_length_px,
    marker_length_px,
    dictionary
)

# 生成图像
img = board.generateImage(
    (
        squares_x * square_length_px + 400,
        squares_y * square_length_px + 400
    ),
    marginSize=200,
    borderBits=1
)

output = "charuco_7x10_38mm_30mm.png"

cv2.imwrite(output, img)

print(f"Saved: {output}")