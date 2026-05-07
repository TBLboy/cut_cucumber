# Progress Log

## 2026-05-06 Local Time

- Objective: Record current working state; understand existing perception pipeline for arm grasping task
- Work completed:
  - Explored cuttofo_xcore package — pure motion control package, no perception/calibration/pose estimation code
  - Explored full dexbot_ros2_ws perception pipeline:
    - sam3_detector_node.py: SAM3 segmentation, publishes /detected_objects (ObjectStateArray with mask), supports image_topic param
    - vision_utils.py: PCA-based OBB 6D pose estimation from mask+depth (placeholder marked with warnings)
    - pose_estimator_node.py: ROS2 wrapper — subscribes /detected_objects + depth + camera_info, publishes /objects_with_pose
    - camera_viewer_node.py: OpenCV visualization with SAM3 mask overlay, supports image_topic param
    - calibration_result.yaml: T_base_cam transformation exists at /home/tbl/Project/dexbot_ros2_ws/src/config/
  - Verified running nodes: only /sam3_detector_node and /hand_monitor active
  - Verified topics: /camera/color/image_raw and /sam3/segmentation_result exist; depth topic absent (camera not running)
  - sam3_detector_node confirmed working with /camera/camera/color/image_raw
  - Fixed sam3_detector_node.py: added declare_parameter("image_topic", "/camera/color/image_raw") and parameterized create_subscription (previous session)
- Problems encountered:
  - RealSense camera NOT running — /camera/depth/image_raw absent
  - pose_estimator_node NOT running
  - Depth topic path likely /camera/camera/depth/image_raw (not /camera/depth/image_raw)
  - vision_utils.py PCA method is placeholder for production use
- Resolution: N/A — investigation only
- Verification: ros2 topic list, ros2 node list, python3 -m py_compile all passed
- Files changed: None (read-only investigation)
- Next steps:
  1. Confirm RealSense startup method (which launch file?)
  2. Fix depth topic path in pose_estimator_node if needed (/camera/camera/depth/image_raw)
  3. Start pose_estimator_node
  4. Test full pipeline: camera → SAM3 → /detected_objects → pose_estimator → /objects_with_pose
  5. Improve vision_utils.py PCA method for textured objects

## 2026-05-06 Local Time (Session 3)

- Objective: Complete full perception pipeline test — SAM3 segmentation + 6D pose estimation
- Work completed:
  - User copied calibration_result.yaml from desktop workspace: `/home/tbl/桌面/dexbot_ros2_ws/src/config/calibration_result.yaml` → `/home/tbl/Project/dexbot_ros2_ws/src/config/`
  - calibration_result.yaml contains T_base_cam transformation: translation=[0.125, -0.006, -0.076]m, rotation RPY=[-16.87°, 88.71°, 39.53°]
  - Desktop workspace (/) contains FULL hand-eye calibration toolchain:
    - hand_eye_calibration_node.py (cv2.calibrateRobotWorldHandEye based)
    - aruco_detector_node.py
    - hand_eye_static_tf_publisher.py
    - calibrate_tool_offset.py
    - calibrate_arm_geometry.py
    - calibration_manual_withUI.launch.py
    - 3 calibration_result.yaml files (28/15/30 samples with varying RMSE)
  - pose_estimator_node requires explicit calibration_file parameter — default paths (install/dexbot_bottom_layer/share/... and /home/kim/...) do not exist
- Problems encountered:
  - Desktop workspace is a SEPARATE copy from Project workspace — different src/ directories
  - Project workspace (/) lacked calibration_result.yaml initially
- Resolution: Copied calibration_result.yaml from desktop workspace to Project workspace src/config/
- Verification:
  - pose_estimator_node launched with params: depth_topic=/camera/camera/depth/image_rect_raw, camera_info_topic=/camera/camera/color/camera_info, calibration_file=/home/tbl/Project/dexbot_ros2_ws/src/config/calibration_result.yaml
  - ros2 topic echo /objects_with_pose --once: SUCCESS — tomato detected with 6D pose in Body_Base_link frame
  - Output verified: class_id=tomato, confidence=0.978, position=[0.279, 0.169, -0.004]m, size=[0.112, 0.056, 0.031]m
- Files changed:
  - `/home/tbl/Project/dexbot_ros2_ws/src/config/calibration_result.yaml` (copied from desktop workspace)
## 2026-05-06 Local Time (Session 4)

- Objective: Add 6D pose visualization overlay to camera_viewer_node; fix mask/depth resolution mismatch
- Work completed:
  1. **camera_viewer_node.py upgrade (FULL version)**:
     - Added ObjectStateArray subscription for /objects_with_pose
     - Added calibration_file parameter (loads T_base_cam, computes T_cam_base inverse)
     - Added auto camera_info subscription (infers from image_topic path)
     - Added _draw_pose_overlay(): draws yellow OBB bounding box (12 edges) + red principal axis arrow + size text
     - Added _project_points(): 3D(base)→2D(image) projection using T_cam_base + K matrix
     - Pose overlay priority: always drawn on top of SAM3/CALIBRATION/RAW images
     - pose_topic parameter (default: /objects_with_pose)
  2. **vision_utils.py mask/depth resolution mismatch fix**:
     - Error: "index 894 is out of bounds for axis 1 with size 848" — RGB 1280x720 vs Depth 848x480
     - Fix: Added auto-resize of mask to match depth image dimensions at get_pose_from_mask() entry
     - 3 lines of code: if shape mismatch, cv2.resize mask to match depth
