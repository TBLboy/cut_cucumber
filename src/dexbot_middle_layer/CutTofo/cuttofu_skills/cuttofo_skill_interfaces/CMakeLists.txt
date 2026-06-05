cmake_minimum_required(VERSION 3.14)
project(cuttofo_skill_interfaces)

find_package(ament_cmake REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(rosidl_default_generators REQUIRED)

rosidl_generate_interfaces(${PROJECT_NAME}
  "action/ExecuteTofuPrepare.action"
  "action/ExecuteTofuCutRound.action"
  "action/ExecuteTofuVerticalCut.action"
  "action/ExecuteHandleApproach.action"
  "action/ExecuteCucumberHold.action"
  "action/ExecutePickPlace.action"
  "action/ExecuteSaucePour.action"
  "srv/ResumeTofuCutRound.srv"
  DEPENDENCIES geometry_msgs
)

ament_package()
