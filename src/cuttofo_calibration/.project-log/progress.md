# Progress Log

## 2026-05-09 — 包创建 + 完整代码实现

- Objective: 创建 cuttofo_calibration 包，实现手眼标定 GUI 工具
- Work completed:
  - 创建完整目录结构（business/ view/ launch/ config/ data/）
  - 编写 calibrator_design.md 详细设计文档（~1100 行）
  - 实现 4 个业务模块 + 4 个界面模块 + 1 个 launch
  - colcon build 通过，所有 import 验证通过
- Problems encountered: None
- Resolution: N/A
- Verification:
  - `colcon build --packages-select cuttofo_calibration` ✅
  - Python import 验证 ✅
  - launch --show-args ✅
- Files changed:
  - 新建 13 个源文件 + 3 个 skel 文件 + 1 个设计文档
- Files created:
  - `package.xml`, `setup.py`, `setup.cfg`
  - `calibrator_design.md`
  - `business/camera_stream.py`, `business/aruco_monitor.py`
  - `business/calibration_client.py`, `business/sample_manager.py`
  - `view/calibration_gui.py`, `view/camera_panel.py`
  - `view/control_panel.py`, `view/metrics_bar.py`
  - `launch/calibration_gui.launch.py`
  - `.project-log/requirements.md`, `.project-log/progress.md`, `.project-log/current-session.md`
- Next steps: 连接实机 (RealSense + Lbot) 验证 GUI 功能

## 2026-05-09 (续) — 适配 Lbot 上电/下电模式 + 代码审查修复

- Objective: 去掉 GUI 独立 SDK 连接，改用标定节点 `force_sdk_connect_on_manual_start` 单连接方案
- Work completed:
  - 多代理全面审查发现 21 个问题 (4 CRITICAL / 10 SEVERE / 7 MODERATE)
  - 修复双 executor 冲突：`_call_trigger` 改用 `rclpy.spin_until_future_complete(node, future)` 不创建临时 executor
  - 移除 GUI 中的 `LbotArmAdapter` 独立连接（避免与标定节点 SDK 连接冲突）
  - 移除 上电/下电 按钮（Lbot 通过控制器/硬件面板操作，不在 GUI 内控制）
  - 所有阻塞调用改用 `after()` 延迟执行，避免冻结 GUI
  - 修复操作顺序：先远程记录成功 → 再本地添加（delete 同理）
  - launch: 添加 `force_sdk_connect_on_manual_start:=true`
- Problems encountered: 标定节点 SDK 单连接读状态，GUI 不另连 SDK
- Resolution: GUI 纯展示+Service调用，标定节点直连 SDK 读关节/TCP
- Verification:
  - `colcon build` ✅
  - import ✅
  - launch --show-args ✅
- Files changed:
  - `business/calibration_client.py` — executor 修复
  - `view/control_panel.py` — 移除 SDK 连接、修复操作顺序
  - `view/calibration_gui.py` — 移除 arm_host 参数
  - `launch/calibration_gui.launch.py` — 添加 force_sdk_connect
  - `cuttofo_lbot/lbot_arm_adapter.py` — 添加 enable_arm 方法（备用）
- Next steps: 实机运行标定

## 2026-05-09 (续2) — 4 代理审查 + 10 项 BUG 修复

- Objective: 第二轮全面审查并修复所有问题
- Work completed:
  - 4 个并行代理全面审查（control_panel、calibration_client/gui、business 模块集成、launch 依赖）
  - 发现 4 项 CRITICAL + 6 项 HIGH + 10 项 MEDIUM/LOW
  - 修复 10 项核心问题
- Problems encountered:
  - CRITICAL: TCP 位姿硬编码 (0,0,0)、`_auto_cli` 未初始化会崩溃、`_eval_split` 死空壳
  - HIGH: 双线程 spin 冲突、`package.xml` 缺依赖、launch 硬编码 IP、`_on_status` YAML 解析失败
  - MEDIUM: 按钮状态混乱、numpy 线程不安全、标签误导
