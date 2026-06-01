// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_low:srv/SetCollisionDetection.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__SET_COLLISION_DETECTION__BUILDER_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__SET_COLLISION_DETECTION__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_low/srv/detail/set_collision_detection__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_low
{

namespace srv
{

namespace builder
{

class Init_SetCollisionDetection_Request_behaviour
{
public:
  explicit Init_SetCollisionDetection_Request_behaviour(::dexbot_interfaces_low::srv::SetCollisionDetection_Request & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_low::srv::SetCollisionDetection_Request behaviour(::dexbot_interfaces_low::srv::SetCollisionDetection_Request::_behaviour_type arg)
  {
    msg_.behaviour = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::SetCollisionDetection_Request msg_;
};

class Init_SetCollisionDetection_Request_sensitivity
{
public:
  explicit Init_SetCollisionDetection_Request_sensitivity(::dexbot_interfaces_low::srv::SetCollisionDetection_Request & msg)
  : msg_(msg)
  {}
  Init_SetCollisionDetection_Request_behaviour sensitivity(::dexbot_interfaces_low::srv::SetCollisionDetection_Request::_sensitivity_type arg)
  {
    msg_.sensitivity = std::move(arg);
    return Init_SetCollisionDetection_Request_behaviour(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::SetCollisionDetection_Request msg_;
};

class Init_SetCollisionDetection_Request_fallback
{
public:
  explicit Init_SetCollisionDetection_Request_fallback(::dexbot_interfaces_low::srv::SetCollisionDetection_Request & msg)
  : msg_(msg)
  {}
  Init_SetCollisionDetection_Request_sensitivity fallback(::dexbot_interfaces_low::srv::SetCollisionDetection_Request::_fallback_type arg)
  {
    msg_.fallback = std::move(arg);
    return Init_SetCollisionDetection_Request_sensitivity(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::SetCollisionDetection_Request msg_;
};

class Init_SetCollisionDetection_Request_enable
{
public:
  Init_SetCollisionDetection_Request_enable()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_SetCollisionDetection_Request_fallback enable(::dexbot_interfaces_low::srv::SetCollisionDetection_Request::_enable_type arg)
  {
    msg_.enable = std::move(arg);
    return Init_SetCollisionDetection_Request_fallback(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::SetCollisionDetection_Request msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_low::srv::SetCollisionDetection_Request>()
{
  return dexbot_interfaces_low::srv::builder::Init_SetCollisionDetection_Request_enable();
}

}  // namespace dexbot_interfaces_low


namespace dexbot_interfaces_low
{

namespace srv
{

namespace builder
{

class Init_SetCollisionDetection_Response_message
{
public:
  explicit Init_SetCollisionDetection_Response_message(::dexbot_interfaces_low::srv::SetCollisionDetection_Response & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_low::srv::SetCollisionDetection_Response message(::dexbot_interfaces_low::srv::SetCollisionDetection_Response::_message_type arg)
  {
    msg_.message = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::SetCollisionDetection_Response msg_;
};

class Init_SetCollisionDetection_Response_success
{
public:
  Init_SetCollisionDetection_Response_success()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_SetCollisionDetection_Response_message success(::dexbot_interfaces_low::srv::SetCollisionDetection_Response::_success_type arg)
  {
    msg_.success = std::move(arg);
    return Init_SetCollisionDetection_Response_message(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::SetCollisionDetection_Response msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_low::srv::SetCollisionDetection_Response>()
{
  return dexbot_interfaces_low::srv::builder::Init_SetCollisionDetection_Response_success();
}

}  // namespace dexbot_interfaces_low

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__SET_COLLISION_DETECTION__BUILDER_HPP_
