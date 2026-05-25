# 终端 G：抓刀（一行启动全部抓刀资源）
cd ~/Project/dexbot_ros2_ws
source install/setup.bash
ros2 launch cuttofo_xcore cuttofu_phase1_grab.launch.py

# 终端 M：监听 → 自动启控制节点 + Phase2
cd ~/Project/dexbot_ros2_ws
source install/setup.bash
ros2 launch cuttofo_xcore cuttofu_phase1_monitor.launch.py




# 机械臂控制节点
cd ~/Project/dexbot_ros2_ws
source /home/tbl/Project/dexbot_ros2_ws/install/setup.bash
ros2 launch dexbot_bringup dual_xcore_controllers.launch.py \
  arm_r_robot_ip:=192.168.2.161 \
  arm_l_robot_ip:=192.168.2.160 \
  enable_internal_hand:=false


# GUI
cd ~/Project/dexbot_ros2_ws/src/gui
python3 main.py

ros2 launch realsense2_camera rs_launch.py   # 启动相机节点
sudo ip link set can0 down && sudo ip link set can0 type can bitrate 1000000 restart-ms 100 && sudo ip link set can0 up # 灵巧手

# 启动相机界面
xhost +local:tbl
export DISPLAY=:1
ros2 run dexbot_toolbox camera_viewer_node --ros-args \
  -p image_topic:=/camera/camera/color/image_raw \
  -p calibration_file:=/home/tbl/Project/dexbot_ros2_ws/src/config/calibration_result.yaml