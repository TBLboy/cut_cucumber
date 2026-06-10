# Current Session

## Last Updated

- 2026-06-10 CST

## Current Objective

- 优化切豆腐端到端自动化效果，逐步减少人工介入；当前优先消除“第二次斜切后人工拨掉豆腐条”的步骤。

## Current Business Logic Position

- Main path: `tofu_workflow_params.yaml` orchestrator -> `handle_approach:default` -> `prepare:first_cut` -> `cut_round:round_1` -> `operator rotate board` -> `prepare:first_cut` -> `cut_round:round_2` -> `operator remove tofu strips` -> `operator rotate tofu upright` -> `prepare:after_rotation_1` -> `vertical_cut:default`
- Current node: 开始把“人工拨条”从 operator step 变成机器人自主动作，作为减少人工介入的第一优先级。
- Active branch: `cut_to_fo_featrue`

## Completed This Session

1. 新建 `cuttofo_skill_tofu_second_cross_cut` 包骨架，加入独立 `debug_hook_lift` 调试入口。
2. 修复独立调试脚本的 ROS service 调用模型：为节点挂载 `MultiThreadedExecutor` 并后台 spin，解决 `enable_arm(True)` future 无人处理导致的超时。
3. 完成 hook-lift 真机闭环首轮验证：
   - `--dry-run` 可正确打印 waypoint。
   - 实机执行成功返回 `hook_lift execution complete`。
4. 将 hook-lift 姿态参数语义从“欧拉角单轴增量”重构为与 `prepare.plane_angle_deg` 一致的绝对刀面倾角语义：
   - 新参数为 `hook_target_plane_angle_deg`
   - 含义为右臂法兰 `+Z` 与 base `XZ` 平面的线面夹角
   - 复用 `build_rotation_with_edge_dir(...)` 生成姿态
5. 将调试脚本的全部可调参数收敛到脚本开头 `DEBUG_CONFIG`，便于现场直接改数值调试。
6. 定位运行时参数不生效的原因：普通 `colcon build` 产生 install 副本，`ros2 run` 读取旧安装代码；已改为 `--symlink-install` 重新构建，后续源码改值可直接反映到运行时。
7. 将 hook-lift 轨迹从“平移+姿态同步变化”重构为连续两阶段 RT 路径：先到目标刀面倾角，再保持该姿态完成上挑/平移。
8. 将 `cuttofo_skill_tofu_second_cross_cut` 从占位包升级为真正的 skill server：
   - `tofu_second_cross_cut_node.py` 挂载 `/tofu_second_cross_cut/execute` ActionServer
   - `tofu_second_cross_cut_workflow.py` 实现最小 `cut_down -> hook_lift -> return_next_anchor` 循环
9. 在 orchestrator 中接入新 skill 类型 `second_cross_cut`：
   - 新增 `second_cross_cut_action_name`
   - `workflow_runner.py` 新增 ActionClient 与 profile-only goal 构造
10. 新增并行的豆腐 workflow v2 调试入口：
   - `config/tofu_workflow_v2_params.yaml`
   - `launch/skills_bringup_v2.launch.py`
   - `launch/tofu_workflow_execute_v2.launch.py`
   仅把标准豆腐 workflow 的第二次横切替换为 `second_cross_cut`，其余环节保持不变。
11. 完成本轮静态验证：
   - `python3 -m py_compile` 通过
   - `tofu_workflow_v2_params.yaml` YAML 解析通过
   - `colcon build --paths cuttofo_orchestrator cuttofu_skills/cuttofo_skill_tofu_second_cross_cut --symlink-install` 通过
12. 补齐根工作空间构建链缺口：`build_cuttofo.sh` 已纳入 `cuttofo_skill_tofu_second_cross_cut`，并在根工作空间完整重建后确认 v2 launch 已进入 root install。
13. 完成 root install 侧 launch 验证：
   - `ros2 launch cuttofo_orchestrator skills_bringup_v2.launch.py --show-args` 通过
   - `ros2 launch cuttofo_orchestrator tofu_workflow_execute_v2.launch.py --show-args` 通过
14. 按当前调试诉求新增临时 `v2 no_approach` 变体：
   - `config/tofu_workflow_v2_no_approach_params.yaml`
   - `launch/tofu_skills_bringup_v2_no_approach.launch.py`
   - `launch/tofu_workflow_execute_v2_no_approach.launch.py`
   该入口直接从 `prepare:first_cut` 起步，跳过 `handle_approach`，同时保留 `round_2 -> second_cross_cut` 的 v2 调试链路。
