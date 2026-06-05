# Sauce Pour — 独立测试指南

## 依赖

- 左臂 xCore 控制器已启动（`dexbot_bringup dual_xcore_controllers`）
- O6 灵巧手 CAN 接口正常
- `robot.tool_offset` 已填写（IK 转换 TCP→法兰必用）
- `phase_b_b.flange_pose_candidates` 已采集（B-b 浇汁位姿必用，见下方）

## 参数准备

### robot.tool_offset

填写 `sauce_pour_params.yaml`，瓶口在法兰坐标系下的 x/y/z 偏移：

```yaml
robot:
  tool_offset:
    x: <测量值>   # m
    y: <测量值>   # m
    z: <测量值>   # m
```

### 采集法兰姿态候选

将机械臂用 teach 模式拖到浇汁位姿，运行：

```bash
# 交互模式（多次回车采集多个位姿）
ros2 run cuttofo_skill_sauce_pour capture_left_flange_pose

# 单次模式（采一个位姿后退出）
ros2 run cuttofo_skill_sauce_pour capture_left_flange_pose --once
```

每次回车读取当前法兰位姿，自动编号 `capture_1`、`capture_2`... 写入 `phase_b_b.flange_pose_candidates`。建议采 2-3 个不同角度。


## 采集真实豆腐坐标（可选）

有实物豆腐时，可用采集脚本记录 sauce 阶段目标点，后续无豆腐时反复用于虚拟测试。

### 前置条件

- 视觉管线已启动（SAM 检测可用）
- 右臂相机能看到完整豆腐

### 采集

```bash
ros2 run cuttofo_skill_sauce_pour capture_tofu_sauce_target --timeout 20 --output tofu_sauce_target.json
```

脚本会：发 SAM prompt → 检测豆腐 → 计算上表面中心 → 转换到左臂 base → 加上 `tcp_target_offset` → 保存 JSON。

输出字段：
- `tofu_center_right_base`：右臂 base 上表面中心（用于发布虚拟 topic）
- `tofu_center_left_base`：左臂 base 上表面中心
- `tcp_target`：sauce B-b 阶段 TCP 目标点

### 用采集结果做虚拟测试

将 JSON 中的 `tofu_center_right_base` 填入下方 topic pub 命令的 x/y/z：

## 测试步骤

### 1. 模拟豆腐中心坐标

```bash
ros2 topic pub \
  --qos-durability transient_local \
  --qos-reliability reliable \
  --qos-depth 1 \
  --rate 1 \
  /cuttofu/perception/shared_tofu_geometry \
  dexbot_interfaces_mid/msg/ObjectStateArray \
  "{objects: [{class_id: 'tofu', confidence: 1.0, pose: {position: {x: 0.25, y: -0.10, z: 0.05}, orientation: {w: 1.0}}}]}"
```

> x/y/z 是右臂 base 坐标系下的豆腐上表面中心，按实际位置调整。

### 2. 启动 node

```bash
ros2 run cuttofo_skill_sauce_pour sauce_pour_node
```

### 3. 发送 Action（完整流程）

```bash
ros2 action send_goal /sauce_pour/execute \
  cuttofo_skill_interfaces/action/ExecuteSaucePour \
  "{profile: 'default', use_vision: true, replay_only: false, timeout_s: 120.0}"
```

流程：ready → A 抓瓶 → B-a 抬升 → B-b 浇汁位姿 → C 挤酱 → D 放瓶 → E 归位

### 4. 仅回放（跳过 B-b/C/D/E）

```bash
ros2 action send_goal /sauce_pour/execute \
  cuttofo_skill_interfaces/action/ExecuteSaucePour \
  "{profile: 'default', use_vision: false, replay_only: true, timeout_s: 60.0}"
```

只执行 ready + A 抓瓶，不触发浇汁逻辑。

## 注意

- 步骤 1 和步骤 2 顺序无关（TRANSIENT_LOCAL 缓存最后一条消息）
- 视觉管线不需要启动
- 跑完整流程前先用 `replay_only=true` 确认抓瓶正常
