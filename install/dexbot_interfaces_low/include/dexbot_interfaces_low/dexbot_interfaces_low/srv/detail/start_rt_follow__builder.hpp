// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_low:srv/StartRtFollow.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_RT_FOLLOW__BUILDER_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_RT_FOLLOW__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_low/srv/detail/start_rt_follow__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_low
{

namespace srv
{

namespace builder
{

class Init_StartRtFollow_Request_speed
{
public:
  explicit Init_StartRtFollow_Request_speed(::dexbot_interfaces_low::srv::StartRtFollow_Request & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_low::srv::StartRtFollow_Request speed(::dexbot_interfaces_low::srv::StartRtFollow_Request::_speed_type arg)
  {
    msg_.speed = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::StartRtFollow_Request msg_;
};

class Init_StartRtFollow_Request_state_ms
{
public:
  explicit Init_StartRtFollow_Request_state_ms(::dexbot_interfaces_low::srv::StartRtFollow_Request & msg)
  : msg_(msg)
  {}
  Init_StartRtFollow_Request_speed state_ms(::dexbot_interfaces_low::srv::StartRtFollow_Request::_state_ms_type arg)
  {
    msg_.state_ms = std::move(arg);
    return Init_StartRtFollow_Request_speed(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::StartRtFollow_Request msg_;
};

class Init_StartRtFollow_Request_segment_s
{
public:
  explicit Init_StartRtFollow_Request_segment_s(::dexbot_interfaces_low::srv::StartRtFollow_Request & msg)
  : msg_(msg)
  {}
  Init_StartRtFollow_Request_state_ms segment_s(::dexbot_interfaces_low::srv::StartRtFollow_Request::_segment_s_type arg)
  {
    msg_.segment_s = std::move(arg);
    return Init_StartRtFollow_Request_state_ms(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::StartRtFollow_Request msg_;
};

class Init_StartRtFollow_Request_hz
{
public:
  explicit Init_StartRtFollow_Request_hz(::dexbot_interfaces_low::srv::StartRtFollow_Request & msg)
  : msg_(msg)
  {}
  Init_StartRtFollow_Request_segment_s hz(::dexbot_interfaces_low::srv::StartRtFollow_Request::_hz_type arg)
  {
    msg_.hz = std::move(arg);
    return Init_StartRtFollow_Request_segment_s(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::StartRtFollow_Request msg_;
};

class Init_StartRtFollow_Request_seq
{
public:
  Init_StartRtFollow_Request_seq()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_StartRtFollow_Request_hz seq(::dexbot_interfaces_low::srv::StartRtFollow_Request::_seq_type arg)
  {
    msg_.seq = std::move(arg);
    return Init_StartRtFollow_Request_hz(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::StartRtFollow_Request msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_low::srv::StartRtFollow_Request>()
{
  return dexbot_interfaces_low::srv::builder::Init_StartRtFollow_Request_seq();
}

}  // namespace dexbot_interfaces_low


namespace dexbot_interfaces_low
{

namespace srv
{

namespace builder
{

class Init_StartRtFollow_Response_message
{
public:
  explicit Init_StartRtFollow_Response_message(::dexbot_interfaces_low::srv::StartRtFollow_Response & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_low::srv::StartRtFollow_Response message(::dexbot_interfaces_low::srv::StartRtFollow_Response::_message_type arg)
  {
    msg_.message = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::StartRtFollow_Response msg_;
};

class Init_StartRtFollow_Response_success
{
public:
  Init_StartRtFollow_Response_success()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_StartRtFollow_Response_message success(::dexbot_interfaces_low::srv::StartRtFollow_Response::_success_type arg)
  {
    msg_.success = std::move(arg);
    return Init_StartRtFollow_Response_message(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::StartRtFollow_Response msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_low::srv::StartRtFollow_Response>()
{
  return dexbot_interfaces_low::srv::builder::Init_StartRtFollow_Response_success();
}

}  // namespace dexbot_interfaces_low

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_RT_FOLLOW__BUILDER_HPP_
