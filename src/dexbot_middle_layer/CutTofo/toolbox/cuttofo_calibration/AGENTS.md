# 项目进度记录

## 项目概况

- **包名**: `cuttofo_calibration` (ROS2 Hand-Eye Calibration GUI)
- **启动命令**: `ros2 launch cuttofo_calibration calibration_gui.launch.py`
- **关联包**: `dexbot_toolbox` (ArUco 检测节点 + 手眼标定算法)

---

## 已完成工作

### 1. 标定算法升级 (2026-05-12)

**目标**: 将 `dexbot_toolbox` 中成熟的标定算法封装到现有 GUI 中

**修改清单**:

| 文件 | 操作 | 说明 |
|------|------|------|
| `business/calibration_engine.py` | **新增** | 从 `hand_eye_calibration_node.py` 提取核心求解器 (~283行) |
| `business/sample_manager.py` | **修改** | `compute_hand_eye()` 改为调用新引擎，移除冗余 cv2 导入 |

**算法提升**:

| 维度 | 之前 | 之后 |
|------|------|------|
| 初始解 | OpenCV 默认 | Shah + Li 双方法选优 |
| 离群点剔除 | 无 | MAD 3.5σ + 保留至少 70% |
| 非线性优化 | 无 | 加权 LM (trf + Huber loss, f_scale=0.002) |
| SO(3) 投影 | 无 | SVD 强制正交 |

### 2. GUI 性能优化 (2026-05-12)

| 文件 | 改动 | 效果 |
|------|------|------|
| `view/control_panel.py` | Treeview 脏标志 + 关节值缓存 + 后台线程计算 | 消除每帧全量 Treeview 重建、关节标签频繁更新、计算时主线程阻塞 |
| `view/camera_panel.py` | Canvas 图片 ID 缓存 + 尺寸变化检测 | 消除每帧 `canvas.delete("all")` / `create_image` 的布局重算 |

### 3. ArUco 数据链路修复 (2026-05-12)

**问题**: ArUco 检测失败后，GUI 持续显示旧帧/旧坐标轴，用户以为软件卡死

| 文件 | 改动 |
|------|------|
| `dexbot_toolbox/calibration/aruco_detector_node.py` | 图像订阅改为 `BEST_EFFORT` QoS；每帧都发布 debug 图（含 `NO ARUCO DETECTED` 等状态文字） |
| `business/aruco_monitor.py` | 增加帧时间戳；>1s 未更新的 pose 自动视为 None |
| `view/camera_panel.py` | 不绘制陈旧坐标轴；显示 `NO ARUCO POSE` / `ARUCO STALE` |

### 4. Bug 修复 (2026-05-12)

| 问题 | 原因 | 修复 |
|------|------|------|
| 点击计算后按钮永远变灰 | 日志格式化 numpy 矩阵抛异常，没走到 `state=NORMAL` | `_on_compute_done()` 加 `try/finally` |
| YAML 保存失败 | 结果含 `numpy.float64`，`yaml.safe_dump` 不识别 | 增加 `_to_builtin_types()` 递归转换 |

### 5. 标定精度改进 (2026-05-13)

**目标**: 将 RMSE 从 ~3mm/1.15° 提升到 <1mm

#### A. 稳定性门控 + 多帧平均 (`business/aruco_monitor.py`)

- **位置稳定性**：窗口内 peak-to-peak < 2mm（原逻辑是 std < 5mm）
- **旋转稳定性**：新增！窗口内所有帧相对第一帧角度差 < 0.5°（之前完全不检查旋转）
- **多帧平均**：`get_averaged_pose(min_frames=5)` — 取最近 5 帧的位置均值 + 四元数平均，消除单帧噪声
- 阈值参数可通过构造函数传入（`stability_threshold=0.002`, `stability_rot_threshold_deg=0.5`）

#### B. TCP-ArUco 同步采集 (`view/control_panel.py`)

- **去掉 50ms 延迟**：之前先读 ArUco，50ms 后再读 TCP，现在在同一回调同步读取
- **强制稳定性门控**：不稳定时直接拒绝记录，提示"ArUco 不稳定，请保持静止后重试"
- 使用多帧平均的 ArUco 位姿替代单帧

#### C. 改进 solvePnP 方法 (`dexbot_toolbox/.../aruco_detector_node.py`)

- `cv2.solvePnP` 增加 `flags=cv2.SOLVEPNP_IPPE_SQUARE`
- 专为平面方形标记优化，旋转估计精度更高

#### D. 覆盖度检查 + 最小样本数 (`view/control_panel.py`)

- 新样本 TCP 位置与已有样本至少相距 3cm，否则拒绝记录（避免重复采样相似位姿）
- 最少 8 个样本才允许计算（建议 15+）

**采样操作规范**:
1. 关闭拖动后等待 1-2 秒让机械臂完全静止
2. 确认 HUD 显示 `stable: YES` 后再按 Enter
3. 采集 15-20 个样本，覆盖不同方向和距离
4. 每次移动至少 3cm 以上

---

## 待办

- [ ] 自动标定模式（可选，需要 `hand_eye_calibration_node` 的 auto_calibrate 服务）

---

## 构建命令

```bash
cd ~/Project/dexbot_ros2_ws
colcon build --packages-select dexbot_toolbox cuttofo_calibration
source install/setup.bash
ros2 launch cuttofo_calibration calibration_gui.launch.py
```

## 诊断命令

```bash
ros2 topic list | grep -E "image_raw|camera_info"
ros2 node list
ros2 topic hz /camera/camera/color/image_raw
```
