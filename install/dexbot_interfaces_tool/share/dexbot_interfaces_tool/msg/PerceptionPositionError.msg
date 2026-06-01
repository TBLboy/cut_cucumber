# 感知层指标消息
# 物体中心位置误差

std_msgs/Header header

# 算法输出的物体中心坐标 (相机坐标系)
geometry_msgs/Point predicted_position

# 真实物体中心坐标 (相机坐标系)
geometry_msgs/Point ground_truth_position

# 位置误差 (欧氏距离, 单位: m)
float64 position_error

# 物体ID (用于追踪)
string object_id
