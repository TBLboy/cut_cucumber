// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from dexbot_interfaces_mid:msg/ObstacleBox.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_MID__MSG__DETAIL__OBSTACLE_BOX__TRAITS_HPP_
#define DEXBOT_INTERFACES_MID__MSG__DETAIL__OBSTACLE_BOX__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "dexbot_interfaces_mid/msg/detail/obstacle_box__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__traits.hpp"

namespace dexbot_interfaces_mid
{

namespace msg
{

inline void to_flow_style_yaml(
  const ObstacleBox & msg,
  std::ostream & out)
{
  out << "{";
  // member: header
  {
    out << "header: ";
    to_flow_style_yaml(msg.header, out);
    out << ", ";
  }

  // member: valid
  {
    out << "valid: ";
    rosidl_generator_traits::value_to_yaml(msg.valid, out);
    out << ", ";
  }

  // member: min_x_m
  {
    out << "min_x_m: ";
    rosidl_generator_traits::value_to_yaml(msg.min_x_m, out);
    out << ", ";
  }

  // member: max_x_m
  {
    out << "max_x_m: ";
    rosidl_generator_traits::value_to_yaml(msg.max_x_m, out);
    out << ", ";
  }

  // member: min_y_m
  {
    out << "min_y_m: ";
    rosidl_generator_traits::value_to_yaml(msg.min_y_m, out);
    out << ", ";
  }

  // member: max_y_m
  {
    out << "max_y_m: ";
    rosidl_generator_traits::value_to_yaml(msg.max_y_m, out);
    out << ", ";
  }

  // member: min_z_m
  {
    out << "min_z_m: ";
    rosidl_generator_traits::value_to_yaml(msg.min_z_m, out);
    out << ", ";
  }

  // member: max_z_m
  {
    out << "max_z_m: ";
    rosidl_generator_traits::value_to_yaml(msg.max_z_m, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ObstacleBox & msg,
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

  // member: valid
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "valid: ";
    rosidl_generator_traits::value_to_yaml(msg.valid, out);
    out << "\n";
  }

  // member: min_x_m
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "min_x_m: ";
    rosidl_generator_traits::value_to_yaml(msg.min_x_m, out);
    out << "\n";
  }

  // member: max_x_m
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "max_x_m: ";
    rosidl_generator_traits::value_to_yaml(msg.max_x_m, out);
    out << "\n";
  }

  // member: min_y_m
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "min_y_m: ";
    rosidl_generator_traits::value_to_yaml(msg.min_y_m, out);
    out << "\n";
  }

  // member: max_y_m
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "max_y_m: ";
    rosidl_generator_traits::value_to_yaml(msg.max_y_m, out);
    out << "\n";
  }

  // member: min_z_m
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "min_z_m: ";
    rosidl_generator_traits::value_to_yaml(msg.min_z_m, out);
    out << "\n";
  }

  // member: max_z_m
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "max_z_m: ";
    rosidl_generator_traits::value_to_yaml(msg.max_z_m, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ObstacleBox & msg, bool use_flow_style = false)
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

}  // namespace dexbot_interfaces_mid

namespace rosidl_generator_traits
{

[[deprecated("use dexbot_interfaces_mid::msg::to_block_style_yaml() instead")]]
inline void to_yaml(
  const dexbot_interfaces_mid::msg::ObstacleBox & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_mid::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_mid::msg::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_mid::msg::ObstacleBox & msg)
{
  return dexbot_interfaces_mid::msg::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_mid::msg::ObstacleBox>()
{
  return "dexbot_interfaces_mid::msg::ObstacleBox";
}

template<>
inline const char * name<dexbot_interfaces_mid::msg::ObstacleBox>()
{
  return "dexbot_interfaces_mid/msg/ObstacleBox";
}

template<>
struct has_fixed_size<dexbot_interfaces_mid::msg::ObstacleBox>
  : std::integral_constant<bool, has_fixed_size<std_msgs::msg::Header>::value> {};

template<>
struct has_bounded_size<dexbot_interfaces_mid::msg::ObstacleBox>
  : std::integral_constant<bool, has_bounded_size<std_msgs::msg::Header>::value> {};

template<>
struct is_message<dexbot_interfaces_mid::msg::ObstacleBox>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // DEXBOT_INTERFACES_MID__MSG__DETAIL__OBSTACLE_BOX__TRAITS_HPP_
