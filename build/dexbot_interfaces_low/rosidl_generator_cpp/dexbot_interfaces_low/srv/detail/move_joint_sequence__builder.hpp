// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_low:srv/MoveJointSequence.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_JOINT_SEQUENCE__BUILDER_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_JOINT_SEQUENCE__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_low/srv/detail/move_joint_sequence__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_low
{

namespace srv
{

namespace builder
{

class Init_MoveJointSequence_Request_label
{
public:
  explicit Init_MoveJointSequence_Request_label(::dexbot_interfaces_low::srv::MoveJointSequence_Request & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_low::srv::MoveJointSequence_Request label(::dexbot_interfaces_low::srv::MoveJointSequence_Request::_label_type arg)
  {
    msg_.label = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::MoveJointSequence_Request msg_;
};

class Init_MoveJointSequence_Request_zone_mm
{
public:
  explicit Init_MoveJointSequence_Request_zone_mm(::dexbot_interfaces_low::srv::MoveJointSequence_Request & msg)
  : msg_(msg)
  {}
  Init_MoveJointSequence_Request_label zone_mm(::dexbot_interfaces_low::srv::MoveJointSequence_Request::_zone_mm_type arg)
  {
    msg_.zone_mm = std::move(arg);
    return Init_MoveJointSequence_Request_label(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::MoveJointSequence_Request msg_;
};

class Init_MoveJointSequence_Request_speed
{
public:
  explicit Init_MoveJointSequence_Request_speed(::dexbot_interfaces_low::srv::MoveJointSequence_Request & msg)
  : msg_(msg)
  {}
  Init_MoveJointSequence_Request_zone_mm speed(::dexbot_interfaces_low::srv::MoveJointSequence_Request::_speed_type arg)
  {
    msg_.speed = std::move(arg);
    return Init_MoveJointSequence_Request_zone_mm(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::MoveJointSequence_Request msg_;
};

class Init_MoveJointSequence_Request_target_joints_flat
{
public:
  Init_MoveJointSequence_Request_target_joints_flat()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MoveJointSequence_Request_speed target_joints_flat(::dexbot_interfaces_low::srv::MoveJointSequence_Request::_target_joints_flat_type arg)
  {
    msg_.target_joints_flat = std::move(arg);
    return Init_MoveJointSequence_Request_speed(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::MoveJointSequence_Request msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_low::srv::MoveJointSequence_Request>()
{
  return dexbot_interfaces_low::srv::builder::Init_MoveJointSequence_Request_target_joints_flat();
}

}  // namespace dexbot_interfaces_low


namespace dexbot_interfaces_low
{

namespace srv
{

namespace builder
{

class Init_MoveJointSequence_Response_message
{
public:
  explicit Init_MoveJointSequence_Response_message(::dexbot_interfaces_low::srv::MoveJointSequence_Response & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_low::srv::MoveJointSequence_Response message(::dexbot_interfaces_low::srv::MoveJointSequence_Response::_message_type arg)
  {
    msg_.message = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::MoveJointSequence_Response msg_;
};

class Init_MoveJointSequence_Response_success
{
public:
  Init_MoveJointSequence_Response_success()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MoveJointSequence_Response_message success(::dexbot_interfaces_low::srv::MoveJointSequence_Response::_success_type arg)
  {
    msg_.success = std::move(arg);
    return Init_MoveJointSequence_Response_message(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::MoveJointSequence_Response msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_low::srv::MoveJointSequence_Response>()
{
  return dexbot_interfaces_low::srv::builder::Init_MoveJointSequence_Response_success();
}

}  // namespace dexbot_interfaces_low

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_JOINT_SEQUENCE__BUILDER_HPP_
