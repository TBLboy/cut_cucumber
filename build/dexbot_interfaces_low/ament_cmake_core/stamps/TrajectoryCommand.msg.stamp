# TrajectoryCommand - 轨迹指令 (控制平面 → 数据平面)

std_msgs/Header header

# 轨迹点序列
float64[] timestamps                # 时间戳序列 (s)
float64[] positions                 # 关节位置序列 (rad) [t0_j0, t0_j1, ..., t1_j0, ...]
float64[] velocities                # 关节速度序列 (rad/s)
float64[] accelerations             # 关节加速度序列 (rad/s²)

# 执行参数
float32 speed_scaling               # 速度缩放 (0.0-1.0)
bool force_control_enabled          # 是否启用力控
float32 force_threshold             # 力控阈值 (N)

# 元数据
string trajectory_id                # 轨迹ID
uint32 num_joints                   # 关节数量
uint32 num_points                   # 轨迹点数量
