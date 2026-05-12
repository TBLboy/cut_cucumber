# Current Session

## Last Updated

- 2026-05-12

## Current Objective

- 标定 GUI 代码审查 + Bug 修复完成，待实机验证

## Completed This Session

- 系统审查全量标定 GUI 代码（8 源文件 + launch）
- 重写 `compute_hand_eye()`: 废除 `calibrateRobotWorldHandEye` → 改用 `cv2.calibrateHandEye` 眼在手外算法
- 注入反转的 marker 位姿 (`T_marker2cam = inv(T_cam2marker)`)，使 `calibrateHandEye` 输出 `T_gripper2marker`
- RMSE 修正：用重投影误差替代 TCP↔ArUco 直接做差
- 字段 `tcp_orientation` → `tcp_euler`，类型纠正为 `tuple[float,float,float]`
- 按钮文本 `[Ctrl+C]` → `[Alt+C]` 与快捷键一致
- `metrics_bar.set_rmse()` 接入 `_do_compute`，底部 RMSE 栏不再为空
- 删除死代码 `calibration_client.py`
- 清理 launch 中未使用的 `robot_ip` 参数

## Problems And Resolutions

- `calibrateRobotWorldHandEye` 返回 4 值解包 2 个 → 改用 `calibrateHandEye` + 反转 marker 位姿
- RMSE 物理意义错误 → 改用标定结果回代重投影
- `metrics_bar.set_rmse` 从未被调用 → 注入 `metrics_bar` 到 `ControlPanel`，`_do_compute` 中更新

## Verification

- `colcon build --packages-select cuttofo_calibration cuttofo_xcore` ✅
- py_compile 全部通过 ✅
- 合成数据数学验证: rmse=0.0, T_base_cam 精确恢复 ✅
- < 6 样本返回 None ✅

## Files Changed

- `business/sample_manager.py` — 完整重写 `compute_hand_eye()`; 字段改名; CSV 同步
- `view/control_panel.py` — 按钮文本; `tcp_euler` 字段; `metrics_bar` 注入; RMSE 更新
- `view/calibration_gui.py` — 传递 `metrics_bar` 到 control_panel
- `launch/calibration_gui.launch.py` — 删除 `robot_ip`
- `business/calibration_client.py` — 删除（死代码）
- `.project-log/progress.md` — 记录本次工作

## Current State

- 代码完整，眼在手外标定算法正确
- 数学验证通过，合成数据精确恢复 ground truth
- 无已知严重 BUG

## Next Steps

- 连接 RealSense + xCore 实机验证全流程（拖动→记录→计算→保存）
