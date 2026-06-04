# CutTofo Skills + Orchestrator

## Layout

```
CutTofo/
├── cuttofu_skills/          # skill packages (motion, IK, action servers)
│   ├── cuttofo_skill_interfaces/
│   ├── cuttofo_skill_common/
│   ├── cuttofo_skill_tofu_prepare/
│   ├── cuttofo_skill_tofu_cut_round/
│   ├── cuttofo_skill_tofu_vertical_cut/
│   └── cuttofo_skill_handle_approach/
├── cuttofo_orchestrator/    # thin workflow (Action clients only)
└── toolbox/                 # URDF assets
```

Legacy `ros/` and `sdk/` are unchanged.

## Skill packages

| Package | Node | Action / Service |
|---------|------|----------------|
| `cuttofo_skill_common` | — | Shared arm adapter, trajectories, IK, errors |
| `cuttofo_skill_interfaces` | — | Action/Service definitions |
| `cuttofo_skill_tofu_prepare` | `tofu_prepare_node` | `/tofu_prepare/execute` |
| `cuttofo_skill_tofu_cut_round` | `tofu_cut_round_node` | `/tofu_cut_round/execute`, `/tofu_cut_round/resume` |
| `cuttofo_skill_tofu_vertical_cut` | `tofu_vertical_cut_node` | `/tofu_vertical_cut/execute` |
| `cuttofo_skill_handle_approach` | `handle_approach_node` | `/handle_approach/execute` |

Human rotation wait: skill blocks at wait pose and sets `waiting_for_resume` in feedback; **orchestrator** prompts the operator and calls `/tofu_cut_round/resume`.

## Orchestrator

| Package | Executable | Role |
|---------|------------|------|
| `cuttofo_orchestrator` | `tofu_task_orchestrator` | Sequences prepare → cut_round → … → vertical_cut, then **exits** |

See [cuttofo_orchestrator/README.md](cuttofo_orchestrator/README.md).

## Config

| Package | YAML | Env override |
|---------|------|----------------|
| `cuttofo_skill_common` | `config/arms.yaml` | `CUTTOFO_ARM_CONFIG` |
| `cuttofo_skill_tofu_prepare` | `config/tofu_prepare_params.yaml` | `CUTTOFO_PREPARE_CONFIG` |
| `cuttofo_skill_tofu_cut_round` | `config/tofu_cut_round_params.yaml` | `CUTTOFO_CUT_ROUND_CONFIG` |
| `cuttofo_skill_tofu_vertical_cut` | `config/tofu_vertical_cut_params.yaml` | `CUTTOFO_VERTICAL_CUT_CONFIG` |
| `cuttofo_skill_handle_approach` | `config/handle_approach_params.yaml` | `CUTTOFO_HANDLE_APPROACH_CONFIG` |
| `cuttofo_orchestrator` | `config/tofu_workflow_params.yaml` | `CUTTOFO_WORKFLOW_CONFIG` |

## Build

```bash
./src/dexbot_middle_layer/CutTofo/scripts/build_cuttofo.sh
source install/setup.bash
export DEXBOT_WS_ROOT="$(pwd)"
```

Skills only: `./scripts/build_skills.sh`

## Launch full workflow

```bash
ros2 launch cuttofo_orchestrator tofu_workflow_execute.launch.py
```

Debug skills without orchestrator:

```bash
ros2 launch cuttofo_orchestrator skills_bringup.launch.py
```

## Profile mapping

| Profile | Legacy phases |
|---------|----------------|
| `first_cut` | 斜切预备（阶段 1/2 横切 round_1、round_2 均用此 profile） |
| `after_rotation_1` | 竖切预备（阶段 3 vertical_cut 前，plane_angle 90°） |
| `after_rotation_2` | 备用竖切几何（当前 orchestrator 未使用） |
| `round_1` | Phase3 cut + wait pose |
| `round_2` | Phase5 cut + wait pose |
| `default` | Phase7 vertical cut |

## Adding a new skill

1. Add package under `cuttofu_skills/cuttofo_skill_<name>/`
2. Define actions in `cuttofo_skill_interfaces` if needed
3. Add server launch under the skill package
4. Extend `cuttofo_orchestrator/config/tofu_workflow_params.yaml` `steps` and orchestrator `TofuTaskOrchestrator._run_step`
5. Include skill launch in `tofu_workflow_execute.launch.py` when needed
