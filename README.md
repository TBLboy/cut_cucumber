# dexbot_ros2_ws  cuttofo_xcore

**dexbot ROS2 cuttofo_xcore 工作空间**

**更新日期**：2026年4月28日

---

## 说明

本 README **仅**覆盖 **cuttofo_xcore** 相关：单 xCore 右臂、沿法兰坐标轴直线切割豆腐、**`demo_cut_tofu_xcore.py`** 直接运行无需 ROS2 话题协同。其它通用框架说明见各包内文档（如 `src/dexbot_bringup/README.md`）。

---

## 1. 环境准备

### 1.1 机器人与网络 IP

默认值集中在 **[`config/robot_defaults.env`](config/robot_defaults.env)**。使用前请：

```bash
source config/robot_defaults.env
```

| 变量 | 典型值 | 说明 |
|------|--------|------|
| `DEXBOT_ARM_L_ROBOT_IP` | `192.168.2.83` | 左臂控制器 |
| `DEXBOT_ARM_R_ROBOT_IP` | `192.168.2.84` | 右臂控制器 |
| `DEXBOT_LOCAL_IP` | 空 | 本机与臂通信网卡，空则由程序自动选 |
| `DEXBOT_ROBOT_IP` | `192.168.2.84` | 单臂/缺省回退 |

临时覆盖可单次命令前加 `VAR=...`，不必改文件。

### 1.2 编译工作空间

```bash
cd ~/Yiping/dexbot_ros2_ws          # 按你本机路径修改
source /opt/ros/humble/setup.bash
rosdep install --from-paths src --ignore-src -r -y
colcon build --symlink-install
source install/setup.bash
```

---

## 2. 双臂 + 双 GUI（本任务的前置运行栈）

左、右臂在 ROS2 中分别为命名空间 **`/arm_l/*`**、**`/arm_r/*`**。灵巧手：脚本默认左 CAN **`can1`**、右 **`can0`**（与现场接线一致时再改 `start_dual_arm_hand_gui_all.sh` 参数）。

### 2.1 一键启动（推荐）

同一 tmux 会话中启 CAN → `dual_xcore_controllers` → 左 GUI → 右 GUI：

```bash
cd ~/Yiping/dexbot_ros2_ws
source config/robot_defaults.env
./tools/start_dual_arm_hand_gui_all.sh --tmux
```

- **切 pane**：`Ctrl-b` 再按方向键。  
- **断开会话保留进程**：`Ctrl-b` `d`；**重连**：`tmux attach -t dexbot_dual`（默认会话名 `dexbot_dual`）。  
- **结束**：`./tools/stop_dual_arm_hand_gui_all.sh` 或 `tmux kill-session -t dexbot_dual`。

**常用变体**：

```bash
# 关闭
./tools/stop_dual_arm_hand_gui_all.sh
# 临时改 IP 或 CAN
./tools/start_dual_arm_hand_gui_all.sh --tmux \
  --arm-l-ip 192.168.2.83 --arm-r-ip 192.168.2.84 \
  --can-l can1 --can-r can0
```

### 2.2 手动分步（仅排障/学习）

**（1）CAN**（可省略若已 `--skip-can-init`）— 与脚本内相同：对 `can0` / `can1` 设 `bitrate 1000000`、`txqueuelen`、置 `up`。

**（2）双臂 controller**

```bash
source /opt/ros/humble/setup.bash
source install/setup.bash
# 若已 source config/robot_defaults.env
ros2 launch dexbot_bringup dual_xcore_controllers.launch.py
```

**（3）左 / 右 ARM+Hand GUI**  
所有 `/robot/*` 到 `/arm_l` 与 `/arm_r` 的 remap 较多，**请优先用 `start_dual_arm_hand_gui_all.sh`**，避免漏 remap。

### 2.3 RViz 双臂可视化

在 `dual_xcore_controllers` 已运行前提下：

```bash
source install/setup.bash
ros2 launch ar5_dual_arm_bringup dual_display.launch.py \
  joint_state_source:=robot \
  enable_realsense:=false enable_aruco:=false publish_hand_eye_tf:=false
```

> 该 launch 的 base 位姿为**可视化近似**，非产线标定真值。

---

## 3. cuttofo_xcore 切豆腐任务

### 3.1 任务说明

单 xCore 右臂沿**法兰坐标轴**方向做直线切割，循环斜切豆腐。核心脚本：

```
src/cuttofo_xcore/demo_cut_tofu_xcore.py
```

**核心逻辑（每循环）**：
1. 沿法兰指定轴直线下刀
2. 沿同一轴反向直线回刀
3. 在基坐标系做平移，进入下一刀位

"斜切"效果通过**法兰轴方向**实现——末端姿态决定切割方向，而非基坐标固定轴。

### 3.2 机械侧准备

1. **双臂 GUI**（如需手动微调或观察）：参考 **第 2 节** 启动 GUI。
2. **手动 MoveJ 到切片起点**：通过 GUI 或脚本将机械臂移到切割起始位置。
3. **确认机器人 IP**：`192.168.2.84`（右臂），如需修改用 `--robot-ip`。

### 3.3 一键运行

```bash
cd ~/Yiping/dexbot_ros2_ws
python3 src/cuttofo_xcore/demo_cut_tofu_xcore.py
```

### 3.4 关键参数

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `--robot-ip` | `192.168.2.84` | xCore 机器人 IP |
| `--arm-side` | `right` | API 兼容选择（xCore 单臂参数） |
| `--flange-axis` | `z` | 下刀方向：`x` / `y` / `z` |
| `--flange-distance` | `-0.017` | 下刀距离（米），负值为沿轴负方向 |
| `--cycles` | `6` | 切割循环次数 |
| `--shift-axis` | `y` | 循环间平移轴：`x` / `y` / `z` |
| `--shift-distance` | `0.015` | 循环间平移距离（米） |
| `--speed` | `0.12` | 笛卡尔速度因子 |
| `--accel` | `0.05` | 加速度因子（xCore 可能忽略） |

### 3.5 运行示例

**沿法兰 Z 轴负方向下刀（默认）**：
```bash
python3 src/cuttofo_xcore/demo_cut_tofu_xcore.py \
  --flange-axis z \
  --flange-distance -0.017 \
  --shift-axis y \
  --shift-distance 0.015 \
  --cycles 6
```

**沿法兰 X 轴正方向切**：
```bash
python3 src/cuttofo_xcore/demo_cut_tofu_xcore.py \
  --flange-axis x \
  --flange-distance 0.020
```

**只下一刀，不平移**：
```bash
python3 src/cuttofo_xcore/demo_cut_tofu_xcore.py \
  --cycles 1 \
  --shift-distance 0.0
```

**查看完整参数**：
```bash
python3 src/cuttofo_xcore/demo_cut_tofu_xcore.py --help
```

---

**停止整套**：`./tools/stop_dual_arm_hand_gui_all.sh`（见脚本可选 `--down-can`）。
