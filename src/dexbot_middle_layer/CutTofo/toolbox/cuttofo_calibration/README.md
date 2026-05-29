# cuttofo_calibration — xCore 手眼标定 GUI

源码位置：`dexbot_middle_layer/CutTofo/toolbox/cuttofo_calibration/`（与 `ar5_*` 等并列）。

编译（CutTofo 一键脚本已包含本包）：

```bash
bash src/dexbot_middle_layer/CutTofo/scripts/build_cuttofo.sh
# 或
colcon build --packages-select cuttofo_calibration --symlink-install
```

保存标定结果默认目录：`工作空间/src/config/calib_<arm_side>/`（GUI「另存为」）；**运行栈默认读取** `CutTofo/config/calibration_result_right.yaml`（右臂请复制/保存到该路径）。

## 前置条件

1. xCore 机械臂已连接网络并上电
2. RealSense 相机已连接
3. ArUco 标定板固定在 TCP 末端
4. 已编译: `colcon build && source install/setup.bash`

## 启动

```bash
# 右臂标定（默认）
ros2 launch cuttofo_calibration calibration_gui.launch.py

# 左臂标定
ros2 launch cuttofo_calibration calibration_gui.launch.py arm_side:=left

# 指定 IP（如与默认不同）
ros2 launch cuttofo_calibration calibration_gui.launch.py robot_ip:=192.168.2.160 arm_side:=left

# 同时指定左右臂和IP
ros2 launch cuttofo_calibration calibration_gui.launch.py arm_side:=left robot_ip:=192.168.2.85

# 无 RealSense（已单独启动时）
ros2 launch cuttofo_calibration calibration_gui.launch.py enable_realsense:=false
```

### 启动参数

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `arm_side` | `right` | `right` / `left` |
| `robot_ip` | `$DEXBOT_ROBOT_IP` 或 `192.168.2.84` | 机械臂 IP |
| `arm_backend` | `xcore` | 后端: `xcore` |
| `marker_length` | `0.038` | ArUco 标定板边长 (m) |
| `max_samples` | `30` | 最大采样数 |
| `enable_realsense` | `true` | 是否同时启动相机 |
| `camera_image_topic` | `/camera/camera/color/image_raw` | 相机话题 |
| `camera_info_topic` | `/camera/camera/color/camera_info` | 相机信息话题 |

## 操作流程

### 1. 连接 + 开启拖动

启动后 GUI 自动连接机械臂。成功后点击 **"🔓 开启拖动"**，机械臂进入拖动示教模式。此时可手动拖动 TCP 到目标位置。

### 2. 开始标定

点击 **"开始标定"** (Alt+S)，后端开始监听采样请求。

### 3. 采点

每次拖动 TCP 到一个新的姿态后:

1. 确认 ArUco 标定板在相机画面中稳定可见（HUD 显示 "稳=YES"）
2. 点击 **"记录采样"** (Enter) 记录当前 TCP 位姿 + ArUco 位姿
3. 重复至采集 10-30 个点

> 建议: 采点覆盖不同方向/距离，TCP 姿态有旋转变化，ArUco 始终在相机视野内。

### 4. 计算

点击 **"计算标定结果"** (Alt+C)，后端运行手眼标定算法。结果 RMSE 显示在底栏。

### 5. 保存

点击 **"保存结果"** 弹出文件对话框。默认路径:

```
~/Project/dexbot_ros2_ws/src/config/calib_right/calibration_result_right.yaml   # 右臂
~/Project/dexbot_ros2_ws/src/config/calib_left/calibration_result_left.yaml     # 左臂
```

采样数据可通过 **"导出 CSV"** 保存。

### 6. 关闭拖动

点击 **"🔒 关闭拖动"**，机械臂退出拖动模式，恢复正常运动控制。

## UI 快捷键

| 按键 | 功能 |
|------|------|
| `Enter` | 记录采样 |
| `Backspace` | 删除上一条 |
| `Alt+S` | 开始标定 |
| `Alt+C` | 计算标定结果 |

## 切换左右臂

### 方式一: 启动时指定

```bash
ros2 launch cuttofo_calibration calibration_gui.launch.py arm_side:=left
```

### 方式二: GUI 内切换

点击左臂/右臂 RadioButton 切换，IP 输入框可手动修改后点"重连"。

## 标定结果使用

生成的 YAML 文件包含 `T_base_cam` 矩阵，直接用于切豆腐框架:

```bash
ros2 launch cuttofo_xcore cuttofu_phase2.launch.py \
  calibration_file:=$HOME/Project/dexbot_ros2_ws/src/config/calib_right/calibration_result_right.yaml
```


source /home/tbl/Project/dexbot_ros2_ws/install/setup.bash
ros2 run cuttofo_calibration camera_intrinsics_calibrator
然后在界面里：

SPACE 采集可用帧
c 计算内参
s 保存
q 退出
采完内参后，再跑：

ros2 run cuttofo_calibration charuco_handeye_capture
然后每到一个姿态：

SPACE 采集该姿态的多帧观测
s 保存
q 退出
最后对某个 run 目录跑：

ros2 run cuttofo_calibration charuco_handeye_solver /path/to/runs/run_xxx