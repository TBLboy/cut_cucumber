// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from dexbot_interfaces_tool:msg/EndToEndTime.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__END_TO_END_TIME__TRAITS_HPP_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__END_TO_END_TIME__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "dexbot_interfaces_tool/msg/detail/end_to_end_time__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__traits.hpp"

namespace dexbot_interfaces_tool
{

namespace msg
{

inline void to_flow_style_yaml(
  const EndToEndTime & msg,
  std::ostream & out)
{
  out << "{";
  // member: header
  {
    out << "header: ";
    to_flow_style_yaml(msg.header, out);
    out << ", ";
  }

  // member: command_received_time_ns
  {
    out << "command_received_time_ns: ";
    rosidl_generator_traits::value_to_yaml(msg.command_received_time_ns, out);
    out << ", ";
  }

  // member: ready_for_next_time_ns
  {
    out << "ready_for_next_time_ns: ";
    rosidl_generator_traits::value_to_yaml(msg.ready_for_next_time_ns, out);
    out << ", ";
  }

  // member: execution_time_s
  {
    out << "execution_time_s: ";
    rosidl_generator_traits::value_to_yaml(msg.execution_time_s, out);
    out << ", ";
  }

  // member: task_id
  {
    out << "task_id: ";
    rosidl_generator_traits::value_to_yaml(msg.task_id, out);
    out << ", ";
  }

  // member: perception_time_s
  {
    out << "perception_time_s: ";
    rosidl_generator_traits::value_to_yaml(msg.perception_time_s, out);
    out << ", ";
  }

  // member: planning_time_s
  {
    out << "planning_time_s: ";
    rosidl_generator_traits::value_to_yaml(msg.planning_time_s, out);
    out << ", ";
  }

  // member: execution_time_s_detail
  {
    out << "execution_time_s_detail: ";
    rosidl_generator_traits::value_to_yaml(msg.execution_time_s_detail, out);
    out << ", ";
  }

  // member: placement_time_s
  {
    out << "placement_time_s: ";
    rosidl_generator_traits::value_to_yaml(msg.placement_time_s, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const EndToEndTime & msg,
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

  // member: command_received_time_ns
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "command_received_time_ns: ";
    rosidl_generator_traits::value_to_yaml(msg.command_received_time_ns, out);
    out << "\n";
  }

  // member: ready_for_next_time_ns
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "ready_for_next_time_ns: ";
    rosidl_generator_traits::value_to_yaml(msg.ready_for_next_time_ns, out);
    out << "\n";
  }

  // member: execution_time_s
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "execution_time_s: ";
    rosidl_generator_traits::value_to_yaml(msg.execution_time_s, out);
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

  // member: perception_time_s
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "perception_time_s: ";
    rosidl_generator_traits::value_to_yaml(msg.perception_time_s, out);
    out << "\n";
  }

  // member: planning_time_s
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "planning_time_s: ";
    rosidl_generator_traits::value_to_yaml(msg.planning_time_s, out);
    out << "\n";
  }

  // member: execution_time_s_detail
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "execution_time_s_detail: ";
    rosidl_generator_traits::value_to_yaml(msg.execution_time_s_detail, out);
    out << "\n";
  }

  // member: placement_time_s
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "placement_time_s: ";
    rosidl_generator_traits::value_to_yaml(msg.placement_time_s, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const EndToEndTime & msg, bool use_flow_style = false)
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
  const dexbot_interfaces_tool::msg::EndToEndTime & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_tool::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_tool::msg::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_tool::msg::EndToEndTime & msg)
{
  return dexbot_interfaces_tool::msg::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_tool::msg::EndToEndTime>()
{
  return "dexbot_interfaces_tool::msg::EndToEndTime";
}

template<>
inline const char * name<dexbot_interfaces_tool::msg::EndToEndTime>()
{
  return "dexbot_interfaces_tool/msg/EndToEndTime";
}

template<>
struct has_fixed_size<dexbot_interfaces_tool::msg::EndToEndTime>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<dexbot_interfaces_tool::msg::EndToEndTime>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<dexbot_interfaces_tool::msg::EndToEndTime>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__END_TO_END_TIME__TRAITS_HPP_
