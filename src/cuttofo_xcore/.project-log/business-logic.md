# 切豆腐项目 - 完整业务逻辑文档

> 创建日期: 2026-05-09
> 最后更新: 2026-05-13

## 1. 系统总览

### 1.1 目标

实现"视觉引导切豆腐"全流程：从相机检测豆腐 → 计算刀预备位 → 机械臂移刀到预备位 → 执行切削 → 旋转豆腐 → 重新就位 → 循环切削。

### 1.2 坐标系约定

| 坐标系 | X+ | Y+ | Z+ | 说明 |
|--------|----|----|----|------|
| Base   | 前 | 上 | 右 | 机械臂基座坐标系 |
| 法兰(归零) | 前 | 上 | 右 | 与base一致 |
| TCP(归零)  | 前 | 上 | 右 | 与法兰一致 |

### 1.3 核心约束

| 约束 | 数学表达 | 说明 |
|------|---------|------|
| 刀脊方向(默认) | `tcp_Y · base_X = 1` | TCP Y轴与Base X同向（edge_align=false） |
| 刀脊方向(边对齐) | `tcp_Y · v = 1` | TCP Y轴沿豆腐左边棱边方向（edge_align=true） |
| 刀面倾斜 | `tcp_Z` 与 XZ平面夹角 = `plane_angle` | joint_6 ±40°安全限位 → max ≈ 40-45° |
| v 方向约束 | v 在 XZ 平面内，v · base_X+ > 0 | v 与 base_X+ 保持锐角 |
| l 方向约束 | l = cross(v, Y_up)，l · base_Z+ > 0 | l 自动满足（由 v.x > 0 保证） |
| 关节安全余量 | ≥15°硬约束 | IK求解时关节实际限位 ±15° |

---

## 2. 整体业务流程（状态机）

```
                    ┌─────────────────────┐
                    │  Phase 0: 系统初始化   │
                    │  启动感知+标定+机械臂  │
                    └──────────┬──────────┘
                               │ 所有节点就绪
                    ┌──────────▼──────────┐
                    │  Phase 1: 拿刀        │
                    │  (外部动作，本项目不负责)│
                    └──────────┬──────────┘
                               │ /knife_grabbed (Bool, True)
                    ┌──────────▼──────────┐
                    │  Phase 2: 移刀到预备位  │◄──────────────────┐
                    │  Action: /move_to_prepare_pose             │ │
                    │  订阅 /tofu_state → 计算 TCP 目标           │ │
                    │  IK求解 → 发布关节角 → 驱动机械臂到达       │ │
                    └──────────┬──────────┘                       │
                               │ Action Result: success            │
                    ┌──────────▼──────────┐                       │
                    │  Phase 3: 切豆腐      │                       │
                    │  RT Service 循环切削   │                       │
                    │  (demo_cut_tofu_xcore_ros 逻辑)             │
                    └──────────┬──────────┘                       │
                               │ 切削完成 (N刀切完)                 │
                    ┌──────────▼──────────┐                       │
                    │  Phase 4: 等待旋转豆腐  │                       │
                    │  (外部动作，本项目不负责)│                       │
                    └──────────┬──────────┘                       │
                               │ /tofu_rotated (Bool, True)        │
                    ┌──────────▼──────────┐                       │
                    │  Phase 5: 重新就位     ├──────────────────────┘
                    │  豆腐位姿已变化        │
                    │  重新计算 → 移刀到新预备位│
                    └──────────┬──────────┘
                               │ 切削轮次结束 / 用户终止
                    ┌──────────▼──────────┐
                    │  Phase 6: 归位/放刀    │
                    │  机械臂回到安全位      │
                    └─────────────────────┘
```

### 2.1 状态转换条件

| 转换 | 触发条件 | 说明 |
|------|---------|------|
| 0→1 | 系统初始化完成 | 所有节点 alive |
| 1→2 | 收到 `/knife_grabbed` = True | 外部确认刀已拿好 |
| 2→3 | Action `/move_to_prepare_pose` 返回 success | 刀已到达预备位 |
| 3→4 | 切削循环完成 (N刀切完) | RT切削脚本返回 |
| 4→5 | 收到 `/tofu_rotated` = True | 外部确认旋转完毕 |
| 5→2 | 需要继续切 | 回到Phase 2重新就位 |
| 5→6 | 无下一轮切削 | 流程结束 |

### 2.2 异常与容错

| 异常 | 处理 |
|------|------|
| 感知丢失(豆腐看不见) | 协调节点等待超时 → 状态机暂停 → 重试或报错 |
| IK 无解 | Action 返回 failed → 等待 tofu_state 更新重试 |
| 切削中途机械臂异常 | RT Service 返回 error → 协调节点中止 → 回安全位 |
| 旋转信号超时 | 协调节点超时 → 用户手动干预 |
| tofu_state 连续 N 帧无效 | Action 还未启动时继续等待; 已启动时使用最后一次有效值 |

---

## 3. ROS 节点架构

### 3.1 节点清单

| 节点名 | 类型 | 包 | 状态 | 说明 |
|--------|------|---|------|------|
| `sam3_detector_node` | 已有 | dexbot_middle_layer | ✅ | SAM3 分割 → /detected_objects |
| `pose_estimator_node` | 已有 | dexbot_middle_layer | ✅ | 6D姿态估计 → /objects_with_pose |
| `tofu_state_node` | **新建** | cuttofo_xcore | 🆕 | 豆腐状态持续发布 → /tofu_state |
| `knife_prepare_action_server` | **新建** | cuttofo_xcore | 🆕 | 刀预备位 Action Server |
| `tofu_cut_coordinator_node` | **新建** | cuttofo_xcore | 🆕 | 整体状态机协调 |
| `xcore_controller_node` | 已有 | dexbot_bottom_layer | ✅ | 机械臂低层控制 (RT Service) |

### 3.2 话题/服务/Action 通信图