- Problems encountered:
  - Mask (1280x720) and depth (848x480) resolution mismatch caused index out of bounds
- Resolution: Added cv2.resize in vision_utils.py get_pose_from_mask() entry
- Verification:
  - python3 -m py_compile on camera_viewer_node.py: pass
  - colcon build --packages-select dexbot_toolbox: pass
  - colcon build --packages-select dexbot_middle_layer: pass
- Files changed:
  - `src/dexbot_toolbox/dexbot_toolbox/visualization/camera_viewer_node.py`: full overlay implementation (~200 lines added)
  - `src/dexbot_middle_layer/dexbot_middle_layer/vision/pipeline/vision_utils.py`: mask resize fix
## 2026-05-06 Local Time (Session 5)

- Objective: Fix OBB pose jittering — yellow bounding box fluctuating even when tomato is stationary
- Root cause: RealSense depth noise + SAM3 mask boundary variation → PCA sensitive to point cloud distribution changes
- Observed jitter: position ±2mm, size ±6mm, quaternion angles fluctuating frame-to-frame
- Work completed:
  - Added EMA (Exponential Moving Average) smoothing to pose_estimator_node.py:
    - New parameter: `pose_smoothing_alpha` (default 0.4, range 0.01-1.0)
    - Position: EMA smoothing (alpha * raw + (1-alpha) * old)
    - Rotation: Spherical linear interpolation (slerp) for quaternion smoothing
    - Extents: EMA smoothing
    - Principal axis: recomputed from smoothed quaternion → rotation matrix
    - Per-object smoothing cache: `_smoothed_poses` dict keyed by obj_id
  - New methods: `_smooth_pose()` and `_slerp_quat()`
- Problems encountered:
  - OBB box jittering despite object being stationary (depth noise + mask boundary variation)
- Resolution: Implemented EMA exponential smoothing with slerp for quaternions
- Verification:
  - python3 -m py_compile on pose_estimator_node.py: pass
  - colcon build --packages-select dexbot_middle_layer: pass
- Files changed:
  - `src/dexbot_middle_layer/dexbot_middle_layer/pose_estimator_node.py`: added pose_smoothing_alpha param, _smooth_pose(), _slerp_quat(), EMA smoothing in synced_callback
- Next steps:
  1. Test pose_estimator_node with smoothing — verify OBB stability
  2. Test camera_viewer_node with calibration_file param — verify pose overlay display
  3. Integrate /objects_with_pose with cuttofo_xcore arm grasping control

## 2026-05-06 Local Time (Session 6)

- Objective: Clarify SAM3 text prompt usage for tofu detection
- Work completed:
  - Confirmed: SAM3 supports Chinese text prompts natively (Grounding DINO + SAM3)
  - "豆腐" (tofu) can be used as text_prompt for detecting tofu objects
  - Command example: `text_prompt:=豆腐` to segment tofu blocks
  - Confirmed red arrow = PCA principal axis (longest dimension direction of object)
  - SAM3 can detect: tomato, orange, cup, tofu, and any text-prompted object
- Problems encountered: None
- Resolution: N/A
- Files changed: None
- Next steps:
  1. Test SAM3 with text_prompt:=豆腐 to detect tofu objects
  2. Full pipeline: RealSense → SAM3(tofu) → /detected_objects → pose_estimator → /objects_with_pose
  3. Integrate with cuttofo_xcore arm grasping control

## 2026-05-06 Local Time (Session 7)

- Objective: Understand and document the complete tofu cutting workflow
- Work completed:
  - **Analyzed demo_cut_tofu.py** (1280+ lines): RT motion control for tofu cutting
  - **Documented cutting stages**:
    - Stage 0: 右手拿刀 (assumed complete)
    - Stage 1: 斜着切豆腐 (current focus)
    - Stage 2: 竖着切豆腐 (deferred)
  - **Key geometric relationship**: 法兰 Z轴正方向 ‖ 刀面 (线面平行)
  - **Oblique cutting mode**: `--cut-direction flange_z` — knife moves along flange +Z direction in base frame
  - **Vertical cutting mode**: `--cut-direction base_y` — knife moves along base +Y
  - **Core function**: `_flange_z_unit_in_base(mat16)` extracts flange Z-axis direction from pose matrix
  - **Cutting trajectory**: knife moves along flange Z-axis by `cut_move_mm` (default 25mm)
  - **Step increment**: each cycle moves down by `step_z_mm` (default -3mm)
  - **Critical insight**: knife pose is determined BEFORE running demo_cut_tofu.py; the script only controls cutting motion direction
- Problems encountered: None — analysis phase
- Resolution: N/A
- Files changed: None
- Key findings:
  - demo_cut_tofu.py does NOT calculate knife pose from tofu position
  - Knife pose must be set BEFORE running the script
  - Script assumes knife is already at correct position/orientation
  - Need to build: /objects_with_pose → knife pose calculation → arm movement → demo_cut_tofu.py execution
