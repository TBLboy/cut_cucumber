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

---

## 2026-05-12 — 代码审查 + Bug 修复

### 目标

对标定 GUI 全量代码进行系统审查，修复点位采集、标定计算逻辑中的关键 bug。

### 发现的 Bug

| # | 严重度 | 文件 | 问题 |
|---|--------|------|------|
| 1 | 🔴 Critical | `sample_manager.py` | `cv2.calibrateRobotWorldHandEye` 返回 4 个值但只解包 2 个 → `ValueError` 崩溃；即使修复，该函数是眼在手上算法，不适用于眼在手外场景 |
| 2 | 🔴 Critical | `sample_manager.py` | RMSE 将 TCP 位置与 ArUco 位置直接做差 — 两者物理位置不同（有 offset），均方根无意义 |
| 3 | 🟡 Medium | `sample_manager.py` | `tcp_orientation` 标注四元数类型但存 Euler 角，语义误导 |
| 4 | 🟡 Medium | `control_panel.py` | 按钮文本 `[Ctrl+C]` 但快捷键是 `<Alt-c>`，用户按 Ctrl+C 无反应 |
| 5 | 🟡 Medium | `metrics_bar.py` + `control_panel.py` | `set_rmse()` 定义了但从未被调用，底部 RMSE 栏始终显示 `"--"` |
| 6 | 🟡 Medium | `calibration_client.py` | 7 个 ROS2 Service Client 全部未使用（GUI 已自包含），死代码 |
| 7 | 🟡 Medium | `calibration_gui.launch.py` | `robot_ip` 参数声明但从未使用 |

### 修复内容

#### P0 — `sample_manager.py` 重写 `compute_hand_eye()`

手眼标定算法改为 `cv2.calibrateHandEye`（眼在手外公式）：

1. 输入：绝对位姿 `T_base2tcp`（正向运动学）+ **反转后的** marker 位姿 `T_marker2cam = inv(T_cam2marker)`
2. 输出：`T_gripper2marker`（marker 在 TCP 下的偏移）
3. 对每个采样计算 `T_cam2base = T_cam2marker_i * inv(T_gripper2marker) * inv(T_base2tcp_i)`
4. 均值化（旋转用 SVD 投影到 SO(3)），得最终 `T_base2cam = inv(mean T_cam2base)`
5. 重投影验证：用标定结果回代预测 marker 在相机坐标系下的位姿，与实际检测值比较

**数学验证**：合成数据测试通过，rmse=0.0，精确恢复 ground truth。

#### P1 — 界面修正

- `control_panel.py`: 按钮文本 `[Ctrl+C]` → `[Alt+C]`；`tcp_orientation` → `tcp_euler`；`_do_compute` 调用 `metrics.set_rmse()`
- `calibration_gui.py`: 创建 `MetricsBar` 后通过 `set_metrics_bar()` 注入到 `ControlPanel`
- `calibration_gui.launch.py`: 删除未使用的 `robot_ip` 参数
- `calibration_client.py`: 已删除（死代码，未被任何模块 import）

#### `SampleRecord` 字段改名

| 旧字段 | 新字段 | 类型 |
|--------|--------|------|
| `tcp_orientation` | `tcp_euler` | `tuple[float, float, float]` |

### 编译验证

```
colcon build --packages-select cuttofo_calibration cuttofo_xcore ✅
```

### 文件改动

| 文件 | 改动 |
|------|------|
| `business/sample_manager.py` | 完整重写 `compute_hand_eye()`；`tcp_orientation` → `tcp_euler`；CSV 字段同步 |
| `view/control_panel.py` | 按钮文本修复；`tcp_euler` 字段同步；注入 `metrics_bar`；`_do_compute` 更新 RMSE 栏 |
| `view/calibration_gui.py` | 创建 MetricsBar 后传给 ControlPanel |
| `launch/calibration_gui.launch.py` | 删除 `robot_ip` |
| `business/calibration_client.py` | 删除（死代码） |

---

## 2026-05-12（后续）— 默认 IP 交换 + 日志 + 点位持久化

### 目标

1. 默认 IP 改为：左臂 `192.168.2.161`，右臂 `192.168.2.160`
2. 所有操作添加详细 `logger.info/debug` 输出
3. 每次采集点位自动保存到 JSON，启动时自动加载
4. 新增"清除所有保存点位"按钮

### 改动

| 文件 | 改动 |
|------|------|
| `view/calibration_gui.py` | IP 默认值交换；`logging.basicConfig`；`data_dir` 基于 `__file__` 相对路径；版本号 v1.1 |
| `view/control_panel.py` | IP 默认值交换；所有操作添加 `logger.info`；新增 `on_clear_saved` 按钮；启动时调用 `_load_samples()` |
| `business/sample_manager.py` | 新增 `SampleRecord.to_dict/from_dict` 序列化；新增 `load()/clear_saved()/_auto_save()`；所有关键路径添加 `logger` |
| `launch/calibration_gui.launch.py` | IP 默认值交换 |

### 日志覆盖范围

