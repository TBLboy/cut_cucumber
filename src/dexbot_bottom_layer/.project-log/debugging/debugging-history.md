# Debugging History

## 2026-06-12 - Joint Readout Stale During Drag (UDP Cache)

- **Symptom**: `/arm_l/joint_states` publishes ~50 Hz but positions frozen; `get_state` returns same stale values. GUI shows frozen left arm joints.
- **Root Cause**: `get_joint_readout_rad()` → `get_joint_positions()` served UDP `jointPos_m` cache. During manual drag, UDP stream may not update while `jointPos(ec)` does.
- **Fix**: `query_joint_positions_for_readout()` always calls synchronous `jointPos(ec)`; wired from `get_joint_readout_rad()`.
- **Deploy**: `colcon build --packages-select dexbot_bottom_layer`; restart xcore controller nodes.
- **Verification**: User confirmed GUI left arm readback updates after controller restart.
- **Files**: `lbot_robot_xcore.py`, `robot_controller_state.py`, `xcore_controller_node.py` (consumer unchanged, uses readout API).