- Next steps:
  1. Design knife pose calculation algorithm from tofu 6D pose
  2. Determine oblique cutting angle (刀面与案板的面面角)
  3. Determine knife orientation relative to tofu principal axis
  4. Implement knife pose calculation node/script
  5. Integrate with arm control to move knife to calculated pose

## 2026-05-06 Local Time (Session 8)

- Objective: Clarify knife orientation constraint and analyze demo_adjust_knife_pose_xcore.py
- Work completed:
  - **Base坐标系方向澄清**:
    - base X = 左右 (横向)
    - base Y = 上下（数值方向，垂直方向）
    - **base Z = 前后（向前）— 刀脊方向**
  - **Knife orientation constraint (corrected)**:
    - 法兰盘 X轴正方向 · base Z轴正方向 = 1 (点积为1，同向)
    - 法兰 X轴（刀脊）‖ base Z轴（向前）
  - **Analyzed demo_adjust_knife_pose_xcore.py** (797 lines):
    - 完整实现了刀姿态计算的参考脚本
    - `build_target_rotation()` 函数从两个约束构建目标法兰姿态
    - 约束1: 线面角 — 法兰某轴与基准平面的夹角
    - 约束2: 轴平行 — 法兰某轴与base某轴平行
    - 默认参数:
      - `constraint_axis = "z"` (法兰 Z轴参与线面角)
      - `plane_angle_deg = 20.0` (可调)
      - `parallel_flange_axis = "x"` (法兰 X轴)
      - `parallel_base_axis = "z"` (‖ base Z)
    - 刀的位置计算未包含在此脚本中
  - **Tilt rotation axis**: 绕法兰 Y轴（刀刃方向）旋转
- Problems encountered: None
- Resolution: N/A
- Files changed: None
- Key findings:
  - `demo_adjust_knife_pose_xcore.py` 的 `build_target_rotation()` 可直接复用
  - 刀脊方向约束已确认: 法兰 X ‖ base Z
  - 倾斜角度绕法兰 Y轴（刀刃）旋转
  - 刀的位置计算待定
- Next steps:
  1. Design knife position calculation from tofu position + offset
  2. Confirm knife_tilt_angle range (0° ~ 90°)
  3. Implement knife pose calculation node/script
  4. Integrate with arm control to move knife to calculated pose

## 2026-05-06 Local Time (Session 9)

- Objective: Clarify knife position scope and 7-DOF arm redundancy consideration
- Work completed:
  - **Knife orientation status**: Fully determined
    - Spine direction: 法兰 X轴 ‖ base Z轴 (dot=1)
    - Tilt angle:绕法兰 Y轴（刀刃）旋转 0°~90°
    - Reference: `demo_adjust_knife_pose_xcore.py` build_target_rotation()
  - **Knife position**: Only remaining undetermined parameter for knife pose
    - Options: fixed height above tofu / tofu surface / edge / user-defined offset
    - Pending user decision
  - **7-DOF arm redundancy problem identified**:
    - Same flange pose → infinite joint angle solutions
    - Some solutions "natural", others "awkward"
    - Awkward poses cause: joint limit proximity, elbow odd direction, wrist singularities, IK failures
- Problems encountered: None
- Resolution: N/A
- Files changed: None
- Key findings:
  - Knife orientation is COMPLETE — spine direction + tilt angle are determined ✅
  - Knife position is the ONLY remaining parameter to determine
  - 7-DOF redundancy: IK solver must prefer "natural" joint configurations
  - Solution options:
    - Option A: Joint angle cost function optimization (optimal but complex)
    - Option C: Pre-set "good pose" as initial guess (simple and practical)
- Next steps:
  1. Confirm knife position calculation scheme (fixed height / surface / edge / user offset)
  2. Confirm 7-DOF arm IK preference scheme (A or C)
  3. Implement knife pose calculation node/script

## 2026-05-06 Local Time (Session 8)

- Objective: 实现法兰姿态约束下的IK求解，并在RViz中可视化（不连接真实机械臂）

- Work completed:
  1. **创建离线URDF FK模块** `offline_urdf_kinematics.py`:
     - 纯Python + numpy + scipy，不依赖xCore SDK/真实机器人/KDL/DH
     - `OfflineURDFKinematics`类：解析URDF XML，按关节链路做矩阵连乘得到末端位姿
     - 提供 `fk_matrix(q)` → 4x4齐次变换矩阵
     - 提供 `fk_pose_rotvec(q)` → [x,y,z,rx,ry,rz] (rotvec格式)
     - 提供 `fk_pose_euler_xyz(q)` → [x,y,z,rx,ry,rz] (欧拉角格式)

  2. **创建离线IK+RViz发布脚本** `demo_offline_ik_to_rviz.py`:
     - scipy `least_squares` 求解IK：20个随机种子 + 关节限位约束
     - 法兰姿态约束：x_flange‖base_X, z_flange⊥base_XZ平面
     - 发布 `/joint_states` 到RViz显示
     - 参数：`--x`, `--y`, `--z`, `--base-link`, `--tip-link`, `--no-rviz`, `--publish-once`, `--list-joints`

  3. **链路检查结果**:
     ```
     base_link: world (自动)
     tip_link: AR5-5_07R-W4C1C1_link_tcp (自动)
     chain: fixed(world->base) + joint_1~joint_7 + joint_tcp(fixed)
     ```
     显式使用机械臂坐标系时：`--base-link AR5-5_07R-W4C1C1_base`

   4. **离线IK验证** (目标 x=0.35, y=0.10, z=0.40, base=AR5-5_07R-W4C1C1_base):
      ```
      position error: 0.050 mm
      rotation error: 0.022 deg

      x_flange dot base_X = 0.99999995  (约束: = 1) ✅
      z_flange dot base_X = 0.00028      (约束: = 0) ✅
      z_flange dot base_Z = -0.00025     (约束: = 0) ✅
      z_flange dot base_Y = 0.99999993   (约束: = 1, Z轴指向+Y/下方) ✅
      ```

   5. **/joint_states发布测试**: `ros2 topic echo /joint_states --once` 成功收到7个关节角

