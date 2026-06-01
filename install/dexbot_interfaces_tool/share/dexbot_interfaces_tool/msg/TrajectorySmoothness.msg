# 抓取执行层指标消息
# 机械臂轨迹平滑度

std_msgs/Header header

# 加加速度 RMS 值 (单位: m/s^3)
float64 jerk_rms

# 轨迹采样点数量
int32 num_samples

# 采样时间间隔 (单位: s)
float64 sampling_interval_s

# 轨迹ID
string trajectory_id

# 最大加加速度 (单位: m/s^3)
float64 max_jerk

# 平均加加速度 (单位: m/s^3)
float64 mean_jerk
