# EpisodeMetrics - 单次抓取-放置的评估指标

std_msgs/Header header

# 成功标志 (MUST)
bool pick_success                   # 抓取成功
bool place_success                  # 放置成功
uint16 failure_code                 # 失败码 (0=OK, 详见文档)

# 性能指标 (MUST)
float32 execution_time_ms           # 执行耗时 (ms)
float32 peak_force                  # 峰值接触力 (N)
float32 peak_jerk                   # 峰值加加速度 (m/s³)

# 精度指标 (OPTIONAL)
float32 placement_error_m           # 放置位置误差 (m)
float32 placement_error_rad         # 放置角度误差 (rad)

# 实验元数据
string experiment_id                # 实验ID
string template_id                  # 使用的模板ID
string fruit_class                  # 水果类别
