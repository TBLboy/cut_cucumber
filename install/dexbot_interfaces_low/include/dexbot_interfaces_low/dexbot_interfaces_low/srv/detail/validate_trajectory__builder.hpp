// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_low:srv/ValidateTrajectory.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__VALIDATE_TRAJECTORY__BUILDER_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__VALIDATE_TRAJECTORY__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_low/srv/detail/validate_trajectory__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_low
{

namespace srv
{

namespace builder
{

class Init_ValidateTrajectory_Request_trajectory
{
public:
  explicit Init_ValidateTrajectory_Request_trajectory(::dexbot_interfaces_low::srv::ValidateTrajectory_Request & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_low::srv::ValidateTrajectory_Request trajectory(::dexbot_interfaces_low::srv::ValidateTrajectory_Request::_trajectory_type arg)
  {
    msg_.trajectory = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::ValidateTrajectory_Request msg_;
};

class Init_ValidateTrajectory_Request_header
{
public:
  Init_ValidateTrajectory_Request_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ValidateTrajectory_Request_trajectory header(::dexbot_interfaces_low::srv::ValidateTrajectory_Request::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_ValidateTrajectory_Request_trajectory(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::ValidateTrajectory_Request msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_low::srv::ValidateTrajectory_Request>()
{
  return dexbot_interfaces_low::srv::builder::Init_ValidateTrajectory_Request_header();
}

}  // namespace dexbot_interfaces_low


namespace dexbot_interfaces_low
{

namespace srv
{

namespace builder
{

class Init_ValidateTrajectory_Response_validation_time_ms
{
public:
  explicit Init_ValidateTrajectory_Response_validation_time_ms(::dexbot_interfaces_low::srv::ValidateTrajectory_Response & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_low::srv::ValidateTrajectory_Response validation_time_ms(::dexbot_interfaces_low::srv::ValidateTrajectory_Response::_validation_time_ms_type arg)
  {
    msg_.validation_time_ms = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::ValidateTrajectory_Response msg_;
};

class Init_ValidateTrajectory_Response_violations
{
public:
  explicit Init_ValidateTrajectory_Response_violations(::dexbot_interfaces_low::srv::ValidateTrajectory_Response & msg)
  : msg_(msg)
  {}
  Init_ValidateTrajectory_Response_validation_time_ms violations(::dexbot_interfaces_low::srv::ValidateTrajectory_Response::_violations_type arg)
  {
    msg_.violations = std::move(arg);
    return Init_ValidateTrajectory_Response_validation_time_ms(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::ValidateTrajectory_Response msg_;
};

class Init_ValidateTrajectory_Response_message
{
public:
  explicit Init_ValidateTrajectory_Response_message(::dexbot_interfaces_low::srv::ValidateTrajectory_Response & msg)
  : msg_(msg)
  {}
  Init_ValidateTrajectory_Response_violations message(::dexbot_interfaces_low::srv::ValidateTrajectory_Response::_message_type arg)
  {
    msg_.message = std::move(arg);
    return Init_ValidateTrajectory_Response_violations(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::ValidateTrajectory_Response msg_;
};

class Init_ValidateTrajectory_Response_valid
{
public:
  Init_ValidateTrajectory_Response_valid()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ValidateTrajectory_Response_message valid(::dexbot_interfaces_low::srv::ValidateTrajectory_Response::_valid_type arg)
  {
    msg_.valid = std::move(arg);
    return Init_ValidateTrajectory_Response_message(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::ValidateTrajectory_Response msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_low::srv::ValidateTrajectory_Response>()
{
  return dexbot_interfaces_low::srv::builder::Init_ValidateTrajectory_Response_valid();
}

}  // namespace dexbot_interfaces_low

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__VALIDATE_TRAJECTORY__BUILDER_HPP_
