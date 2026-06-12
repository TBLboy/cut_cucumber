# Current Session

## Last Updated

- 2026-06-12 11:12 CST

## Current Objective

- second_cross_cut 左臂 handoff per-candidate offset — **代码已交付**；待完整 workflow 联调

## Current Business Logic Position

- Main path: transfer → reorient → left_handoff（per-candidate offset 已接入选优）
- Active branch: None

## Completed This Session

- **Per-candidate handoff offset**：删除 params 全局 `right_flange_target_offset`；每条候选自带 `derived_right_flange_target_offset`；选优 loop 按候选 offset 算 tcp + IK。
- **配置/脚本/文档**：config、capture 脚本、`启动指令.md`、workflow/debug 日志已对齐。
- **构建验证**：`cuttofo_skill_tofu_second_cross_cut` build + `debug_left_handoff --dry-run` ✓
- **关联（非 CutTofo）**：GUI 左臂关节读数冻结 — 根因在 `dexbot_bottom_layer` 控制器 UDP 缓存，已修复（见 `src/gui/.project-log`）。

## Verification

- Per-candidate offset：dry-run ✓；此前真机 debug_left_handoff 到位 ✓
- 完整 8 cycle workflow：未在本轮验证

## Next Steps

1. `_DEBUG_STOP_AFTER_TRANSFER = False` → 真机完整 workflow 联调
2. 确认多 cycle 下 left_handoff 选优稳定
3. 候选姿态采集规范（同刀点、只变姿态）按需迭代
