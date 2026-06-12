# 快速开始指南

## 📋 完整工作流

### 一键采集 + 处理（推荐）

```bash
cd /home/tbl/Project/cucumber/dexbot_ros2_ws/src/dexbot_middle_layer/CutTofo/scripts/flange_motion_editor

# 采集 + 自动处理（生成可用的动作文件）
python3 motion_editor_demo.py --name "pick_tofu" --hz 80

# 交互步骤：
# 1. 按 Enter 启动拖动
# 2. 缓冲 1 秒
# 3. 手动拖动机械臂执行动作
# 4. 输入 q 回车停止采集 → 自动处理完成
```

**输出文件** 保存在 `recordings/` 目录：
```
recordings/
├── pick_tofu_20260611_183000_raw.yaml        # 原始采样 (~9600 帧 @ 80Hz)
├── pick_tofu_20260611_183000_processed.yaml  # 平滑处理后
└── pick_tofu_20260611_183000_delta.yaml      # ✓ 增量轨迹（可直接回放）
```

---

### 回放测试

```bash
# 从 delta.yaml 文件直接回放动作
python3 test_replay_motion.py recordings/pick_tofu_20260611_183000_delta.yaml

# 可选参数：
# --speed 0.5              # 速度缩放（0-1，默认0.5）
# --max-linear-vel 0.03    # 最大线速（m/s）
# --max-angular-vel 0.35   # 最大角速（rad/s）
# --test-only              # 仅显示轨迹，不执行
```

**工作流程：**
1. 加载 delta.yaml
2. 连接机器人，获取当前法兰位姿
3. 计算绝对轨迹：`T_i = T_current @ Delta_i`
4. 用 RT 控制模式执行笛卡尔路径

---

## 🎯 典型使用场景

### 场景 1：第一次捕捉动作

```bash
# 1. 采集并处理
python3 motion_editor_demo.py --name "my_first_motion"

# 按提示完成采集 → 自动生成 delta.yaml
# 最后会显示推荐的回放命令
```

### 场景 2：测试刚才采集的动作

```bash
# 从生成的 delta.yaml 直接测试（先不动，仅查看轨迹）
python3 test_replay_motion.py recordings/my_first_motion_*_delta.yaml --test-only

# 确认轨迹正确后，执行回放
python3 test_replay_motion.py recordings/my_first_motion_*_delta.yaml --speed 0.3
```

### 场景 3：在不同初始位姿回放同一动作

```bash
# 先手动移动机械臂到新起始位置
# 然后回放同一个 delta.yaml 文件（自动相对当前位姿执行）
python3 test_replay_motion.py recordings/my_motion_*_delta.yaml --speed 0.5
```

---

## 📊 文件输出详解

### motion_editor_demo.py 输出三个文件

**1. raw.yaml** — 原始采样数据
```yaml
motion_name: pick_tofu
coordinate_system: flangeInBase
sample_rate_hz: 80
sample_count: 1200
waypoints:
  - ts: 1718033400.123
    pose6: [0.5, 0.2, 0.3, 0.1, 0.2, 0.3]  # [x,y,z,rx,ry,rz]
  - ts: 1718033400.135
    pose6: [...]
  ...
```

**2. processed.yaml** — 纯空间轨迹（无时间戳；拖动快慢/停留已压缩）
```yaml
motion_name: pick_tofu
trajectory_semantic: spatial_only
coordinate_system: flangeInBase
total_arc_length_m: 0.42
waypoint_count: 55
waypoints:
  - index: 0
    s: 0.0          # 归一化弧长参数 [0,1]，非时间
    pose6: [0.5, 0.2, 0.3, 0.1, 0.2, 0.3]
  - index: 1
    s: 0.018
    pose6: [...]
```

**3. delta.yaml** — 空间增量轨迹（**回放用这个**）
```yaml
motion_name: pick_tofu
trajectory_semantic: spatial_only
total_arc_length_m: 0.42
waypoint_count: 55
deltas:
  - index: 0
    delta: [0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
  - index: 1
    delta: [0.001, 0.001, 0.001, ...]
```

---

## 🔧 参数配置

### motion_editor_demo.py

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `--name` | motion | 动作名称 |
| `--hz` | 80 | 采样频率（Hz） |
| `--output` | ./recordings | 输出目录 |
| `--robot-ip` | 192.168.2.160 | 机器人 IP（或 `DEXBOT_ROBOT_IP`） |
| `--local-ip` | 192.168.2.100 | 本机 IP（留空则自动探测） |

### test_replay_motion.py

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `--speed` | 0.5 | 速度缩放 [0, 1] |
| `--duration` | 0.0 | 总时长（秒），0=自动 |
| `--max-linear-vel` | 0.03 | 最大线速（m/s） |
| `--max-angular-vel` | 0.35 | 最大角速（rad/s） |
| `--max-accel` | 0.2 | 最大加速度（m/s²） |
| `--test-only` | — | 仅显示轨迹，不执行 |
| `--robot-ip` | 192.168.2.160 | 机器人 IP（或 `DEXBOT_ROBOT_IP`） |
| `--local-ip` | 192.168.2.100 | 本机 IP（留空则自动探测） |

---

## 💡 关键特性

✅ **完全端到端**  
一条命令完成采集 + 降噪 + 平滑 + 增量提取  
无需手动运行多个脚本

✅ **SE(3) 增量轨迹**  
动作自动适应不同初始位姿  
拟人复合动作 = 法兰坐标系相对运动

✅ **自动数据处理**
- 异常点移除（位置跳变检测）
- 位置平滑（移动平均）
- 姿态平滑（旋转矩阵 SVD 平均）
- 空间重采样（均匀弧长）

✅ **RT 控制模式**  
使用原生 SDK `move_rt_cartesian_path()`  
硬实时轨迹执行

✅ **灵活回放**  
支持速度缩放、时间约束、加速度限制  
可从任意起始位姿回放

---

## 🚀 快速命令速记

```bash
# 一键采集（全自动）
python3 motion_editor_demo.py --name motion

# 测试回放（先检查轨迹）
python3 test_replay_motion.py recordings/*_delta.yaml --test-only

# 实际回放（速度 50%）
python3 test_replay_motion.py recordings/*_delta.yaml --speed 0.5

# 快速回放（速度 80%）
python3 test_replay_motion.py recordings/*_delta.yaml --speed 0.8
```

---

## ⚠️ 注意事项

1. **先关闭控制节点**：采集/回放脚本直连 xCore SDK。运行前请停止对应臂的 `xcore_controller_node`，避免双连接冲突。
2. **机器人状态**：执行前确保机器人已正常初始化
2. **安全距离**：回放前检查工作区是否清空
3. **速度参数**：首次测试建议从 0.3-0.5 开始
4. **拖动缓冲**：采集时的 1 秒缓冲是必要的（吸收初始抖动）
5. **坐标系**：所有操作均在法兰坐标系（flangeInBase）

---

## 📂 目录结构

```
flange_motion_editor/
├── README.md
├── QUICKSTART.md
├── sdk_paths.py                   # 工作空间路径解析
├── sdk_robot.py                   # SDK 连接 / drag / 采样
├── capture_session.py             # 交互式采集流程
├── motion_editor_demo.py          # ✓ 一键采集+处理
├── capture_flange_motion.py       # 单独采集
├── process_flange_motion.py       # 单独处理
├── test_replay_motion.py          # ✓ 回放测试
├── replay_flange_motion.py        # 单独回放
└── recordings/
```

---

最后，祝你使用愉快！🎉
