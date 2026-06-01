// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from dexbot_interfaces_tool:msg/SystemStability.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__SYSTEM_STABILITY__TRAITS_HPP_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__SYSTEM_STABILITY__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "dexbot_interfaces_tool/msg/detail/system_stability__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__traits.hpp"
// Member 'start_time'
// Member 'end_time'
#include "builtin_interfaces/msg/detail/time__traits.hpp"

namespace dexbot_interfaces_tool
{

namespace msg
{

inline void to_flow_style_yaml(
  const SystemStability & msg,
  std::ostream & out)
{
  out << "{";
  // member: header
  {
    out << "header: ";
    to_flow_style_yaml(msg.header, out);
    out << ", ";
  }

  // member: total_runtime_hours
  {
    out << "total_runtime_hours: ";
    rosidl_generator_traits::value_to_yaml(msg.total_runtime_hours, out);
    out << ", ";
  }

  // member: num_failures
  {
    out << "num_failures: ";
    rosidl_generator_traits::value_to_yaml(msg.num_failures, out);
    out << ", ";
  }

  // member: mtbf_hours
  {
    out << "mtbf_hours: ";
    rosidl_generator_traits::value_to_yaml(msg.mtbf_hours, out);
    out << ", ";
  }

  // member: intervention_frequency
  {
    out << "intervention_frequency: ";
    rosidl_generator_traits::value_to_yaml(msg.intervention_frequency, out);
    out << ", ";
  }

  // member: software_crashes
  {
    out << "software_crashes: ";
    rosidl_generator_traits::value_to_yaml(msg.software_crashes, out);
    out << ", ";
  }

  // member: hardware_failures
  {
    out << "hardware_failures: ";
    rosidl_generator_traits::value_to_yaml(msg.hardware_failures, out);
    out << ", ";
  }

  // member: emergency_stops
  {
    out << "emergency_stops: ";
    rosidl_generator_traits::value_to_yaml(msg.emergency_stops, out);
    out << ", ";
  }

  // member: manual_resets
  {
    out << "manual_resets: ";
    rosidl_generator_traits::value_to_yaml(msg.manual_resets, out);
    out << ", ";
  }

  // member: start_time
  {
    out << "start_time: ";
    to_flow_style_yaml(msg.start_time, out);
    out << ", ";
  }

  // member: end_time
  {
    out << "end_time: ";
    to_flow_style_yaml(msg.end_time, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const SystemStability & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: header
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "header:\n";
    to_block_style_yaml(msg.header, out, indentation + 2);
  }

  // member: total_runtime_hours
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "total_runtime_hours: ";
    rosidl_generator_traits::value_to_yaml(msg.total_runtime_hours, out);
    out << "\n";
  }

  // member: num_failures
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "num_failures: ";
    rosidl_generator_traits::value_to_yaml(msg.num_failures, out);
    out << "\n";
  }

  // member: mtbf_hours
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "mtbf_hours: ";
    rosidl_generator_traits::value_to_yaml(msg.mtbf_hours, out);
    out << "\n";
  }

  // member: intervention_frequency
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "intervention_frequency: ";
    rosidl_generator_traits::value_to_yaml(msg.intervention_frequency, out);
    out << "\n";
  }

  // member: software_crashes
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "software_crashes: ";
    rosidl_generator_traits::value_to_yaml(msg.software_crashes, out);
    out << "\n";
  }

  // member: hardware_failures
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "hardware_failures: ";
    rosidl_generator_traits::value_to_yaml(msg.hardware_failures, out);
    out << "\n";
  }

  // member: emergency_stops
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "emergency_stops: ";
    rosidl_generator_traits::value_to_yaml(msg.emergency_stops, out);
    out << "\n";
  }

  // member: manual_resets
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "manual_resets: ";
    rosidl_generator_traits::value_to_yaml(msg.manual_resets, out);
    out << "\n";
  }

  // member: start_time
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "start_time:\n";
    to_block_style_yaml(msg.start_time, out, indentation + 2);
  }

  // member: end_time
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "end_time:\n";
    to_block_style_yaml(msg.end_time, out, indentation + 2);
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const SystemStability & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace msg

}  // namespace dexbot_interfaces_tool

namespace rosidl_generator_traits
{

[[deprecated("use dexbot_interfaces_tool::msg::to_block_style_yaml() instead")]]
inline void to_yaml(
  const dexbot_interfaces_tool::msg::SystemStability & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_tool::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_tool::msg::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_tool::msg::SystemStability & msg)
{
  return dexbot_interfaces_tool::msg::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_tool::msg::SystemStability>()
{
  return "dexbot_interfaces_tool::msg::SystemStability";
}

template<>
inline const char * name<dexbot_interfaces_tool::msg::SystemStability>()
{
  return "dexbot_interfaces_tool/msg/SystemStability";
}

template<>
struct has_fixed_size<dexbot_interfaces_tool::msg::SystemStability>
  : std::integral_constant<bool, has_fixed_size<builtin_interfaces::msg::Time>::value && has_fixed_size<std_msgs::msg::Header>::value> {};

template<>
struct has_bounded_size<dexbot_interfaces_tool::msg::SystemStability>
  : std::integral_constant<bool, has_bounded_size<builtin_interfaces::msg::Time>::value && has_bounded_size<std_msgs::msg::Header>::value> {};

template<>
struct is_message<dexbot_interfaces_tool::msg::SystemStability>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__SYSTEM_STABILITY__TRAITS_HPP_
