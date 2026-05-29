# CutTofo config

- **`calibration_result_right.yaml`** — 右臂手眼标定（`T_base_cam`），`cuttofu_vision` / 编排 / GUI 默认加载。
- **`calibration_result_left.yaml`** — 左臂（由右臂几何换算；正式标定请用 GUI 重采）。

Legacy JSON and misc assets for old `ros/` / `sdk/` nodes.

Skill YAML: [`../cuttofu_skills/`](../cuttofu_skills/) (per package `config/`).

Workflow YAML: [`../cuttofo_orchestrator/config/tofu_workflow_params.yaml`](../cuttofo_orchestrator/config/tofu_workflow_params.yaml) (`CUTTOFO_WORKFLOW_CONFIG`).
