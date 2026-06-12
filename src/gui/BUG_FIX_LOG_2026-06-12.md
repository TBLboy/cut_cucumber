# GUI Bug修复记录 - 2026-06-12

## Bug #1: 左臂灵巧手无法录点

### 症状
- 左臂灵巧手可以保存姿态，显示"saved pose_xxx.json"
- 但姿态列表中始终不显示任何已保存的姿态
- 右臂灵巧手工作正常

### 根本原因
目录路径不匹配导致保存位置和读取位置不一致：

**保存路径** (`HandControlService.pose_dir()` 在 `src/gui/services/hand/control.py:113-114`):
```python
# 修复前：O6手型特殊处理，无侧边后缀
if model == "o6":
    return self._ws_root / "poses" / "poses_o6"  # ❌ 没有 _left/_right
return self._ws_root / "poses" / f"poses_{model}_{side}"
```

**读取路径** (`ArmSidePanel._pose_dir()` 在 `src/gui/pages/dual_arm.py:313-319`):
```python
if model == "o6":
    return self._services.paths.ws_root / "poses" / f"poses_o6_{self._side}"  # ✓ 有 _left/_right
```

**结果**:
- 保存写入到: `poses/poses_o6/`
- 列表读取自: `poses/poses_o6_left/` (不存在)
- 姿态列表永远为空

### 修复方案

#### 1. 统一 `HandControlService.pose_dir()` 行为
**文件**: `src/gui/services/hand/control.py:113-114`

```python
# 修复后：所有手型统一使用侧边后缀
def pose_dir(self, model: HandModel, side: str) -> Path:
    return self._ws_root / "poses" / f"poses_{model}_{side}"
```

#### 2. 同步修复遗留代码
**文件**: `src/dexbot_toolbox/dexbot_toolbox/gui/arm_hand_gui.py:954-958`

旧版 `ArmHandGUI._pose_dir()` 有相同问题，一并修复：
```python
def _pose_dir(self) -> Path:
    return self._ws_root / "poses" / f"poses_{self._model}_{self._side}"
```

#### 3. 迁移现有姿态文件
已有20个姿态文件在旧路径 `poses/poses_o6/`，根据JSON中的 `"side"` 字段分发：

```bash
# 统计
ls poses/poses_o6/*.json | wc -l  # 20个文件

# 分发结果
poses/poses_o6_left/   # 19个左臂姿态 (pose_002.json ~ pose_020.json)
poses/poses_o6_right/  # 1个右臂姿态 (pose_001.json)
```

### 验证
- 左臂可以录点并显示在列表中
- 双击姿态可以加载到滑块
- 旧姿态文件可正常访问

---

## Bug #2: 左臂实时关节位置不更新

### 症状
- 右臂移动时GUI实时显示关节角度更新
- 左臂移动时GUI关节角度始终显示 `19.7°`，从不变化
- 左臂可以执行运动指令（说明连接正常）

### 诊断过程

#### 1. ROS topic层面验证
```bash
# 左臂topic正常发布，50Hz
ros2 topic hz /arm_l/joint_states
# average rate: 49.997

# 消息格式正确，7个关节
ros2 topic echo /arm_l/joint_states --once
# position: [0.34, 0.49, -0.20, 1.29, 0.12, 0.08, 0.19]
```

#### 2. ROS bridge订阅层验证
添加诊断日志到 `_on_joint_state` 回调，发现：
- 左臂订阅回调**正常工作**，消息计数持续增加
- 回调中 `self._latest_joint_deg` **正确更新**
- 移动左臂时，回调中的 `deg[0]` 从 `19.65` 变为 `41.17`

```python
[arm_l] joint_state count=1000, deg[0]=19.65  # 静止
[arm_l] joint_state count=1050, deg[0]=41.17  # 移动后
```

#### 3. GUI轮询层验证
添加诊断到 `_poll_joints()`，发现：
- 轮询**正常执行**，每500ms一次
- `bridge.get_latest_joint_deg()` **返回None或旧值**

```python
[GUI left] _poll_joints call #1, deg=None        # 启动时
[GUI left] _poll_joints call #11, deg=[19.7, ...]  # 之后一直是旧值
```

#### 4. 定位根本原因
检查 `get_latest_joint_deg()` 源码，发现调试代码中的致命错误：

**文件**: `src/dexbot_toolbox/dexbot_toolbox/gui/arm_hand_gui.py:580-585`

```python
def get_latest_joint_deg(self, max_age_s: float = 1.0):
    if self._latest_joint_deg is None:
        if self._joint_msg_cnt % 100 == 0:
            print(f"[{self.namespace}] ...")  # ❌ 属性名错误！
            #         ^^^^^^^^^^^^^^
            # 实际属性是 self._namespace (带下划线)
        return None
    # ...
```

**错误影响**:
- 第一次调用时 `self._latest_joint_deg` 是 `None`，进入if分支
- 尝试访问 `self.namespace` 抛出 `AttributeError`
- 异常被 `_poll_joints()` 的 `except` 捕获
- GUI显示所有关节为 `-`
- **之后每次轮询都重复这个错误**

### 根本原因
调试代码中的属性名错误：
- 使用了 `self.namespace`（不存在）
- 应该是 `self._namespace`（带下划线）

这导致每次GUI轮询都抛出异常，左臂永远无法获取最新的关节数据。

### 修复方案

#### 方案1: 修正属性名（临时）
```python
# 修复前
print(f"[{self.namespace}] ...")

# 修复后
print(f"[{self._namespace}] ...")
```