```
RealSense D435i
  ├── /camera/color/image_raw ──▶ sam3_detector_node ──▶ /detected_objects
  ├── /camera/depth/image_raw ─┐                              │
  └── /camera/color/camera_info ┘─▶ pose_estimator_node ──▶ /objects_with_pose
                                                                    │
                                                            tofu_state_node
                                                          (10Hz 持续发布)
                                                                    │
                                                             /tofu_state
                                                          (TofuState 自定义消息)
                                                                  │
                              ┌─────────────────────────────────────┤
                              │                                     │
                 knife_prepare_action_server              tofu_cut_coordinator_node
                 Action: /move_to_prepare_pose             (状态机编排)
                 订阅: /tofu_state                         订阅: /knife_grabbed
                 订阅: /joint_states                              /tofu_rotated
                 发布: /joint_states_remapped                    /tofu_state
                              │                            调用 Action: /move_to_prepare_pose
                              │                            调用 Service: /arm_r/robot/move_rt_*
                              ▼
                    机械臂到达预备位

                ── 外部信号 ──────────────────────────────────────
                /knife_grabbed (Bool)  ← 外部发布: 刀已拿好
                /tofu_rotated (Bool)   ← 外部发布: 豆腐旋转完毕
```

---

## 4. 消息/Action/Service 定义

### 4.1 新增消息: TofuState.msg

```
# TofuState.msg - 豆腐状态（持续性话题，每帧发布）
# 文件位置: cuttofo_lbot_interfaces/msg/TofuState.msg

std_msgs/Header header

# 基础位姿（来自 /objects_with_pose）
geometry_msgs/Pose pose             # 豆腐中心在 base 坐标系下的 6D 位姿
float32[3] extents                  # 豆腐 3D 尺寸 [extX, extY, extZ]（全尺寸，单位 m）
float32 confidence                  # 检测置信度

# 预计算的顶面几何
geometry_msgs/Point[] top_corners   # 顶面4顶点（base坐标系，Y最大的4个）
geometry_msgs/Vector3 edge_dir     # 豆腐左边棱边方向向量（归一化，在XZ平面内，与base_X+锐角）
geometry_msgs/Point tcp_target      # 预计算的 TCP 目标点（base坐标系）
float32 top_y                       # 豆腐顶面 Y 坐标（4角点平均Y）

# 状态标记
bool is_valid                       # 当前帧检测是否有效
uint32 object_id                    # 物体 ID
```

**设计说明**：
- `top_corners`: 由 `pose + quaternion + extents → 重建8角点 → 取Y最大4个` 得到
- `edge_dir`: 由 `top_corners → A,B(Z最小2个) → v(AB方向,XZ投影,锐角约束) → 归一化` 得到
- `tcp_target`: 由 `top_corners + offset_a + vertical_offset → 7步几何算法` 得到
- 消费端无需重复计算，直接使用 `tcp_target` 和 `edge_dir` 即可

### 4.2 新增 Action: MoveToPreparePose.action

```
# MoveToPreparePose.action - 移动刀到预备位
# 文件位置: cuttofo_xcore/action/MoveToPreparePose.action

# Goal
float64 plane_angle_deg                   # 刀面倾斜角（默认 40°）
bool use_vision                            # True: 从 /tofu_state 获取目标; False: 手动目标
geometry_msgs/Pose manual_target_pose     # 手动目标（use_vision=false 时用）
float64 offset_a                           # 水平偏移量（覆盖 tofu_state 的值，默认 0.03m）
float64 vertical_offset                    # 垂直偏移量（覆盖 tofu_state 的值，默认 0.03m）
bool edge_align                            # 是否使用边对齐约束（默认 false）
float64 timeout_s                          # 等待有效豆腐状态超时（默认 5.0s）
---
# Result
bool success
geometry_msgs/Pose reached_tcp_pose        # 实际到达的 TCP 位姿
float64[] reached_joints                    # 到达的关节角 (7个, rad)
float64 position_error_mm                  # 位置误差 (mm)
string message
---
# Feedback
string current_phase                        # "waiting_tofu"/"computing_ik"/"moving"/"verifying"
float32 progress                            # 进度 0.0 ~ 1.0
float64 position_error_mm                   # 当前位置误差
float64[] current_joints                    # 当前关节角
```

### 4.3 已有接口（复用）

| 接口 | 类型 | 消息 | 说明 |
|------|------|------|------|
| `/objects_with_pose` | Topic | ObjectStateArray | 感知管线输出 |
| `/joint_states` | Topic | JointState | 机械臂关节角 |
| `/joint_states_remapped` | Topic | JointState | RViz 显示用（双臂合并） |
| `/arm_r/robot/move_rt_cartesian_segment` | Service | MoveRtCartesianSegment | RT 切削运动 |
| `/arm_r/robot/get_state` | Service | GetRobotState | 获取当前位姿 |
| `/knife_grabbed` | Topic | Bool | 外部发布：刀已拿好 |
| `/tofu_rotated` | Topic | Bool | 外部发布：豆腐旋转完毕 |

---

## 5. 各节点详细设计

### 5.1 tofu_state_node（豆腐状态节点）

**职责**: 持续监听视觉感知管线，提取豆腐目标，预计算顶面几何和 TCP 目标点，以固定频率发布。

**订阅**:
- `/objects_with_pose` (ObjectStateArray) — 感知管线输出

**发布**:
- `/tofu_state` (TofuState) — 10Hz 持续发布

**参数**:

| 参数 | 默认值 | 类型 | 说明 |
|------|--------|------|------|
| `class_filter` | `"tofu"` | string | 过滤的目标类别 |
| `offset_a` | `0.03` | double | 水平偏移（m） |
| `vertical_offset` | `0.03` | double | 垂直偏移（m） |
| `publish_rate` | `10.0` | double | 发布频率 (Hz) |
| `buffer_size` | `15` | int | 滑动窗口帧数（多帧平均抑制噪声） |
| `jump_threshold` | `0.05` | double | 跳变检测阈值 (m)，超过则清空 buffer |
| `min_buffer_frames` | `3` | int | buffer 最少帧数才输出有效结果 |
| `valid_timeout` | `2.0` | double | 检测超时标记无效 (s) |

**噪声抑制策略 — 滑动窗口多帧平均**:

由于豆腐和相机在切削准备阶段都是静止的，深度噪声和 SAM3 分割边缘波动会导致
角点坐标帧间抖动。采用滑动窗口对 `top_corners` 做多帧平均，在几何计算**之前**
抑制噪声，使 `edge_dir` 和 `tcp_target` 输出稳定。

