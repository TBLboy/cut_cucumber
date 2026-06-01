# 单段 RT 笛卡尔运动（1:1 复刻 slice_cycle 的 cut 段：预规划 + 1kHz 线性插值）
# - target_pose 使用 flangeInBase 坐标语义（与 GUI/JointBank/RtCartesianStream 一致）
# - duration_s = 0 时由后端按距离自动算（max(min_duration, dist*8 + dRot*2) * 速度倍率）
# - max_linear_velocity / max_angular_velocity 用于在 duration_s 自动计算时限速
# - use_impedance 走 cartesianImpedance 模式（默认 cartesianPosition）

geometry_msgs/Pose target_pose
float64 duration_s
float64 speed_scale
float64 max_linear_velocity
float64 max_angular_velocity
bool use_impedance
float64[] stiffness
