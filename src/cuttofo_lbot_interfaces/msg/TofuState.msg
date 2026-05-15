std_msgs/Header header

geometry_msgs/Pose pose
float32[3] extents
float32 confidence

geometry_msgs/Point[] top_corners
geometry_msgs/Vector3 edge_dir
geometry_msgs/Point tcp_target
float32 top_y

uint8 HEALTH_TRACKING=0
uint8 HEALTH_STALE=1
uint8 HEALTH_LOST=2

uint8 health_state
float32 last_update_age
uint32 stable_frames
string source_status
string lost_reason

bool is_valid
uint32 object_id
