# Current Session

## Last Updated

- 2026-05-06 Local Time

## Current Objective

- 实现法兰姿态约束下的IK求解，并在RViz中可视化显示（不连接真实机械臂）

## 法兰姿态约束（已确认）

**目标姿态**：
- 法兰X轴（刀脊）‖ base +X轴（点积=1）
- 法兰Z轴（刀面法向量）与 base XZ 平面的线面夹角 = `--plane-angle-deg`（默认 90°）
- **base坐标系中 +Y 方向是垂直向下**，所以法兰Z轴实际朝向为**垂直向下**

**旋转矩阵构造**：
```python
# 法兰X轴固定为base +X
# 法兰Z轴与base XZ平面的线面角 = plane_angle_deg
# Z轴在base YZ平面内摆动
z_flange = sin(angle) * base_Y + cos(angle) * base_Z

# 右手系
y_flange = cross(z_flange, x_flange)
R = [x_flange, y_flange, z_flange]
```

**约束验证**（默认90度）：
```
x_flange dot base_X ≈ 1  ✅
z_flange dot base_X ≈ 0  ✅
z_flange dot base_Z ≈ 0  ✅ (90度时)
z_flange dot base_Y ≈ 1  ✅ (Z轴指向+Y/下方)
线面角 ≈ 90° ✅
```

## Completed This Session

### Prepare Pose Selector（面向后续切豆腐的准备姿态选择器）

**新增文件**:
- `src/cuttofo_xcore/cuttofo_xcore/prepare_pose_selector.py`

**核心目标**:
- 不再只做单点IK，而是为同一个 `target_prepare_pose` 生成多个 `q_prepare` 候选
- 对每个候选从准备姿态开始离线预演“一刀下切”preview
- 根据后续preview轨迹质量打分，选择最适合未来切豆腐的 `best_q_prepare`
- 发布 `best_q_prepare` 到 `/joint_states`

**已实现功能**:
- 订阅 `/joint_states` 读取当前RViz机械臂关节角；若超时则使用 `q_home`
- 从URDF读取关节限位，并按 `--safety-margin-deg` 收紧bounds（默认15°）
- 多seed生成prepare IK候选：current、q_home、关节中心、current扰动、safe bounds随机采样
- prepare IK硬验收：位置误差 < 0.1mm，姿态误差 < 0.06°，关节在safe bounds内
- 对每个prepare候选执行cut preview rollout：prepare → down
- preview每个点以上一个点IK解为seed，保持分支连续
- scoring项：path_cost、jump_cost、joint1_range、limit_cost、wrist_cost、current_cost
- 打印top候选和best候选详细评分
- 支持 `--no-rviz`、`--publish-once`

**快速验证结果** (x=0.35, y=0.10, z=0.40, plane_angle=90, cut_depth=0.017, preview_steps=4, candidate_count=40):
```
valid prepare candidates: 2
preview success candidates: 2

best q_prepare deg:
[130.273, -60.618, -72.152, 93.939, -138.482, -36.076, -16.736]

prepare position error: 0.000010 mm
prepare rotation error: 0.000024 deg
min joint margin: 18.922 deg

future preview score:
  total: 2.649462
  path_cost: 0.009238
  jump_cost: 0.055715
  joint1_range_deg: 1.023448
  min_margin_deg: 16.959594
  wrist_cost: 2.360707
  current_cost: 15.081879

constraint check:
  x_flange dot base_X: 0.9999999999999215
  actual plane angle deg: 89.999976
```

**关键修正**:
- scoring中的 `min_margin_deg` 应按URDF原始关节限位计算，不能按safe bounds计算
- IK已经通过safe bounds保证原始限位≥15°；若再要求距离safe bounds≥15°，等效变成原始限位≥30°，过严

## Prepare Pose Selector 使用指南

### 命令行参数

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `--x --y --z` | 目标末端位置（米） | 必需 |
| `--plane-angle-deg` | 法兰Z轴与XZ平面线面角 | 90° |
| `--base-link` | URDF base link | AR5-5_07R-W4C1C1_base |
| `--tip-link` | URDF tip link | AR5-5_07R-W4C1C1_link_tcp |
| `--cut-depth` | 下刀深度（米） | 0.017 |
| `--preview-steps` | 轨迹离散点数 | 8 |
| `--candidate-count` | 候选IK解数量 | 80 |
| `--safety-margin-deg` | 关节距限位最小余量 | 15° |
| `--no-rviz` | 只算不发布 | False |
| `--publish-once` | 发布一次后退出 | False |
| `--joint-state-timeout` | 等待/joint_states超时秒 | 1.0 |

