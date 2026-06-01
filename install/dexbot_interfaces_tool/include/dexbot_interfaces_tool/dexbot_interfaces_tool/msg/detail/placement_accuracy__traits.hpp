// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from dexbot_interfaces_tool:msg/PlacementAccuracy.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PLACEMENT_ACCURACY__TRAITS_HPP_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PLACEMENT_ACCURACY__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "dexbot_interfaces_tool/msg/detail/placement_accuracy__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__traits.hpp"
// Member 'target_position'
// Member 'actual_position'
#include "geometry_msgs/msg/detail/point__traits.hpp"

namespace dexbot_interfaces_tool
{

namespace msg
{

inline void to_flow_style_yaml(
  const PlacementAccuracy & msg,
  std::ostream & out)
{
  out << "{";
  // member: header
  {
    out << "header: ";
    to_flow_style_yaml(msg.header, out);
    out << ", ";
  }

  // member: target_position
  {
    out << "target_position: ";
    to_flow_style_yaml(msg.target_position, out);
    out << ", ";
  }

  // member: actual_position
  {
    out << "actual_position: ";
    to_flow_style_yaml(msg.actual_position, out);
    out << ", ";
  }

  // member: position_error_m
  {
    out << "position_error_m: ";
    rosidl_generator_traits::value_to_yaml(msg.position_error_m, out);
    out << ", ";
  }

  // member: target_angle_rad
  {
    out << "target_angle_rad: ";
    rosidl_generator_traits::value_to_yaml(msg.target_angle_rad, out);
    out << ", ";
  }

  // member: actual_angle_rad
  {
    out << "actual_angle_rad: ";
    rosidl_generator_traits::value_to_yaml(msg.actual_angle_rad, out);
    out << ", ";
  }

  // member: angle_error_rad
  {
    out << "angle_error_rad: ";
    rosidl_generator_traits::value_to_yaml(msg.angle_error_rad, out);
    out << ", ";
  }

  // member: angle_error_deg
  {
    out << "angle_error_deg: ";
    rosidl_generator_traits::value_to_yaml(msg.angle_error_deg, out);
    out << ", ";
  }

  // member: meets_threshold
  {
    out << "meets_threshold: ";
    rosidl_generator_traits::value_to_yaml(msg.meets_threshold, out);
    out << ", ";
  }

  // member: task_id
  {
    out << "task_id: ";
    rosidl_generator_traits::value_to_yaml(msg.task_id, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const PlacementAccuracy & msg,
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

  // member: target_position
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "target_position:\n";
    to_block_style_yaml(msg.target_position, out, indentation + 2);
  }

  // member: actual_position
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "actual_position:\n";
    to_block_style_yaml(msg.actual_position, out, indentation + 2);
  }

  // member: position_error_m
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "position_error_m: ";
    rosidl_generator_traits::value_to_yaml(msg.position_error_m, out);
    out << "\n";
  }

  // member: target_angle_rad
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "target_angle_rad: ";
    rosidl_generator_traits::value_to_yaml(msg.target_angle_rad, out);
    out << "\n";
  }

  // member: actual_angle_rad
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "actual_angle_rad: ";
    rosidl_generator_traits::value_to_yaml(msg.actual_angle_rad, out);
    out << "\n";
  }

  // member: angle_error_rad
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "angle_error_rad: ";
    rosidl_generator_traits::value_to_yaml(msg.angle_error_rad, out);
    out << "\n";
  }

  // member: angle_error_deg
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "angle_error_deg: ";
    rosidl_generator_traits::value_to_yaml(msg.angle_error_deg, out);
    out << "\n";
  }

  // member: meets_threshold
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "meets_threshold: ";
    rosidl_generator_traits::value_to_yaml(msg.meets_threshold, out);
    out << "\n";
  }

  // member: task_id
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "task_id: ";
    rosidl_generator_traits::value_to_yaml(msg.task_id, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const PlacementAccuracy & msg, bool use_flow_style = false)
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
  const dexbot_interfaces_tool::msg::PlacementAccuracy & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_tool::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_tool::msg::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_tool::msg::PlacementAccuracy & msg)
{
  return dexbot_interfaces_tool::msg::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_tool::msg::PlacementAccuracy>()
{
  return "dexbot_interfaces_tool::msg::PlacementAccuracy";
}

template<>
inline const char * name<dexbot_interfaces_tool::msg::PlacementAccuracy>()
{
  return "dexbot_interfaces_tool/msg/PlacementAccuracy";
}

template<>
struct has_fixed_size<dexbot_interfaces_tool::msg::PlacementAccuracy>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<dexbot_interfaces_tool::msg::PlacementAccuracy>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<dexbot_interfaces_tool::msg::PlacementAccuracy>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PLACEMENT_ACCURACY__TRAITS_HPP_