- 法兰姿态约束（已确认）：
  - 法兰X轴（刀脊）‖ base +X轴（点积≈1）
  - 法兰Z轴（刀面法向量）指向 base +Y方向（= 垂直向下）
  - 旋转矩阵：Roll = -90° (Z轴指向+Y)

- Problems encountered:
  - 之前尝试xCore SDK compute_forward_kinematics(): 需要机器人网络连接 ❌
  - 之前尝试KDL URDF解析: URDF解析卡住 ❌
  - 之前尝试手写DH参数: DH参数不准确，误差187mm ❌
  - 最终方案: 纯XML解析URDF + 矩阵连乘，完全不依赖任何SDK ✅

- Files created:
  - `src/cuttofo_xcore/cuttofo_xcore/offline_urdf_kinematics.py`
  - `src/cuttofo_xcore/cuttofo_xcore/demo_offline_ik_to_rviz.py` (chmod +x)

- 使用方式:
  ```bash
  # 终端1：启动RViz（关闭GUI避免/joint_states冲突）
  ros2 launch ar5_07r_w4c1c1_description display.launch.py use_joint_gui:=false

  # 终端2：运行IK并发布到RViz
  python3 src/cuttofo_xcore/cuttofo_xcore/demo_offline_ik_to_rviz.py \
    --x 0.35 --y 0.10 --z 0.40 --base-link AR5-5_07R-W4C1C1_base
  ```

- Next steps:
  1. 将 `offline_urdf_kinematics.py` 接入 `demo_flange_pose_constraints.py`
  2. 替换掉 `robot.compute_forward_kinematics()` 为 `kin.fk_pose_euler_xyz(q)`
  3. 实现用户指定目标位置的IK求解（替代当前hardcoded值）
  4. 确认刀位置计算方案（fix height / surface / user offset）

## 2026-05-06 Local Time (Session 9)

- Objective: 给 `demo_offline_ik_to_rviz.py` 增加线面夹角参数

- Work completed:
  1. **修改 `build_target_rotation_from_constraints()`**:
     - 原来：固定 Roll=-90°（Z轴指向base +Y/下方）
     - 现在：参数化 `plane_angle_deg`（法兰Z轴与base XZ平面的线面角）
     - 新增 `in_plane_axis_sign` 控制倾斜方向（+Z或-Z）
     - 数学：z_flange = sin(angle)*base_Y + cos(angle)*base_Z，右手系确定y_flange

  2. **新增命令行参数**:
     - `--plane-angle-deg`：法兰Z轴与base XZ平面的线面角，默认90度
     - `--in-plane-axis-sign`：倾斜方向（-1.0或+1.0），默认+1.0（向+Z倾斜）

  3. **新增验证输出**:
     - `z_flange vs base XZ plane angle`：当前法兰Z轴与XZ平面的实际夹角
     - `target line-plane angle`：目标夹角

  4. **90度验证**（法兰Z轴垂直向下）：
     ```
     position error: 0.050 mm
     rotation error: 0.022 deg
     z_flange vs base XZ plane angle = 89.98°
     target line-plane angle = 90.0
     ```
     满足验收标准 ✅

  5. **45度验证**（法兰Z轴向+Z倾斜45°）：
     ```
     position error: 0.045 mm
     rotation error: 0.018 deg
     z_flange dot base_Y = 0.707
     z_flange dot base_Z = 0.707
     z_flange vs base XZ plane angle = 44.99°
     target line-plane angle = 45.0
     ```
     满足验收标准 ✅

- Files modified:
  - `src/cuttofo_xcore/cuttofo_xcore/demo_offline_ik_to_rviz.py`

- Next steps:
  1. 将此离线FK接入 `demo_flange_pose_constraints.py` 替换真实机器人FK
  2. 实现用户指定目标位置的IK求解

## 2026-05-06 Local Time (Session 10)

- Objective: 实现“面向后续切豆腐的准备姿态选择器”