### 输出格式（已改进）

每个关节角度单独一行：

```
========== BEST CANDIDATE ==========
current_joints deg:
  AR5-5_07R-W4C1C1_joint_1: 0.000°
  AR5-5_07R-W4C1C1_joint_2: -30.000°
  AR5-5_07R-W4C1C1_joint_3: 0.000°
  AR5-5_07R-W4C1C1_joint_4: 60.000°
  AR5-5_07R-W4C1C1_joint_5: 0.000°
  AR5-5_07R-W4C1C1_joint_6: 39.998°
  AR5-5_07R-W4C1C1_joint_7: 0.000°

q_prepare deg:
  AR5-5_07R-W4C1C1_joint_1: -36.712°
  AR5-5_07R-W4C1C1_joint_2: 88.536°
  AR5-5_07R-W4C1C1_joint_3: 122.645°
  AR5-5_07R-W4C1C1_joint_4: 102.427°
  AR5-5_07R-W4C1C1_joint_5: -159.077°
  AR5-5_07R-W4C1C1_joint_6: -17.959°
  AR5-5_07R-W4C1C1_joint_7: 11.783°
```

### 快速验证命令

```bash
# 45度倾斜，20个候选，4步preview，离线不发布
python3 src/cuttofo_xcore/cuttofo_xcore/prepare_pose_selector.py \
  --x 0.35 --y 0.10 --z 0.40 \
  --plane-angle-deg 45 \
  --candidate-count 20 \
  --preview-steps 4 \
  --no-rviz
```

### 验收结果

```
valid prepare candidates: 2
preview success candidates: 2

best q_prepare:
  position error: 0.000008 mm
  rotation error: 0.000014 deg
  min joint margin: 18.924 deg

constraint check:
  x_flange dot base_X: 0.9999999999999807
  actual plane angle deg: 45.000008
```

## Offline URDF FK + scipy IK + RViz 可视化链路

### 新增文件
- `src/cuttofo_xcore/cuttofo_xcore/offline_urdf_kinematics.py`
- `src/cuttofo_xcore/cuttofo_xcore/demo_offline_ik_to_rviz.py`
- `src/cuttofo_xcore/cuttofo_xcore/prepare_pose_selector.py`

**新增文件**:
- `src/cuttofo_xcore/cuttofo_xcore/offline_urdf_kinematics.py`
- `src/cuttofo_xcore/cuttofo_xcore/demo_offline_ik_to_rviz.py`

**技术方案**:
- 纯URDF离线FK：不连接真实机械臂、不导入xCore SDK、不用KDL、不手写DH参数
- `OfflineURDFKinematics`类：解析URDF XML，按关节链路做矩阵连乘得到末端位姿
- scipy `least_squares` 求解IK：20个随机种子 + 关节限位约束
- 发布 `/joint_states` 到RViz显示

**链路检查**:
```
base_link: world
tip_link: AR5-5_07R-W4C1C1_link_tcp
chain: fixed(world->base) + joint_1~joint_7 + joint_tcp(fixed)
```
显式使用机械臂坐标系时：`--base-link AR5-5_07R-W4C1C1_base`

**离线IK验证结果** (目标位置 x=0.35, y=0.10, z=0.40):

### 默认90度（法兰Z轴垂直向下）
```
position error: 0.050 mm
rotation error: 0.022 deg
x_flange dot base_X = 0.99999995
z_flange vs base XZ plane angle = 89.98°
target line-plane angle = 90.0
```

### 45度倾斜测试
```
position error: 0.045 mm
rotation error: 0.018 deg
z_flange dot base_Y = 0.707  (与+Y夹角45°)
z_flange dot base_Z = 0.707  (与+Z夹角45°)
z_flange vs base XZ plane angle = 44.99°
target line-plane angle = 45.0
```

验收标准全部满足：
- position error < 5 mm ✅
- rotation error < 2 deg ✅
- x_flange dot base_X ≈ 1 ✅
- 线面角误差 < 0.1° ✅

**使用方式**:
```bash
# 终端1：启动RViz（关闭GUI避免抢/joint_states）
ros2 launch ar5_07r_w4c1c1_description display.launch.py use_joint_gui:=false

# 终端2：运行IK并发布到RViz
# 法兰Z轴垂直向下（默认）
python3 src/cuttofo_xcore/cuttofo_xcore/demo_offline_ik_to_rviz.py \
  --x 0.35 --y 0.10 --z 0.40 \
  --base-link AR5-5_07R-W4C1C1_base

# 法兰Z轴倾斜45度
python3 src/cuttofo_xcore/cuttoto_xcore/demo_offline_ik_to_rviz.py \
  --x 0.35 --y 0.10 --z 0.40 \
  --base-link AR5-5_07R-W4C1C1_base \
  --plane-angle-deg 45

# 列出所有参数
python3 src/cuttofo_xcore/cuttofo_xcore/demo_offline_ik_to_rviz.py --help
```

