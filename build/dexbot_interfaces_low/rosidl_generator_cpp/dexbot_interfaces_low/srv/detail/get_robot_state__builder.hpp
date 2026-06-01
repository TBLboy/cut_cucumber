// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_low:srv/GetRobotState.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__GET_ROBOT_STATE__BUILDER_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__GET_ROBOT_STATE__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_low/srv/detail/get_robot_state__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_low
{

namespace srv
{


}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_low::srv::GetRobotState_Request>()
{
  return ::dexbot_interfaces_low::srv::GetRobotState_Request(rosidl_runtime_cpp::MessageInitialization::ZERO);
}

}  // namespace dexbot_interfaces_low


namespace dexbot_interfaces_low
{

namespace srv
{

namespace builder
{

class Init_GetRobotState_Response_cartesian_pose
{
public:
  explicit Init_GetRobotState_Response_cartesian_pose(::dexbot_interfaces_low::srv::GetRobotState_Response & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_low::srv::GetRobotState_Response cartesian_pose(::dexbot_interfaces_low::srv::GetRobotState_Response::_cartesian_pose_type arg)
  {
    msg_.cartesian_pose = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::GetRobotState_Response msg_;
};

class Init_GetRobotState_Response_joint_positions
{
public:
  explicit Init_GetRobotState_Response_joint_positions(::dexbot_interfaces_low::srv::GetRobotState_Response & msg)
  : msg_(msg)
  {}
  Init_GetRobotState_Response_cartesian_pose joint_positions(::dexbot_interfaces_low::srv::GetRobotState_Response::_joint_positions_type arg)
  {
    msg_.joint_positions = std::move(arg);
    return Init_GetRobotState_Response_cartesian_pose(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::GetRobotState_Response msg_;
};

class Init_GetRobotState_Response_message
{
public:
  explicit Init_GetRobotState_Response_message(::dexbot_interfaces_low::srv::GetRobotState_Response & msg)
  : msg_(msg)
  {}
  Init_GetRobotState_Response_joint_positions message(::dexbot_interfaces_low::srv::GetRobotState_Response::_message_type arg)
  {
    msg_.message = std::move(arg);
    return Init_GetRobotState_Response_joint_positions(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::GetRobotState_Response msg_;
};

class Init_GetRobotState_Response_success
{
public:
  Init_GetRobotState_Response_success()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_GetRobotState_Response_message success(::dexbot_interfaces_low::srv::GetRobotState_Response::_success_type arg)
  {
    msg_.success = std::move(arg);
    return Init_GetRobotState_Response_message(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::GetRobotState_Response msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_low::srv::GetRobotState_Response>()
{
  return dexbot_interfaces_low::srv::builder::Init_GetRobotState_Response_success();
}

}  // namespace dexbot_interfaces_low

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__GET_ROBOT_STATE__BUILDER_HPP_
