# Current Session

## Last Updated

- 2026-05-12

## Current Objective

- 标定算法修复：calibrateHandEye → calibrateRobotWorldHandEye

## Completed This Session

- **标定算法修复**: `compute_hand_eye()` 从 `cv2.calibrateHandEye` (AX=XB, 眼在手上) 改为 `cv2.calibrateRobotWorldHandEye` (AX=YB, 眼在手外)
- **取消标记反转**: 不再手动反转 ArUco 位姿，直接传入 `R_cam_marker, t_cam_marker`
- **正确解包**: 4 个返回值 `R_bc, t_bc, R_tm, t_tm` 直接使用
- **重投影公式**: `T_bt @ T_base_cam vs T_tm @ T_cm` 符合 AX=YB 约束
- **合成数据验证**: 无噪声 RMSE=0, 1mm 噪声 RMSE≈1.6mm

## Problems And Resolutions

- 之前用 `calibrateHandEye` + 反转标记 → 参考实现 `hand_eye_calibration_node.py` 证实应使用 `calibrateRobotWorldHandEye` 直接输入

## Verification

- `colcon build --packages-select cuttofo_calibration` ✅
- 合成数据数学验证 ✅

## Files Changed

- `business/sample_manager.py` — 重写 `compute_hand_eye()` 算法
- `.project-log/progress.md`

## Current State

- 标定算法已修正，待实机测试验证 RMSE

## Next Steps

- 实机测试标定 GUI，验证 RMSE 是否从 200mm 降至合理范围
