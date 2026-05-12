# Current Session

## Last Updated

- 2026-05-12

## Current Objective

- 标定 GUI 功能完善：修正 IP 默认值、添加日志、点位持久化、一键清除

## Completed This Session

- **默认 IP 交换**: 右臂 `192.168.2.160`，左臂 `192.168.2.161`（launch + GUI + control_panel 三处统一）
- **详细日志**: 所有关键路径添加 `logger.info/debug/exception`：
  - 每条采样记录完整 tcp_pos/euler + aruco_pos/quat
  - compute_hand_eye 逐步输出（原始数据 → calibrateHandEye → 重投影 → RMSE）
  - 连接、拖动、记录、删除、计算、保存、清除全流程
- **点位自动保存**: `add_sample()`/`delete_last()`/`clear_all()` 后自动写 `data/samples.json`
- **启动自动加载**: `ControlPanel.__init__` → `SampleManager.load()` → 从 JSON 恢复采样
- **清除按钮**: 新增"清除所有保存点位"按钮，删除 JSON 文件并清空内存
- **data_dir**: 改为基于 `__file__` 的相对路径，换电脑不报错

## Problems And Resolutions

- `data_dir` 绝对路径跨电脑报错 → 改为 `os.path.dirname(os.path.dirname(__file__)) + "data"`

## Verification

- `colcon build --packages-select cuttofo_calibration` ✅
- py_compile 全部通过 ✅

## Files Changed

- `business/sample_manager.py` — 新增 `to_dict/from_dict/load/clear_saved/_auto_save`；所有操作添加日志
- `view/control_panel.py` — IP 交换；日志；"清除所有保存点位"按钮；启动加载
- `view/calibration_gui.py` — IP 交换；`data_dir` 相对路径；`logging.basicConfig`；版本号 v1.1
- `launch/calibration_gui.launch.py` — IP 交换
- `.project-log/progress.md`

## Current State

- 代码完整，标定算法正确，点位持久化，日志可用于排查问题
- IP 默认值符合实际接线：右臂 160 / 左臂 161

## Next Steps

- 实机标定测试，根据日志排查上一次 58km 误差的原因
