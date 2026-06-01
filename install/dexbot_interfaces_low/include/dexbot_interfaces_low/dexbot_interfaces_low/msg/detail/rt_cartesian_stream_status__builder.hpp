// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_low:msg/RtCartesianStreamStatus.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__MSG__DETAIL__RT_CARTESIAN_STREAM_STATUS__BUILDER_HPP_
#define DEXBOT_INTERFACES_LOW__MSG__DETAIL__RT_CARTESIAN_STREAM_STATUS__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_low/msg/detail/rt_cartesian_stream_status__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_low
{

namespace msg
{

namespace builder
{

class Init_RtCartesianStreamStatus_message
{
public:
  explicit Init_RtCartesianStreamStatus_message(::dexbot_interfaces_low::msg::RtCartesianStreamStatus & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_low::msg::RtCartesianStreamStatus message(::dexbot_interfaces_low::msg::RtCartesianStreamStatus::_message_type arg)
  {
    msg_.message = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_low::msg::RtCartesianStreamStatus msg_;
};

class Init_RtCartesianStreamStatus_target_pose
{
public:
  explicit Init_RtCartesianStreamStatus_target_pose(::dexbot_interfaces_low::msg::RtCartesianStreamStatus & msg)
  : msg_(msg)
  {}
  Init_RtCartesianStreamStatus_message target_pose(::dexbot_interfaces_low::msg::RtCartesianStreamStatus::_target_pose_type arg)
  {
    msg_.target_pose = std::move(arg);
    return Init_RtCartesianStreamStatus_message(msg_);
  }

private:
  ::dexbot_interfaces_low::msg::RtCartesianStreamStatus msg_;
};

class Init_RtCartesianStreamStatus_last_target_age_ms
{
public:
  explicit Init_RtCartesianStreamStatus_last_target_age_ms(::dexbot_interfaces_low::msg::RtCartesianStreamStatus & msg)
  : msg_(msg)
  {}
  Init_RtCartesianStreamStatus_target_pose last_target_age_ms(::dexbot_interfaces_low::msg::RtCartesianStreamStatus::_last_target_age_ms_type arg)
  {
    msg_.last_target_age_ms = std::move(arg);
    return Init_RtCartesianStreamStatus_target_pose(msg_);
  }

private:
  ::dexbot_interfaces_low::msg::RtCartesianStreamStatus msg_;
};

class Init_RtCartesianStreamStatus_timeout_ms
{
public:
  explicit Init_RtCartesianStreamStatus_timeout_ms(::dexbot_interfaces_low::msg::RtCartesianStreamStatus & msg)
  : msg_(msg)
  {}
  Init_RtCartesianStreamStatus_last_target_age_ms timeout_ms(::dexbot_interfaces_low::msg::RtCartesianStreamStatus::_timeout_ms_type arg)
  {
    msg_.timeout_ms = std::move(arg);
    return Init_RtCartesianStreamStatus_last_target_age_ms(msg_);
  }

private:
  ::dexbot_interfaces_low::msg::RtCartesianStreamStatus msg_;
};

class Init_RtCartesianStreamStatus_timed_out
{
public:
  explicit Init_RtCartesianStreamStatus_timed_out(::dexbot_interfaces_low::msg::RtCartesianStreamStatus & msg)
  : msg_(msg)
  {}
  Init_RtCartesianStreamStatus_timeout_ms timed_out(::dexbot_interfaces_low::msg::RtCartesianStreamStatus::_timed_out_type arg)
  {
    msg_.timed_out = std::move(arg);
    return Init_RtCartesianStreamStatus_timeout_ms(msg_);
  }

private:
  ::dexbot_interfaces_low::msg::RtCartesianStreamStatus msg_;
};

class Init_RtCartesianStreamStatus_position_only
{
public:
  explicit Init_RtCartesianStreamStatus_position_only(::dexbot_interfaces_low::msg::RtCartesianStreamStatus & msg)
  : msg_(msg)
  {}
  Init_RtCartesianStreamStatus_timed_out position_only(::dexbot_interfaces_low::msg::RtCartesianStreamStatus::_position_only_type arg)
  {
    msg_.position_only = std::move(arg);
    return Init_RtCartesianStreamStatus_timed_out(msg_);
  }

private:
  ::dexbot_interfaces_low::msg::RtCartesianStreamStatus msg_;
};

class Init_RtCartesianStreamStatus_use_impedance
{
public:
  explicit Init_RtCartesianStreamStatus_use_impedance(::dexbot_interfaces_low::msg::RtCartesianStreamStatus & msg)
  : msg_(msg)
  {}
  Init_RtCartesianStreamStatus_position_only use_impedance(::dexbot_interfaces_low::msg::RtCartesianStreamStatus::_use_impedance_type arg)
  {
    msg_.use_impedance = std::move(arg);
    return Init_RtCartesianStreamStatus_position_only(msg_);
  }

private:
  ::dexbot_interfaces_low::msg::RtCartesianStreamStatus msg_;
};

class Init_RtCartesianStreamStatus_state
{
public:
  explicit Init_RtCartesianStreamStatus_state(::dexbot_interfaces_low::msg::RtCartesianStreamStatus & msg)
  : msg_(msg)
  {}
  Init_RtCartesianStreamStatus_use_impedance state(::dexbot_interfaces_low::msg::RtCartesianStreamStatus::_state_type arg)
  {
    msg_.state = std::move(arg);
    return Init_RtCartesianStreamStatus_use_impedance(msg_);
  }

private:
  ::dexbot_interfaces_low::msg::RtCartesianStreamStatus msg_;
};

class Init_RtCartesianStreamStatus_active
{
public:
  explicit Init_RtCartesianStreamStatus_active(::dexbot_interfaces_low::msg::RtCartesianStreamStatus & msg)
  : msg_(msg)
  {}
  Init_RtCartesianStreamStatus_state active(::dexbot_interfaces_low::msg::RtCartesianStreamStatus::_active_type arg)
  {
    msg_.active = std::move(arg);
    return Init_RtCartesianStreamStatus_state(msg_);
  }

private:
  ::dexbot_interfaces_low::msg::RtCartesianStreamStatus msg_;
};

class Init_RtCartesianStreamStatus_header
{
public:
  Init_RtCartesianStreamStatus_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_RtCartesianStreamStatus_active header(::dexbot_interfaces_low::msg::RtCartesianStreamStatus::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_RtCartesianStreamStatus_active(msg_);
  }

private:
  ::dexbot_interfaces_low::msg::RtCartesianStreamStatus msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_low::msg::RtCartesianStreamStatus>()
{
  return dexbot_interfaces_low::msg::builder::Init_RtCartesianStreamStatus_header();
}

}  // namespace dexbot_interfaces_low

#endif  // DEXBOT_INTERFACES_LOW__MSG__DETAIL__RT_CARTESIAN_STREAM_STATUS__BUILDER_HPP_
