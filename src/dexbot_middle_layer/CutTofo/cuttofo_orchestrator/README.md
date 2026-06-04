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

Manual resume without full workflow:

```bash
ros2 service call /tofu_cut_round/resume cuttofo_skill_interfaces/srv/ResumeTofuCutRound "{round_index: 1}"
```
