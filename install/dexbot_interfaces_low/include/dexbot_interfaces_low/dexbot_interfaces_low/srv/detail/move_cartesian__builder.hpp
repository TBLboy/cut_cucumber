// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_low:srv/MoveCartesian.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_CARTESIAN__BUILDER_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_CARTESIAN__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_low/srv/detail/move_cartesian__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_low
{

namespace srv
{

namespace builder
{

class Init_MoveCartesian_Request_skip_validation
{
public:
  explicit Init_MoveCartesian_Request_skip_validation(::dexbot_interfaces_low::srv::MoveCartesian_Request & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_low::srv::MoveCartesian_Request skip_validation(::dexbot_interfaces_low::srv::MoveCartesian_Request::_skip_validation_type arg)
  {
    msg_.skip_validation = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::MoveCartesian_Request msg_;
};

class Init_MoveCartesian_Request_z_floor
{
public:
  explicit Init_MoveCartesian_Request_z_floor(::dexbot_interfaces_low::srv::MoveCartesian_Request & msg)
  : msg_(msg)
  {}
  Init_MoveCartesian_Request_skip_validation z_floor(::dexbot_interfaces_low::srv::MoveCartesian_Request::_z_floor_type arg)
  {
    msg_.z_floor = std::move(arg);
    return Init_MoveCartesian_Request_skip_validation(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::MoveCartesian_Request msg_;
};

class Init_MoveCartesian_Request_label
{
public:
  explicit Init_MoveCartesian_Request_label(::dexbot_interfaces_low::srv::MoveCartesian_Request & msg)
  : msg_(msg)
  {}
  Init_MoveCartesian_Request_z_floor label(::dexbot_interfaces_low::srv::MoveCartesian_Request::_label_type arg)
  {
    msg_.label = std::move(arg);
    return Init_MoveCartesian_Request_z_floor(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::MoveCartesian_Request msg_;
};

class Init_MoveCartesian_Request_speed
{
public:
  explicit Init_MoveCartesian_Request_speed(::dexbot_interfaces_low::srv::MoveCartesian_Request & msg)
  : msg_(msg)
  {}
  Init_MoveCartesian_Request_label speed(::dexbot_interfaces_low::srv::MoveCartesian_Request::_speed_type arg)
  {
    msg_.speed = std::move(arg);
    return Init_MoveCartesian_Request_label(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::MoveCartesian_Request msg_;
};

class Init_MoveCartesian_Request_use_orientation
{
public:
  explicit Init_MoveCartesian_Request_use_orientation(::dexbot_interfaces_low::srv::MoveCartesian_Request & msg)
  : msg_(msg)
  {}
  Init_MoveCartesian_Request_speed use_orientation(::dexbot_interfaces_low::srv::MoveCartesian_Request::_use_orientation_type arg)
  {
    msg_.use_orientation = std::move(arg);
    return Init_MoveCartesian_Request_speed(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::MoveCartesian_Request msg_;
};

class Init_MoveCartesian_Request_target_pose
{
public:
  Init_MoveCartesian_Request_target_pose()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MoveCartesian_Request_use_orientation target_pose(::dexbot_interfaces_low::srv::MoveCartesian_Request::_target_pose_type arg)
  {
    msg_.target_pose = std::move(arg);
    return Init_MoveCartesian_Request_use_orientation(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::MoveCartesian_Request msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_low::srv::MoveCartesian_Request>()
{
  return dexbot_interfaces_low::srv::builder::Init_MoveCartesian_Request_target_pose();
}

}  // namespace dexbot_interfaces_low


namespace dexbot_interfaces_low
{

namespace srv
{

namespace builder
{

class Init_MoveCartesian_Response_message
{
public:
  explicit Init_MoveCartesian_Response_message(::dexbot_interfaces_low::srv::MoveCartesian_Response & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_low::srv::MoveCartesian_Response message(::dexbot_interfaces_low::srv::MoveCartesian_Response::_message_type arg)
  {
    msg_.message = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::MoveCartesian_Response msg_;
};

class Init_MoveCartesian_Response_success
{
public:
  Init_MoveCartesian_Response_success()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MoveCartesian_Response_message success(::dexbot_interfaces_low::srv::MoveCartesian_Response::_success_type arg)
  {
    msg_.success = std::move(arg);
    return Init_MoveCartesian_Response_message(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::MoveCartesian_Response msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_low::srv::MoveCartesian_Response>()
{
  return dexbot_interfaces_low::srv::builder::Init_MoveCartesian_Response_success();
}

}  // namespace dexbot_interfaces_low

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_CARTESIAN__BUILDER_HPP_
