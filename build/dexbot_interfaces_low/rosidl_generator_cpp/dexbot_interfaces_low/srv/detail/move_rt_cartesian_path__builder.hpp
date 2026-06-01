// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_low:srv/MoveRtCartesianPath.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_RT_CARTESIAN_PATH__BUILDER_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_RT_CARTESIAN_PATH__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_low/srv/detail/move_rt_cartesian_path__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_low
{

namespace srv
{

namespace builder
{

class Init_MoveRtCartesianPath_Request_stiffness
{
public:
  explicit Init_MoveRtCartesianPath_Request_stiffness(::dexbot_interfaces_low::srv::MoveRtCartesianPath_Request & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_low::srv::MoveRtCartesianPath_Request stiffness(::dexbot_interfaces_low::srv::MoveRtCartesianPath_Request::_stiffness_type arg)
  {
    msg_.stiffness = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::MoveRtCartesianPath_Request msg_;
};

class Init_MoveRtCartesianPath_Request_use_impedance
{
public:
  explicit Init_MoveRtCartesianPath_Request_use_impedance(::dexbot_interfaces_low::srv::MoveRtCartesianPath_Request & msg)
  : msg_(msg)
  {}
  Init_MoveRtCartesianPath_Request_stiffness use_impedance(::dexbot_interfaces_low::srv::MoveRtCartesianPath_Request::_use_impedance_type arg)
  {
    msg_.use_impedance = std::move(arg);
    return Init_MoveRtCartesianPath_Request_stiffness(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::MoveRtCartesianPath_Request msg_;
};

class Init_MoveRtCartesianPath_Request_max_angular_velocity
{
public:
  explicit Init_MoveRtCartesianPath_Request_max_angular_velocity(::dexbot_interfaces_low::srv::MoveRtCartesianPath_Request & msg)
  : msg_(msg)
  {}
  Init_MoveRtCartesianPath_Request_use_impedance max_angular_velocity(::dexbot_interfaces_low::srv::MoveRtCartesianPath_Request::_max_angular_velocity_type arg)
  {
    msg_.max_angular_velocity = std::move(arg);
    return Init_MoveRtCartesianPath_Request_use_impedance(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::MoveRtCartesianPath_Request msg_;
};

class Init_MoveRtCartesianPath_Request_max_acceleration
{
public:
  explicit Init_MoveRtCartesianPath_Request_max_acceleration(::dexbot_interfaces_low::srv::MoveRtCartesianPath_Request & msg)
  : msg_(msg)
  {}
  Init_MoveRtCartesianPath_Request_max_angular_velocity max_acceleration(::dexbot_interfaces_low::srv::MoveRtCartesianPath_Request::_max_acceleration_type arg)
  {
    msg_.max_acceleration = std::move(arg);
    return Init_MoveRtCartesianPath_Request_max_angular_velocity(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::MoveRtCartesianPath_Request msg_;
};

class Init_MoveRtCartesianPath_Request_max_linear_velocity
{
public:
  explicit Init_MoveRtCartesianPath_Request_max_linear_velocity(::dexbot_interfaces_low::srv::MoveRtCartesianPath_Request & msg)
  : msg_(msg)
  {}
  Init_MoveRtCartesianPath_Request_max_acceleration max_linear_velocity(::dexbot_interfaces_low::srv::MoveRtCartesianPath_Request::_max_linear_velocity_type arg)
  {
    msg_.max_linear_velocity = std::move(arg);
    return Init_MoveRtCartesianPath_Request_max_acceleration(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::MoveRtCartesianPath_Request msg_;
};

class Init_MoveRtCartesianPath_Request_speed_scale
{
public:
  explicit Init_MoveRtCartesianPath_Request_speed_scale(::dexbot_interfaces_low::srv::MoveRtCartesianPath_Request & msg)
  : msg_(msg)
  {}
  Init_MoveRtCartesianPath_Request_max_linear_velocity speed_scale(::dexbot_interfaces_low::srv::MoveRtCartesianPath_Request::_speed_scale_type arg)
  {
    msg_.speed_scale = std::move(arg);
    return Init_MoveRtCartesianPath_Request_max_linear_velocity(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::MoveRtCartesianPath_Request msg_;
};

class Init_MoveRtCartesianPath_Request_duration_s
{
public:
  explicit Init_MoveRtCartesianPath_Request_duration_s(::dexbot_interfaces_low::srv::MoveRtCartesianPath_Request & msg)
  : msg_(msg)
  {}
  Init_MoveRtCartesianPath_Request_speed_scale duration_s(::dexbot_interfaces_low::srv::MoveRtCartesianPath_Request::_duration_s_type arg)
  {
    msg_.duration_s = std::move(arg);
    return Init_MoveRtCartesianPath_Request_speed_scale(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::MoveRtCartesianPath_Request msg_;
};

class Init_MoveRtCartesianPath_Request_waypoints
{
public:
  Init_MoveRtCartesianPath_Request_waypoints()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MoveRtCartesianPath_Request_duration_s waypoints(::dexbot_interfaces_low::srv::MoveRtCartesianPath_Request::_waypoints_type arg)
  {
    msg_.waypoints = std::move(arg);
    return Init_MoveRtCartesianPath_Request_duration_s(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::MoveRtCartesianPath_Request msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_low::srv::MoveRtCartesianPath_Request>()
{
  return dexbot_interfaces_low::srv::builder::Init_MoveRtCartesianPath_Request_waypoints();
}

}  // namespace dexbot_interfaces_low


namespace dexbot_interfaces_low
{

namespace srv
{

namespace builder
{

class Init_MoveRtCartesianPath_Response_elapsed_s
{
public:
  explicit Init_MoveRtCartesianPath_Response_elapsed_s(::dexbot_interfaces_low::srv::MoveRtCartesianPath_Response & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_low::srv::MoveRtCartesianPath_Response elapsed_s(::dexbot_interfaces_low::srv::MoveRtCartesianPath_Response::_elapsed_s_type arg)
  {
    msg_.elapsed_s = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::MoveRtCartesianPath_Response msg_;
};

class Init_MoveRtCartesianPath_Response_executed_steps
{
public:
  explicit Init_MoveRtCartesianPath_Response_executed_steps(::dexbot_interfaces_low::srv::MoveRtCartesianPath_Response & msg)
  : msg_(msg)
  {}
  Init_MoveRtCartesianPath_Response_elapsed_s executed_steps(::dexbot_interfaces_low::srv::MoveRtCartesianPath_Response::_executed_steps_type arg)
  {
    msg_.executed_steps = std::move(arg);
    return Init_MoveRtCartesianPath_Response_elapsed_s(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::MoveRtCartesianPath_Response msg_;
};

class Init_MoveRtCartesianPath_Response_message
{
public:
  explicit Init_MoveRtCartesianPath_Response_message(::dexbot_interfaces_low::srv::MoveRtCartesianPath_Response & msg)
  : msg_(msg)
  {}
  Init_MoveRtCartesianPath_Response_executed_steps message(::dexbot_interfaces_low::srv::MoveRtCartesianPath_Response::_message_type arg)
  {
    msg_.message = std::move(arg);
    return Init_MoveRtCartesianPath_Response_executed_steps(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::MoveRtCartesianPath_Response msg_;
};

class Init_MoveRtCartesianPath_Response_success
{
public:
  Init_MoveRtCartesianPath_Response_success()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MoveRtCartesianPath_Response_message success(::dexbot_interfaces_low::srv::MoveRtCartesianPath_Response::_success_type arg)
  {
    msg_.success = std::move(arg);
    return Init_MoveRtCartesianPath_Response_message(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::MoveRtCartesianPath_Response msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_low::srv::MoveRtCartesianPath_Response>()
{
  return dexbot_interfaces_low::srv::builder::Init_MoveRtCartesianPath_Response_success();
}

}  // namespace dexbot_interfaces_low

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_RT_CARTESIAN_PATH__BUILDER_HPP_
