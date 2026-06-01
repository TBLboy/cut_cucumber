// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_low:srv/EmergencyStop.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__EMERGENCY_STOP__BUILDER_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__EMERGENCY_STOP__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_low/srv/detail/emergency_stop__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_low
{

namespace srv
{

namespace builder
{

class Init_EmergencyStop_Request_enable
{
public:
  Init_EmergencyStop_Request_enable()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::dexbot_interfaces_low::srv::EmergencyStop_Request enable(::dexbot_interfaces_low::srv::EmergencyStop_Request::_enable_type arg)
  {
    msg_.enable = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::EmergencyStop_Request msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_low::srv::EmergencyStop_Request>()
{
  return dexbot_interfaces_low::srv::builder::Init_EmergencyStop_Request_enable();
}

}  // namespace dexbot_interfaces_low


namespace dexbot_interfaces_low
{

namespace srv
{

namespace builder
{

class Init_EmergencyStop_Response_message
{
public:
  explicit Init_EmergencyStop_Response_message(::dexbot_interfaces_low::srv::EmergencyStop_Response & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_low::srv::EmergencyStop_Response message(::dexbot_interfaces_low::srv::EmergencyStop_Response::_message_type arg)
  {
    msg_.message = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::EmergencyStop_Response msg_;
};

class Init_EmergencyStop_Response_success
{
public:
  Init_EmergencyStop_Response_success()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_EmergencyStop_Response_message success(::dexbot_interfaces_low::srv::EmergencyStop_Response::_success_type arg)
  {
    msg_.success = std::move(arg);
    return Init_EmergencyStop_Response_message(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::EmergencyStop_Response msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_low::srv::EmergencyStop_Response>()
{
  return dexbot_interfaces_low::srv::builder::Init_EmergencyStop_Response_success();
}

}  // namespace dexbot_interfaces_low

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__EMERGENCY_STOP__BUILDER_HPP_
