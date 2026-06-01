// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from dexbot_interfaces_tool:msg/GraspSuccessRate.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__GRASP_SUCCESS_RATE__TRAITS_HPP_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__GRASP_SUCCESS_RATE__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "dexbot_interfaces_tool/msg/detail/grasp_success_rate__struct.hpp"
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
  const GraspSuccessRate & msg,
  std::ostream & out)
{
  out << "{";
  // member: header
  {
    out << "header: ";
    to_flow_style_yaml(msg.header, out);
    out << ", ";
  }

  // member: total_attempts
  {
    out << "total_attempts: ";
    rosidl_generator_traits::value_to_yaml(msg.total_attempts, out);
    out << ", ";
  }

  // member: successful_grasps
  {
    out << "successful_grasps: ";
    rosidl_generator_traits::value_to_yaml(msg.successful_grasps, out);
    out << ", ";
  }

  // member: failed_grasps
  {
    out << "failed_grasps: ";
    rosidl_generator_traits::value_to_yaml(msg.failed_grasps, out);
    out << ", ";
  }

  // member: missed_grasps
  {
    out << "missed_grasps: ";
    rosidl_generator_traits::value_to_yaml(msg.missed_grasps, out);
    out << ", ";
  }

  // member: drops
  {
    out << "drops: ";
    rosidl_generator_traits::value_to_yaml(msg.drops, out);
    out << ", ";
  }

  // member: damages
  {
    out << "damages: ";
    rosidl_generator_traits::value_to_yaml(msg.damages, out);
    out << ", ";
  }

  // member: placement_errors
  {
    out << "placement_errors: ";
    rosidl_generator_traits::value_to_yaml(msg.placement_errors, out);
    out << ", ";
  }

  // member: success_rate
  {
    out << "success_rate: ";
    rosidl_generator_traits::value_to_yaml(msg.success_rate, out);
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
  const GraspSuccessRate & msg,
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

  // member: total_attempts
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "total_attempts: ";
    rosidl_generator_traits::value_to_yaml(msg.total_attempts, out);
    out << "\n";
  }

  // member: successful_grasps
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "successful_grasps: ";
    rosidl_generator_traits::value_to_yaml(msg.successful_grasps, out);
    out << "\n";
  }

  // member: failed_grasps
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "failed_grasps: ";
    rosidl_generator_traits::value_to_yaml(msg.failed_grasps, out);
    out << "\n";
  }

  // member: missed_grasps
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "missed_grasps: ";
    rosidl_generator_traits::value_to_yaml(msg.missed_grasps, out);
    out << "\n";
  }

  // member: drops
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "drops: ";
    rosidl_generator_traits::value_to_yaml(msg.drops, out);
    out << "\n";
  }

  // member: damages
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "damages: ";
    rosidl_generator_traits::value_to_yaml(msg.damages, out);
    out << "\n";
  }

  // member: placement_errors
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "placement_errors: ";
    rosidl_generator_traits::value_to_yaml(msg.placement_errors, out);
    out << "\n";
  }

  // member: success_rate
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "success_rate: ";
    rosidl_generator_traits::value_to_yaml(msg.success_rate, out);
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

inline std::string to_yaml(const GraspSuccessRate & msg, bool use_flow_style = false)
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
  const dexbot_interfaces_tool::msg::GraspSuccessRate & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_tool::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_tool::msg::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_tool::msg::GraspSuccessRate & msg)
{
  return dexbot_interfaces_tool::msg::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_tool::msg::GraspSuccessRate>()
{
  return "dexbot_interfaces_tool::msg::GraspSuccessRate";
}

template<>
inline const char * name<dexbot_interfaces_tool::msg::GraspSuccessRate>()
{
  return "dexbot_interfaces_tool/msg/GraspSuccessRate";
}

template<>
struct has_fixed_size<dexbot_interfaces_tool::msg::GraspSuccessRate>
  : std::integral_constant<bool, has_fixed_size<builtin_interfaces::msg::Time>::value && has_fixed_size<std_msgs::msg::Header>::value> {};

template<>
struct has_bounded_size<dexbot_interfaces_tool::msg::GraspSuccessRate>
  : std::integral_constant<bool, has_bounded_size<builtin_interfaces::msg::Time>::value && has_bounded_size<std_msgs::msg::Header>::value> {};

template<>
struct is_message<dexbot_interfaces_tool::msg::GraspSuccessRate>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__GRASP_SUCCESS_RATE__TRAITS_HPP_
