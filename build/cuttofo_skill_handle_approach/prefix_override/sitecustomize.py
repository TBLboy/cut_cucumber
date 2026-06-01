import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/a/projects/dexbot_ros2_ws_525/install/cuttofo_skill_handle_approach'