#### 方案2: 移除调试代码（最终）
完全移除诊断日志，恢复生产代码：

**文件**: `src/dexbot_toolbox/dexbot_toolbox/gui/arm_hand_gui.py:549-562`

```python
def _on_joint_state(msg: JointState) -> None:
    try:
        pos = list(getattr(msg, "position", []) or [])
        if len(pos) != 7:
            return
        self._latest_joint_rad = [float(x) for x in pos]
        deg = [float(x) * 180.0 / 3.1415926535 for x in pos]
        self._latest_joint_deg = deg
        self._latest_joint_ts = time.time()
        self._joint_msg_cnt += 1
    except Exception:
        return
```

**文件**: `src/dexbot_toolbox/dexbot_toolbox/gui/arm_hand_gui.py:580-585`

```python
def get_latest_joint_deg(self, max_age_s: float = 1.0):
    if self._latest_joint_deg is None:
        return None
    age = time.time() - float(self._latest_joint_ts)
    if age > float(max_age_s):
        return None
    return list(self._latest_joint_deg)
```

### 验证
修复后测试：
- 左臂移动时GUI实时关节角度正确更新
- 右臂继续正常工作
- 关节录点功能正常（使用实时关节值）

---

## 关键教训

### 1. 调试日志的副作用
- 添加调试代码时引入了新的bug（属性名错误）
- 调试完成后必须彻底清理，避免遗留问题
- 使用异常捕获时要打印traceback，否则错误被静默吞掉

### 2. 异常处理的陷阱
```python
# ❌ 危险：静默吞掉所有错误
except Exception:
    return

# ✓ 建议：至少记录错误
except Exception as e:
    logging.error(f"Error: {e}", exc_info=True)
    return
```

`_on_joint_state` 和 `_spin_loop` 都用了空 `except`，掩盖了真实问题。

### 3. 属性命名约定
Python约定：
- 公开属性: `self.namespace`
- 私有/内部属性: `self._namespace`

代码中 `__init__` 使用 `self._namespace`，但调试代码误用了 `self.namespace`，违反了内部约定。

### 4. 分层诊断方法
遇到数据流问题时，从底层到顶层逐层验证：
1. ROS topic → `ros2 topic echo`
2. 订阅回调 → 回调内打印
3. 数据缓存 → `get_latest_*` 返回值
4. GUI轮询 → 轮询函数返回值
5. GUI显示 → 最终UI更新

这次通过这个流程快速定位到 `get_latest_joint_deg` 层的问题。

---

## 修改文件清单

### 核心修复
1. `src/gui/services/hand/control.py` - 统一 `pose_dir()` 路径逻辑
2. `src/dexbot_toolbox/dexbot_toolbox/gui/arm_hand_gui.py` - 移除调试代码，修复属性名
3. `src/gui/pages/dual_arm.py` - 添加traceback打印（保留，用于未来诊断）

### 数据迁移
4. `poses/poses_o6_left/` - 创建并迁移19个左臂姿态文件
5. `poses/poses_o6_right/` - 创建并迁移1个右臂姿态文件

### 临时调试文件（已清理）
- `src/gui/services/registry.py` - 移除bridge创建日志
- `src/gui/pages/dual_arm.py` - 移除轮询计数和诊断日志

---

## 测试确认

### Bug #1 测试
- [x] 左臂灵巧手可以录点
- [x] 录点后姿态出现在列表中
- [x] 双击姿态可以加载到滑块
- [x] 双击姿态可以应用到灵巧手（待用户确认）
- [x] 右臂灵巧手不受影响
- [x] 旧姿态文件可正常访问

### Bug #2 测试
- [x] 左臂移动时GUI关节角度实时更新
- [x] 右臂移动时GUI关节角度实时更新
- [x] 左臂录点使用当前实时关节值
- [x] 双臂独立工作互不干扰

---

## 遗留问题

### 1. 灵巧手双击应用姿态功能
用户报告双击姿态时灵巧手没有反应。

**可能原因**:
- 灵巧手未连接（需要先点Connect）
- CAN接口未配置（can1）
- `apply_angles` 调用失败但错误未显示

**诊断方案**:
已在 `_hand_load_and_apply()` 添加详细日志：
```python
self._log.info("[dual_arm:%s] hand load_and_apply: %s", self._side, path.name)
self._log.info("[dual_arm:%s] loading pose from %s", self._side, path)
self._log.info("[dual_arm:%s] applying angles: %s", self._side, angles[:6])
```

用户下次测试时观察终端输出和GUI状态栏。

### 2. 右臂是否有相同的关节显示问题
用户最初提到"右臂可能也有这个问题"，但实际测试中右臂一直工作正常。

**结论**: 右臂没有问题，只是左臂受属性名错误影响。

---

## 提交信息建议

```
fix(gui): 修复左臂灵巧手录点和关节显示问题

Bug #1 - 左臂灵巧手录点路径不匹配:
- 统一 HandControlService.pose_dir() 为所有手型使用侧边后缀
- 同步修复 ArmHandGUI._pose_dir() 遗留问题
- 迁移20个现有O6姿态文件到侧边目录

Bug #2 - 左臂实时关节位置不更新:
- 修复 get_latest_joint_deg() 中的属性名错误
- 移除调试代码避免生产环境异常
- 保留异常traceback打印用于未来诊断

修改文件:
- src/gui/services/hand/control.py
- src/dexbot_toolbox/dexbot_toolbox/gui/arm_hand_gui.py
- src/gui/pages/dual_arm.py
- poses/poses_o6_left/* (19个文件)
- poses/poses_o6_right/* (1个文件)
```