- Work completed:
  1. **新增 `prepare_pose_selector.py`**：
     - 读取 `/joint_states` 获取 `current_joints`
     - 在无话题时使用 `q_home` 作为fallback
     - 构造 `target_prepare_pose`，保持既有法兰姿态构造不变
     - 使用URDF离线FK + scipy `least_squares` 生成多个 `q_prepare` 候选
     - 对每个候选执行一刀下切 preview rollout
     - 按 future cost 评分，选择 `best_q_prepare`
     - 发布 `best_q_prepare` 到 `/joint_states`

  2. **新增评分维度**：
     - `path_cost`: preview总关节运动
     - `jump_cost`: 单步最大跳变
   - `joint1_range_deg`: joint_1 稳定性
   - `limit_cost`: 接近限位的惩罚
   - `wrist_cost`: wrist过度扭转惩罚
   - `current_cost`: 与当前关节角的距离，仅低权重参考

   3. **关节角度格式化输出改进**：
      - 每个关节角度单独一行打印
      - 格式：`AR5-5_07R-W4C1C1_joint_N: XXX.XXX°`
      - 替换原有的numpy数组成员输出

   4. **重要修正**：
      - 15°安全余量是对URDF原始限位的硬约束
      - scoring中的 `min_margin_deg` 改为相对原始限位计算，避免将"safe bounds"重复计算成更严格的30°要求

   5. **验证结果**：
      - `python3 -m py_compile` ✅
      - 离线测试通过：
        - candidate=20, preview_steps=4, plane_angle=45
        - valid prepare candidates: 2
        - preview success: 2
        - best candidate:
          - position error: 0.000008 mm
          - rotation error: 0.000014°
          - min joint margin: 18.924°
          - x_flange dot base_X: 0.9999999999999807
          - actual plane angle: 45.000008°
      - 输出格式验证：
        ```
        q_prepare deg:
          AR5-5_07R-W4C1C1_joint_1: -36.712°
          AR5-5_07R-W4C1C1_joint_2: 88.536°
          ...
        ```

   6. **Files modified**:
      - `src/cuttofo_xcore/cuttofo_xcore/prepare_pose_selector.py`（关节角度格式化输出）

   7. **Next steps**:
      1. 用真实 `/joint_states` 话题替代当前fallback测试
      2. 根据实际切豆腐需求微调 future cost 权重
      3. 第二版再扩展 preview：prepare → down → up

## 2026-05-07 Local Time

- Objective: 为 RViz 机械臂模型添加末端执行器（LinkerHand O6 Right 灵巧手）

