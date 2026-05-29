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
| 2 | prepare after_rotation_1 → cut_round round_2 | 进入阶段 2 **前** 终端按回车 |
| 3 | prepare after_rotation_2 → vertical_cut | 进入阶段 3 **前** 按回车 |

步骤上设 `wait_before: true` 即可；无 TTY 时用 `touch /tmp/cuttofo_phase_after_round1_continue` 等文件代替回车（路径见 YAML `operator_wait`）。

`cut_round` 执行中若技能上报 `waiting_for_resume`，仍会按 `operator_wait.round_1/round_2` 再停一次（刀 mid-cut 暂停，与阶段间旋转确认不同）。

Manual resume without full workflow:

```bash
ros2 service call /tofu_cut_round/resume cuttofo_skill_interfaces/srv/ResumeTofuCutRound "{round_index: 1}"
```
