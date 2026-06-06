**sdk文件夹下的代码为纯sdk，ros文件夹下的代码为上了视觉之后使用ros进行控制的代码**
**demo开头的代码为自研的带壳机器人，xcore开头的代码为珞石的机器人**

# 若手的打开有问题需要重新设置can
  sudo ip link set can0 down
  sudo ip link set can0 type can bitrate 1000000
  sudo ip link set can0 up

# 若仅写 ``--install-base ./install`` 而不写 ``--build-base ./build``，会与仓库根
# ``colcon_defaults.yaml`` 里默认的 ``/tmp/colcon_dexbot_ros2_ws/build`` 混用，易出现
# ``File exists``、``pythonpath_develop.sh`` 路径错误等。请与下面 ``colcon build`` 一行保持一致。

# 编译
cd /home/tbl/Project/cucumber/dexbot_ros2_ws
source /opt/ros/humble/setup.bash
colcon build --symlink-install --build-base ./build --install-base ./install
source /home/tbl/Project/cucumber/dexbot_ros2_ws/install/setup.bash

# 仅重编本包时（与上相同：必须同时指定 build + install）：
# colcon build --packages-select dexbot_middle_layer --symlink-install
  
#准备运动
export RMW_IMPLEMENTATION=rmw_cyclonedds_cpp
cd /home/tbl/Project/cucumber/dexbot_ros2_ws
source install/setup.bash


#启动感知

##一键启动
ros2 launch dexbot_bringup realsense_vision_pose_stack.launch.py  \
  calibration_file:=/home/tbl/Project/cucumber/dexbot_ros2_ws/src/config1/calibration_result_right.yaml

##分步骤启动

### 启动 RealSense（对齐深度到彩色分辨率，便于 SAM mask 与深度逐像素对应）
source /opt/ros/humble/setup.bash
ros2 launch realsense2_camera rs_launch.py align_depth.enable:=true

  # 若终端有 sequence size exceeds remaining buffer 警告，可先执行（需已安装）：
  # export RMW_IMPLEMENTATION=rmw_cyclonedds_cpp

### 启动感知（install 路径须与上面 colcon 编译一致，勿混用 /tmp 与桌面工作区）
## sam3_detector_node 订阅 RealSense 彩色图（见 perception_params.yaml：当前默认只识别刀把 text_prompt，不跑桌面）。
source /opt/ros/humble/setup.bash
source /home/tbl/Project/cucumber/dexbot_ros2_ws/install/setup.bash
ros2 launch dexbot_bringup vision_stack.launch.py enable_camera_node:=false enable_viewer:=true

### 启动姿态计算（同样需要 humble + 本工作区 install；深度须与彩色/mask 对齐）
###pose_estimator：订阅 /detected_objects（SAM，pose 多为 0）→ 发布 /objects_with_pose（基座位姿）。
### 监控直连 /objects_with_pose 锁刀把时建议 include_mask_in_output:=true（perception_params 默认已开）。
source /opt/ros/humble/setup.bash
source /home/tbl/Project/cucumber/dexbot_ros2_ws/install/setup.bash
ros2 run dexbot_middle_layer pose_estimator_node --ros-args \
  -p calibration_file:=/home/tbl/Project/cucumber/dexbot_ros2_ws/src/config1/calibration_result.yaml \
  -p depth_scale:=1.0 \
  -p include_mask_in_output:=true \
  -r /camera/depth/image_raw:=/camera/camera/aligned_depth_to_color/image_raw \
  -r /camera/color/camera_info:=/camera/camera/color/camera_info

若仍无 `/objects_with_pose`：确认三终端 **ROS_DOMAIN_ID** 一致；`ros2 topic list | grep aligned` 可见 `.../aligned_depth_to_color/image_raw`。单独用 `vision_stack` 且 `enable_pose_estimator:=true` 时已内置上述 remap。**手眼标定**用 `calibration_xcore_auto_calibration.launch.py` 且 `launch_realsense:=true` 时，内置 RealSense 同样已传 **`align_depth.enable:=true`**。

