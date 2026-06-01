# StopMotion.srv — 暂停当前运动（不断电），语义对齐 xCore move_example 的 pause：
#   NRT: robot.stop() +（可选）RT: stopMove/stopLoop/stopReceiveRobotState
# 与 /robot/emergency_stop 不同：后者 enable=true 会停并下电。