**新增参数**：
- `--plane-angle-deg`：法兰Z轴与base XZ平面的线面角，默认90（垂直向下）
- `--in-plane-axis-sign`：倾斜方向（+Z或-Z），默认+1.0

**下一步计划**: 将此离线FK接入 `demo_flange_pose_constraints.py`，替换掉依赖真实机器人的 `robot.compute_forward_kinematics()` 调用

- Full perception pipeline verified working end-to-end:
  - RealSense camera → SAM3 segmentation → /detected_objects → pose_estimator_node → /objects_with_pose
  - tomato/tofu detected with 6D pose in Body_Base_link frame
- calibration_result.yaml: copied from desktop workspace
- camera_viewer_node: added 6D pose visualization overlay (OBB box + axis arrow + size text)
- vision_utils.py: fixed mask/depth resolution mismatch (RGB 1280x720 vs Depth 848x480)
- pose_estimator_node.py: added EMA exponential smoothing for position, rotation (slerp), and extents

## Base Coordinate System

| 轴 | 方向 | 说明 |
|---|---|---|
| base X | 左右 | 横向 |
| base Y | 上下（数值方向） | 垂直方向 |
| **base Z** | **前后（向前）** | **刀脊方向** |

## Knife Orientation Constraint (Confirmed)

```
法兰盘 X轴正方向 · base Z轴正方向 = 1  (点积为1，同向)
```

- 法兰 X轴（刀脊）‖ base Z轴（向前）
- 法兰 Z轴（刀面法向量）与 base XZ 平面之间的线面角 = `knife_tilt_angle`

## Knife Tilt

- **旋转轴**: 法兰 Y轴（刀刃方向）
- **旋转角度**: `knife_tilt_angle` (可调参数，0° ~ 90°)
  - 0° = 刀面 ⊥ 案板（正常切菜姿态）
  - 90° = 刀面 ‖ 案板（躺平）
- 法兰 Z轴（刀面法向量）被旋转后与 base XZ 平面形成一个角度

## Reference Implementation

**File**: `demo_adjust_knife_pose_xcore.py` (797 lines)

**Core function**: `build_target_rotation()` (lines 340-447)

**Two constraints**:
1. **Line-plane angle**: 法兰 constraint_axis 与 base XZ 平面的夹角 = `plane_angle_deg`
2. **Axis parallel**: 法兰 parallel_flange_axis ‖ base parallel_base_axis

**Default parameters**:
```python
constraint_axis = "z"           # 法兰 Z 轴参与线面角
plane_angle_deg = 20.0          # 可调
parallel_flange_axis = "x"      # 法兰 X 轴
parallel_base_axis = "z"        # ‖ base Z (向前)
```

**NOT included**: 刀的位置计算

## Cutting Parameters (All Tunable)

- `knife_tilt_angle`: 刀面与案板的面面角 (0° ~ 90°)
- `cut_move_mm`: 单刀位移 (default 25mm)
- `step_z_mm`: 每刀下移量 (default -3mm)
- `cycles`: 切割次数

## Current State

- sam3_detector_node: running ✅
- camera_viewer_node: running ✅ (with 6D pose overlay)
- pose_estimator_node: running ✅ (with EMA smoothing)
- /objects_with_pose: publishing ✅
- Full perception pipeline: WORKING ✅
- **Cutting motion planning**: IN DESIGN PHASE

## Missing Link

```
/objects_with_pose (tofu 6D pose)
    ↓
[刀姿态计算] — 法兰 X‖base Z + 绕Y轴倾斜 — ✅ 有参考实现
[刀位置计算] — ❓ 待定（唯一未确定参数）
[7-DOF 冗余] — ❓ 关节角度优化/预设姿势 — 待定
    ↓
Arm movement to knife pose
    ↓
demo_cut_tofu.py --cut-direction flange_z
```

## Next Steps

1. **Confirm knife position calculation scheme**:
   - Fixed height above tofu center?
   - Tofu surface height?
   - User-defined offset?

2. **Confirm 7-DOF arm IK preference**:
   - Option A: Joint angle cost function optimization
   - Option C: Pre-set "good pose" as initial guess

3. Implement knife pose calculation node/script
4. Integrate with arm control to move knife to calculated pose
