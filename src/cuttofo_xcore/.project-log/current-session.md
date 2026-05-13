# Current Session

## Last Updated

- 2026-05-13 Local Time

## Current Objective

视觉引导切豆腐 Phase 2：TCP Offset 代码实施与验证

## Completed This Session

### TCP Offset 实施完成

| # | 文件 | 改动 |
|---|------|------|
| 1 | `config/cuttofo_config.yaml` | 两臂新增 `tcp_offset: [0,0,0]`；`tip_link` 从 `link_tcp` 改为 `link7` |
| 2 | `xcore_arm_adapter.py` | 加载 `tcp_offset`；`get_pose/compute_fk` 返回 TCP 位姿；`solve_ik` 内部补偿 |
| 3 | `execute_prepare_pose.py` | 删除硬编码 `_FLANGE_TO_TCP`；从 config 读取参数 |
| 4 | `prepare_pose_selector.py` | `--tip-link` 默认值改为 `link7` |

### 验证

- `colcon build` ✅
- FK 数学验证 ✅
- Launch args 正常 ✅
- `knife_prepare_action_server.py` 无需修改 ✅

## Files Changed

- `config/cuttofo_config.yaml`
- `cuttofo_xcore/xcore_arm_adapter.py`
- `cuttofo_xcore/execute_prepare_pose.py`
- `cuttofo_xcore/prepare_pose_selector.py`

## Current State

- TCP offset 补偿已实施，默认值 [0,0,0]（TCP=法兰原点）
- 标定后填入实际偏移值即可生效，无需改代码

## Next Steps

1. 实机测试 TCP offset 补偿是否正常工作
2. TCP 标定工具实现（多点标定法）