- Analysis completed:

  1. **LinkerHand O6 Right URDF 分析**：
     - 文件：`~/Project/dexbot_ros2_ws/linkerhand-urdf-main/o6/right/linkerhand_o6_right.urdf`
     - Robot name: `linker_o6_right_v1.0_urdf`
     - 根 link: `rh_hand_base_link`
     - Link 前缀: `rh_`
     - Joint 前缀: `rh_`
     - 总 joint 数: 16（5指 × 2-3 joint）
     - 无 transmissions，无 gazebo plugins
     - Mesh: `meshes/*.STL`（14个文件，相对路径）

  2. **关节结构**（5指 + 16 joints，含mimic）：
     | Finger | Joint chain |
     |--------|-------------|
     | Thumb  | rh_thumb_cmc_yaw → rh_thumb_cmc_pitch → rh_thumb_ip (mimic: 1.86×) |
     | Index  | rh_index_mcp_pitch → rh_index_dip (mimic: 0.89×) |
     | Middle | rh_middle_mcp_pitch → rh_middle_dip (mimic: 0.89×) |
     | Ring   | rh_ring_mcp_pitch → rh_ring_dip (mimic: 0.89×) |
     | Pinky  | rh_pinky_mcp_pitch → rh_pinky_dip (mimic: 0.89×) |

  3. **机械臂末端连接点**：
     - 右臂 URDF: `src/ar5_07r_w4c1c1_description/urdf/AR5-5_07R-W4C1C1.urdf`
     - 双臂 URDF: `src/ar5_dual_arm_bringup/urdf/AR5_dual_W4C1C1.urdf`
     - 末端 link: `AR5-5_07R-W4C1C1_link_tcp`
     - 前一级: `AR5-5_07R-W4C1C1_link7` + `joint_tcp` (fixed, xyz=0,0,0.097)

  4. **坐标系定义**（用户明确）：
     - **base 坐标系**:
       - Y 轴正方向: 垂直向下
       - Z 轴正方向: 水平向右
       - X 轴正方向: 垂直屏幕向外（向后）
     - **法兰坐标系**（关节归零时与 base 方向完全一致）:
       - Y+ 朝下
       - Z+ 水平向右（法兰超前方向）
       - X+ 向后
     - 法兰 Z 轴指向末端工具方向（径向朝外）
     - 法兰 X 轴指向刀夹/刀具朝前方向

  5. **目标安装姿态**（用户明确）：
     - 核心原则：**同轴挂载**，`rh_hand_base_link` 与 `AR5-5_07R-W4C1C1_link_tcp` 坐标系完全同向
     - `+X_hand → +X_tcp`
     - `+Y_hand → +Y_tcp`
     - `+Z_hand → +Z_tcp`
     - 名义安装旋转：**`rpy="0 0 0"`**（identity，无任何翻转）

  6. **手部 URDF 原始坐标系**：
     - 从 URDF joint 结构分析（finger proximal link 沿 +Z 延伸，thumb 沿 +X）：
       - 手指方向: +Z
       - 掌心法向: +Y（掌心朝上）
       - 拇指方向: +X
     - LinkerHand O6 原始模型手掌朝上（+Y），安装后手掌应朝下（-Y）
     - 但本任务以 link frame 同轴为准，不以 mesh 外观朝向为准
     - mesh 外观朝向属于后续调试项，不在本任务范围内

  7. **当前工程状态**：
     - `src/linkerhand_o6_r_description/` 已创建（见"已完成工作"）
     - `AR5_dual_W4C1C1.urdf` 已有 `xmlns:xacro="http://www.ros.org/wiki/xacro"`
     - `ar5_dual_arm_bringup/CMakeLists.txt` 已安装 `launch urdf rviz`，新增 `.urdf.xacro` 无需改 CMakeLists
     - `ar5_dual_arm_bringup/package.xml` 已增加 `exec_depend linkerhand_o6_r_description`
     - `dual_display.launch.py` 已改造为使用 `xacro.process_file()`，保留 `_set_fixed_joint_origin()` 逻辑

  8. **launch.py 改造要点**：
     - 不能简单替换成 `Command([xacro ...])`，会丢失现有的 `_set_fixed_joint_origin()` 逻辑
     - 推荐：引入 Python `xacro` 库，用 `xacro.process_file()` 展开 xacro，拿到 XML 字符串后再用 `ET.fromstring()` 解析
     - 保留原有 `_set_fixed_joint_origin()` 对 `fixed_left` / `fixed_right` 的修改逻辑
     - 保留 `use_joint_gui`、`joint_state_source`、RealSense、ArUco、hand-eye、world_display 等全部现有功能

  9. **fragment xacro XML 合法性方案**：
     - 不能有多个无 root 的顶层 `<link>` / `<joint>`，非法 XML
     - 推荐：创建 `<robot>` 根节点 + `<xacro:macro name="linkerhand_o6_right">` 包装内容
     - 主 xacro 中 `include` 后通过 macro 调用方式嵌入，不产生 nested robot
     - 文件示例：
       ```xml
       <?xml version="1.0"?>
       <robot xmlns:xacro="http://www.ros.org/wiki/xacro">
         <xacro:macro name="linkerhand_o6_right">
           <!-- 所有 link 和 joint 定义 -->
         </xacro:macro>
       </robot>
       ```
     - 主 xacro 中：
       ```xml
       <xacro:include filename="$(find linkerhand_o6_r_description)/urdf/linkerhand_o6_right.xacro"/>
       <xacro:linkerhand_o6_right/>
       ```

  10. **执行计划**：

     **步骤 1 - 备份**：
     ```
     cp src/ar5_dual_arm_bringup/urdf/AR5_dual_W4C1C1.urdf \
        src/ar5_dual_arm_bringup/urdf/AR5_dual_W4C1C1.urdf.bak
     cp src/ar5_dual_arm_bringup/launch/dual_display.launch.py \
        src/ar5_dual_arm_bringup/launch/dual_display.launch.py.bak
     ```

     **步骤 2 - 创建 package**：
     ```
     cd ~/Project/dexbot_ros2_ws/src
     ros2 pkg create linkerhand_o6_r_description --build-type ament_cmake
     mkdir -p src/linkerhand_o6_r_description/{urdf,meshes}
     ```

     **步骤 3 - 复制 hand 资源**：
     ```
     cp ~/Project/dexbot_ros2_ws/linkerhand-urdf-main/o6/right/linkerhand_o6_right.urdf \
        src/linkerhand_o6_r_description/urdf/
     cp ~/Project/dexbot_ros2_ws/linkerhand-urdf-main/o6/right/meshes/*.STL \
        src/linkerhand_o6_r_description/meshes/
     ```

     **步骤 4 - 修改 hand URDF mesh 路径**：
     ```
     sed -i 's#filename="meshes/#filename="package://linkerhand_o6_r_description/meshes/#g' \
       src/linkerhand_o6_r_description/urdf/linkerhand_o6_right.urdf
     ```

     **步骤 5 - 生成 xacro macro 文件**：
     - 从修改后的 hand URDF 生成 `linkerhand_o6_right.xacro`
     - 在 `<robot>` 根节点内用 `<xacro:macro name="linkerhand_o6_right">` 包装所有 link/joint
     - 删除原始 `<robot name="...">` 中的 name 属性，保留 root `<robot>` 用于 xacro 解析

     **步骤 6 - 配置 package.xml 和 CMakeLists.txt**：
     - `package.xml`: buildtool_depend ament_cmake, exec_depend xacro/robot_state_publisher/joint_state_publisher_gui/rviz2
     - `CMakeLists.txt`: install DIRECTORY urdf meshes to share/

     **步骤 7 - 复制主 URDF 为 xacro**：
     ```
     cp src/ar5_dual_arm_bringup/urdf/AR5_dual_W4C1C1.urdf \
        src/ar5_dual_arm_bringup/urdf/AR5_dual_W4C1C1.urdf.xacro
     ```

     **步骤 8 - 在主 xacro 中 include hand**：
     ```xml
     <xacro:include filename="$(find linkerhand_o6_r_description)/urdf/linkerhand_o6_right.xacro"/>
     <xacro:linkerhand_o6_right/>
     ```

     **步骤 9 - 在主 xacro 中添加安装 frame 参数和 joint**：
     ```xml
     <xacro:arg name="right_hand_mount_xyz" default="0 0 0"/>
     <xacro:arg name="right_hand_mount_roll" default="0"/>
     <xacro:arg name="right_hand_mount_pitch" default="0"/>
     <xacro:arg name="right_hand_mount_yaw" default="0"/>

     <link name="right_hand_mount_link"/>

     <joint name="right_tcp_to_hand_mount" type="fixed">
       <parent link="AR5-5_07R-W4C1C1_link_tcp"/>
       <child link="right_hand_mount_link"/>
       <origin
         xyz="$(arg right_hand_mount_xyz)"
         rpy="$(arg right_hand_mount_roll) $(arg right_hand_mount_pitch) $(arg right_hand_mount_yaw)"/>
     </joint>

     <joint name="right_arm_to_linkerhand_o6_right" type="fixed">
       <parent link="right_hand_mount_link"/>
       <child link="rh_hand_base_link"/>
       <origin xyz="0 0 0" rpy="0 0 0"/>
     </joint>
     ```

     **步骤 10 - 修改 dual_display.launch.py**：
     - `_setup()` 中引入 `xacro`
     - 用 `xacro.process_file()` 展开 `.urdf.xacro`
     - 展开后用 `ET.fromstring()` 解析，保留 `_set_fixed_joint_origin()` 逻辑
     - 添加 `right_hand_mount_*` launch 参数声明
     - 声明默认值全部为 0

     **步骤 11 - 更新 package.xml exec_depend**：
     - 在 `ar5_dual_arm_bringup/package.xml` 增加 `<exec_depend>linkerhand_o6_r_description</exec_depend>`

     **步骤 12 - 编译**：
     ```
     cd ~/Project/dexbot_ros2_ws
     colcon build --packages-select linkerhand_o6_r_description ar5_dual_arm_bringup
     source install/setup.bash
     ```

     **步骤 13 - 验证**：
     ```
     ros2 run xacro xacro \
       src/ar5_dual_arm_bringup/urdf/AR5_dual_W4C1C1.urdf.xacro \
       right_hand_mount_xyz:="0 0 0" \
       right_hand_mount_roll:=0 \
       right_hand_mount_pitch:=0 \
       right_hand_mount_yaw:=0 \
       > /tmp/ar5_dual_with_linkerhand.urdf

     grep -n "rh_hand_base_link" /tmp/ar5_dual_with_linkerhand.urdf
     grep -n "right_arm_to_linkerhand_o6_right" /tmp/ar5_dual_with_linkerhand.urdf
     grep -n "package://linkerhand_o6_r_description/meshes" /tmp/ar5_dual_with_linkerhand.urdf
     check_urdf /tmp/ar5_dual_with_linkerhand.urdf
     ```

     **步骤 14 - RViz 启动**：
     ```
     ros2 launch ar5_dual_arm_bringup dual_display.launch.py \
       right_hand_mount_xyz:="0 0 0" \
       right_hand_mount_roll:=0 \
       right_hand_mount_pitch:=0 \
       right_hand_mount_yaw:=0
     ```
     验证 TF：rh_hand_base_link 的 X(红)/Y(绿)/Z(蓝) 应与 TCP 同向

  11. **禁止事项**：
     - 不要使用 `rpy="0 0 3.1415926"` 或任何 180° 翻转
     - 不要把 `+Y_hand` 翻成 `-Y_tcp`
     - 不要修改 LinkerHand 内部各手指 joint 的 origin
     - 不要删除 mimic joint
     - 不要添加 transmission 或 gazebo plugin
     - 不要把 hand mesh 路径保留成相对路径 `meshes/xxx.STL`
     - 不要把完整 hand URDF 直接嵌套 include 到主 robot 里
     - 不要破坏原有双臂模型和 `joint_state_publisher_gui` 的启动逻辑
     - 不要直接替换 launch 中的 `robot_description` 为纯 `Command([xacro ...])`，会丢失 `_set_fixed_joint_origin()` 逻辑

  12. **核心原则**：
     - 本任务不是调姿态任务，而是同轴挂载任务
     - 右手根坐标系 `rh_hand_base_link` 与右臂 TCP 坐标系完全同向
     - 默认 `rpy` 必须为 `0 0 0`
     - mesh 外观朝向属于后续调试项，不在本任务范围内

