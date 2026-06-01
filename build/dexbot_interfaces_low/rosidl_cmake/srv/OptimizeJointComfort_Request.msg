# OptimizeJointComfort.srv - Optimize joint comfort while keeping pose
float32[] margins_deg          # len=7
int32 max_iterations
float32 learning_rate
float32 weight_limit
float32 weight_mid
float32 weight_smooth
float32 pose_tolerance_m
float32 pose_tolerance_rad
float32 speed                 # 0.0-1.0, 0 uses default
float32 zone_mm               # 0 means default
bool move                     # apply motion if true