- `sample_manager`: 每条采样记录（tcp_pos, tcp_eul, aruco_pos, aruco_quat, stable）；`compute_hand_eye` 逐步输出（每帧 tcp/aruco 原始数据、calibrateHandEye 结果、重投影误差、最终 RMSE）
- `control_panel`: 连接、拖动开关、记录、删除、计算、保存、清除全流程
- compute 异常时 `logger.exception` 可定位 `calibrateHandEye` 崩溃位置

### 编译

```
colcon build --packages-select cuttofo_calibration ✅
```

---

## 2026-05-12（后续）— 实时关节角度显示

### 目标

在 GUI 中实时显示机械臂 7 个关节角度（°），方便监控机械臂姿态。

### 改动

仅修改 `view/control_panel.py`：

1. **新增关节角度 LabelFrame** — 放在"机械臂选择"和"机械臂控制"之间，用 grid 排版 4+3 列显示 J1~J7
2. **`_refresh_joints()` 方法** — 每 33ms 调用 `self._arm.get_joints()`，弧度转角度实时更新
   - 已连接 → 黑色显示 `J1: -12.3°` 等
   - 未连接 → 灰色
   - 读取失败 → 橙色
3. **头部新增 `from __future__ import annotations`** 和 `import math`

### 编译

```
colcon build --packages-select cuttofo_calibration ✅
```
---

## 2026-05-12 — 代码审查 + Bug 修复

### 目标

对标定 GUI 全量代码进行系统审查，修复点位采集、标定计算逻辑中的关键 bug。

### 发现的 Bug

| # | 严重度 | 文件 | 问题 |
|---|--------|------|------|
| 1 | 🔴 Critical | `sample_manager.py` | `cv2.calibrateRobotWorldHandEye` 返回 4 个值但只解包 2 个 → `ValueError` 崩溃；即使修复，该函数是眼在手上算法，不适用于眼在手外场景 |
| 2 | 🔴 Critical | `sample_manager.py` | RMSE 将 TCP 位置与 ArUco 位置直接做差 — 两者物理位置不同（有 offset），均方根无意义 |
| 3 | 🟡 Medium | `sample_manager.py` | `tcp_orientation` 标注四元数类型但存 Euler 角，语义误导 |
| 4 | 🟡 Medium | `control_panel.py` | 按钮文本 `[Ctrl+C]` 但快捷键是 `<Alt-c>`，用户按 Ctrl+C 无反应 |
| 5 | 🟡 Medium | `metrics_bar.py` + `control_panel.py` | `set_rmse()` 定义了但从未被调用，底部 RMSE 栏始终显示 `"--"` |
| 6 | 🟡 Medium | `calibration_client.py` | 7 个 ROS2 Service Client 全部未使用（GUI 已自包含），死代码 |
| 7 | 🟡 Medium | `calibration_gui.launch.py` | `robot_ip` 参数声明但从未使用 |

### 修复内容

#### P0 — `sample_manager.py` 重写 `compute_hand_eye()`

手眼标定算法改为 `cv2.calibrateHandEye`（眼在手外公式）：

1. 输入：绝对位姿 `T_base2tcp`（正向运动学）+ **反转后的** marker 位姿 `T_marker2cam = inv(T_cam2marker)`
2. 输出：`T_gripper2marker`（marker 在 TCP 下的偏移）
3. 对每个采样计算 `T_cam2base = T_cam2marker_i * inv(T_gripper2marker) * inv(T_base2tcp_i)`
4. 均值化（旋转用 SVD 投影到 SO(3)），得最终 `T_base2cam = inv(mean T_cam2base)`
5. 重投影验证：用标定结果回代预测 marker 在相机坐标系下的位姿，与实际检测值比较

**数学验证**：合成数据测试通过，rmse=0.0，精确恢复 ground truth。

#### P1 — 界面修正

- `control_panel.py`: 按钮文本 `[Ctrl+C]` → `[Alt+C]`；`tcp_orientation` → `tcp_euler`；`_do_compute` 调用 `metrics.set_rmse()`
- `calibration_gui.py`: 创建 `MetricsBar` 后通过 `set_metrics_bar()` 注入到 `ControlPanel`
- `calibration_gui.launch.py`: 删除未使用的 `robot_ip` 参数
- `calibration_client.py`: 已删除（死代码，未被任何模块 import）

#### `SampleRecord` 字段改名

| 旧字段 | 新字段 | 类型 |
|--------|--------|------|
| `tcp_orientation` | `tcp_euler` | `tuple[float, float, float]` |

### 编译验证

```
colcon build --packages-select cuttofo_calibration cuttofo_xcore ✅
```

### 文件改动

| 文件 | 改动 |
|------|------|
| `business/sample_manager.py` | 完整重写 `compute_hand_eye()`；`tcp_orientation` → `tcp_euler`；CSV 字段同步 |
| `view/control_panel.py` | 按钮文本修复；`tcp_euler` 字段同步；注入 `metrics_bar`；`_do_compute` 更新 RMSE 栏 |
| `view/calibration_gui.py` | 创建 MetricsBar 后传给 ControlPanel |
| `launch/calibration_gui.launch.py` | 删除 `robot_ip` |
| `business/calibration_client.py` | 删除（死代码） |