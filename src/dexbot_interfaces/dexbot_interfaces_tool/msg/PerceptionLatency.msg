# 感知层指标消息
# 感知耗时

std_msgs/Header header

# 图像捕获时刻 (纳秒时间戳)
int64 image_capture_time_ns

# 感知输出时刻 (纳秒时间戳)
int64 perception_output_time_ns

# 感知耗时 (单位: ms)
float64 latency_ms

# 处理的物体数量
int32 num_objects

# 帧ID
string frame_id
