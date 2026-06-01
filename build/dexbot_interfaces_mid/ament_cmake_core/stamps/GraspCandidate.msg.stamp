# GraspCandidate - 抓取候选方案

std_msgs/Header header

# 抓取位姿 (MUST)
geometry_msgs/Pose grasp_pose       # 抓取位姿
geometry_msgs/Vector3 approach_vector  # 接近方向 (法向量)
geometry_msgs/Vector3 retreat_vector   # 撤离方向

# 力控参数 (OPTIONAL)
float32 force_threshold             # 力控阈值 (N)
float32 gripper_width               # 夹爪张开宽度 (m)
float32 stiffness                   # 刚度系数
float32 damping                     # 阻尼系数

# 接触预测 (OPTIONAL)
geometry_msgs/Point[] contact_points  # 接触点预测

# 元数据
string template_id                  # 使用的模板ID
float32 quality_score               # 抓取质量评分 (0.0-1.0)
