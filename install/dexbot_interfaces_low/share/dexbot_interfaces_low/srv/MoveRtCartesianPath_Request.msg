# 多路点连续 RT 笛卡尔轨迹（单条 RT 会话，按折线总长匀速，中间路点不停）
# - waypoints[0..n-1] 为依次要经过的 flangeInBase 位姿（至少 1 个）
# - 实际轨迹：当前 robot.posture() -> waypoints[0] -> ... -> waypoints[last]，折线插值
# - duration_s = 0 时由总长 + speed_scale + max_* 自动算
# - duration_s = 0 时沿路径弧长使用梯形速度曲线：一次加速 → 匀速 → 一次减速（中间路点不单独加减速）
# - max_acceleration <= 0 时用内置默认（约 0.35 m/s²）
# - 与 MoveRtCartesianSegment 共用同一套 RT 进入/退出逻辑

geometry_msgs/Pose[] waypoints
float64 duration_s
float64 speed_scale
float64 max_linear_velocity
float64 max_acceleration
float64 max_angular_velocity
bool use_impedance
float64[] stiffness
