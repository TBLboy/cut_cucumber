cmake_minimum_required(VERSION 3.8)
project(dexbot_interfaces_mid)

find_package(ament_cmake REQUIRED)
find_package(rosidl_default_generators REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(sensor_msgs REQUIRED)
find_package(std_msgs REQUIRED)
find_package(action_msgs REQUIRED)
find_package(builtin_interfaces REQUIRED)
rosidl_generate_interfaces(${PROJECT_NAME}
  "action/PickPlace.action"
  "msg/EpisodeMetrics.msg"
  "msg/GraspCandidate.msg"
  "msg/GraspResult.msg"
  "msg/ObjectState.msg"
  "msg/ObjectStateArray.msg"
  "msg/ObstacleBox.msg"
  "msg/TableWorkspace.msg"
  DEPENDENCIES geometry_msgs std_msgs action_msgs sensor_msgs builtin_interfaces
)

ament_export_dependencies(rosidl_default_runtime)
ament_export_dependencies(action_msgs)
ament_export_dependencies(builtin_interfaces)
ament_package()
