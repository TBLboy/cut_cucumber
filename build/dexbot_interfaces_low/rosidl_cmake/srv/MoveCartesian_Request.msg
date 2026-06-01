# MoveCartesian.srv - Move robot to cartesian pose
geometry_msgs/Pose target_pose
bool use_orientation  # If false, only position is constrained (orientation free)
float32 speed  # Speed factor (0.0-1.0), 0 uses default
string label  # Optional label for logging
float64 z_floor  # Z floor limit (m), 0 means disabled
bool skip_validation  # Skip trajectory validation (for pre-motion moves)
