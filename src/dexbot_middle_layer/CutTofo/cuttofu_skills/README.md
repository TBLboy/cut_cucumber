# cuttofu_skills

ROS2 **skill** packages for tofu cutting. Each package exposes Action servers; no workflow orchestration here.

Orchestration lives in the sibling package [`../cuttofo_orchestrator/`](../cuttofo_orchestrator/).

## Packages

| Directory | Role |
|-----------|------|
| `cuttofo_skill_interfaces` | Actions / services |
| `cuttofo_skill_common` | Arm adapter, trajectories, IK, errors |
| `cuttofo_skill_tofu_prepare` | Move to prepare pose |
| `cuttofo_skill_tofu_cut_round` | Horizontal cut + return + wait pose (resume via service) |
| `cuttofo_skill_tofu_vertical_cut` | Vertical cut + push |
| `cuttofo_skill_handle_approach` | Phase-1 knife pull (handle lock → 5-step → O6 → retract → home) |

## Build

```bash
../scripts/build_skills.sh
```

Full stack (skills + orchestrator): `../scripts/build_cuttofo.sh`

See [../SKILLS_README.md](../SKILLS_README.md).
