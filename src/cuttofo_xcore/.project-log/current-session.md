# Current Session

## Last Updated

- 2026-05-14 Local Time

## Current Objective

修复 AB 角点内缩（沿 +Z 偏移）和视野变窄问题

## Completed This Session

### Bug #1: AB 内缩，沿 +Z 偏移

- **根因**: ABCD 的 Z/X 边界从 `top_points`（Y 高分位点）里取，但 SAM3 mask 边缘深度噪声导致左侧点 Y 略低，被顶面筛选排除，Z min 向 +Z 内缩
- **修复**: Z/X 边界改从**完整目标点云** (`points_base`) 取 1%/99% 分位；Y (top_y) 仍从顶面点云高分位估计
- **文件**: `src/dexbot_middle_layer/.../vision_utils.py`

### Bug #2: 视野右侧部分消失

- **根因**: 强制 `rgb_camera.profile=640x480x30` 可能导致 D435I FOV 裁切
- **修复**: 恢复 `rgb_camera.profile=1280x720x30`（D435I 默认），保持 aligned_depth 链路（K/depth 匹配）
- **文件**: `viz_display.launch.py`, `cuttofu_phase2.launch.py`

## Current State

- ABCD 已贴合豆腐表面 ✅
- AB 内缩问题待验证
- 视野恢复正常待验证
- T_base_cam 标定 RMSE 4.36mm，AB 偏差可能部分来自标定误差

## Next Steps

1. 实机验证 AB 贴豆腐左边，FOV 恢复正常
2. 评估 Z 偏移残余是否可接受
3. TCP 标定（tcp_offset=[0,0,0]）
4. 端到端测试
