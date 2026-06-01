# 抓取执行层指标消息
# 端到端执行时间

std_msgs/Header header

# 接收抓取指令时刻 (纳秒时间戳)
int64 command_received_time_ns

# 机械臂复位/准备好下一次抓取时刻 (纳秒时间戳)
int64 ready_for_next_time_ns

# 端到端执行时间 (单位: s)
float64 execution_time_s

# 任务ID
string task_id

# 阶段耗时分解 (可选)
float64 perception_time_s
float64 planning_time_s
float64 execution_time_s_detail
float64 placement_time_s
