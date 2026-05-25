# cuttofo_xcore 阶段框架说明

这是 xCore 侧豆腐切割框架的启动说明，分成三类场景：完整演示、单阶段测试、纯可视化。

## 1. 完整演示启动流程

这是现场演示时推荐的启动方式。

### 第一步，启动底层控制器

```bash
source /home/tbl/Project/dexbot_ros2_ws/install/setup.bash
ros2 launch dexbot_bringup dual_xcore_controllers.launch.py \
  arm_r_robot_ip:=192.168.2.161 \
  arm_l_robot_ip:=192.168.2.160 \
  enable_internal_hand:=false
```

说明：
- 这一步只负责机械臂控制器
- 如果现场是左臂或不同 IP，按实际改参数

### 第二步，启动完整框架

```bash
source install/setup.bash
ros2 launch cuttofo_xcore cuttofu_phase2.launch.py enable_rviz:=true
```

说明：
- 启动 RealSense
- 启动 SAM3 检测
- 启动姿态估计
- 启动 `tofu_state_node`
- 启动 `knife_prepare_action_server`
- 启动 `knife_cut_action_server`
- 启动 `phase_manager_node`
- 可选启动 RViz

如果想直接从某个阶段开始，可以加参数：

```bash
ros2 launch cuttofo_xcore cuttofu_phase2.launch.py \
  start_phase:=PHASE_2_MOVE_TO_PREPARE \
  enable_rviz:=true
```

## 2. 单阶段测试

### 只跑 Phase2 准备位

```bash
ros2 launch cuttofo_xcore cuttofu_phase2.launch.py \
  start_phase:=PHASE_2_MOVE_TO_PREPARE
```

### 手动跳转到指定阶段

```bash
ros2 launch cuttofo_xcore cuttofu_phase2.launch.py \
  manual_phase_override:=true \
  manual_jump_phase:=PHASE_3_FIRST_CUT
```

常用阶段名：
- `PHASE_1_GRAB_KNIFE`
- `PHASE_2_MOVE_TO_PREPARE`
- `PHASE_3_FIRST_CUT`
- `PHASE_4_RETURN_TO_PREPARE`
- `PHASE_5_SECOND_CUT`
- `DONE`

## 3. 纯可视化启动

这个入口只负责显示，不启动业务控制节点。

### 启动可视化（真实臂 + 虚拟手 + 点云）

```bash
ros2 launch cuttofo_xcore viz_display.launch.py enable_realsense:=true
```

作用：
- 显示双臂模型
- 显示虚拟手
- 显示 RealSense 点云
- 显示 tofu 几何 marker
- 只做展示，不做动作控制

### 只看机器人，不开视觉链路

```bash
ros2 launch cuttofo_xcore viz_display.launch.py enable_vision:=false
```

### 切换到真实手

```bash
ros2 launch cuttofo_xcore viz_display.launch.py use_real_hand:=true
```

## 4. 常用调试指令

查看 tofu 状态：

```bash
ros2 topic echo /tofu_state
```

查看阶段状态：

```bash
ros2 topic echo /phase_state
ros2 topic echo /phase_status
```

查看可视化 marker：

```bash
ros2 topic echo /tofu_visualization
```

查看关节状态：

```bash
ros2 topic echo /arm_r/joint_states
ros2 topic echo /arm_l/joint_states
ros2 topic echo /joint_states_full
```

手动发布阶段跳转：

```bash
ros2 topic pub --once /phase_jump std_msgs/msg/String "{data: 'PHASE_2_MOVE_TO_PREPARE'}"
```

## 5. 相关节点

- `tofu_state_node.py`：把感知结果转换成 `/tofu_state`
- `tofu_visualizer_node.py`：把 `/tofu_state` 转成 RViz MarkerArray
- `viz_hand_joint_bridge.py`：合并双臂和手的关节状态
- `phase_manager_node.py`：阶段状态管理
- `knife_prepare_action_server.py`：Phase2 准备位动作
- `knife_cut_action_server.py`：切割动作执行

## 6. 说明

- `cuttofu_phase2.launch.py` 负责完整业务流程。
- `viz_display.launch.py` 负责纯展示，不再启动业务控制节点。
- 现场演示优先用完整演示启动流程。
- 平时调试可以单独起可视化或单独起某个阶段。