### 读取坐标（SAM 原始 vs 姿态估计后）
ros2 topic echo /detected_objects --once
ros2 topic echo /objects_with_pose --once
 

#手眼标定

##自研机械臂一键标定
source /opt/ros/humble/setup.bash
source /home/tbl/Project/cucumber/dexbot_ros2_ws/install/setup.bash
ros2 launch dexbot_bringup calibration_lbot_one.launch.py \
robot_ip:=192.168.10.21 \
arm_type:=right

##珞石机械臂一键标定
export WS=/home/tbl/Project/cucumber/dexbot_ros2_ws

# 本 Desktop 工作区默认无 scripts/ros_env.sh；若有自建脚本再取消注释下一行
# source "$WS/scripts/ros_env.sh"
source /opt/ros/humble/setup.bash
source "$WS/install/setup.bash"

# launch_realsense:=true 时，bringup 内嵌 rs_launch 已传 align_depth.enable:=true。
# 若改为 launch_realsense:=false 并自启相机，请先：ros2 launch realsense2_camera rs_launch.py align_depth.enable:=true
ros2 launch dexbot_bringup calibration_xcore_auto_calibration.launch.py \
  robot_ip:=192.168.2.160 \
  arm_type:=left \
  enable_camera:=false \
  launch_realsense:=true \
  enable_viewer:=true \
  auto_start:=true \
  manual_enable_drag:=false \
  manual_enter_to_sample:=false \
  replay_poses_file:="$WS/src/dexbot_bringup/launch/xcore_calibration_samples.json" \
  replay_strict:=false \
  auto_workspace_relative:=true \
  auto_workspace_half_extent_m:=0.75 \
  min_samples:=6 \
  max_samples:=12 \
  max_joint_step_deg:=90.0 \
  auto_vel_scale:=0.35 \
  state_sync_wait_sec:=5.0 \
  auto_post_move_settle_sec:=3.0 \
  camera_image_topic:=/camera/camera/color/image_raw \
  camera_info_topic:=/camera/camera/color/camera_info \
  robot_cartesian_pose_topic:=/robot/cartesian_pose \
  robot_joint_states_topic:=/joint_states \
  xcore_sdk_root:="$WS/src/dexbot_bottom_layer/dexbot_bottom_layer/xcoresdk_python-v0.5.1.ar_12" \
  output_file:="$WS/src/config1/calibration_result.yaml"


# 启动控制（精简：刀把 → 接近 → O6 抓握 → TCP ±Y）

先启动相机、SAM、``pose_estimator``，再启动**跟随**与**监控**。无需 ``cut_tofu_object_recognition_node``。

监控默认 ``perception_subscribe_enable:=true``，从 ``/objects_with_pose`` 锁刀把后自动跑 5 步接近、
O6、沿 TCP +Y（左臂）或 −Y（右臂）回撤。``handle_sequence_single_shot_enable:=true`` 时整段只跑一次；
再跑前向 ``/task/reset_mission_latch`` 发 ``Bool(data:=true)``。

**批量接近（默认开）**：监控将 5 个航点打成 JSON 一次发 ``/follow/execute_sequence``，跟随内连续执行，
段间仅 ``follow_batch_inter_sleep_sec``（默认 0.05 s），省去逐步 ``segment_done`` 与 ``post_reach_sleep``（约 7 s）。
关闭：监控 ``follow_batch_sequence_enable:=false``（退回逐步 ``/follow/target_pose``）。
段间停顿仍可调：监控 ``follow_batch_inter_sleep_sec``、跟随 ``sequence_inter_waypoint_sleep_sec``。

跟随 SDK 等待（默认 **60 s / 25 s**，可改）：``sdk_motion_wait_timeout_sec``、
``sdk_joint_converge_timeout_sec``。右臂 −Y 步 MoveJ+IK 常需 **8–10 s/段**，勿设成 5 s（会报
``等待 MoveJ 完成超时`` / ``关节反馈与目标偏差仍大``）。想略收紧可试 ``15`` + ``12``，仍不够再加大。

  # 链式执行节点（须先于监控启动，以便 /follow/current_tcp_pose 有数据）
