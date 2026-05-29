# 若手的打开有问题需要重新设置can
  sudo ip link set can0 down
  sudo ip link set can0 type can bitrate 1000000
  sudo ip link set can0 up

  sudo ip link set can1 down
  sudo ip link set can1 type can bitrate 1000000
  sudo ip link set can1 up

#准备运动
cd ~/projects/dexbot_ros2_ws_525/dexbot_ros2_ws
export ROS_DOMAIN_ID=0
export RMW_IMPLEMENTATION=rmw_cyclonedds_cpp
source /opt/ros/humble/setup.bash
source install/setup.bash

#双臂控制节点
cd ~/projects/dexbot_ros2_ws_525/dexbot_ros2_ws
source /opt/ros/humble/setup.bash
source install/setup.bash

source config/robot_defaults.env
export LOCAL_IP=$(ip route get 192.168.2.160 | awk '/src/{for(i=1;i<=NF;i++) if($i=="src") print $(i+1)}')
echo "LOCAL_IP=$LOCAL_IP"

ros2 launch dexbot_bringup dual_xcore_controllers.launch.py \
  arm_l_robot_ip:=192.168.2.160 \
  arm_r_robot_ip:=192.168.2.161 \
  xcore_local_ip:=$LOCAL_IP

#感知
ros2 launch cuttofu_vision vision_bringup.launch.py

#启动指令
##启动hold
ros2 launch cuttofo_skill_cucumber_hold cucumber_hold_server.launch.py

##启动抓刀
ros2 launch cuttofo_skill_handle_approach handle_approach_server.launch.py \
  perception_subscribe_enable:=true

##启动prepare
ros2 launch cuttofo_skill_tofu_prepare tofu_prepare_server.launch.py

#启动阻抗切割
ros2 launch cuttofo_skill_tofu_cut_round tofu_cut_round_server.launch.py

#启动位置切割
ros2 launch cuttofo_skill_tofu_vertical_cut tofu_vertical_cut_server.launch.py

### 完整流程
ros2 launch cuttofo_orchestrator tofu_workflow_execute.launch.py

#触发指令
##触发hold
ros2 action send_goal /cucumber_hold/execute \
  cuttofo_skill_interfaces/action/ExecuteCucumberHold \
  "{profile: 'default', use_vision: true, timeout_s: 15.0}" --feedback

##触发抓刀
ros2 action send_goal /handle_approach/execute \
  cuttofo_skill_interfaces/action/ExecuteHandleApproach \
  "{profile: 'default', use_perception: true, lock_timeout_s: 30.0}" --feedback

##触发prepare
ros2 action send_goal /tofu_prepare/execute \
  cuttofo_skill_interfaces/action/ExecuteTofuPrepare \
  "{profile: 'cucumber', use_vision: true, timeout_s: 15.0}" --feedback

##触发阻抗切割
ros2 action send_goal /tofu_cut_round/execute \
  cuttofo_skill_interfaces/action/ExecuteTofuCutRound \
  "{profile: 'cucumber'}" --feedback

##触发位置切割
ros2 action send_goal /tofu_vertical_cut/execute \
  cuttofo_skill_interfaces/action/ExecuteTofuVerticalCut \
  "{profile: 'default'}" --feedback


#编译
cd ~/projects/dexbot_ros2_ws_525/dexbot_ros2_ws
bash src/dexbot_middle_layer/CutTofo/scripts/build_skills.sh --packages-select cuttofo_skill_common cuttofo_skill_cucumber_hold

##若改了orchestrator的luanch或者config，用以下命令重装
colcon build --paths src/dexbot_middle_layer/CutTofo/cuttofo_orchestrator --symlink-install