## 已完成工作 (2026-05-07)

### 执行结果

| 检查项 | 结果 |
|--------|------|
| colcon build | ✅ 通过 |
| xacro 展开 | ✅ 通过 |
| check_urdf | ✅ 通过 |
| 无 nested robot | ✅ (仅1个 `<robot>` 标签) |
| `rh_hand_base_link` 存在 | ✅ (7处) |
| `right_arm_to_linkerhand_o6_right` 存在 | ✅ (1处) |
| `right_hand_mount_link` 存在 | ✅ (3处) |
| mesh 路径全部 `package://` | ✅ (24处) |
| 链路完整 | ✅ `link_tcp → right_hand_mount_link → rh_hand_base_link → fingers` |
| 默认 rpy | ✅ `0 0 0` (identity) |

### 新增文件

1. **`src/linkerhand_o6_r_description/`** (新 ROS2 package)
   - `package.xml` - 包描述，依赖 xacro/robot_state_publisher/joint_state_publisher_gui/rviz2
   - `CMakeLists.txt` - 安装 urdf/ 和 meshes/ 到 share/
   - `urdf/linkerhand_o6_right.urdf` - 原始 URDF（mesh 路径已改为 package://）
   - `urdf/linkerhand_o6_right.xacro` - xacro macro 文件（`<robot><xacro:macro name="linkerhand_o6_right">...</xacro:macro></robot>`）
   - `meshes/*.STL` - 14个 mesh 文件（从原始目录复制）

