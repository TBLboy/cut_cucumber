// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_tool:msg/SystemStability.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__SYSTEM_STABILITY__BUILDER_HPP_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__SYSTEM_STABILITY__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_tool/msg/detail/system_stability__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_tool
{

namespace msg
{

namespace builder
{

class Init_SystemStability_end_time
{
public:
  explicit Init_SystemStability_end_time(::dexbot_interfaces_tool::msg::SystemStability & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_tool::msg::SystemStability end_time(::dexbot_interfaces_tool::msg::SystemStability::_end_time_type arg)
  {
    msg_.end_time = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::SystemStability msg_;
};

class Init_SystemStability_start_time
{
public:
  explicit Init_SystemStability_start_time(::dexbot_interfaces_tool::msg::SystemStability & msg)
  : msg_(msg)
  {}
  Init_SystemStability_end_time start_time(::dexbot_interfaces_tool::msg::SystemStability::_start_time_type arg)
  {
    msg_.start_time = std::move(arg);
    return Init_SystemStability_end_time(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::SystemStability msg_;
};

class Init_SystemStability_manual_resets
{
public:
  explicit Init_SystemStability_manual_resets(::dexbot_interfaces_tool::msg::SystemStability & msg)
  : msg_(msg)
  {}
  Init_SystemStability_start_time manual_resets(::dexbot_interfaces_tool::msg::SystemStability::_manual_resets_type arg)
  {
    msg_.manual_resets = std::move(arg);
    return Init_SystemStability_start_time(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::SystemStability msg_;
};

class Init_SystemStability_emergency_stops
{
public:
  explicit Init_SystemStability_emergency_stops(::dexbot_interfaces_tool::msg::SystemStability & msg)
  : msg_(msg)
  {}
  Init_SystemStability_manual_resets emergency_stops(::dexbot_interfaces_tool::msg::SystemStability::_emergency_stops_type arg)
  {
    msg_.emergency_stops = std::move(arg);
    return Init_SystemStability_manual_resets(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::SystemStability msg_;
};

class Init_SystemStability_hardware_failures
{
public:
  explicit Init_SystemStability_hardware_failures(::dexbot_interfaces_tool::msg::SystemStability & msg)
  : msg_(msg)
  {}
  Init_SystemStability_emergency_stops hardware_failures(::dexbot_interfaces_tool::msg::SystemStability::_hardware_failures_type arg)
  {
    msg_.hardware_failures = std::move(arg);
    return Init_SystemStability_emergency_stops(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::SystemStability msg_;
};

class Init_SystemStability_software_crashes
{
public:
  explicit Init_SystemStability_software_crashes(::dexbot_interfaces_tool::msg::SystemStability & msg)
  : msg_(msg)
  {}
  Init_SystemStability_hardware_failures software_crashes(::dexbot_interfaces_tool::msg::SystemStability::_software_crashes_type arg)
  {
    msg_.software_crashes = std::move(arg);
    return Init_SystemStability_hardware_failures(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::SystemStability msg_;
};

class Init_SystemStability_intervention_frequency
{
public:
  explicit Init_SystemStability_intervention_frequency(::dexbot_interfaces_tool::msg::SystemStability & msg)
  : msg_(msg)
  {}
  Init_SystemStability_software_crashes intervention_frequency(::dexbot_interfaces_tool::msg::SystemStability::_intervention_frequency_type arg)
  {
    msg_.intervention_frequency = std::move(arg);
    return Init_SystemStability_software_crashes(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::SystemStability msg_;
};

class Init_SystemStability_mtbf_hours
{
public:
  explicit Init_SystemStability_mtbf_hours(::dexbot_interfaces_tool::msg::SystemStability & msg)
  : msg_(msg)
  {}
  Init_SystemStability_intervention_frequency mtbf_hours(::dexbot_interfaces_tool::msg::SystemStability::_mtbf_hours_type arg)
  {
    msg_.mtbf_hours = std::move(arg);
    return Init_SystemStability_intervention_frequency(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::SystemStability msg_;
};

class Init_SystemStability_num_failures
{
public:
  explicit Init_SystemStability_num_failures(::dexbot_interfaces_tool::msg::SystemStability & msg)
  : msg_(msg)
  {}
  Init_SystemStability_mtbf_hours num_failures(::dexbot_interfaces_tool::msg::SystemStability::_num_failures_type arg)
  {
    msg_.num_failures = std::move(arg);
    return Init_SystemStability_mtbf_hours(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::SystemStability msg_;
};

class Init_SystemStability_total_runtime_hours
{
public:
  explicit Init_SystemStability_total_runtime_hours(::dexbot_interfaces_tool::msg::SystemStability & msg)
  : msg_(msg)
  {}
  Init_SystemStability_num_failures total_runtime_hours(::dexbot_interfaces_tool::msg::SystemStability::_total_runtime_hours_type arg)
  {
    msg_.total_runtime_hours = std::move(arg);
    return Init_SystemStability_num_failures(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::SystemStability msg_;
};

class Init_SystemStability_header
{
public:
  Init_SystemStability_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_SystemStability_total_runtime_hours header(::dexbot_interfaces_tool::msg::SystemStability::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_SystemStability_total_runtime_hours(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::SystemStability msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_tool::msg::SystemStability>()
{
  return dexbot_interfaces_tool::msg::builder::Init_SystemStability_header();
}

}  // namespace dexbot_interfaces_tool

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__SYSTEM_STABILITY__BUILDER_HPP_
