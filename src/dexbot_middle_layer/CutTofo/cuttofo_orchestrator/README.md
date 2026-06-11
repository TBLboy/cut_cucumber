# cuttofo_orchestrator

Thin workflow layer for CutTofo (aligned with `rokae_orchestrator`).

- Calls skill Action/Service clients only; no motion/IK here.
- Sibling to `cuttofu_skills/`, not inside it.
- `tofu_task_orchestrator` runs the workflow once and exits.

## Launch

**Normal (2 terminals):** vision in T1, full stack in T2:

```bash
# T1
ros2 launch cuttofu_vision vision_bringup.launch.py ...

# T2 — all skill servers + tofu_state + run workflow once
ros2 launch cuttofo_orchestrator tofu_workflow_execute.launch.py
```

**Segment debug:** same T1, T2 without orchestrator (manual Action / single skill):

```bash
ros2 launch cuttofo_orchestrator tofu_workflow_execute.launch.py run_orchestrator:=false
# same as skills_bringup.launch.py
```

Skills only (alias):

```bash
ros2 launch cuttofo_orchestrator skills_bringup.launch.py
```

**仅黄瓜（不切豆腐）：** 同上 T1 视觉，T2：

```bash
ros2 launch cuttofo_orchestrator cucumber_workflow_execute.launch.py
```

加载 `config/cucumber_workflow_params.yaml`，`tofu_state_node` 默认 `class_filter:=cucumber`。

## Config

`config/tofu_workflow_params.yaml` — 豆腐全流程。仅黄瓜用 `config/cucumber_workflow_params.yaml`（或由 `cucumber_workflow_execute.launch.py` 自动设置 `CUTTOFO_WORKFLOW_CONFIG`）。

**三阶段与操作员确认：**

| 阶段 | steps | 确认 |
|------|-------|------|
| 1 | handle_approach → prepare first_cut → cut_round round_1 | 无，启动后自动跑 |
| 2 | prepare **first_cut** → cut_round round_2 | 进入阶段 2 **前** 确认（第二次横切，刀位同阶段 1） |
| 3 | prepare **after_rotation_1** → vertical_cut | 进入阶段 3 **前** 确认（竖切 90° 预备） |

步骤上设 `wait_before: true` 即可。确认继续（须在提示出现**之后**）：

```bash
# 推荐：任意终端
ros2 service call /cuttofo_operator/continue std_srvs/srv/Trigger

# 或 touch（路径见 YAML operator_wait.*.wait_continue_file）
touch /tmp/cuttofo_phase_after_round1_continue
```

`ros2 launch` 下终端回车不可靠；推荐 service/touch。

编排器为 **tick 状态机**（`workflow_runner.py`）：主循环只做 `spin_once` + 状态推进，操作员等待/发 Action 均不阻塞 ROS。`send_goal_timeout_sec` 默认 60s（原 15s 易在轮转后 prepare 上报超时）。

豆腐 `round_1/round_2` 已 `skip_human_wait`：横切整轮结束后 Action 直接 success，**只在** `wait_before`（`phase_after_round_*`）转豆腐一次再进下一阶段。

## V2 Workflow Entry

`tofu_workflow_v2` / `tofu_workflow_v2_no_approach` 现在支持在启动时用命名入口选择从哪个阶段进入，不再需要为了“跳过前置阶段”复制新的 steps 编排。

典型用法：

```bash
ros2 launch cuttofo_orchestrator tofu_workflow_execute_v2.launch.py workflow_entry:=full
ros2 launch cuttofo_orchestrator tofu_workflow_execute_v2.launch.py workflow_entry:=second_cut_prepare
ros2 launch cuttofo_orchestrator tofu_workflow_execute_v2.launch.py workflow_entry:=second_cross_cut
ros2 launch cuttofo_orchestrator tofu_workflow_execute_v2.launch.py workflow_entry:=vertical_cut_prepare
```

`tofu_workflow_execute_v2_no_approach.launch.py` 默认入口是 `workflow_entry:=no_approach`，也可以手动切到更后的阶段：

```bash
ros2 launch cuttofo_orchestrator tofu_workflow_execute_v2_no_approach.launch.py workflow_entry:=no_approach
ros2 launch cuttofo_orchestrator tofu_workflow_execute_v2_no_approach.launch.py workflow_entry:=second_cut_prepare
```

当前入口语义：

- `full`：完整 v2 工作流，从 `handle_approach` 开始。
- `no_approach`：跳过 `handle_approach`，从第一次横切 `prepare:first_cut` 开始。
- `second_cut_prepare`：跳过第一次横切，直接进入第二次横切 `prepare:second_cut`。
- `second_cross_cut`：直接进入第二次横切执行段。
- `vertical_cut_prepare`：直接进入竖切前 `prepare:after_rotation_1`。

注意：

- 这只是“启动时选择入口”，不是运行中热跳阶段。
- 从中途入口进入时，orchestrator 会先弹出该入口专属的人工确认提示，确认现场状态已经被人工摆到对应阶段后再继续。
- `second_cut_prepare` / `vertical_cut_prepare` 这类入口会跳过该首 step 自带的历史阶段 wait 文案，避免把“从中途直接进入”误提示成“上一阶段刚执行完”。

