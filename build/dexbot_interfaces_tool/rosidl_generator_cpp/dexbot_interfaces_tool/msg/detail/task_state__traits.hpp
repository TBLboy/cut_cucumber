// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from dexbot_interfaces_tool:msg/TaskState.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__TASK_STATE__TRAITS_HPP_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__TASK_STATE__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "dexbot_interfaces_tool/msg/detail/task_state__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__traits.hpp"
// Member 'state_entry_time'
#include "builtin_interfaces/msg/detail/time__traits.hpp"

namespace dexbot_interfaces_tool
{

namespace msg
{

inline void to_flow_style_yaml(
  const TaskState & msg,
  std::ostream & out)
{
  out << "{";
  // member: header
  {
    out << "header: ";
    to_flow_style_yaml(msg.header, out);
    out << ", ";
  }

  // member: state
  {
    out << "state: ";
    rosidl_generator_traits::value_to_yaml(msg.state, out);
    out << ", ";
  }

  // member: previous_state
  {
    out << "previous_state: ";
    rosidl_generator_traits::value_to_yaml(msg.previous_state, out);
    out << ", ";
  }

  // member: state_entry_time
  {
    out << "state_entry_time: ";
    to_flow_style_yaml(msg.state_entry_time, out);
    out << ", ";
  }

  // member: state_duration
  {
    out << "state_duration: ";
    rosidl_generator_traits::value_to_yaml(msg.state_duration, out);
    out << ", ";
  }

  // member: detection_duration
  {
    out << "detection_duration: ";
    rosidl_generator_traits::value_to_yaml(msg.detection_duration, out);
    out << ", ";
  }

  // member: grasp_planning_duration
  {
    out << "grasp_planning_duration: ";
    rosidl_generator_traits::value_to_yaml(msg.grasp_planning_duration, out);
    out << ", ";
  }

  // member: grasp_execution_duration
  {
    out << "grasp_execution_duration: ";
    rosidl_generator_traits::value_to_yaml(msg.grasp_execution_duration, out);
    out << ", ";
  }

  // member: place_planning_duration
  {
    out << "place_planning_duration: ";
    rosidl_generator_traits::value_to_yaml(msg.place_planning_duration, out);
    out << ", ";
  }

  // member: place_execution_duration
  {
    out << "place_execution_duration: ";
    rosidl_generator_traits::value_to_yaml(msg.place_execution_duration, out);
    out << ", ";
  }

  // member: task_id
  {
    out << "task_id: ";
    rosidl_generator_traits::value_to_yaml(msg.task_id, out);
    out << ", ";
  }

  // member: object_id
  {
    out << "object_id: ";
    rosidl_generator_traits::value_to_yaml(msg.object_id, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const TaskState & msg,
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

  // member: state
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "state: ";
    rosidl_generator_traits::value_to_yaml(msg.state, out);
    out << "\n";
  }

  // member: previous_state
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "previous_state: ";
    rosidl_generator_traits::value_to_yaml(msg.previous_state, out);
    out << "\n";
  }

  // member: state_entry_time
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "state_entry_time:\n";
    to_block_style_yaml(msg.state_entry_time, out, indentation + 2);
  }

  // member: state_duration
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "state_duration: ";
    rosidl_generator_traits::value_to_yaml(msg.state_duration, out);
    out << "\n";
  }

  // member: detection_duration
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "detection_duration: ";
    rosidl_generator_traits::value_to_yaml(msg.detection_duration, out);
    out << "\n";
  }

  // member: grasp_planning_duration
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "grasp_planning_duration: ";
    rosidl_generator_traits::value_to_yaml(msg.grasp_planning_duration, out);
    out << "\n";
  }

  // member: grasp_execution_duration
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "grasp_execution_duration: ";
    rosidl_generator_traits::value_to_yaml(msg.grasp_execution_duration, out);
    out << "\n";
  }

  // member: place_planning_duration
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "place_planning_duration: ";
    rosidl_generator_traits::value_to_yaml(msg.place_planning_duration, out);
    out << "\n";
  }

  // member: place_execution_duration
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "place_execution_duration: ";
    rosidl_generator_traits::value_to_yaml(msg.place_execution_duration, out);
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

  // member: object_id
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "object_id: ";
    rosidl_generator_traits::value_to_yaml(msg.object_id, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const TaskState & msg, bool use_flow_style = false)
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
  const dexbot_interfaces_tool::msg::TaskState & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_tool::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_tool::msg::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_tool::msg::TaskState & msg)
{
  return dexbot_interfaces_tool::msg::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_tool::msg::TaskState>()
{
  return "dexbot_interfaces_tool::msg::TaskState";
}

template<>
inline const char * name<dexbot_interfaces_tool::msg::TaskState>()
{
  return "dexbot_interfaces_tool/msg/TaskState";
}

template<>
struct has_fixed_size<dexbot_interfaces_tool::msg::TaskState>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<dexbot_interfaces_tool::msg::TaskState>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<dexbot_interfaces_tool::msg::TaskState>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__TASK_STATE__TRAITS_HPP_
