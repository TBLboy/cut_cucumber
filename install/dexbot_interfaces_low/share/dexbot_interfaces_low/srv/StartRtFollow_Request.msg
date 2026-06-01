# StartRtFollow.srv - Start RT follow session (node will execute sequence)
string seq          # e.g. "1-3,8"
float32 hz
float32 segment_s
float32 state_ms
float32 speed       # 0.0-1.0, 0 uses default