```
帧 t-14 ─┐
帧 t-13 ─┤
...      ─┼─→ buffer[15帧] ──→ mean(top_corners) ──→ 几何计算 ──→ 输出
帧 t-1  ─┤
帧 t    ─┘
```

**滑动窗口工作流程**:
1. 每帧：`ObjectState → reconstruct_corners → extract_top_corners → 4个3D点`
2. 将新帧 `top_corners` 推入 buffer（FIFO，满时弹出最老帧）
3. 跳变检测：若新帧角点中心与 buffer 最后一帧中心距离 > `jump_threshold`，清空 buffer
4. 若 buffer 帧数 ≥ `min_buffer_frames`：对 buffer 内所有帧的角点取均值
5. 从平均后的角点计算 `edge_dir` 和 `tcp_target`
6. 若 buffer 帧数 < `min_buffer_frames`：不输出（`is_valid=False`）

**边界情况处理**:

| 情况 | 处理 |
|------|------|
| buffer 未满（< buffer_size 帧） | 只要 ≥ min_buffer_frames 就正常输出 |
| 豆腐消失（无检测） | 不推入新帧，buffer 保持不变，超时后 is_valid=False |
| 豆腐位置突变（旋转后） | 跳变检测触发 → 清空 buffer → 重新积累 |
| 首次启动 | buffer 为空，等待积累到 min_buffer_frames 后才输出 |

**核心逻辑**:

```python
class TofuStateNode(Node):
    def __init__(self):
        self._subscription = self.create_subscription(
            ObjectStateArray, "/objects_with_pose", self._on_objects, 10)
        self._publisher = self.create_publisher(TofuState, "/tofu_state", 10)
        self._timer = self.create_timer(1.0 / publish_rate, self._publish_timer)
        self._buffer = []                # 滑动窗口: list of top_corners (4×3 ndarray)
        self._latest_state = None        # 最新 TofuState
        self._last_update_time = 0.0     # 最后更新时间

    def _on_objects(self, msg: ObjectStateArray):
        # 1. 过滤 class_id == class_filter 的目标
        # 2. 取第一个匹配目标
        # 3. 重建 8 角点: pose + quaternion + extents → corners_8
        # 4. 取 Y 最大的 4 个 = top_corners (4×3)
        # 5. 跳变检测: 若 buffer 非空且新帧中心偏移 > jump_threshold → 清空 buffer
        # 6. 推入 buffer，弹出最老帧（若满）
        # 7. 若 len(buffer) < min_buffer_frames → 不计算，等待积累
        # 8. avg_corners = mean(buffer, axis=0)  ← 多帧平均
        # 9. edge_dir = compute_edge_dir(avg_corners)
        # 10. tcp_target = compute_tcp_target_from_corners(avg_corners, offset_a, vertical_offset)
        # 11. 保存到 self._latest_state

    def _publish_timer(self):
        # 构造 TofuState 消息
        # 若 self._latest_state 非空且未超时: is_valid = True
        # 若超时: is_valid = False
        # 发布
```

**关键计算函数**（位于 `tofu_geometry.py`）:

```python
def compute_tcp_target_from_corners(corners_4, offset_a, vertical_offset, edge_align=True):
    """7步几何算法: 顶面4顶点 → TCP目标点
    
    Args:
        corners_4: 顶面4角点 (base坐标系)
        offset_a: 沿 l 方向偏移量 (m)
        vertical_offset: 垂直偏移量 (m)
        edge_align: True=用实际AB方向, False=假设AB平行于base_X
    """
    # Step 1: top_y = mean(corners_4[:, 1])
    # Step 2: A, B = Z最小的2个顶点（左边棱边）
    #          sorted_idx = argsort(corners_4[:, 2])
    #          A = corners_4[sorted_idx[0]], B = corners_4[sorted_idx[1]]
    # Step 3: v = AB方向，投影XZ平面，保证 v.x > 0
    #          edge_align=false 时 v = [1, 0, 0]
    #          edge_align=true 时 v = normalize([v_raw.x, 0, v_raw.z])
    # Step 4: l = cross(v, [0,1,0]) = [-vz, 0, vx]（自动满足 l.z > 0，无需flip）
    # Step 5: D = (A + B) / 2
    # Step 6: D_prime = D + offset_a * l
    # Step 7: tcp_target = [D_prime[0], top_y + vertical_offset, D_prime[2]]
    return tcp_target

def compute_edge_dir(corners_4, edge_align=True):
    """顶面4顶点 → 左边棱边方向向量（归一化，XZ平面内，与base_X+锐角）
    
    Args:
        corners_4: 顶面4角点 (base坐标系)
        edge_align: True=用实际AB方向, False=返回[1,0,0]
    """
    # A, B = Z最小的2个顶点
    # v_raw = B - A 或 A - B（取 X 分量 > 0 的）
    # edge_dir = normalize([v_raw.x, 0, v_raw.z])
    # edge_align=false 时直接返回 [1, 0, 0]
    return edge_dir

def reconstruct_corners(pos, quat, extents):
    """pose + quaternion + extents → 8角点（base坐标系）"""
    half = np.array(extents) / 2.0
    corners_local = ...  # 8个 ±half 组合
    R = Rotation.from_quat(quat).as_matrix()
    return corners_local @ R.T + pos
```

### 5.2 knife_prepare_action_server（刀预备位 Action 服务器）

**职责**: 接收 Action Goal，从 /tofu_state 获取目标（或使用手动目标），IK 求解最优预备关节角，发布关节状态驱动机械臂到位。

**订阅**:
- `/tofu_state` (TofuState) — 豆腐状态（获取 tcp_target, edge_dir）
- `/joint_states` (JointState) — 当前关节角

**Action**:
- `/move_to_prepare_pose` (MoveToPreparePose)

**发布**:
- `/joint_states_remapped` (JointState) — 预备位关节角

**参数**:

| 参数 | 默认值 | 类型 | 说明 |
|------|--------|------|------|
| `candidate_count` | `240` | int | IK 候选数量 |
| `preview_steps` | `15` | int | preview 步数 |
| `safety_margin_deg` | `15.0` | double | 关节安全余量 |
| `position_tolerance_mm` | `1.0` | double | 到位位置容差 (mm) |
| `arrival_timeout_s` | `10.0` | double | 到位超时 (s) |

**核心逻辑**:

```python
class KnifePrepareActionServer(Node):
    def __init__(self):
        self._kin = OfflineURDFKinematics(URDF_PATH)
        self._action_server = ActionServer(
            self, MoveToPreparePose, "/move_to_prepare_pose",
            self.execute_callback)

    def execute_callback(self, goal_handle):
        # 1. 获取目标位置和姿态
        if goal_handle.use_vision:
            # 等待有效的 /tofu_state
            tofu_state = self._wait_for_tofu_state(goal_handle.timeout_s)
            target_pos = tofu_state.tcp_target
            edge_dir = tofu_state.edge_dir if goal_handle.edge_align else None
        else:
            target_pos = [goal_handle.manual_target_pose.position.x, ...]
            edge_dir = None

        # 2. 构建目标旋转矩阵
        target_R = build_rotation(plane_angle, edge_dir)

        # 3. IK 多候选求解 + preview 评分
        best_q = self._solve_ik_with_preview(target_pos, target_R, current_q)

        # 4. 发布关节角
        # 若有 xCore RT 控制: 通过 Service 指令机械臂移动
        # 若离线调试: 发布到 /joint_states_remapped 驱动 RViz

        # 5. 等待到位
        # 监测关节角与目标差 < threshold 或超时

        # 6. 返回 Result
        goal_handle.succeed(result)
```

**与 prepare_pose_selector.py 的关系**:
- `prepare_pose_selector.py` 保留为**离线调试工具**
- `knife_prepare_action_server` 复用其核心算法（IK求解、评分、约束构建）
- 核心函数抽取到共享模块 `ik_utils.py` 和 `tofu_geometry.py`

### 5.3 tofu_cut_coordinator_node（协调节点，状态机）

**职责**: 管理整体切削流程状态机，协调各节点按序执行。

**订阅**:
- `/knife_grabbed` (Bool) — 刀已拿好信号
- `/tofu_rotated` (Bool) — 豆腐旋转完毕信号
- `/tofu_state` (TofuState) — 豆腐状态监控（仅监控，不用于计算）

**Action Client**:
- `/move_to_prepare_pose` (MoveToPreparePose) — 移刀到预备位

**Service Client**:
- `/arm_r/robot/move_rt_cartesian_segment` — RT 切削运动
- `/arm_r/robot/get_state` — 获取当前位姿

**发布**:
- `/tofu_cut/task_state` (TaskState) — 任务状态广播

**参数**:

| 参数 | 默认值 | 类型 | 说明 |
|------|--------|------|------|
| `plane_angle_deg` | `40.0` | double | 刀面倾斜角 |
| `cut_cycles` | `3` | int | 每轮切削刀数 |
| `cut_flange_axis` | `"z"` | string | 切削方向（法兰坐标系轴）|
| `cut_flange_distance` | `-0.017` | double | 单次切深 (m) |
| `shift_axis` | `"y"` | string | 切间横移轴 |
| `shift_distance` | `0.015` | double | 切间横移距离 (m) |
| `speed_scale` | `0.12` | double | RT 速度缩放 |
| `edge_align` | `false` | bool | 是否使用边对齐 |
| `offset_a` | `0.03` | double | 水平偏移 |
| `vertical_offset` | `0.03` | double | 垂直偏移 |

**状态机详细设计**:

```python
class TofuCutCoordinator(Node):
    STATES = [
        "IDLE",               # 等待开始信号
        "WAITING_KNIFE",      # Phase 1: 等待拿刀信号
        "MOVING_TO_PREPARE",  # Phase 2: 移刀到预备位
        "CUTTING",            # Phase 3: 切豆腐 (RT循环)
        "WAITING_ROTATION",   # Phase 4: 等待旋转完毕
        "REPOSITIONING",      # Phase 5: 重新就位
        "HOMING",             # Phase 6: 归位
        "ERROR",              # 异常
    ]

    def run_state_machine(self):
        while self.state not in ("IDLE", "ERROR"):
            if self.state == "WAITING_KNIFE":
                self._wait_for_knife_grabbed()
            elif self.state == "MOVING_TO_PREPARE":
                self._move_to_prepare()
            elif self.state == "CUTTING":
                self._execute_cutting()
            elif self.state == "WAITING_ROTATION":
                self._wait_for_tofu_rotated()
            elif self.state == "REPOSITIONING":
                self._move_to_prepare()  # 同 Phase 2 逻辑
            elif self.state == "HOMING":
                self._go_home()

    def _move_to_prepare(self):
        """Phase 2 / Phase 5: 调用 Action 移刀到预备位"""
        goal = MoveToPreparePose.Goal()
        goal.use_vision = True
        goal.plane_angle_deg = self.plane_angle_deg
        goal.edge_align = self.edge_align
        goal.offset_a = self.offset_a
        goal.vertical_offset = self.vertical_offset

        future = self._action_client.send_goal_async(goal)
        # 等待 Action 完成
        result = self._wait_for_action_result(future)

        if result.success:
            self.state = self._next_state_after_prepare()
        else:
            self.state = "ERROR"

    def _next_state_after_prepare(self):
        """从预备位状态转换到下一状态"""
        if self._is_first_prepare:
            return "CUTTING"           # Phase 2 → Phase 3
        else:
            return "CUTTING"           # Phase 5 → Phase 3

    def _execute_cutting(self):
        """Phase 3: 循环调用 RT Service 执行切削"""
        for cycle in range(cut_cycles):
            # 1. 获取当前位姿
            current_pos, current_ori = self._get_robot_state()

            # 2. 沿法兰Z轴下切 (flange_distance)
            down_pos, down_ori = build_target_pose_along_flange_axis(
                current_pos, current_ori, flange_axis, flange_distance)
            self._move_segment(down_pos, down_ori, speed_scale)

            # 3. 沿法兰Z轴回刀 (-flange_distance)
            up_pos, up_ori = build_target_pose_along_flange_axis(
                current_pos, current_ori, flange_axis, -flange_distance)
            self._move_segment(up_pos, up_ori, speed_scale)

            # 4. 切间横移（非最后一刀）
            if cycle < cut_cycles - 1:
                shift_pos, shift_ori = build_target_pose_in_base(
                    current_pos, current_ori, shift_axis, shift_distance)
                self._move_segment(shift_pos, shift_ori, speed_scale)

        # 切削完成
        self.state = "WAITING_ROTATION"

    def _wait_for_tofu_rotated(self):
        """Phase 4: 等待 /tofu_rotated 信号"""
        # 阻塞等待 Bool topic
        # 收到 True → state = "REPOSITIONING"
        # 超时 → state = "ERROR" 或 "HOMING"

    def _go_home(self):
        """Phase 6: 机械臂回到安全位"""
        # 使用关节空间运动回到 home 位姿
        # state = "IDLE"
```

