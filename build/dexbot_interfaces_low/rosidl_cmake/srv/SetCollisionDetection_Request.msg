# SetCollisionDetection.srv - Enable/disable collision detection
bool enable
float32 fallback  # seconds or vendor-specific; 0 uses node default
float32[] sensitivity  # optional (vendor-defined), empty uses SDK defaults
string behaviour  # optional (e.g. "stop0"/"stop1"); empty uses SDK default
