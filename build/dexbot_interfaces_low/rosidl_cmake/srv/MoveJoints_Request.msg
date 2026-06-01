# MoveJoints.srv - Move robot to joint configuration
float64[] target_joints  # 7 joint angles in radians
float32 speed  # Speed factor (0.0-1.0), 0 uses default
string label  # Optional label for logging
