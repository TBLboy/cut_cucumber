# Current Session

## Last Updated

- 2026-05-14 Local Time

## Current Objective

将豆腐视觉管线集成到 viz_display.launch.py，实现单命令启动臂+点云+豆腐可视化

## Completed This Session

- **viz_display.launch.py 集成豆腐视觉管线**
  - 新增 `enable_vision:=true`（默认开启），启动 SAM3 → pose_estimator → tofu_state_node
  - `tofu_visualizer_node` 始终运行，订阅 `/tofu_state` → 发布 `/tofu_visualization` MarkerArray
  - 从 `cuttofo_config.yaml` 自动读取视觉/切削参数
  - 自动根据 `active_arm` 选择标定文件
- **修复话题不匹配问题**
  - `sam3_detector_node`: `image_topic` → `/camera/camera/color/image_raw`
  - `pose_estimator_node`: `depth_topic` → `/camera/camera/depth/image_rect_raw`, `camera_info_topic` → `/camera/camera/color/camera_info`
  - `detection_rate` 从 10.0 降至 5.0
- **同步修复 cuttofu_phase2.launch.py**

## Problems And Resolutions

- **RealSense 段错误（SIGSEGV）**: 已知 USB/UVC 驱动问题，相机断开连接，需重新连接实机测试
- **tofu_state_node 未出现在节点列表**: 因 pose_estimator_node 启动失败（话题不匹配），launch 整体报错；已通过显式指定话题路径修复
- **SAM3 检测到分割结果但 /detected_objects 无数据**: 分割 mask 图像有输出，但 /detected_objects 发布需要 SAM3 成功分割目标；待实机验证

## Verification

- `colcon build --packages-select cuttofo_xcore`: ✅
- launch 文件语法验证（29 entities 加载成功）: ✅
- RealSense 相机关闭（exit code -11），尚未实机端到端验证

## Files Changed

- `src/cuttofo_xcore/launch/viz_display.launch.py`: 集成视觉管线，添加 enable_vision 参数
- `src/cuttofo_xcore/launch/cuttofu_phase2.launch.py`: 修复 sam3/pose_estimator 话题参数

## Current State

- 集成代码已完成，编译通过
- RealSense 相机当前断开，待重连后验证完整链路
- tofu_state_node 依赖 pose_estimator_node 输出（/objects_with_pose），需相机开启后验证

## Next Steps

1. 连接 RealSense 相机，实机验证完整视觉链路
2. 验证 RViz 中 /tofu_visualization MarkerArray 显示（角点 A/B/C/D、TCP 目标、刀面法线）
3. 完成 TCP 标定（当前 tcp_offset=[0,0,0]，需标定刀刃中心）
4. Phase 2 端到端测试（感知 → 就位 → 切削协调）