ros2 run dexbot_middle_layer xcore_follow_tcp_chain_node_movej --ros-args \
  -p robot_ip:=192.168.2.160 \
  -p arm_type:=left \
  -p robot_type:=xcore \
  -p xcore_sdk_root:=/home/tbl/Project/cucumber/dexbot_ros2_ws/src/dexbot_bottom_layer/dexbot_bottom_layer/xcoresdk_python-v0.5.1.ar_12 \
  -p hand_o6_enable:=true \
  -p hand_can_interface:=can0 \
  -p hand_o6_side:=left \
  -p cartesian_interp_enabled:=false

ros2 run dexbot_middle_layer xcore_follow_tcp_chain_node_movej --ros-args \
  -p robot_ip:=192.168.2.161 \
  -p arm_type:=right \
  -p robot_type:=xcore \
  -p xcore_sdk_root:=/home/tbl/Project/cucumber/dexbot_ros2_ws/src/dexbot_bottom_layer/dexbot_bottom_layer/xcoresdk_python-v0.5.1.ar_12 \
  -p hand_o6_enable:=true \
  -p hand_can_interface:=can0 \
  -p hand_o6_side:=right \
  -p cartesian_interp_enabled:=false \
  -p align_orientation:=false 


  #  -p cartesian_primary_mode:=movej_then_ik \  先movej再ik求解
  # 勿将 sdk_motion_wait_timeout_sec / sdk_joint_converge_timeout_sec 设为 5（−Y 步易超时失败）

  # 监控（默认已开感知订阅 + O6 + 关阶段二/三；深度/内参 remap 与 pose_estimator 一致）
ros2 run dexbot_middle_layer xcore_monitor_handle_sequence_node --ros-args \
  -p arm_type:=left \
  -p calibration_file:=/home/tbl/Project/cucumber/dexbot_ros2_ws/src/config1/calibration_result.yaml \
  -p hand_o6_close_degrees_csv:="0,70,0,0,0,0" \
  -p post_grasp_tcp_plus_y_m:=0.25 \
  -p target_z_compensation_m:=0.03 \
  -p target_y_compensation_m:=0.01 \
  -p target_x_compensation_m:=-0.01 \
  -r /camera/depth/image_raw:=/camera/camera/aligned_depth_to_color/image_raw \
  -r /camera/color/camera_info:=/camera/camera/color/camera_info

ros2 run dexbot_middle_layer xcore_monitor_handle_sequence_node --ros-args \
  -p arm_type:=right \
  -p calibration_file:=/home/tbl/Project/cucumber/dexbot_ros2_ws/src/config1/calibration_result_right.yaml \
  -p hand_o6_close_degrees_csv:="0,70,0,0,0,0" \
  -p post_grasp_tcp_plus_y_m:=0.35 \
  -p target_z_compensation_m:=0.01 \
  -p target_y_compensation_m:=-0.02 \
  -p target_x_compensation_m:=-0.03 \
  -r /camera/depth/image_raw:=/camera/camera/aligned_depth_to_color/image_raw \
  -r /camera/color/camera_info:=/camera/camera/color/camera_info


  # 可选：经识别节点中转阶段一（设 perception_subscribe_enable:=false 并启动识别节点）
  # ros2 run dexbot_middle_layer cut_tofu_object_recognition_node --ros-args \
  #   -p task_run_scope:=phase1 -p auto_start:=true
  # 完整豆腐任务（阶段二刀盒/豆腐、阶段三切割）：recognition_phase2_enable:=true、phase3_enable:=true，
  # perception_subscribe_enable:=false，并启动 cut_tofu_object_recognition_node（见该节点文档）。

  # 开摄像头画面
ros2 run rqt_image_view rqt_image_view