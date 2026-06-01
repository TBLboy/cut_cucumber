// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from dexbot_interfaces_mid:msg/GraspResult.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_MID__MSG__DETAIL__GRASP_RESULT__TRAITS_HPP_
#define DEXBOT_INTERFACES_MID__MSG__DETAIL__GRASP_RESULT__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "dexbot_interfaces_mid/msg/detail/grasp_result__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__traits.hpp"
// Member 'start_time'
// Member 'end_time'
#include "builtin_interfaces/msg/detail/time__traits.hpp"
// Member 'target_pose'
// Member 'actual_pose'
#include "geometry_msgs/msg/detail/pose__traits.hpp"

namespace dexbot_interfaces_mid
{

namespace msg
{

inline void to_flow_style_yaml(
  const GraspResult & msg,
  std::ostream & out)
{
  out << "{";
  // member: header
  {
    out << "header: ";
    to_flow_style_yaml(msg.header, out);
    out << ", ";
  }

  // member: success
  {
    out << "success: ";
    rosidl_generator_traits::value_to_yaml(msg.success, out);
    out << ", ";
  }

  // member: failure_type
  {
    out << "failure_type: ";
    rosidl_generator_traits::value_to_yaml(msg.failure_type, out);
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
    out << ", ";
  }

  // member: target_pose
  {
    out << "target_pose: ";
    to_flow_style_yaml(msg.target_pose, out);
    out << ", ";
  }

  // member: actual_pose
  {
    out << "actual_pose: ";
    to_flow_style_yaml(msg.actual_pose, out);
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
  const GraspResult & msg,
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

  // member: success
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "success: ";
    rosidl_generator_traits::value_to_yaml(msg.success, out);
    out << "\n";
  }

  // member: failure_type
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "failure_type: ";
    rosidl_generator_traits::value_to_yaml(msg.failure_type, out);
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

  // member: target_pose
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "target_pose:\n";
    to_block_style_yaml(msg.target_pose, out, indentation + 2);
  }

  // member: actual_pose
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "actual_pose:\n";
    to_block_style_yaml(msg.actual_pose, out, indentation + 2);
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

inline std::string to_yaml(const GraspResult & msg, bool use_flow_style = false)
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
  const dexbot_interfaces_mid::msg::GraspResult & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_mid::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_mid::msg::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_mid::msg::GraspResult & msg)
{
  return dexbot_interfaces_mid::msg::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_mid::msg::GraspResult>()
{
  return "dexbot_interfaces_mid::msg::GraspResult";
}

template<>
inline const char * name<dexbot_interfaces_mid::msg::GraspResult>()
{
  return "dexbot_interfaces_mid/msg/GraspResult";
}

template<>
struct has_fixed_size<dexbot_interfaces_mid::msg::GraspResult>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<dexbot_interfaces_mid::msg::GraspResult>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<dexbot_interfaces_mid::msg::GraspResult>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // DEXBOT_INTERFACES_MID__MSG__DETAIL__GRASP_RESULT__TRAITS_HPP_
