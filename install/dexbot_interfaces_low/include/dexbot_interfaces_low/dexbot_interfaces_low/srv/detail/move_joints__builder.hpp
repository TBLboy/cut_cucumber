// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_low:srv/MoveJoints.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_JOINTS__BUILDER_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_JOINTS__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_low/srv/detail/move_joints__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_low
{

namespace srv
{

namespace builder
{

class Init_MoveJoints_Request_label
{
public:
  explicit Init_MoveJoints_Request_label(::dexbot_interfaces_low::srv::MoveJoints_Request & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_low::srv::MoveJoints_Request label(::dexbot_interfaces_low::srv::MoveJoints_Request::_label_type arg)
  {
    msg_.label = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::MoveJoints_Request msg_;
};

class Init_MoveJoints_Request_speed
{
public:
  explicit Init_MoveJoints_Request_speed(::dexbot_interfaces_low::srv::MoveJoints_Request & msg)
  : msg_(msg)
  {}
  Init_MoveJoints_Request_label speed(::dexbot_interfaces_low::srv::MoveJoints_Request::_speed_type arg)
  {
    msg_.speed = std::move(arg);
    return Init_MoveJoints_Request_label(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::MoveJoints_Request msg_;
};

class Init_MoveJoints_Request_target_joints
{
public:
  Init_MoveJoints_Request_target_joints()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MoveJoints_Request_speed target_joints(::dexbot_interfaces_low::srv::MoveJoints_Request::_target_joints_type arg)
  {
    msg_.target_joints = std::move(arg);
    return Init_MoveJoints_Request_speed(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::MoveJoints_Request msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_low::srv::MoveJoints_Request>()
{
  return dexbot_interfaces_low::srv::builder::Init_MoveJoints_Request_target_joints();
}

}  // namespace dexbot_interfaces_low


namespace dexbot_interfaces_low
{

namespace srv
{

namespace builder
{

class Init_MoveJoints_Response_message
{
public:
  explicit Init_MoveJoints_Response_message(::dexbot_interfaces_low::srv::MoveJoints_Response & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_low::srv::MoveJoints_Response message(::dexbot_interfaces_low::srv::MoveJoints_Response::_message_type arg)
  {
    msg_.message = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::MoveJoints_Response msg_;
};

class Init_MoveJoints_Response_success
{
public:
  Init_MoveJoints_Response_success()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MoveJoints_Response_message success(::dexbot_interfaces_low::srv::MoveJoints_Response::_success_type arg)
  {
    msg_.success = std::move(arg);
    return Init_MoveJoints_Response_message(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::MoveJoints_Response msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_low::srv::MoveJoints_Response>()
{
  return dexbot_interfaces_low::srv::builder::Init_MoveJoints_Response_success();
}

}  // namespace dexbot_interfaces_low

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_JOINTS__BUILDER_HPP_