- Resolution:
  - TCP: `_do_record` 改为 `arm.get_pose()` 读取实际位姿
  - 双线程: `_call_trigger` 改用 `future.add_done_callback` + `Event.wait()`
  - `_auto_cli`: `__init__` 添加 `/calibration/auto_calibrate` client
  - `_eval_split`: 实现基本误差计算
  - 按钮: record/delete 初始 DISABLED，start→ENABLED，stop→DISABLED
  - 连接: label 改为 "已连接（已上电）"
- Verification:
  - `colcon build` ✅
  - import + `_auto_cli` 创建 ✅
- Files changed:
  - `business/calibration_client.py`, `business/sample_manager.py`
  - `view/control_panel.py`, `view/calibration_gui.py`, `view/camera_panel.py`
  - `launch/calibration_gui.launch.py`, `package.xml`
- Next steps: 第二轮审查完善

## 2026-05-09 (续3) — 3 代理第二轮审查 + 关键修复

- Objective: 第二轮审查边缘情况、死代码、逻辑完善
- Work completed:
  - 3 代理并行审查（端到端流程、边缘情况、死代码一致性）
  - 修复 `_on_status` YAML 解析：不再擦除之前的有效结果，扩大匹配键范围
  - 修复键盘快捷键：Ctrl+S/Ctrl+C 与终端冲突 → Alt+S/Alt+C
  - 修复 TCP/ArUco 丢失时静默记录垃圾数据 → 显示橙色警告
  - 清理死代码：移除 `self._camera`、`_result_raw`、`import yaml` 等
  - 移除 `compute_cross_validation` 和 `_eval_split` 死函数
- Problems resolved:
  - `_on_status` 每次非 YAML 消息都清空 `_result_data` → 已修复
  - Ctrl+S 冻结终端输出 → 已修复
  - ArUco/TCP 为 None 时静默记录 (0,0,0) → 显示警告标签
- Verification:
  - `colcon build` ✅
  - ControlPanel 签名验证 ✅
- Files changed:
  - `business/calibration_client.py`, `business/sample_manager.py`
  - `view/calibration_gui.py`, `view/control_panel.py`
- Next steps: 实机验证

---

## 2026-05-11 - xCore 适配改造

### 目标

移除 Lbot 依赖，适配 xCore 机械臂：上电/下电 → 拖动模式，支持左右臂选择和 IP 配置。

### 新增文件

| 文件 | 说明 |
|------|------|
| `business/xcore_drag_controller.py` | xCore SDK 直调封装：connect/enable_drag/disable_drag/get_pose/get_joints |

### 修改文件

| 文件 | 改动 |
|------|------|
| `view/control_panel.py` | 重写机械臂控制区: LbotArmAdapter → XcoreDragController；上电/下电 → 开启/关闭拖动；新增左右臂 RadioButton + IP 输入 + 重连按钮；新增"保存结果"按钮(filedialog)；CSV 导出支持路径选择 |
| `business/sample_manager.py` | `save_csv()` 支持绝对路径 |
| `view/calibration_gui.py` | 新增 `arm_side` ROS 参数 |
| `launch/calibration_gui.launch.py` | 新增 `arm_side`，输出路径改为 `calib_{side}/` |
| `package.xml` + `setup.py` | 移除 `cuttofo_lbot` 依赖 |

### 拖动模式实现

xCore SDK 的 `enableDrag`/`disableDrag` 无 ROS2 Service 封装，直接调用 SDK：
```
开启: NRT模式 → Manual → PowerOff → enableDrag(笛卡尔, 自由, 免按钮)
关闭: disableDrag → Auto → PowerOn
```
尝试 4 组合(笛卡尔/轴空间 × 免按钮/需按钮)直到成功。

### 编译: colcon build ✅ | py_compile 4/4 ✅