---

## 6. 数据流详解

### 6.1 Phase 2 数据流（移刀到预备位）

```
RealSense → sam3 → /detected_objects
                              │
                     pose_estimator_node
                              │
                      /objects_with_pose (ObjectStateArray)
                              │
                   tofu_state_node (10Hz 持续发布)
                   ┌─────────────────────────────────┐
                   │ 重建8角点                         │
                   │ 取Y最大4顶点 = top_corners        │
                   │ A,B = Z最小2个（左边棱边）         │
                   │ v = AB方向(XZ投影,锐角约束)        │
                   │ edge_dir = v                      │
                   │ l = cross(v, Y_up) = [-vz,0,vx]  │
                   │ D = (A+B)/2, D' = D + offset*l   │
                   │ tcp_target = [D'.x, top_y+off, D'.z] │
                   │ EMA平滑                           │
                   └─────────────────────────────────┘
                              │
                       /tofu_state (TofuState)
                        │           │           │
                        ▼           ▼           ▼
                  tcp_target   edge_dir   top_corners
                        │           │
                        ▼           ▼
              knife_prepare_action_server
              ┌──────────────────────────────────────┐
              │ 1. target_pos = tcp_target             │
              │ 2. if edge_align:                      │
              │      target_R = build_rotation_with_edge_dir(α, edge_dir) │
              │    else:                               │
              │      target_R = build_target_rotation_from_constraints(α) │
              │ 3. IK multi-candidate solve (240 candidates) │
              │ 4. Preview评分 → best_q                │
              │ 5. 关节安全检查 (±15° margin)          │
              │ 6. 发布关节角 → 机械臂运动             │
              └──────────────────────────────────────┘
                              │
                              ▼
               机械臂到达预备位 (TCP 在豆腐左边棱边上方 3cm)
               姿态: tcp_Y 沿 v 方向(刀脊), tcp_Z 倾斜 α°(刀面法线)
```

### 6.2 Phase 3 数据流（切豆腐）

```
当前位姿 (get_state) → 计算切削轨迹

                    ┌────────────────────────────┐
                    │ for cycle in range(N):       │
                    │   1. 法兰Z轴下切 (down)      │
                    │      move_rt_cartesian_segment│
                    │   2. 法兰Z轴回刀 (up)        │
                    │      move_rt_cartesian_segment│
                    │   3. (非最后一刀) base横移     │
                    │      move_rt_cartesian_segment│
                    └────────────────────────────┘
                              │
                              ▼
                    xCore RT Service 执行
                              │
                              ▼
                    机械臂完成N刀切削
```

### 6.3 Phase 5 数据流（旋转后重新就位）

```
/tofu_rotated = True
         │
         ▼
tofu_state_node 检测到豆腐位置/姿态变化 → 更新 /tofu_state
         │
         ▼
coordinator 发现 /tofu_rotated=True, 切换到 REPOSITIONING
         │
         ▼
coordinator 发送 Action Goal: /move_to_prepare_pose (use_vision=True)
         │
         ▼
knife_prepare_action_server 从 /tofu_state 获取新 tcp_target + edge_dir
         │
         ▼
IK求解 → 机械臂移动到新的预备位 (姿态可能随豆腐旋转而变化)
```

---

## 7. 关键算法复用关系

### 7.1 已有算法 → 新模块映射

| 算法 | 来源 (prepare_pose_selector.py) | 目标模块 |
|------|--------------------------------|----------|
| 双约束旋转矩阵 | `build_target_rotation_from_constraints()` | `ik_utils.py` |
| 边对齐广义旋转矩阵 | 广义公式 (e_x, e_z) | `ik_utils.py` |
| IK 多候选求解 | `solve_ik_multi_candidate()` | `ik_utils.py` |
| Preview 评分 | `score_candidate()` | `ik_utils.py` |
| TCP 目标几何 | `compute_tcp_target_from_corners()` | `tofu_geometry.py` |
| OBB 8 角点重建 | `_reconstruct_corners()` | `tofu_geometry.py` |
| 边方向计算 | `compute_edge_dir()` | `tofu_geometry.py` |
| 离线 FK | `OfflineURDFKinematics` | `offline_urdf_kinematics.py` (保留) |
| 静态关节发布 | `StaticJointStatePublisher` | 仅调试用，不抽取 |

### 7.2 新建代码文件结构

```
cuttofo_xcore/
├── msg/
│   └── TofuState.msg                    # 新增消息定义
├── action/
│   └── MoveToPreparePose.action          # 新增Action定义
│
├── cuttofo_xcore/
│   ├── tofu_geometry.py                  # 从 prepare_pose_selector.py 抽取
│   │   ├── reconstruct_corners()
│   │   ├── compute_tcp_target_from_corners()
│   │   └── compute_edge_dir()
│   │
│   ├── ik_utils.py                       # 从 prepare_pose_selector.py 抽取
│   │   ├── build_target_rotation_from_constraints()
│   │   ├── build_rotation_with_edge_dir()
│   │   ├── solve_ik_with_preview()
│   │   └── score_candidate()
│   │
│   ├── offline_urdf_kinematics.py        # 保留不动
│   ├── tofu_state_node.py                # 新建: 豆腐状态持续发布
│   ├── knife_prepare_action_server.py     # 新建: 刀预备位Action
│   ├── tofu_cut_coordinator_node.py       # 新建: 整体状态机协调
│   ├── prepare_pose_selector.py           # 保留: 离线调试工具
│   ├── demo_offline_ik_to_rviz.py         # 保留: 离线调试
│   ├── demo_cut_tofu_xcore_ros.py         # 保留: RT切削核心逻辑参考
│   └── ...
```

---

## 8. 启动与运行

### 8.1 完整系统启动顺序

