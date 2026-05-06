# TaskState - 任务状态消息
# 用于评估系统的观察者模式，跟踪pick-place任务的状态转换

std_msgs/Header header

# 任务状态
string state                        # IDLE, DETECTING, PLANNING_GRASP, GRASPING, LIFTING, PLANNING_PLACE, PLACING, COMPLETED, FAILED
string previous_state               # 前一个状态

# 状态转换时间
builtin_interfaces/Time state_entry_time    # 进入当前状态的时间
float64 state_duration              # 当前状态持续时间 (秒)

# 各阶段耗时统计 (秒)
float64 detection_duration          # 检测阶段耗时
float64 grasp_planning_duration     # 抓取规划耗时
float64 grasp_execution_duration    # 抓取执行耗时
float64 place_planning_duration     # 放置规划耗时
float64 place_execution_duration    # 放置执行耗时

# 元数据
string task_id                      # 任务ID
uint32 object_id                    # 物体ID
