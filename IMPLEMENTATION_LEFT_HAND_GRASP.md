# 左臂灵巧手与检查点实现

**实现日期:** 2026-06-11  
**状态:** ✅ 完成

---

## 📋 实现内容

### 1️⃣ 灵巧手初始化指令（仅第一次）

**功能:** 在左臂第一次把手放在刀上之前，发送一次灵巧手关节指令

**指令:** `[0, 57, 100, 100, 100, 100]`

**实现位置:**
- **文件:** `src/dexbot_middle_layer/CutTofo/cuttofu_skills/cuttofo_skill_tofu_second_cross_cut/cuttofu_skill_tofu_second_cross_cut/tofu_second_cross_cut_workflow.py`
- **行号:** 720-729
- **逻辑:**
  - 添加全局跟踪标志 `left_hand_first_grasp_sent`（第 401 行）
  - 在左臂第一次移动到刀之前检查该标志
  - 如果为 False，发送灵巧手指令并将标志设置为 True
  - 后续循环不再发送（已 grasping）

**代码片段:**
```python
# Send left hand grasp command on first cycle only
if not left_hand_first_grasp_sent:
    left_hand_first_grasp_sent = True
    left_hand_grasp_joints = [0, 57, 100, 100, 100, 100]
    node.get_logger().info(
        "[%s] cycle %d: sending left hand grasp command before moving to knife: %s"
        % (profile_name, cycle_index + 1, left_hand_grasp_joints)
    )
    try:
        left_handoff_executor.send_hand_grasp_command(left_hand_grasp_joints)
        time.sleep(0.5)  # Give the hand time to grasp
    except Exception as exc:
        node.get_logger().warn(
            "[%s] cycle %d: failed to send left hand grasp command: %s"
            % (profile_name, cycle_index + 1, exc)
        )
```

---

### 2️⃣ 左手放在刀上的检查点钩子

**功能:** 在左臂成功移动到刀上后，插入一个钩子，允许程序在此中断并保持状态

**状态保持:**
- 右臂在容器中心（transfer + reorient 位置）
- 左臂放在刀上（handoff 位置）
- 可用于后续调试

**实现位置:**
- **文件:** `src/dexbot_middle_layer/CutTofo/cuttofu_skills/cuttofo_skill_tofu_second_cross_cut/cuttofu_skill_tofu_second_cross_cut/tofu_second_cross_cut_workflow.py`
- **行号:** 730-750
- **触发条件:** `_should_stop()` 检查

**代码片段:**
```python
# Hook point: after left hand placed on knife
node.get_logger().info(
    "[%s] cycle %d: left hand placed on knife. Checkpoint reached."
    % (profile_name, cycle_index + 1)
)
if _should_stop():
    node.get_logger().warn(
        "[%s] cycle %d: interrupted at left_hand_on_knife checkpoint"
        % (profile_name, cycle_index + 1)
    )
    result.success = True
    result.message = "checkpoint_left_hand_on_knife: right arm in container, left hand on knife"
    result.error_code = 0
    result.error_tag = ""
    result.stage_path = "tofu_second_cross_cut:left_hand_on_knife"
    result.executed_waypoints = executed
    result.elapsed_s = 0.0
    return result
```

---

### 3️⃣ 灵巧手指令发送方法

**功能:** 新增 `send_hand_grasp_command()` 方法到 XcoreDirectExecutor

**实现位置:**
- **文件:** `src/dexbot_middle_layer/CutTofo/cuttofu_skills/cuttofo_skill_common/cuttofo_skill_common/arm/xcore_direct_executor.py`
- **行号:** 1045+

**方法签名:**
```python
def send_hand_grasp_command(self, joints: List[int]) -> bool:
    """
    Send grasp command to left hand (灵巧手).
    
    Args:
        joints: List of 6 joint angles [j0, j1, j2, j3, j4, j5]
               Example: [0, 57, 100, 100, 100, 100]
    
    Returns:
        True if command sent successfully, False otherwise
    """
```

**功能:**
- 验证输入参数（6 个关节）
- 设置最大扭矩（100）用于抓取
- 发送关节角度指令
- 等待灵巧手稳定

---

## 🔄 执行流程

```
第一轮周期循环:
  ↓
  右臂 RT 运动 (cut + hook + transfer + reorient)
  ↓
  左臂开始交接
    ↓
    [首次] 发送灵巧手指令 [0, 57, 100, 100, 100, 100]
    ↓
    等待 0.5 秒
    ↓
  ↓
  左臂 move_cartesian 到刀上
  ↓
  ✓ 左手放在刀上 → 检查点
  ↓
  如果 _should_stop() == True:
    → 中断程序
    → 保持右臂在容器，左臂在刀上
    → 返回 success
  否则:
    → 继续后续流程（parallel return）

第二轮及以后:
  ↓
  跳过灵巧手指令（已发送过）
  ↓
  左臂 move_cartesian 到新位置
  ↓
  继续...
```

---

## 📝 关键改动汇总

| 文件 | 行号 | 改动 | 说明 |
|------|------|------|------|
| tofu_second_cross_cut_workflow.py | 401 | 添加 `left_hand_first_grasp_sent = False` | 跟踪灵巧手指令是否已发送 |
| tofu_second_cross_cut_workflow.py | 720-729 | 灵巧手初始化逻辑 | 仅第一次发送 `[0, 57, 100, 100, 100, 100]` |
| tofu_second_cross_cut_workflow.py | 730-750 | 左手检查点钩子 | 允许在此中断，保持状态 |
| xcore_direct_executor.py | 1045+ | `send_hand_grasp_command()` | 灵巧手指令发送方法 |

---

## 🧪 测试建议

1. **灵巧手指令验证**
   - 运行工作流，观察日志中的灵巧手指令发送消息
   - 确认第一次发送，后续不发送
   - 验证灵巧手能否正常 grasp

2. **检查点中断验证**
   - 设置 `_should_stop()` 返回 True（通过外部事件触发）
   - 验证程序在"左手放在刀上"后中断
   - 观察右臂和左臂的最终位置

3. **完整流程验证**
   - 运行完整 8 cycle 流程
   - 验证灵巧手只在第 1 cycle 发送指令
   - 验证所有 cycle 的左臂 handoff 都正常执行

---

## 📚 相关文件

- `tofu_second_cross_cut_workflow.py` — 主工作流程
- `xcore_direct_executor.py` — 直接 SDK 执行器
- `tofu_second_cross_cut_config.py` — 配置文件
- `left_handoff_pose.py` — 左臂交接位姿计算

---

## 🎯 下一步

- [ ] 真机测试灵巧手指令
- [ ] 真机测试检查点中断
- [ ] 调整灵巧手关节指令参数（根据实际需求）
- [ ] 集成到完整拔刀流程

---

**实现完成** ✅
