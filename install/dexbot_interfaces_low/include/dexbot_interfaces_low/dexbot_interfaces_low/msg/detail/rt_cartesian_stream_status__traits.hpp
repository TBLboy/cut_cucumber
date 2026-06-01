// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from dexbot_interfaces_low:msg/RtCartesianStreamStatus.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__MSG__DETAIL__RT_CARTESIAN_STREAM_STATUS__TRAITS_HPP_
#define DEXBOT_INTERFACES_LOW__MSG__DETAIL__RT_CARTESIAN_STREAM_STATUS__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "dexbot_interfaces_low/msg/detail/rt_cartesian_stream_status__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__traits.hpp"
// Member 'target_pose'
#include "geometry_msgs/msg/detail/pose__traits.hpp"

namespace dexbot_interfaces_low
{

namespace msg
{

inline void to_flow_style_yaml(
  const RtCartesianStreamStatus & msg,
  std::ostream & out)
{
  out << "{";
  // member: header
  {
    out << "header: ";
    to_flow_style_yaml(msg.header, out);
    out << ", ";
  }

  // member: active
  {
    out << "active: ";
    rosidl_generator_traits::value_to_yaml(msg.active, out);
    out << ", ";
  }

  // member: state
  {
    out << "state: ";
    rosidl_generator_traits::value_to_yaml(msg.state, out);
    out << ", ";
  }

  // member: use_impedance
  {
    out << "use_impedance: ";
    rosidl_generator_traits::value_to_yaml(msg.use_impedance, out);
    out << ", ";
  }

  // member: position_only
  {
    out << "position_only: ";
    rosidl_generator_traits::value_to_yaml(msg.position_only, out);
    out << ", ";
  }

  // member: timed_out
  {
    out << "timed_out: ";
    rosidl_generator_traits::value_to_yaml(msg.timed_out, out);
    out << ", ";
  }

  // member: timeout_ms
  {
    out << "timeout_ms: ";
    rosidl_generator_traits::value_to_yaml(msg.timeout_ms, out);
    out << ", ";
  }

  // member: last_target_age_ms
  {
    out << "last_target_age_ms: ";
    rosidl_generator_traits::value_to_yaml(msg.last_target_age_ms, out);
    out << ", ";
  }

  // member: target_pose
  {
    out << "target_pose: ";
    to_flow_style_yaml(msg.target_pose, out);
    out << ", ";
  }

  // member: message
  {
    out << "message: ";
    rosidl_generator_traits::value_to_yaml(msg.message, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const RtCartesianStreamStatus & msg,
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

  // member: active
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "active: ";
    rosidl_generator_traits::value_to_yaml(msg.active, out);
    out << "\n";
  }

  // member: state
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "state: ";
    rosidl_generator_traits::value_to_yaml(msg.state, out);
    out << "\n";
  }

  // member: use_impedance
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "use_impedance: ";
    rosidl_generator_traits::value_to_yaml(msg.use_impedance, out);
    out << "\n";
  }

  // member: position_only
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "position_only: ";
    rosidl_generator_traits::value_to_yaml(msg.position_only, out);
    out << "\n";
  }

  // member: timed_out
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "timed_out: ";
    rosidl_generator_traits::value_to_yaml(msg.timed_out, out);
    out << "\n";
  }

  // member: timeout_ms
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "timeout_ms: ";
    rosidl_generator_traits::value_to_yaml(msg.timeout_ms, out);
    out << "\n";
  }

  // member: last_target_age_ms
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "last_target_age_ms: ";
    rosidl_generator_traits::value_to_yaml(msg.last_target_age_ms, out);
    out << "\n";
  }

  // member: target_pose
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "target_pose:\n";
    to_block_style_yaml(msg.target_pose, out, indentation + 2);
  }

  // member: message
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "message: ";
    rosidl_generator_traits::value_to_yaml(msg.message, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const RtCartesianStreamStatus & msg, bool use_flow_style = false)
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

}  // namespace dexbot_interfaces_low

namespace rosidl_generator_traits
{

[[deprecated("use dexbot_interfaces_low::msg::to_block_style_yaml() instead")]]
inline void to_yaml(
  const dexbot_interfaces_low::msg::RtCartesianStreamStatus & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_low::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_low::msg::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_low::msg::RtCartesianStreamStatus & msg)
{
  return dexbot_interfaces_low::msg::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_low::msg::RtCartesianStreamStatus>()
{
  return "dexbot_interfaces_low::msg::RtCartesianStreamStatus";
}

template<>
inline const char * name<dexbot_interfaces_low::msg::RtCartesianStreamStatus>()
{
  return "dexbot_interfaces_low/msg/RtCartesianStreamStatus";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::msg::RtCartesianStreamStatus>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<dexbot_interfaces_low::msg::RtCartesianStreamStatus>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<dexbot_interfaces_low::msg::RtCartesianStreamStatus>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // DEXBOT_INTERFACES_LOW__MSG__DETAIL__RT_CARTESIAN_STREAM_STATUS__TRAITS_HPP_
