# 项目进展日志

---

## 2026-04-28

### 背景

用户将原 `cuttofo` 工程目录重命名为 `cuttofo_xcore`，计划将原 lbot 机械臂的切豆腐功能迁移到 xCore 机械臂（luoshi）上。

### 主要工作

#### 1. 代码探索与分析

- **lbot API vs xCore API 对比**
  - 两者在 `LbotRobot` facade 层接口兼容，主要差异在于：
    - `lbot` 后端使用公司自研 C 库；`xcore` 后端使用 xCore Python SDK
    - xCore 的 `accel` 参数在 `linear_move_to_pose` 中被忽略
    - xCore 提供 RT 级别的直线运动（`move_rt_cartesian_segment`）
    - xCore 不支持 `l6_set_position` / `l10_set_position`（灵巧手 TCP 控制）
  - 共同拥有的接口：`connect`、`get_cartesian_pose`、`linear_move_to_pose`、`compute_fk/ik`、`get_joint_positions` 等

- **xCore SDK 位置确认**
  - 路径：`/home/tbl/Project/dexbot_ros2_ws/src/dexbot_bottom_layer/dexbot_bottom_layer/xcoresdk_python-v0.5.1.ar_12`

#### 2. 新建 xCore 切豆腐脚本

- **文件**：`src/cuttofo_xcore/demo_cut_tofu_xcore.py`
- **核心设计**：
  - 去掉了原脚本的 WeightedIK、关节1约束、StreamExecutor、轨迹缓存
  - 直接使用 xCore 的 `linear_move_to_pose()` 做法兰坐标系下的直线运动
  - 沿法兰指定轴（x/y/z）下刀/回刀，循环间在基坐标系平移
- **可调参数**：
  - `--flange-axis`：下刀轴（x/y/z）
  - `--flange-distance`：下刀距离（米），带符号
  - `--shift-axis` / `--shift-distance`：循环间平移
  - `--cycles` / `--speed` / `--accel`
- **默认配置**：
  - IP: 192.168.2.84（右臂）
  - 法兰轴: z，方向: 负方向，距离: -0.017m
  - 平移轴: y，距离: 0.015m
  - 循环: 6 次

#### 3. README.md 更新

- 标题从 `cut_cucumber` 替换为 `cuttofo_xcore`
- 删除作者信息
- 第 3 节替换为 cuttofo_xcore 任务说明，包含：
  - 任务描述
  - 机械侧准备
  - 一键运行命令
  - 关键参数表
  - 运行示例

### 待办事项

- [ ] 实际连接 xCore 机械臂测试脚本
- [ ] 验证法兰轴方向是否与实际切割需求一致
- [ ] 考虑是否需要添加"先 MoveJ 到起始点"的逻辑
- [ ] 考虑是否需要添加逐圈深度补偿功能（原脚本有）

---

## 2026-04-27

### 背景

dexbot_ros2_ws 项目原本用于双 xCore 机械臂切黄瓜任务（cut_cucumber），双臂协同，左臂切，右臂持手。

### 主要工作

- 项目结构梳理
- 双臂 GUI 启动脚本分析
- xCore 控制器 ROS2 节点研究
