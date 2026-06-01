// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from dexbot_interfaces_tool:msg/FruitLossRate.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__FRUIT_LOSS_RATE__TRAITS_HPP_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__FRUIT_LOSS_RATE__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "dexbot_interfaces_tool/msg/detail/fruit_loss_rate__struct.hpp"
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
  const FruitLossRate & msg,
  std::ostream & out)
{
  out << "{";
  // member: header
  {
    out << "header: ";
    to_flow_style_yaml(msg.header, out);
    out << ", ";
  }

  // member: total_fruits
  {
    out << "total_fruits: ";
    rosidl_generator_traits::value_to_yaml(msg.total_fruits, out);
    out << ", ";
  }

  // member: damaged_fruits
  {
    out << "damaged_fruits: ";
    rosidl_generator_traits::value_to_yaml(msg.damaged_fruits, out);
    out << ", ";
  }

  // member: crushed_fruits
  {
    out << "crushed_fruits: ";
    rosidl_generator_traits::value_to_yaml(msg.crushed_fruits, out);
    out << ", ";
  }

  // member: dropped_fruits
  {
    out << "dropped_fruits: ";
    rosidl_generator_traits::value_to_yaml(msg.dropped_fruits, out);
    out << ", ";
  }

  // member: loss_rate
  {
    out << "loss_rate: ";
    rosidl_generator_traits::value_to_yaml(msg.loss_rate, out);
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
  const FruitLossRate & msg,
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

  // member: total_fruits
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "total_fruits: ";
    rosidl_generator_traits::value_to_yaml(msg.total_fruits, out);
    out << "\n";
  }

  // member: damaged_fruits
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "damaged_fruits: ";
    rosidl_generator_traits::value_to_yaml(msg.damaged_fruits, out);
    out << "\n";
  }

  // member: crushed_fruits
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "crushed_fruits: ";
    rosidl_generator_traits::value_to_yaml(msg.crushed_fruits, out);
    out << "\n";
  }

  // member: dropped_fruits
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "dropped_fruits: ";
    rosidl_generator_traits::value_to_yaml(msg.dropped_fruits, out);
    out << "\n";
  }

  // member: loss_rate
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "loss_rate: ";
    rosidl_generator_traits::value_to_yaml(msg.loss_rate, out);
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

inline std::string to_yaml(const FruitLossRate & msg, bool use_flow_style = false)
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
  const dexbot_interfaces_tool::msg::FruitLossRate & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_tool::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_tool::msg::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_tool::msg::FruitLossRate & msg)
{
  return dexbot_interfaces_tool::msg::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_tool::msg::FruitLossRate>()
{
  return "dexbot_interfaces_tool::msg::FruitLossRate";
}

template<>
inline const char * name<dexbot_interfaces_tool::msg::FruitLossRate>()
{
  return "dexbot_interfaces_tool/msg/FruitLossRate";
}

template<>
struct has_fixed_size<dexbot_interfaces_tool::msg::FruitLossRate>
  : std::integral_constant<bool, has_fixed_size<builtin_interfaces::msg::Time>::value && has_fixed_size<std_msgs::msg::Header>::value> {};

template<>
struct has_bounded_size<dexbot_interfaces_tool::msg::FruitLossRate>
  : std::integral_constant<bool, has_bounded_size<builtin_interfaces::msg::Time>::value && has_bounded_size<std_msgs::msg::Header>::value> {};

template<>
struct is_message<dexbot_interfaces_tool::msg::FruitLossRate>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__FRUIT_LOSS_RATE__TRAITS_HPP_