15. 完成 `v2 no_approach` 静态验证：
   - `python3 -m py_compile` 新增 no-approach v2 launch 文件通过
   - root install 侧 `ros2 launch cuttofo_orchestrator tofu_skills_bringup_v2_no_approach.launch.py --show-args` 通过
   - root install 侧 `ros2 launch cuttofo_orchestrator tofu_workflow_execute_v2_no_approach.launch.py --show-args` 通过
16. 针对第二次横切残余的“轮次边界重复上下电/动作重新起步感”继续优化 `second_cross_cut` 连续性：
   - 将执行模型从“每轮一次 RT 请求”改为“整个 `round_2` 全轮次共用一次 RT 笛卡尔路径请求”
   - 在 `tofu_second_cross_cut_workflow.py` 中预构建所有 cycle 的 `cut_down -> hook_lift -> return_next_anchor` waypoint，并汇总为单个 `all_waypoints`
   - `feedback_cb` 的总 waypoint 计数同步改为基于 `len(all_waypoints)`
17. 完成上述连续性优化后的静态验证：
   - `python3 -m py_compile cuttofo_skill_tofu_second_cross_cut/.../tofu_second_cross_cut_workflow.py` 通过
   - `colcon build --paths cuttofo_skills/cuttofo_skill_tofu_second_cross_cut --symlink-install` 通过
   - root install 侧 `ros2 launch cuttofo_orchestrator tofu_workflow_execute_v2_no_approach.launch.py --show-args` 通过

## Problems And Resolutions

1. **SAM3 提示词冲突**：`cucumber_hold_node` 发布 "cucumber" 与 `handle_approach_node` 发布 "wooden cleaver handle" 互相覆盖。修复：从 `skills_bringup.launch.py` 移除 cucumber_hold_server include（豆腐工作流不涉及黄瓜对象，cucumber 有自己独立的 bringup 文件）。
2. **相机画面不显示**：`tofu_workflow_execute.launch.py` 中 `show_camera_display` 默认值写成了 `"false"`，覆盖了 vision_bringup 自身的 `true` 默认值。修复：改为 `"true"`。
3. **RealSense 分辨率默认值错误**：`rs_color_profile` 和 `rs_depth_profile` 默认值写成 `1280,720,30`，与 vision_bringup 的 `424x240x15` / `640x480x15` 不匹配。修复：改为与 vision_bringup 一致的默认值。
4. **colcon 无法发现 CutTofo 包**：`colcon list` 只发现 workspace 根目录下 11 个包，`src/dexbot_middle_layer/CutTofo/` 下 17 个包全部缺失。原因未深究。绕过方案：由于 install 用 egg-link 指向 build 目录，手动同步源码 Python 到 build；launch 文件本身是 symlink 链，源码编辑直接生效。

## Verification

- `python3 -m py_compile` 新增 orchestrator / second_cross_cut / v2 launch 相关 Python 文件通过
- `python3` + `yaml.safe_load` 确认 `tofu_workflow_params.yaml`、`tofu_workflow_v2_params.yaml`、`tofu_second_cross_cut_params.yaml` 解析通过
- `colcon build --paths cuttofo_orchestrator cuttofu_skills/cuttofo_skill_tofu_second_cross_cut --symlink-install` 通过
- 根工作空间执行 `src/dexbot_middle_layer/CutTofo/scripts/build_cuttofo.sh` 后，新增 v2 launch 已进入 root install
- `source /home/tbl/Project/cucumber/dexbot_ros2_ws/install/setup.bash && ros2 launch cuttofo_orchestrator skills_bringup_v2.launch.py --show-args` 通过
- `source /home/tbl/Project/cucumber/dexbot_ros2_ws/install/setup.bash && ros2 launch cuttofo_orchestrator tofu_workflow_execute_v2.launch.py --show-args` 通过

## Files Changed

