cmake_minimum_required(VERSION 3.8)
project(dexbot_interfaces_tool)

find_package(ament_cmake REQUIRED)
find_package(rosidl_default_generators REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(std_msgs REQUIRED)
find_package(action_msgs REQUIRED) 
rosidl_generate_interfaces(${PROJECT_NAME}
  "msg/ClassificationF1Score.msg"
  "msg/EndToEndTime.msg"
  "msg/FruitLossRate.msg"
  "msg/GraspSuccessRate.msg"
  "msg/PerceptionLatency.msg"
  "msg/PerceptionOrientationError.msg"
  "msg/PerceptionPositionError.msg"
  "msg/PlacementAccuracy.msg"
  "msg/SystemStability.msg"
  "msg/TaskState.msg"
  "msg/TrajectorySmoothness.msg"
  DEPENDENCIES geometry_msgs std_msgs action_msgs
)

ament_export_dependencies(rosidl_default_runtime)
ament_export_dependencies(action_msgs)
ament_package()
