# GraspResult - 抓取结果消息
# 用于评估系统的观察者模式，核心节点发布此消息作为"契约"

std_msgs/Header header

# 抓取结果
bool success                        # 抓取是否成功

# 失败类型 (仅当success=false时有效)
string failure_type                 # NONE, MISSED, DROP, DAMAGE, PLACEMENT
# NONE: 成功
# MISSED: 空抓（爪子闭合时未抓到水果）
# DROP: 掉落（抓取过程中或运输过程中水果掉落）
# DAMAGE: 损伤（抓取力度过大导致水果被抓烂）
# PLACEMENT: 放置偏差（放置位姿偏差极大导致堆叠倒塌或滑出）

# 时间信息
builtin_interfaces/Time start_time  # 抓取任务开始时间
builtin_interfaces/Time end_time    # 抓取任务结束时间

# 位姿信息 (用于放置精度评估)
geometry_msgs/Pose target_pose      # 目标放置位姿
geometry_msgs/Pose actual_pose      # 实际放置位姿

# 元数据
string task_id                      # 任务ID
uint32 object_id                    # 物体ID
