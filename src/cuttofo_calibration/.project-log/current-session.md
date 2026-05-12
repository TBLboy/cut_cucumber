# Current Session

## Last Updated

- 2026-05-12

## Current Objective

- 标定 GUI 实时关节角度显示

## Completed This Session

- **实时关节角度显示** — 在"机械臂选择"和"机械臂控制"之间新增 LabelFrame，grid 排版 4+3 列显示 J1~J7
  - `_refresh_joints()` 每 33ms 调用 `get_joints()`，弧度自动转角度
  - 已连接 → 黑色；未连接 → 灰色；读取失败 → 橙色
- **默认 IP 确认**: 右臂 `192.168.2.161`，左臂 `192.168.2.160`
- **详细日志**: 所有操作全流程 `logger.info`（含 compute_hand_eye 逐步输出）
- **点位持久化**: 自动保存/加载 `data/samples.json` + "清除所有保存点位"按钮
- **data_dir**: 基于 `__file__` 相对路径，跨电脑不报错

## Problems And Resolutions

- `data_dir` 绝对路径跨电脑报错 → 相对于 package 路径
- `DATA_DIR` 常量残留导致 NameError → 替换为局部变量 `data_dir`

## Verification

- `colcon build --packages-select cuttofo_calibration` ✅
- py_compile 全部通过 ✅

## Files Changed

- `view/control_panel.py` — 新增 `joint_frame` + `_refresh_joints()`；头部 `from __future__ import annotations` + `import math`
- `view/calibration_gui.py` — `data_dir` 相对路径；`DATA_DIR` 修复
- `launch/calibration_gui.launch.py` — IP 交换
- `business/sample_manager.py` — 点位持久化 + 日志
- `.project-log/progress.md`

## Current State

- 标定 GUI v1.1，功能完整：
  - 实时关节角度显示
  - 眼在手外标定算法（`cv2.calibrateHandEye` + 反转 marker 位姿）
  - 点位自动保存/加载
  - 全流程日志
  - 左右臂 IP 配置

## Next Steps

- 实机标定测试，排查上一次 58km 误差的原因
