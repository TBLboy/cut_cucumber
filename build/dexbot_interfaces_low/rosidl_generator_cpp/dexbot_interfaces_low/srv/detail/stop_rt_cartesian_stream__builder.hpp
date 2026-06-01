// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_low:srv/StopRtCartesianStream.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__STOP_RT_CARTESIAN_STREAM__BUILDER_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__STOP_RT_CARTESIAN_STREAM__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_low/srv/detail/stop_rt_cartesian_stream__struct.hpp"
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
auto build<::dexbot_interfaces_low::srv::StopRtCartesianStream_Request>()
{
  return ::dexbot_interfaces_low::srv::StopRtCartesianStream_Request(rosidl_runtime_cpp::MessageInitialization::ZERO);
}

}  // namespace dexbot_interfaces_low


namespace dexbot_interfaces_low
{

namespace srv
{

namespace builder
{

class Init_StopRtCartesianStream_Response_message
{
public:
  explicit Init_StopRtCartesianStream_Response_message(::dexbot_interfaces_low::srv::StopRtCartesianStream_Response & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_low::srv::StopRtCartesianStream_Response message(::dexbot_interfaces_low::srv::StopRtCartesianStream_Response::_message_type arg)
  {
    msg_.message = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::StopRtCartesianStream_Response msg_;
};

class Init_StopRtCartesianStream_Response_success
{
public:
  Init_StopRtCartesianStream_Response_success()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_StopRtCartesianStream_Response_message success(::dexbot_interfaces_low::srv::StopRtCartesianStream_Response::_success_type arg)
  {
    msg_.success = std::move(arg);
    return Init_StopRtCartesianStream_Response_message(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::StopRtCartesianStream_Response msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_low::srv::StopRtCartesianStream_Response>()
{
  return dexbot_interfaces_low::srv::builder::Init_StopRtCartesianStream_Response_success();
}

}  // namespace dexbot_interfaces_low

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__STOP_RT_CARTESIAN_STREAM__BUILDER_HPP_
