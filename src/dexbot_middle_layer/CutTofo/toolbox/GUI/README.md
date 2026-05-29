# CutTofo 控制台 GUI

## 启动

```bash
cd /home/a/projects/dexbot_ros2_ws_525/dexbot_ros2_ws
source install/setup.bash
python3 src/dexbot_middle_layer/CutTofo/toolbox/GUI/cuttofo_workflow_gui.py
```

或赋予执行权限后直接运行 `./cuttofo_workflow_gui.py`。

## 按钮

| 区域 | 按钮 | 作用 |
|------|------|------|
| 左 | 启动识别 | `ros2 launch cuttofu_vision vision_bringup.launch.py`（RealSense + SAM3 + 位姿 + 相机窗口） |
| 左 | 停止识别 | 结束视觉 launch |
| 右 | 执行全流程 | `ros2 launch cuttofo_orchestrator tofu_workflow_execute.launch.py` |
| 右 | 停止全流程 | 结束编排与子进程 |

## 阶段确认

编排等待时（阶段 2/3 或横切 mid-cut）可任选其一：

1. **GUI** 弹出「确认继续」
2. **编排终端** 按回车（若该进程在 TTY 中运行）
3. `touch` 对应文件（见 `tofu_workflow_params.yaml` 中 `operator_wait.*.wait_continue_file`）

GUI 通过轮询 `/tmp/cuttofo_operator_wait.json` 与编排器同步。