- `src/dexbot_middle_layer/CutTofo/cuttofo_orchestrator/launch/tofu_workflow_execute.launch.py`（修改）
- `src/dexbot_middle_layer/CutTofo/cuttofo_orchestrator/launch/skills_bringup.launch.py`（修改：移除 cucumber_hold）
- `src/dexbot_middle_layer/CutTofo/cuttofo_orchestrator/cuttofo_orchestrator/workflow_runner.py`（修改）
- `src/dexbot_middle_layer/CutTofo/cuttofo_orchestrator/cuttofo_orchestrator/workflow_config.py`（修改）
- `src/dexbot_middle_layer/CutTofo/cuttofo_orchestrator/cuttofo_orchestrator/tofu_task_orchestrator.py`（修改）
- `src/dexbot_middle_layer/CutTofo/cuttofo_orchestrator/config/tofu_workflow_v2_params.yaml`（新增）
- `src/dexbot_middle_layer/CutTofo/cuttofo_orchestrator/launch/skills_bringup_v2.launch.py`（新增）
- `src/dexbot_middle_layer/CutTofo/cuttofo_orchestrator/launch/tofu_workflow_execute_v2.launch.py`（新增）
- `src/dexbot_middle_layer/CutTofo/cuttofo_orchestrator/config/tofu_workflow_v2_no_approach_params.yaml`（新增）
- `src/dexbot_middle_layer/CutTofo/cuttofo_orchestrator/launch/tofu_skills_bringup_v2_no_approach.launch.py`（新增）
- `src/dexbot_middle_layer/CutTofo/cuttofo_orchestrator/launch/tofu_workflow_execute_v2_no_approach.launch.py`（新增）
- `src/dexbot_middle_layer/CutTofo/cuttofu_skills/cuttofo_skill_tofu_second_cross_cut/**`（新增/修改）
- `src/dexbot_middle_layer/CutTofo/.project-log/current-session.md`（追记）
- `src/dexbot_middle_layer/CutTofo/.project-log/progress.md`（待追记）
- `src/dexbot_middle_layer/CutTofo/启动指令.md`（追记）

## Current State

- 第二次横切新包 `cuttofo_skill_tofu_second_cross_cut` 已从调试包升级为可被 workflow 编排调用的正式 skill server。
- 首个原子动作 `debug_hook_lift` 已可在 ROS 控制节点上独立执行，当前核心轨迹语义为：
  - `tilt_then_translate`
  - 先到目标 `hook_target_plane_angle_deg`
  - 再在保持该姿态的前提下完成上挑/平移
- `hook_target_plane_angle_deg` 的姿态控制语义已与 `prepare.plane_angle_deg` 对齐，不再使用欧拉角单轴增量。
- `tofu_second_cross_cut_params.yaml` 已补齐为可直接驱动 workflow 的 profile 结构，当前包含 `cut` / `hook_lift` / `motion` / `human_wait`。
- 新增 `tofu_workflow_v2` 调试 workflow：第二次横切步骤已切换为 `second_cross_cut`，其余环节保持标准豆腐 workflow 不变。
- 新增 `tofu_workflow_v2_no_approach` 临时调试 workflow：在保留 v2 第二次横切替换逻辑的同时，入口直接跳过 `handle_approach`，便于只测切豆腐链路。
- `second_cross_cut` 当前已进一步改成“整个 round_2 全轮次单次 RT 请求”的执行模式，用于压掉轮次边界的重复控制切换感。
- 当前已确认：
  1. ROS service 链路通。
  2. hook-lift 可执行成功。
  3. `second_cross_cut` 已被 orchestrator 识别并可构造 goal。
  4. v2 workflow 配置与 launch 文件已落地并通过 root install 侧 `--show-args` 验证。
  5. v2 no-approach workflow 配置与 launch 文件已落地并通过 root install 侧 `--show-args` 验证。
- 当前未确认：
  1. `second_cross_cut` 的最小 `cut_down -> hook_lift -> return_next_anchor` 循环在“全轮次单 RT 请求”改造后，是否已经彻底消除轮次边界的重复上下电/重新起步感，仍需真机复验。
  2. `hook_target_plane_angle_deg=150` 的物理效果是否优于 `140/145` 仍需继续真机比较。
  3. 左臂拨条、容器转运、并行双臂回位等后续链路仍未接入当前最小版 workflow。

## Next Steps

- 在 `tofu_workflow_v2` 上做 `second_cross_cut` 最小链路真机联调：优先验证 `cut_down -> hook_lift -> return_next_anchor` 是否能连续执行。
- 优先使用 `tofu_workflow_v2_no_approach` 做真机联调，先排除 `handle_approach` 对切豆腐测试节奏的干扰。
- 优先复验 `second_cross_cut` 在“全轮次单 RT 请求”后的连续性，重点观察 `hook_lift -> return_next_anchor -> 下一刀 cut_down` 之间是否还残留重复上下电/顿挫感。
- 继续围绕 `debug_hook_lift` / `second_cross_cut` 做参数收敛：重点比较 `hook_target_plane_angle_deg=140/145/150` 的效果。
- 验证 base `+Y` 平移是否等价于现场期望的“上挑”方向；若不一致，改主平移方向语义而不是继续硬调数值。
- 后续在 v2 workflow 上逐步补入 `transfer_to_drop_zone -> left_scrape_drop -> 双臂并行回位`。
