# cuttofo_xcore — 豆腐切割演示

## 启动模式


# 启动控制器
```bash
source install/setup.bash
ros2 launch dexbot_bringup dual_xcore_controllers.launch.py \
  arm_r_robot_ip:=192.168.2.161 arm_l_robot_ip:=192.168.2.160 \
  enable_internal_hand:=false
```

### 模式 A：独立模式（全链路一键启动，Phase1 等待 /knife_grabbed 信号）

```bash
source install/setup.bash
ros2 launch cuttofo_xcore cuttofu_phase2.launch.py enable_rviz:=true
# Phase1 监控 /knife_grabbed → 收到后自动进入 Phase2
```
# 手动发送抓刀完成指令
ros2 topic pub /knife_grabbed std_msgs/Bool "data: true" --rate 5

### 模式 B：协作模式（只启动轻量监控节点，相机/SAM3/GPU 留给同学抓刀程序）

```bash
# Terminal A — 等待同学抓刀完成
ros2 launch cuttofo_xcore cuttofu_phase1_monitor.launch.py

# Terminal B — 同学运行抓刀程序（独立框架，占用相机+SAM3+视觉管线）
# 抓刀完成后发 /knife_grabbed=true → 退出所有节点
# Terminal A 检测到后自动启动 Phase2 完整链路
```

---

## 常用命令（按使用频次排序）

### 1. 阶段跳转（跳过 Phase1）

```bash
ros2 launch cuttofo_xcore cuttofu_phase2.launch.py start_phase:=PHASE_2_MOVE_TO_PREPARE
ros2 launch cuttofo_xcore cuttofu_phase2.launch.py start_phase:=PHASE_3_FIRST_CUT
ros2 launch cuttofo_xcore cuttofu_phase2.launch.py start_phase:=PHASE_4_ROTATE_TOFU
ros2 launch cuttofo_xcore cuttofu_phase2.launch.py start_phase:=PHASE_5_SECOND_CUT
ros2 launch cuttofo_xcore cuttofu_phase2.launch.py start_phase:=PHASE_6_ROTATE_TOFU
ros2 launch cuttofo_xcore cuttofu_phase2.launch.py start_phase:=PHASE_7_THIRD_CUT
```

### 2. 运行时阶段跳转

```bash
ros2 topic pub /phase_jump std_msgs/String "data: 'PHASE_2_MOVE_TO_PREPARE'"
```

### 3. Phase4/6 旋转豆腐后继续

```bash
touch /tmp/cuttofo_phase4_continue
touch /tmp/cuttofo_phase6_continue
```

### 4. 运行时监控

```bash
ros2 topic echo /phase_state
ros2 topic echo /tofu_state --field health_state
ros2 topic echo /phase_status
```

### 5. 发布刀已抓取信号（独立模式）

```bash
ros2 topic pub /knife_grabbed std_msgs/Bool "data: true"
```

### 6. 指定左臂 / 自定义配置

```bash
CUTTOFO_ACTIVE_ARM=left ros2 launch cuttofo_xcore cuttofu_phase2.launch.py
CUTTOFO_CONFIG=/path/to/custom.yaml ros2 launch cuttofo_xcore cuttofu_phase2.launch.py
```

### 7. RViz 可视化

```bash
ros2 launch cuttofo_xcore cuttofu_phase2.launch.py enable_rviz:=true
```

### 8. 单独起某个节点（不启动全链路）

```bash
ros2 run cuttofo_xcore phase_manager_node
ros2 run cuttofo_xcore knife_prepare_action_server
ros2 run cuttofo_xcore knife_cut_action_server
```

### 9. 编译

```bash
cd ~/Project/dexbot_ros2_ws
colcon build --packages-select cuttofo_xcore
source install/setup.bash
```

### 10. 清空 ROS 日志

```bash
rm -rf /tmp/ros/log/*
```

---

## 配置文件

- 主配置：`config/cuttofo_config.yaml`
- 手眼标定（右臂）：`config/calib_right/calibration_result_right.yaml`
- 手眼标定（左臂）：`config/calib_left/calibration_result_left.yaml`
