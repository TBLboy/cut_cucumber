cmake_minimum_required(VERSION 3.8)
project(dexbot_interfaces_low)

find_package(ament_cmake REQUIRED)
find_package(rosidl_default_generators REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(std_msgs REQUIRED)
find_package(action_msgs REQUIRED) 
rosidl_generate_interfaces(${PROJECT_NAME}
  "msg/TrajectoryCommand.msg"
  "msg/RtCartesianStreamStatus.msg"
  "srv/ComputeIK.srv"
  "srv/GetRobotState.srv"
  "srv/GripperAction.srv"
  "srv/MoveCartesian.srv"
  "srv/MoveJoints.srv"
  "srv/MoveJointSequence.srv"
  "srv/EnableArm.srv"
    "srv/EmergencyStop.srv"
    "srv/StopMotion.srv"
    "srv/ClearErrors.srv"
  "srv/SetCollisionDetection.srv"
  "srv/StartCartesianJog.srv"
  "srv/StopCartesianJog.srv"
  "srv/StartRtFollow.srv"
  "srv/StopRtFollow.srv"
  "srv/StartRtCartesianStream.srv"
  "srv/StopRtCartesianStream.srv"
  "srv/MoveRtCartesianSegment.srv"
  "srv/MoveRtCartesianPath.srv"
  "srv/OptimizeJointComfort.srv"
  "srv/ValidateTrajectory.srv"
  "srv/HandExecuteAction.srv"
  "srv/HandGetSnapshot.srv"
  "srv/HandListActions.srv"
  "srv/HandSetEffort.srv"
  "srv/HandSetPosition.srv"
  "srv/HandSetVelocity.srv"
  DEPENDENCIES geometry_msgs std_msgs action_msgs
)

ament_export_dependencies(rosidl_default_runtime)
ament_export_dependencies(action_msgs)
ament_package()