```bash
# Step 1: 启动机械臂 + RViz
ros2 launch ar5_dual_arm_bringup dual_display.launch.py \
  use_joint_gui:=false enable_realsense:=true enable_aruco:=false

# Step 2: 启动 SAM3 检测 (指定豆腐)
ros2 run dexbot_middle_layer sam3_detector_node --ros-args \
  -p text_prompt:=豆腐

# Step 3: 启动姿态估计
ros2 run dexbot_middle_layer pose_estimator_node --ros-args \
  -p calibration_file:=/home/tbl/Project/dexbot_ros2_ws/src/config/calibration_result.yaml

# Step 4: 启动豆腐状态节点
ros2 run cuttofo_xcore tofu_state_node --ros-args \
  -p class_filter:=tofu \
  -p offset_a:=0.03 \
  -p vertical_offset:=0.03

# Step 5: 启动刀预备位 Action 服务器
ros2 run cuttofo_xcore knife_prepare_action_server --ros-args \
  -p candidate_count:=240 \
  -p preview_steps:=15

# Step 6: 启动协调节点
ros2 run cuttofo_xcore tofu_cut_coordinator_node --ros-args \
  -p plane_angle_deg:=40.0 \
  -p cut_cycles:=3

# Step 7: 机械臂拿刀 (外部操作)
# ... 人或外部脚本控制 ...

# Step 8: 发送拿刀完成信号
ros2 topic pub --once /knife_grabbed std_msgs/msg/Bool '{data: true}'

# 切削完成后，发送旋转完成信号
ros2 topic pub --once /tofu_rotated std_msgs/msg/Bool '{data: true}'
```

### 8.2 调试模式（不连机械臂，RViz预览）

```bash
# 离线调试：手动指定目标位
python3 src/cuttofo_xcore/cuttofo_xcore/prepare_pose_selector.py \
  --x 0.25 --y 0.0 --z 0.25 \
  --plane-angle-deg 40 \
  --publish-topic /joint_states_remapped

# ROS 视觉输入调试
python3 src/cuttofo_xcore/cuttofo_xcore/prepare_pose_selector.py \
  --ros-input --ros-input-class tofu \
  --plane-angle-deg 40 \
  --publish-topic /joint_states_remapped

# 边对齐约束调试
python3 src/cuttofo_xcore/cuttofo_xcore/prepare_pose_selector.py \
  --ros-input --ros-input-class tofu \
  --edge-align --plane-angle-deg 40 \
  --publish-topic /joint_states_remapped
```

---

## 9. 与现有代码的关系

### 9.1 现有脚本 → 新模块映射

| 现有脚本 | 功能 | 新模块中对应 | 处理方式 |
|---------|------|------------|---------|
| `prepare_pose_selector.py` | 离线IK+RViz预览 | 核心算法抽入 `ik_utils.py` | **保留**为调试工具 |
| `demo_offline_ik_to_rviz.py` | 离线FK+IK | 被新模块取代 | **保留**为调试工具 |
| `offline_urdf_kinematics.py` | URDF正运动学 | 被 `ik_utils.py` 引用 | **保留**，共享模块 |
| `demo_cut_tofu_xcore_ros.py` | RT切削执行 | 核心逻辑抽入 coordinator | **保留**为参考 |
| `demo_adjust_knife_pose_xcore.py` | 刀姿态调整 | 参考逻辑 | **保留**，不再单独使用 |

### 9.2 感知管线 → tofu_state_node 数据映射

| 感知管线输出 | 字段 | tofu_state_node 使用 |
|-------------|------|---------------------|
| `ObjectState.pose` | 6D位姿 | 重建8角点 → 4顶面顶点 |
| `ObjectState.geometric_features[5:8]` | extX, extY, extZ (全尺寸) | 重建8角点 |
| `ObjectState.class_id` | "tofu" | 过滤条件 |
| `ObjectState.confidence` | 置信度 | 直通 |
| `ObjectState.id` | 物体ID | 直通 |

### 9.3 关键参数适配

| 参数 | 单臂版本(旧) | 双臂版本(当前) | 说明 |
|------|------------|--------------|------|
| base Y+ 方向 | 向下 | **向上** | `base_y = [0, -1, 0]` 已修正 |
| 法兰坐标系 | 与base一致 | 与base一致 | 归零时完全相同 |
| 刀脊约束 | `tcp_x·base_x=1` | **`tcp_Y·v=1`** | 刀脊=TCP Y轴=v方向 |
| v 方向约束 | — | v·base_X+ > 0 | v 在 XZ 平面内，与 base_X+ 锐角 |
| l 方向约束 | — | l=cross(v,Y_up), l.z>0 | 自动满足（v.x>0 保证） |
| plane_angle max | 90° | **40-45°** | joint_6 ±40°安全限位 |
| 关节安全余量 | — | **15°** | IK求解硬约束 |
| A,B 选取 | — | Z最小的2个顶点 | 左边棱边端点 |
| edge_align | — | false(默认)/true | false=v固定base_X, true=v跟随实际AB |

---

## 10. 里程碑与优先级

| 阶段 | 内容 | 优先级 | 依赖 | 状态 |
|------|------|--------|------|------|
| **M0** | 定义 TofuState.msg + MoveToPreparePose.action | P0 | 无 | 📋 待实现 |
| **M1** | 抽取共享模块 `ik_utils.py` + `tofu_geometry.py` | P0 | 无 | 📋 待实现 |
| **M2** | 实现 `tofu_state_node`（订阅+计算+持续发布） | P0 | M0 | 📋 待实现 |
| **M3** | 实现 `knife_prepare_action_server`（Action+IK+评分） | P0 | M0, M1 | 📋 待实现 |
| **M4** | 实现 `tofu_cut_coordinator_node`（状态机+协调） | P1 | M2, M3 | 📋 待实现 |
| **M5** | 端到端测试：感知→就位→切削→旋转→再就位 | P2 | M4 | 📋 待实现 |

---

## 11. 风险与待决事项

