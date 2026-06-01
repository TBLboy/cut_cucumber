// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_low:srv/StartRtCartesianStream.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_RT_CARTESIAN_STREAM__BUILDER_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_RT_CARTESIAN_STREAM__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_low/srv/detail/start_rt_cartesian_stream__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_low
{

namespace srv
{

namespace builder
{

class Init_StartRtCartesianStream_Request_desired_force
{
public:
  explicit Init_StartRtCartesianStream_Request_desired_force(::dexbot_interfaces_low::srv::StartRtCartesianStream_Request & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_low::srv::StartRtCartesianStream_Request desired_force(::dexbot_interfaces_low::srv::StartRtCartesianStream_Request::_desired_force_type arg)
  {
    msg_.desired_force = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::StartRtCartesianStream_Request msg_;
};

class Init_StartRtCartesianStream_Request_stiffness
{
public:
  explicit Init_StartRtCartesianStream_Request_stiffness(::dexbot_interfaces_low::srv::StartRtCartesianStream_Request & msg)
  : msg_(msg)
  {}
  Init_StartRtCartesianStream_Request_desired_force stiffness(::dexbot_interfaces_low::srv::StartRtCartesianStream_Request::_stiffness_type arg)
  {
    msg_.stiffness = std::move(arg);
    return Init_StartRtCartesianStream_Request_desired_force(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::StartRtCartesianStream_Request msg_;
};

class Init_StartRtCartesianStream_Request_timeout_ms
{
public:
  explicit Init_StartRtCartesianStream_Request_timeout_ms(::dexbot_interfaces_low::srv::StartRtCartesianStream_Request & msg)
  : msg_(msg)
  {}
  Init_StartRtCartesianStream_Request_stiffness timeout_ms(::dexbot_interfaces_low::srv::StartRtCartesianStream_Request::_timeout_ms_type arg)
  {
    msg_.timeout_ms = std::move(arg);
    return Init_StartRtCartesianStream_Request_stiffness(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::StartRtCartesianStream_Request msg_;
};

class Init_StartRtCartesianStream_Request_position_only
{
public:
  explicit Init_StartRtCartesianStream_Request_position_only(::dexbot_interfaces_low::srv::StartRtCartesianStream_Request & msg)
  : msg_(msg)
  {}
  Init_StartRtCartesianStream_Request_timeout_ms position_only(::dexbot_interfaces_low::srv::StartRtCartesianStream_Request::_position_only_type arg)
  {
    msg_.position_only = std::move(arg);
    return Init_StartRtCartesianStream_Request_timeout_ms(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::StartRtCartesianStream_Request msg_;
};

class Init_StartRtCartesianStream_Request_use_impedance
{
public:
  Init_StartRtCartesianStream_Request_use_impedance()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_StartRtCartesianStream_Request_position_only use_impedance(::dexbot_interfaces_low::srv::StartRtCartesianStream_Request::_use_impedance_type arg)
  {
    msg_.use_impedance = std::move(arg);
    return Init_StartRtCartesianStream_Request_position_only(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::StartRtCartesianStream_Request msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_low::srv::StartRtCartesianStream_Request>()
{
  return dexbot_interfaces_low::srv::builder::Init_StartRtCartesianStream_Request_use_impedance();
}

}  // namespace dexbot_interfaces_low


namespace dexbot_interfaces_low
{

namespace srv
{

namespace builder
{

class Init_StartRtCartesianStream_Response_message
{
public:
  explicit Init_StartRtCartesianStream_Response_message(::dexbot_interfaces_low::srv::StartRtCartesianStream_Response & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_low::srv::StartRtCartesianStream_Response message(::dexbot_interfaces_low::srv::StartRtCartesianStream_Response::_message_type arg)
  {
    msg_.message = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::StartRtCartesianStream_Response msg_;
};

class Init_StartRtCartesianStream_Response_success
{
public:
  Init_StartRtCartesianStream_Response_success()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_StartRtCartesianStream_Response_message success(::dexbot_interfaces_low::srv::StartRtCartesianStream_Response::_success_type arg)
  {
    msg_.success = std::move(arg);
    return Init_StartRtCartesianStream_Response_message(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::StartRtCartesianStream_Response msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_low::srv::StartRtCartesianStream_Response>()
{
  return dexbot_interfaces_low::srv::builder::Init_StartRtCartesianStream_Response_success();
}

}  // namespace dexbot_interfaces_low

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_RT_CARTESIAN_STREAM__BUILDER_HPP_
