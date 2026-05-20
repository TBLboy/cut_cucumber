# 终端 G：抓刀（一行启动全部抓刀资源）
cd ~/Project/dexbot_ros2_ws
source install/setup.bash
ros2 launch cuttofo_xcore cuttofu_phase1_grab.launch.py

# 终端 M：监听 → 自动启控制节点 + Phase2
cd ~/Project/dexbot_ros2_ws
source install/setup.bash
ros2 launch cuttofo_xcore cuttofu_phase1_monitor.launch.py


