// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_low:srv/StartCartesianJog.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_CARTESIAN_JOG__BUILDER_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_CARTESIAN_JOG__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_low/srv/detail/start_cartesian_jog__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_low
{

namespace srv
{

namespace builder
{

class Init_StartCartesianJog_Request_z_floor
{
public:
  explicit Init_StartCartesianJog_Request_z_floor(::dexbot_interfaces_low::srv::StartCartesianJog_Request & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_low::srv::StartCartesianJog_Request z_floor(::dexbot_interfaces_low::srv::StartCartesianJog_Request::_z_floor_type arg)
  {
    msg_.z_floor = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::StartCartesianJog_Request msg_;
};

class Init_StartCartesianJog_Request_use_orientation
{
public:
  explicit Init_StartCartesianJog_Request_use_orientation(::dexbot_interfaces_low::srv::StartCartesianJog_Request & msg)
  : msg_(msg)
  {}
  Init_StartCartesianJog_Request_z_floor use_orientation(::dexbot_interfaces_low::srv::StartCartesianJog_Request::_use_orientation_type arg)
  {
    msg_.use_orientation = std::move(arg);
    return Init_StartCartesianJog_Request_z_floor(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::StartCartesianJog_Request msg_;
};

class Init_StartCartesianJog_Request_speed
{
public:
  explicit Init_StartCartesianJog_Request_speed(::dexbot_interfaces_low::srv::StartCartesianJog_Request & msg)
  : msg_(msg)
  {}
  Init_StartCartesianJog_Request_use_orientation speed(::dexbot_interfaces_low::srv::StartCartesianJog_Request::_speed_type arg)
  {
    msg_.speed = std::move(arg);
    return Init_StartCartesianJog_Request_use_orientation(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::StartCartesianJog_Request msg_;
};

class Init_StartCartesianJog_Request_rate_hz
{
public:
  explicit Init_StartCartesianJog_Request_rate_hz(::dexbot_interfaces_low::srv::StartCartesianJog_Request & msg)
  : msg_(msg)
  {}
  Init_StartCartesianJog_Request_speed rate_hz(::dexbot_interfaces_low::srv::StartCartesianJog_Request::_rate_hz_type arg)
  {
    msg_.rate_hz = std::move(arg);
    return Init_StartCartesianJog_Request_speed(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::StartCartesianJog_Request msg_;
};

class Init_StartCartesianJog_Request_step_mm
{
public:
  explicit Init_StartCartesianJog_Request_step_mm(::dexbot_interfaces_low::srv::StartCartesianJog_Request & msg)
  : msg_(msg)
  {}
  Init_StartCartesianJog_Request_rate_hz step_mm(::dexbot_interfaces_low::srv::StartCartesianJog_Request::_step_mm_type arg)
  {
    msg_.step_mm = std::move(arg);
    return Init_StartCartesianJog_Request_rate_hz(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::StartCartesianJog_Request msg_;
};

class Init_StartCartesianJog_Request_direction
{
public:
  explicit Init_StartCartesianJog_Request_direction(::dexbot_interfaces_low::srv::StartCartesianJog_Request & msg)
  : msg_(msg)
  {}
  Init_StartCartesianJog_Request_step_mm direction(::dexbot_interfaces_low::srv::StartCartesianJog_Request::_direction_type arg)
  {
    msg_.direction = std::move(arg);
    return Init_StartCartesianJog_Request_step_mm(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::StartCartesianJog_Request msg_;
};

class Init_StartCartesianJog_Request_axis
{
public:
  Init_StartCartesianJog_Request_axis()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_StartCartesianJog_Request_direction axis(::dexbot_interfaces_low::srv::StartCartesianJog_Request::_axis_type arg)
  {
    msg_.axis = std::move(arg);
    return Init_StartCartesianJog_Request_direction(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::StartCartesianJog_Request msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_low::srv::StartCartesianJog_Request>()
{
  return dexbot_interfaces_low::srv::builder::Init_StartCartesianJog_Request_axis();
}

}  // namespace dexbot_interfaces_low


namespace dexbot_interfaces_low
{

namespace srv
{

namespace builder
{

class Init_StartCartesianJog_Response_message
{
public:
  explicit Init_StartCartesianJog_Response_message(::dexbot_interfaces_low::srv::StartCartesianJog_Response & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_low::srv::StartCartesianJog_Response message(::dexbot_interfaces_low::srv::StartCartesianJog_Response::_message_type arg)
  {
    msg_.message = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::StartCartesianJog_Response msg_;
};

class Init_StartCartesianJog_Response_success
{
public:
  Init_StartCartesianJog_Response_success()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_StartCartesianJog_Response_message success(::dexbot_interfaces_low::srv::StartCartesianJog_Response::_success_type arg)
  {
    msg_.success = std::move(arg);
    return Init_StartCartesianJog_Response_message(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::StartCartesianJog_Response msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_low::srv::StartCartesianJog_Response>()
{
  return dexbot_interfaces_low::srv::builder::Init_StartCartesianJog_Response_success();
}

}  // namespace dexbot_interfaces_low

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_CARTESIAN_JOG__BUILDER_HPP_
