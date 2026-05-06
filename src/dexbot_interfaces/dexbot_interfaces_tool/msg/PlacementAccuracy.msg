# 抓取执行层指标消息
# 放置精度

std_msgs/Header header

# 目标位置
geometry_msgs/Point target_position

# 实际位置
geometry_msgs/Point actual_position

# 位置误差 (单位: m)
float64 position_error_m

# 目标角度 (绕Z轴, 单位: rad)
float64 target_angle_rad

# 实际角度 (绕Z轴, 单位: rad)
float64 actual_angle_rad

# 角度误差 (单位: rad)
float64 angle_error_rad

# 角度误差 (单位: degree)
float64 angle_error_deg

# 是否达标 (根据阈值判定)
bool meets_threshold

# 任务ID
string task_id
