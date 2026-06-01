# 抓取执行层指标消息
# 水果损失率

std_msgs/Header header

# 总处理水果数量
int32 total_fruits

# 损坏水果数量
int32 damaged_fruits

# 损坏类型统计
int32 crushed_fruits    # 抓烂
int32 dropped_fruits    # 摔坏

# 水果损失率
float64 loss_rate

# 评估时间段
builtin_interfaces/Time start_time
builtin_interfaces/Time end_time
