# ComputeIK.srv - 逆运动学求解服务

# Request
std_msgs/Header header
geometry_msgs/Pose target_pose      # 目标位姿
float64[] seed_state                # 种子关节角 (可选)
float32 position_tolerance          # 位置容差 (m)
float32 orientation_tolerance       # 姿态容差 (rad)