| 风险/待决 | 说明 | 影响 | 缓解措施 |
|----------|------|------|---------|
| 豆腐检测稳定性 | SAM3+PCA对豆腐的检测稳定性未充分验证 | tofu_state_node 可能频繁 `is_valid=False` | EMA平滑 + 超时容错 + 手动目标回退 |
| 切削轨迹参数 | 切深、速度、横移距离需现场调试 | 影响切削质量和效率 | 参数可配（launch args） |
| 机械臂到位确认 | 如何判断已到达预备位？ | Action 结果可靠性 | 关节角阈值（±2°）+ 时间超时（10s） |
| 旋转豆腐精度 | 旋转后豆腐位置变化幅度不确定 | edge_align 约束重要性凸显 | 旋转后重新检测+重新IK求解 |
| EMA平滑参数 | 平滑系数需要平衡响应速度与稳定性 | 过渡平滑 vs 响应延迟 | 默认0.4，可通过参数调节 |
| 多豆腐目标 | 当前只取第一个 tofu 目标 | 误选或漏选 | 未来可加手动选择或最近目标策略 |
| Action Server 中断 | Action 执行中收到新 Goal 如何处理？ | 状态机混乱 | 策略：抢占（Preempt）当前 Goal |
| 协调节点重启恢复 | 协调节点崩溃后如何恢复状态？ | 流程中断 | 状态机持久化 + 参数化初始状态 |

---

## 12. 附录：核心几何算法速查

### 12.1 坐标系约定

```
       Y(上)
       ↑
       │         arm 在 +Z 侧（右侧）
       │
       └──────→ X(前)
      ╱
     ╱
    ↙
   Z(右)
```

- Base X+ = 前（forward）
- Base Y+ = 上（up）
- Base Z+ = 右（right）—— arm 在此侧
- 法兰归零时与 base 同向

### 12.2 核心约束表

| 约束 | 数学表达 | 说明 |
|------|---------|------|
| 刀脊方向 | `tcp_Y · v = 1` | TCP Y轴单位向量 = v 方向单位向量（刀脊沿棱边） |
| 刀面倾斜 | `tcp_Z` 与 XZ 平面夹角 = α | α = plane_angle_deg，受 joint_6 ±40° 限制 |
| v 方向约束 | v 在 XZ 平面内，v · base_X+ > 0 | v 与 base_X+ 保持锐角 |
| l 方向约束 | l ⊥ v，l 在 XZ 平面内，l · base_Z+ > 0 | l 与 base_Z+ 保持锐角（自动满足） |
| 关节安全余量 | ≥15° 硬约束 | IK 求解时关节实际限位收缩 15° |

### 12.3 A, B 点定义

```
输入: top_corners (顶面4角点, base坐标系, Y最大的4个)

sorted_by_Z = argsort(top_corners[:, 2])    ← 按 Z 从小到大排序

A = top_corners[sorted_by_Z[0]]             ← Z 最小（最左侧）
B = top_corners[sorted_by_Z[1]]             ← Z 第二小（次左侧）

A, B 构成豆腐顶面的【左边棱边】的两个端点
```

几何含义：在 base 坐标系中，Z 越小越靠左。取 Z 最小的两个角点，
它们是顶面矩形左侧那条边的两个端点。

```
俯视图 (Y 轴朝上，看不见):

              Z(右, arm侧)
              ↑
              │
    C ●───────────● D        ← Z 较大的两个点（右边棱边）
      │           │
      │   豆腐    │
      │   顶面    │
    A ●───────────● B        ← Z 最小的两个点（左边棱边）
              │
              └──────────→ X(前)
```

### 12.4 v 向量（棱边方向）

**定义**: v = 豆腐左边棱边 AB 的方向向量，投影到 XZ 平面，与 base_X+ 保持锐角。

```
v_raw = B - A  或  A - B，取使 X 分量 > 0 的那个
v = normalize([v_raw.x, 0, v_raw.z])
```

**约束**:
- v 在 XZ 平面内（Y 分量 = 0）
- v · base_X+ > 0（与前方保持锐角）
- |v| = 1（单位向量）

**两种模式**:

| 模式 | v 的值 | 说明 |
|------|--------|------|
| edge_align=false | [1, 0, 0]（固定） | 假设豆腐平放，AB 边平行于 base_X |
| edge_align=true | 实际 AB 方向 | 根据检测到的角点计算，跟随豆腐实际朝向 |

**edge_align=false 是理想情况的简化**：假设豆腐完美平放，AB 边严格平行于 base_X，
此时 v 直接取 [1,0,0]，无需计算。

**edge_align=true 是真实情况**：豆腐放置不完美，AB 边可能与 base_X 有夹角，
此时 v 根据实际检测到的 A、B 角点计算，刀脊跟随豆腐实际棱边方向。

### 12.5 l 向量（接近方向 = AB 的垂线）

**定义**: l = v 在 XZ 平面内的垂线方向，指向 arm 侧（+Z 方向）。

```
l = cross(v, [0, 1, 0]) = [-vz, 0, vx]
```

**性质验证**:
- l ⊥ v ✓（叉积定义保证正交）
- l 在 XZ 平面 ✓（Y 分量 = 0）
- l · base_Z+ = l.z = vx > 0 ✓（因为 v.x > 0 的锐角约束，l.z 自动为正）

**结论：不需要任何 flip 逻辑。v.x > 0 的约束自动保证 l.z > 0。**

**示例**:
| v | l = [-vz, 0, vx] | l.z |
|---|---|---|
| [1, 0, 0] | [0, 0, 1] | 1 > 0 ✓ |
| [0.9, 0, 0.4] | [-0.4, 0, 0.9] | 0.9 > 0 ✓ |
| [0.9, 0, -0.4] | [0.4, 0, 0.9] | 0.9 > 0 ✓ |
| [0.7, 0, 0.7] | [-0.7, 0, 0.7] | 0.7 > 0 ✓ |

### 12.6 TCP 目标点计算（7步）

```
输入: corners_4 (顶面4顶点, base坐标系), offset_a=0.03, vertical_offset=0.03

Step 1: top_y = mean(corners_4[:, 1])
        → 顶面平均高度

Step 2: A, B = Z 最小的 2 个顶点（左边棱边的两个端点）
        → sorted_idx = argsort(corners_4[:, 2])
        → A = corners_4[sorted_idx[0]], B = corners_4[sorted_idx[1]]

Step 3: v = AB 方向，投影到 XZ 平面，保证 v.x > 0
        → v_raw = B - A 或 A - B（取 X 分量 > 0 的）
        → v = normalize([v_raw.x, 0, v_raw.z])
        → edge_align=false 时直接取 v = [1, 0, 0]

Step 4: l = cross(v, [0, 1, 0]) = [-vz, 0, vx]
        → 自动满足 l.z > 0（无需 flip）
        → l 已经是单位向量（因为 v 是单位向量且在 XZ 平面内）

Step 5: D = (A + B) / 2
        → 左边棱边中点

Step 6: D' = D + offset_a * l
        → 沿 l 方向（向 arm 侧/+Z）偏移 offset_a

Step 7: TCP = [D'.x, top_y + vertical_offset, D'.z]
        → X, Z 在 D' 位置，Y 比顶面高 vertical_offset
```

