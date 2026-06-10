# Current Session

## Last Updated

- 2026-06-09 CST

## Current Objective

- 优化切豆腐端到端自动化效果，逐步减少人工介入；当前优先消除“第二次斜切后人工拨掉豆腐条”的步骤。

## Current Business Logic Position

- Main path: `tofu_workflow_params.yaml` orchestrator -> `handle_approach:default` -> `prepare:first_cut` -> `cut_round:round_1` -> `operator rotate board` -> `prepare:first_cut` -> `cut_round:round_2` -> `operator remove tofu strips` -> `operator rotate tofu upright` -> `prepare:after_rotation_1` -> `vertical_cut:default`
- Current node: 开始把“人工拨条”从 operator step 变成机器人自主动作，作为减少人工介入的第一优先级。
- Active branch: `cut_to_fo_featrue`

## Completed This Session

1. 规划拔刀+切豆腐一键启动集成方案（plan mode）。
2. 修改 `tofu_workflow_execute.launch.py`：
   - 新增 `vision_bringup` 引入（`cuttofu_vision`，`tofu_vision_params.yaml`）
   - 新增 `task_visualizer` 引入（`cuttofo_task_visualizer`）
   - orchestrator 包装 `TimerAction`（默认 2s 延迟）
   - 新增 5 个 launch arguments
3. 修改 `workflow_runner.py`：PREFLIGHT 检查改为动态收集所有 steps 引用的 skill servers
4. 补充 `启动指令.md`：追加带拔刀全流程的一键启动与手动测试命令

## Problems And Resolutions

1. **SAM3 提示词冲突**：`cucumber_hold_node` 发布 "cucumber" 与 `handle_approach_node` 发布 "wooden cleaver handle" 互相覆盖。修复：从 `skills_bringup.launch.py` 移除 cucumber_hold_server include（豆腐工作流不涉及黄瓜对象，cucumber 有自己独立的 bringup 文件）。
2. **相机画面不显示**：`tofu_workflow_execute.launch.py` 中 `show_camera_display` 默认值写成了 `"false"`，覆盖了 vision_bringup 自身的 `true` 默认值。修复：改为 `"true"`。
3. **RealSense 分辨率默认值错误**：`rs_color_profile` 和 `rs_depth_profile` 默认值写成 `1280,720,30`，与 vision_bringup 的 `424x240x15` / `640x480x15` 不匹配。修复：改为与 vision_bringup 一致的默认值。
4. **colcon 无法发现 CutTofo 包**：`colcon list` 只发现 workspace 根目录下 11 个包，`src/dexbot_middle_layer/CutTofo/` 下 17 个包全部缺失。原因未深究。绕过方案：由于 install 用 egg-link 指向 build 目录，手动同步源码 Python 到 build；launch 文件本身是 symlink 链，源码编辑直接生效。

## Verification

- `python3 -m py_compile` 两只修改文件均通过
- `ros2 launch ... --show-args` 确认参数声明正确
- launch 文件 symlink 链确认生效（install → build → source）
- Python 模块手动同步到 build 目录确认一致

## Files Changed

- `src/dexbot_middle_layer/CutTofo/cuttofo_orchestrator/launch/tofu_workflow_execute.launch.py`（修改）
- `src/dexbot_middle_layer/CutTofo/cuttofo_orchestrator/launch/skills_bringup.launch.py`（修改：移除 cucumber_hold）
- `src/dexbot_middle_layer/CutTofo/cuttofo_orchestrator/cuttofo_orchestrator/workflow_runner.py`（修改）
- `src/dexbot_middle_layer/CutTofo/启动指令.md`（追记）

## Current State

- 三个运行时 bug（SAM3 提示词冲突、无相机画面、分辨率不匹配）已修复。
- 所有改动已同步到运行时路径，等待真机验证。
- 无拔刀变体不受影响。
- 新的优化方向已明确：当前不是继续单点修 bug，而是提升整个切豆腐 workflow 的端到端自治度。
- 当前人工介入点共 3 个：
  1. 第一次斜切后人工旋转豆腐所在案板。
  2. 第二次斜切后人工拨掉切下来的豆腐条。
  3. 再次人工旋转豆腐，准备竖切。
- 当前首要目标是消除第 2 个介入点，让机械臂 + 灵巧手在第二次斜切后自主处理豆腐条。
- 初步分析：该动作本质不是再切一刀，而是“接触式清料 / 拨料”子任务；它比 cut_round 更接近一个带顺应性的 manipulation skill，重点在于避免把已成形的锯齿面压坏，同时把条状残料稳定拨离主块。

## Next Steps

- 为“第二次斜切后自主拨条”定义动作目标：拨条方向、接触区域、允许残留、与主块最小安全间距。
- 梳理现有 skill 中可复用的执行能力：右臂持刀 / 左臂灵巧手、RT/NRT 笛卡尔动作、阻抗/位置控制、视觉重定位。
- 明确该步骤应落在现有 orchestrator 中的新 skill，还是先作为 `prepare` / `vertical_cut` 前的过渡步骤验证。
- 真机先做最小实验：单独验证“拨条”动作是否能稳定移除切条且不破坏锯齿面。
