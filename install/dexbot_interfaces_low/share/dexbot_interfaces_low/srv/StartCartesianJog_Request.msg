# StartCartesianJog.srv - Start continuous cartesian jogging
string axis        # "x"|"y"|"z"
int32 direction    # +1 / -1
float32 step_mm    # step in millimeters per tick
float32 rate_hz    # ticks per second
float32 speed      # 0.0-1.0, 0 uses default
bool use_orientation  # keep current orientation if true
float64 z_floor    # Z floor limit (m), 0 means disabled