**几何含义**: TCP 在豆腐左边棱边中点，向 arm 侧（+Z）偏移 3cm，抬高 3cm。
刀从 arm 侧接近豆腐左边棱边，悬停在顶面上方。

```
俯视图:

              Z(右, arm侧)
              ↑
              │
              │         ● TCP (D' 位置)
              │         ↑ l (接近方向, 指向+Z)
              │         │
    A ●───────● D ──────┘        ← 左边棱边
      │       (中点)    │
      │                 │
    B ●─────────────────┘
              │
              └──────────→ X(前)
                    → v (棱边方向)
```

### 12.7 刀姿态旋转矩阵

**输入**: plane_angle = α, v = [ex, 0, ez]（edge_dir，单位向量）

**推导**:
```
tcp_Y = v = [ex, 0, ez]                              ← 刀脊 = 棱边方向
n = cross(v, Y_up) = [-ez, 0, ex]                    ← XZ 平面内垂直于 v（= l 方向）
tcp_Z = cos(α)·n - sin(α)·Y_up                       ← 刀面法线，从水平面倾斜 α 度
      = [-ez·cos(α), -sin(α), ex·cos(α)]
tcp_X = cross(tcp_Y, tcp_Z)                           ← 右手系叉积保证正交
      = [ez·sin(α), -cos(α), -ex·sin(α)]
```

**旋转矩阵** (列向量 = tcp 各轴在 base 系下的表达):
```
R = [tcp_X | tcp_Y | tcp_Z]

    | ez·sinα      ex       -ez·cosα  |
R = | -cosα        0        -sinα     |
    | -ex·sinα     ez        ex·cosα  |
```

**验证 det(R) = 1**:
```
det = ex·(0·ex·cosα - (-sinα)·ez) + 0 + (-ez·cosα)·((-cosα)·ez - 0)
    = ex·(sinα·ez) + (-ez·cosα)·(-cosα·ez)
    = ex·ez·sinα + ez²·cos²α
    ... (展开后 = ex² + ez² = 1) ✓
```

**退化验证** (edge_align=false, v=[1,0,0], ex=1, ez=0):
```
tcp_X = [0, -cosα, -sinα]
tcp_Y = [1, 0, 0]              ← 刀脊 = base_X ✓
tcp_Z = [0, -sinα, cosα]

R = | 0       1       0     |
    | -cosα   0      -sinα  |
    | -sinα   0       cosα  |
```

与 `build_target_rotation_from_constraints(α)` 完全一致 ✓

### 12.8 edge_align=false vs edge_align=true 完整对比

| | edge_align=false（理想/默认） | edge_align=true（真实/自适应） |
|---|---|---|
| **假设** | 豆腐完美平放，AB ‖ base_X | 豆腐放置不完美，AB 有偏角 |
| **v** | [1, 0, 0]（固定） | 实际 AB 方向（投影 XZ，锐角约束） |
| **l** | [0, 0, 1]（固定 = base_Z+） | cross(v, Y_up)（跟随 v 变化） |
| **edge_dir** | [1, 0, 0] | 实际 AB 方向 |
| **刀脊 tcp_Y** | [1, 0, 0] = base_X | = v = 实际 AB 方向 |
| **TCP 偏移方向** | 纯 +Z（右） | 沿 l（⊥AB，指向 arm 侧） |
| **旋转矩阵** | `build_target_rotation_from_constraints(α)` | `build_rotation_with_edge_dir(α, v)` |
| **适用场景** | 快速测试、豆腐放置精确时 | 生产环境、豆腐放置有偏差时 |

### 12.9 OBB 8角点重建

```
输入: pos (OBB中心, base坐标系), quat (姿态四元数), extents (全尺寸 [extX, extY, extZ])

half = extents / 2
corners_local = [±half[0], ±half[1], ±half[2]] 的 8 种组合 (2³=8)
R = Rotation.from_quat(quat).as_matrix()
corners_base = corners_local @ R.T + pos       ← 旋转 + 平移到 base 系

top_corners = corners_base 中 Y 最大的 4 个    ← 顶面（Y 向上）
```

### 12.10 完整数据流（Phase 2 几何计算）

```
/objects_with_pose (ObjectStateArray)
        │
        ├─ pos, quat, extents
        │
        ▼
reconstruct_corners(pos, quat, extents)  →  8 个 base 系角点
        │
        ▼
extract_top_corners(corners_8)  →  Y 最大的 4 个 = 顶面角点
        │
        ├──────────────────────────────────────────┐
        │                                          │
        ▼                                          ▼
compute_edge_dir(corners_4)              compute_tcp_target_from_corners(corners_4)
  │                                        │
  │ Step 2: A,B = Z最小2个                  │ Step 2: A,B = Z最小2个
  │ Step 3: v = AB方向(XZ投影,锐角)         │ Step 3: v = AB方向(XZ投影,锐角)
  │ → edge_dir = v                         │ Step 4: l = cross(v, Y_up)
  │                                        │ Step 5: D = (A+B)/2
  │                                        │ Step 6: D' = D + offset_a * l
  │                                        │ Step 7: TCP = [D'.x, top_y+offset, D'.z]
  │                                        │
  ▼                                        ▼
TofuState.edge_dir                    TofuState.tcp_target
        │                                   │
        └───────────┬───────────────────────┘
                    │
                    ▼
        knife_prepare_action_server
          │
          ├─ target_pos = tcp_target
          │
          ├─ if edge_align:
          │     target_R = build_rotation_with_edge_dir(α, edge_dir)
          │  else:
          │     target_R = build_target_rotation_from_constraints(α)
          │
          ├─ IK 求解 → best_q
          │
          └─ 驱动机械臂到达预备位
```