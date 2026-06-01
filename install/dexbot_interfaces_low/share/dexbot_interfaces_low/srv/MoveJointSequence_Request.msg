# MoveJointSequence.srv - Move robot through a queued joint-space sequence
float64[] target_joints_flat  # Concatenated joint targets, 7 values per point, radians
float32 speed  # Speed factor (0.0-1.0), 0 uses default
int32 zone_mm  # Default zone / blend radius in mm for queued motion
string label  # Optional label for logging
