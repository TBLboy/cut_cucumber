# Prepare `target_offset_m` 标定使用说明

本文档说明如何使用 `calibrate_prepare_target_offset.py` 标定豆腐 prepare 阶段的 `target_offset_m`。

## 1. 作用

该标定脚本用于校准 prepare 阶段控制目标上的固定平移补偿：

```text
final target_offset_m = current target_offset_m + (after_flange_pos - before_flange_pos)
```

这里：
- `before_flange_pos` 是 prepare 自动执行到位后、手动拖动前的右臂法兰位置。
- `after_flange_pos` 是你手动把刀刃中心拖到理想目标点之后的右臂法兰位置。
- 脚本输出的是最终推荐值，不是增量值，可以直接写回配置文件。

## 2. 标定对象

脚本对外只暴露两个阶段名：

- `step1` -> `first_cut`
- `step2` -> `after_rotation_1`

对应关系说明：
- `step1` 用于标定横切 prepare 的 `target_offset_m`
- `step2` 用于标定竖切 prepare 的 `target_offset_m`

## 3. 前置条件

运行前请确认：

1. `/tofu_prepare/execute` 对应的 prepare server 已经启动。
2. 视觉链路正常，prepare 能成功执行。
3. 你自己的 GUI 已准备好，能够手动拖动机械臂。
4. 当前机器人 IP 正确。默认使用 `192.168.2.161`。

## 4. 启动机械臂与技能链路

在运行标定脚本之前，先在工作区根目录 `dexbot_ros2_ws` 下准备好对应链路。

### 4.1 编译技能包

如果你刚改过代码，先编译：

```bash
bash src/dexbot_middle_layer/CutTofo/scripts/build_skills.sh
```

### 4.2 Source 工作区环境

每个新终端都建议先执行：

```bash
source install/setup.bash
```

### 4.3 启动 prepare 所需链路

为了让标定脚本能够成功调用 `/tofu_prepare/execute`，至少要把 prepare server 和 perception 链路启动起来。当前仓库里直接可用的命令是：

```bash
ros2 launch cuttofo_orchestrator tofu_skills_bringup_no_approach.launch.py
```

如果你现场已经有自己常用的启动方式，只要最终满足下面两个条件也可以：
- `/tofu_prepare/execute` 已经存在
- perception 正常，prepare 能成功拿到 tofu 的 vision target

### 4.4 可选检查命令

可以用下面命令确认 action server 是否已经起来：

```bash
ros2 action list | grep tofu_prepare
```

正常情况下应能看到：

```text
/tofu_prepare/execute
```

也可以手动测试一次 prepare action：

```bash
ros2 action send_goal /tofu_prepare/execute \
  cuttofo_skill_interfaces/action/ExecuteTofuPrepare \
  "{profile: 'first_cut', use_vision: true, timeout_s: 15.0}" --feedback
```

如果这条命令都能跑通，说明标定脚本调用 prepare action 的基础链路通常也是通的。

## 5. 运行标定脚本

在工作区根目录 `dexbot_ros2_ws` 下执行。

### 标定 `step1`

```bash
python3 src/dexbot_middle_layer/CutTofo/scripts/calibrate_prepare_target_offset.py --step step1
```

### 标定 `step2`

```bash
python3 src/dexbot_middle_layer/CutTofo/scripts/calibrate_prepare_target_offset.py --step step2
```

### 如果要手动指定 IP

```bash
python3 src/dexbot_middle_layer/CutTofo/scripts/calibrate_prepare_target_offset.py --step step1 --ip 192.168.2.161
```

### 如果当前不希望脚本主动 enable arm

```bash
python3 src/dexbot_middle_layer/CutTofo/scripts/calibrate_prepare_target_offset.py --step step2 --skip-enable-arm
```

## 6. 现场操作步骤

### Step A: 启动标定脚本

运行 `step1` 或 `step2` 对应命令。

脚本启动后会打印：
- 当前 step alias
- 内部真实 prepare profile
- 当前初始 `target_offset_m`

### Step B: 触发一次 prepare

终端提示：

```text
按回车开始执行 prepare...
```

此时按一次回车。

脚本会自动调用 `/tofu_prepare/execute`，让机械臂按照当前参数先执行一次 prepare 到位。

### Step C: 自动采集拖动前法兰位姿

prepare 成功后，脚本会自动读取当前右臂法兰 pose，作为：

```text
before
```

这一步不需要你额外操作。

### Step D: 手动拖动到理想目标点

此时你用自己的 GUI 手动拖动机械臂。

目标是：
- 把刀刃中心拖到你预先认定的理想目标点。
- 本次标定默认主要修正的是位置误差，所以尽量少引入额外姿态转动。

### Step E: 自动采集拖动后法兰位姿

拖动完成后，回到终端。

终端提示：

```text
请手动拖动到理想目标点，完成后按回车采集 after...
```

此时再按一次回车。

脚本会自动读取当前右臂法兰 pose，作为：

```text
after
```

### Step F: 查看输出结果

脚本会输出以下内容：

- `initial target_offset_m`
- `before flange_xyz`
- `after flange_xyz`
- `delta_m`
- `recommended target_offset_m`
- `orientation change`

其中最重要的是：

```text
recommended target_offset_m
```

这个值就是建议你写回配置文件的最终值。

## 7. 如何写回配置

把脚本输出的：

```text
recommended target_offset_m
```

写回下面文件中对应 profile 的 `target_offset_m`：

[Tofu Prepare Params](src/dexbot_middle_layer/CutTofo/cuttofu_skills/cuttofo_skill_tofu_prepare/config/tofu_prepare_params.yaml)

对应关系：
- `step1` 写回 `first_cut.target_offset_m`
- `step2` 写回 `after_rotation_1.target_offset_m`

## 8. 输出结果如何理解

### 1. `delta_m`

表示这次你手动拖动导致的法兰位置变化量：

```text
delta_m = after - before
```

### 2. `recommended target_offset_m`

表示脚本已经把当前初始值和这次增量合并后的最终推荐值：

```text
recommended = initial + delta
```

所以这个值可以直接拿来替换配置，不需要你再手算。

### 3. `orientation change`

表示拖动前后法兰姿态变化角度。

如果这个值明显偏大，脚本会给出 warning。含义是：
- 这次拖动不再接近“纯平移修正”
- 结果可能混入姿态误差带来的影响
- 建议你重新做一次，更稳定地只修正位置

## 9. 退出方式

脚本在等待你输入时，如果你不想继续，可以输入：

```text
q
```

然后回车，脚本会退出。

## 10. 建议操作习惯

建议每次只改一个阶段：

1. 先标定 `step1`
2. 写回配置
3. 再单独验证 `step1` prepare 效果
4. 然后再标定 `step2`

这样更容易判断是哪一组 offset 生效，避免一次改太多导致现场难以回溯。
