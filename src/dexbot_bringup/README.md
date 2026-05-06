# dexbot_bringup — 手眼标定（推荐：`hand_eye_replay_gui` 一键链路）

本文档只描述**手眼标定**相关 launch 与 GUI；工作空间总说明见仓库根目录 `README.md`。

下面所有命令**默认新用户刚 `git clone` 完**，只要在每个终端先设置一次 `WS` 变量即可复制即用，无需替换绝对路径。

---

## 0) 一次性：设置工作空间变量 + 编译

**第一次使用或源码更新后**，先 `cd` 进你 clone 出来的 `dexbot_ros2_ws`（即包含 `src/` 的目录），然后执行（整段复制粘贴）：

```bash
# 把 /path/to/your/dexbot_ros2_ws 改成你的实际路径：


source /opt/ros/humble/setup.bash
colcon build --symlink-install
source install/setup.bash
```


---

## 推荐流程（单机图形界面）

### 1) 终端 A：起机械臂控制节点

```bash

source /opt/ros/humble/setup.bash
source "install/setup.bash"

ros2 run dexbot_bottom_layer xcore_controller_node
```


### 2) 终端 B：用 `arm_hand_gui` 预先录关节 JSON（只在**第一次**或重录位姿时做）

```bash

source /opt/ros/humble/setup.bash
source "install/setup.bash"

ros2 run dexbot_toolbox arm_hand_gui
```

在 GUI 的 **Arm** 区：

1. **Record 模式** 选 **`eye_on_base`**；
2. 「eye_on_base 文件」路径保持默认 `$WS/src/config1/calibration_result_samples.json`；
3. 拖动/手动到每个想采集的位姿后点一次 **「Record -> next id」**；
4. 录够点数（建议 ≥ 12）后关掉此 GUI 即可。

> 这个 JSON 会被下面的 `hand_eye_replay_gui` 加载为回放轨迹；也可以作为 `calibration_manual_withUI.launch.py` 的 `replay_poses_file` 给**自动**标定用。

### 3) 终端 C：起回放 GUI

```bash

source /opt/ros/humble/setup.bash
source "install/setup.bash"

ros2 run dexbot_toolbox hand_eye_replay_gui
```

### 4) 在 GUI 里「后台启动相机链路」

点击 **「后台启动相机链路」**，默认执行 `ros2 launch dexbot_bringup calibration_manual_withUI.launch.py ...`（含 RealSense + ArUco + `hand_eye_calibration_node`）。如需改参数可在文本框里直接修改后再点。

### 5) 在 GUI 里完成标定

1. **加载** 关节回放 JSON：默认即 `$WS/src/config1/calibration_result_samples.json`，GUI 启动后若文件存在会**自动加载**，也可手动点「加载」。格式为 `dexbot_hand_eye_replay_v1`，由第 2 步 `arm_hand_gui` 的 `eye_on_base` 录制。
2. **初始化标定** → **允许采样** → **下一步位姿**（走 `/robot/move_joints`）→ **记录样本** → 循环。
3. 全部完成后 **计算标定**；结果 YAML 默认写入 `$WS/src/config1/calibration_result.yaml`（以 launch 参数 `output_file` 为准）。

---

## RViz 检查标定外参

在已生成 `calibration_result.yaml` 后，**新开终端**：

```bash

source /opt/ros/humble/setup.bash
source "install/setup.bash"

ros2 launch ar5_07r_w4c1c1_description display.launch.py \
  publish_hand_eye_tf:=true \
  hand_eye_calibration_yaml:="$WS/src/config1/calibration_result.yaml" \
  joint_state_source:=robot \
  enable_realsense:=true
```

---