2. **`src/ar5_dual_arm_bringup/urdf/AR5_dual_W4C1C1.urdf.xacro`** (新 xacro)
   - 从原 URDF 复制
   - 新增 `<xacro:include>` 引用 hand xacro
   - 新增 `right_hand_mount_xyz/roll/pitch/yaw` 参数（默认值全部为 0）
   - 新增 `right_hand_mount_link` + `right_tcp_to_hand_mount` joint + `right_arm_to_linkerhand_o6_right` joint

3. **`src/ar5_dual_arm_bringup/launch/dual_display.launch.py`** (修改)
   - 新增 `import xacro`
   - `_setup()` 改用 `xacro.process_file()` 展开 URDF，保留 `_set_fixed_joint_origin()` 逻辑
   - 新增 4个 launch 参数声明：`right_hand_mount_xyz`（默认"0 0 0"）、`right_hand_mount_roll/pitch/yaw`（默认0）

4. **`src/ar5_dual_arm_bringup/package.xml`** (修改)
   - 新增 `<exec_depend>linkerhand_o6_r_description</exec_depend>`

### 备份文件

- `src/ar5_dual_arm_bringup/urdf/AR5_dual_W4C1C1.urdf.bak`
- `src/ar5_dual_arm_bringup/launch/dual_display.launch.py.bak`

### 安装链路（URDF tree 验证）

```
AR5-5_07R-W4C1C1_link_tcp
  └── right_hand_mount_link
        └── rh_hand_base_link
              ├── rh_thumb_metacarpals_base2 → ... → rh_thumb_distal
              ├── rh_index_proximal → rh_index_distal
              ├── rh_middle_proximal → rh_middle_distal
              ├── rh_ring_proximal → rh_ring_distal
              └── rh_pinky_proximal → rh_pinky_distal
```

### 安装 joint

| Joint | Parent | Child | xyz | rpy |
|-------|--------|-------|-----|-----|
| `right_tcp_to_hand_mount` | `AR5-5_07R-W4C1C1_link_tcp` | `right_hand_mount_link` | `$(arg right_hand_mount_xyz)` | `$(arg right_hand_mount_roll) $(arg right_hand_mount_pitch) $(arg right_hand_mount_yaw)` |
| `right_arm_to_linkerhand_o6_right` | `right_hand_mount_link` | `rh_hand_base_link` | `0 0 0` | `0 0 0` |

### 默认参数值

| 参数 | 默认值 |
|------|--------|
| `right_hand_mount_xyz` | `"0 0 0"` |
| `right_hand_mount_roll` | `0` |
| `right_hand_mount_pitch` | `0` |
| `right_hand_mount_yaw` | `0` |

### 启动命令

```bash
ros2 launch ar5_dual_arm_bringup dual_display.launch.py \
  right_hand_mount_xyz:="0 0 0" \
  right_hand_mount_roll:=0 \
  right_hand_mount_pitch:=0 \
  right_hand_mount_yaw:=0
```

### 验证命令

```bash
# xacro 展开测试
source install/setup.bash
ros2 run xacro xacro \
  src/ar5_dual_arm_bringup/urdf/AR5_dual_W4C1C1.urdf.xacro \
  right_hand_mount_xyz:="0 0 0" \
  right_hand_mount_roll:=0 \
  right_hand_mount_pitch:=0 \
  right_hand_mount_yaw:=0 \
  > /tmp/ar5_dual_with_linkerhand.urdf

# 检查关键元素
grep -c "rh_hand_base_link" /tmp/ar5_dual_with_linkerhand.urdf  # 应为7
grep -c "right_arm_to_linkerhand_o6_right" /tmp/ar5_dual_with_linkerhand.urdf  # 应为1
grep -c "package://linkerhand_o6_r_description/meshes" /tmp/ar5_dual_with_linkerhand.urdf  # 应为24

# URDF 合法性检查
check_urdf /tmp/ar5_dual_with_linkerhand.urdf
```

- Next steps:
  1. RViz 启动验证：TF 同轴性确认
  2. 如 TF 同轴但 mesh 外观不符合预期，通过 `right_hand_mount_roll/pitch/yaw` 微调
  3. 如 TF 不同轴，排查问题
