// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from dexbot_interfaces_tool:msg/TrajectorySmoothness.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__TRAJECTORY_SMOOTHNESS__TRAITS_HPP_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__TRAJECTORY_SMOOTHNESS__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "dexbot_interfaces_tool/msg/detail/trajectory_smoothness__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__traits.hpp"

namespace dexbot_interfaces_tool
{

namespace msg
{

inline void to_flow_style_yaml(
  const TrajectorySmoothness & msg,
  std::ostream & out)
{
  out << "{";
  // member: header
  {
    out << "header: ";
    to_flow_style_yaml(msg.header, out);
    out << ", ";
  }

  // member: jerk_rms
  {
    out << "jerk_rms: ";
    rosidl_generator_traits::value_to_yaml(msg.jerk_rms, out);
    out << ", ";
  }

  // member: num_samples
  {
    out << "num_samples: ";
    rosidl_generator_traits::value_to_yaml(msg.num_samples, out);
    out << ", ";
  }

  // member: sampling_interval_s
  {
    out << "sampling_interval_s: ";
    rosidl_generator_traits::value_to_yaml(msg.sampling_interval_s, out);
    out << ", ";
  }

  // member: trajectory_id
  {
    out << "trajectory_id: ";
    rosidl_generator_traits::value_to_yaml(msg.trajectory_id, out);
    out << ", ";
  }

  // member: max_jerk
  {
    out << "max_jerk: ";
    rosidl_generator_traits::value_to_yaml(msg.max_jerk, out);
    out << ", ";
  }

  // member: mean_jerk
  {
    out << "mean_jerk: ";
    rosidl_generator_traits::value_to_yaml(msg.mean_jerk, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const TrajectorySmoothness & msg,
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

  // member: jerk_rms
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "jerk_rms: ";
    rosidl_generator_traits::value_to_yaml(msg.jerk_rms, out);
    out << "\n";
  }

  // member: num_samples
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "num_samples: ";
    rosidl_generator_traits::value_to_yaml(msg.num_samples, out);
    out << "\n";
  }

  // member: sampling_interval_s
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "sampling_interval_s: ";
    rosidl_generator_traits::value_to_yaml(msg.sampling_interval_s, out);
    out << "\n";
  }

  // member: trajectory_id
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "trajectory_id: ";
    rosidl_generator_traits::value_to_yaml(msg.trajectory_id, out);
    out << "\n";
  }

  // member: max_jerk
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "max_jerk: ";
    rosidl_generator_traits::value_to_yaml(msg.max_jerk, out);
    out << "\n";
  }

  // member: mean_jerk
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "mean_jerk: ";
    rosidl_generator_traits::value_to_yaml(msg.mean_jerk, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const TrajectorySmoothness & msg, bool use_flow_style = false)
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
  const dexbot_interfaces_tool::msg::TrajectorySmoothness & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_tool::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_tool::msg::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_tool::msg::TrajectorySmoothness & msg)
{
  return dexbot_interfaces_tool::msg::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_tool::msg::TrajectorySmoothness>()
{
  return "dexbot_interfaces_tool::msg::TrajectorySmoothness";
}

template<>
inline const char * name<dexbot_interfaces_tool::msg::TrajectorySmoothness>()
{
  return "dexbot_interfaces_tool/msg/TrajectorySmoothness";
}

template<>
struct has_fixed_size<dexbot_interfaces_tool::msg::TrajectorySmoothness>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<dexbot_interfaces_tool::msg::TrajectorySmoothness>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<dexbot_interfaces_tool::msg::TrajectorySmoothness>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__TRAJECTORY_SMOOTHNESS__TRAITS_HPP_
