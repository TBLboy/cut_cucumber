// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from cuttofo_lbot_interfaces:action/ExecuteKnifeCut.idl
// generated code does not contain a copyright notice

#ifndef CUTTOFO_LBOT_INTERFACES__ACTION__DETAIL__EXECUTE_KNIFE_CUT__TRAITS_HPP_
#define CUTTOFO_LBOT_INTERFACES__ACTION__DETAIL__EXECUTE_KNIFE_CUT__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "cuttofo_lbot_interfaces/action/detail/execute_knife_cut__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace cuttofo_lbot_interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const ExecuteKnifeCut_Goal & msg,
  std::ostream & out)
{
  out << "{";
  // member: phase_name
  {
    out << "phase_name: ";
    rosidl_generator_traits::value_to_yaml(msg.phase_name, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ExecuteKnifeCut_Goal & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: phase_name
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "phase_name: ";
    rosidl_generator_traits::value_to_yaml(msg.phase_name, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ExecuteKnifeCut_Goal & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace action

}  // namespace cuttofo_lbot_interfaces

namespace rosidl_generator_traits
{

[[deprecated("use cuttofo_lbot_interfaces::action::to_block_style_yaml() instead")]]
inline void to_yaml(
  const cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Goal & msg,
  std::ostream & out, size_t indentation = 0)
{
  cuttofo_lbot_interfaces::action::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use cuttofo_lbot_interfaces::action::to_yaml() instead")]]
inline std::string to_yaml(const cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Goal & msg)
{
  return cuttofo_lbot_interfaces::action::to_yaml(msg);
}

template<>
inline const char * data_type<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Goal>()
{
  return "cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Goal";
}

template<>
inline const char * name<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Goal>()
{
  return "cuttofo_lbot_interfaces/action/ExecuteKnifeCut_Goal";
}

template<>
struct has_fixed_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Goal>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Goal>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Goal>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace cuttofo_lbot_interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const ExecuteKnifeCut_Result & msg,
  std::ostream & out)
{
  out << "{";
  // member: success
  {
    out << "success: ";
    rosidl_generator_traits::value_to_yaml(msg.success, out);
    out << ", ";
  }

  // member: message
  {
    out << "message: ";
    rosidl_generator_traits::value_to_yaml(msg.message, out);
    out << ", ";
  }

  // member: executed_waypoints
  {
    out << "executed_waypoints: ";
    rosidl_generator_traits::value_to_yaml(msg.executed_waypoints, out);
    out << ", ";
  }

  // member: elapsed_s
  {
    out << "elapsed_s: ";
    rosidl_generator_traits::value_to_yaml(msg.elapsed_s, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ExecuteKnifeCut_Result & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: success
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "success: ";
    rosidl_generator_traits::value_to_yaml(msg.success, out);
    out << "\n";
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

  // member: executed_waypoints
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "executed_waypoints: ";
    rosidl_generator_traits::value_to_yaml(msg.executed_waypoints, out);
    out << "\n";
  }

  // member: elapsed_s
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "elapsed_s: ";
    rosidl_generator_traits::value_to_yaml(msg.elapsed_s, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ExecuteKnifeCut_Result & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace action

}  // namespace cuttofo_lbot_interfaces

namespace rosidl_generator_traits
{

[[deprecated("use cuttofo_lbot_interfaces::action::to_block_style_yaml() instead")]]
inline void to_yaml(
  const cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Result & msg,
  std::ostream & out, size_t indentation = 0)
{
  cuttofo_lbot_interfaces::action::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use cuttofo_lbot_interfaces::action::to_yaml() instead")]]
inline std::string to_yaml(const cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Result & msg)
{
  return cuttofo_lbot_interfaces::action::to_yaml(msg);
}

template<>
inline const char * data_type<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Result>()
{
  return "cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Result";
}

template<>
inline const char * name<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Result>()
{
  return "cuttofo_lbot_interfaces/action/ExecuteKnifeCut_Result";
}

template<>
struct has_fixed_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Result>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Result>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Result>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace cuttofo_lbot_interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const ExecuteKnifeCut_Feedback & msg,
  std::ostream & out)
{
  out << "{";
  // member: current_phase
  {
    out << "current_phase: ";
    rosidl_generator_traits::value_to_yaml(msg.current_phase, out);
    out << ", ";
  }

  // member: progress
  {
    out << "progress: ";
    rosidl_generator_traits::value_to_yaml(msg.progress, out);
    out << ", ";
  }

  // member: waypoint_index
  {
    out << "waypoint_index: ";
    rosidl_generator_traits::value_to_yaml(msg.waypoint_index, out);
    out << ", ";
  }

  // member: waypoint_count
  {
    out << "waypoint_count: ";
    rosidl_generator_traits::value_to_yaml(msg.waypoint_count, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ExecuteKnifeCut_Feedback & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: current_phase
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "current_phase: ";
    rosidl_generator_traits::value_to_yaml(msg.current_phase, out);
    out << "\n";
  }

  // member: progress
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "progress: ";
    rosidl_generator_traits::value_to_yaml(msg.progress, out);
    out << "\n";
  }

  // member: waypoint_index
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "waypoint_index: ";
    rosidl_generator_traits::value_to_yaml(msg.waypoint_index, out);
    out << "\n";
  }

  // member: waypoint_count
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "waypoint_count: ";
    rosidl_generator_traits::value_to_yaml(msg.waypoint_count, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ExecuteKnifeCut_Feedback & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace action

}  // namespace cuttofo_lbot_interfaces

namespace rosidl_generator_traits
{

[[deprecated("use cuttofo_lbot_interfaces::action::to_block_style_yaml() instead")]]
inline void to_yaml(
  const cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Feedback & msg,
  std::ostream & out, size_t indentation = 0)
{
  cuttofo_lbot_interfaces::action::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use cuttofo_lbot_interfaces::action::to_yaml() instead")]]
inline std::string to_yaml(const cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Feedback & msg)
{
  return cuttofo_lbot_interfaces::action::to_yaml(msg);
}

template<>
inline const char * data_type<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Feedback>()
{
  return "cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Feedback";
}

template<>
inline const char * name<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Feedback>()
{
  return "cuttofo_lbot_interfaces/action/ExecuteKnifeCut_Feedback";
}

template<>
struct has_fixed_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Feedback>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Feedback>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Feedback>
  : std::true_type {};

}  // namespace rosidl_generator_traits

// Include directives for member types
// Member 'goal_id'
#include "unique_identifier_msgs/msg/detail/uuid__traits.hpp"
// Member 'goal'
#include "cuttofo_lbot_interfaces/action/detail/execute_knife_cut__traits.hpp"

namespace cuttofo_lbot_interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const ExecuteKnifeCut_SendGoal_Request & msg,
  std::ostream & out)
{
  out << "{";
  // member: goal_id
  {
    out << "goal_id: ";
    to_flow_style_yaml(msg.goal_id, out);
    out << ", ";
  }

  // member: goal
  {
    out << "goal: ";
    to_flow_style_yaml(msg.goal, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ExecuteKnifeCut_SendGoal_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: goal_id
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "goal_id:\n";
    to_block_style_yaml(msg.goal_id, out, indentation + 2);
  }

  // member: goal
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "goal:\n";
    to_block_style_yaml(msg.goal, out, indentation + 2);
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ExecuteKnifeCut_SendGoal_Request & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace action

}  // namespace cuttofo_lbot_interfaces

namespace rosidl_generator_traits
{

[[deprecated("use cuttofo_lbot_interfaces::action::to_block_style_yaml() instead")]]
inline void to_yaml(
  const cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  cuttofo_lbot_interfaces::action::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use cuttofo_lbot_interfaces::action::to_yaml() instead")]]
inline std::string to_yaml(const cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Request & msg)
{
  return cuttofo_lbot_interfaces::action::to_yaml(msg);
}

template<>
inline const char * data_type<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Request>()
{
  return "cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Request";
}

template<>
inline const char * name<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Request>()
{
  return "cuttofo_lbot_interfaces/action/ExecuteKnifeCut_SendGoal_Request";
}

template<>
struct has_fixed_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Request>
  : std::integral_constant<bool, has_fixed_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Goal>::value && has_fixed_size<unique_identifier_msgs::msg::UUID>::value> {};

template<>
struct has_bounded_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Request>
  : std::integral_constant<bool, has_bounded_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Goal>::value && has_bounded_size<unique_identifier_msgs::msg::UUID>::value> {};

template<>
struct is_message<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Request>
  : std::true_type {};

}  // namespace rosidl_generator_traits

// Include directives for member types
// Member 'stamp'
#include "builtin_interfaces/msg/detail/time__traits.hpp"

namespace cuttofo_lbot_interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const ExecuteKnifeCut_SendGoal_Response & msg,
  std::ostream & out)
{
  out << "{";
  // member: accepted
  {
    out << "accepted: ";
    rosidl_generator_traits::value_to_yaml(msg.accepted, out);
    out << ", ";
  }

  // member: stamp
  {
    out << "stamp: ";
    to_flow_style_yaml(msg.stamp, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ExecuteKnifeCut_SendGoal_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: accepted
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "accepted: ";
    rosidl_generator_traits::value_to_yaml(msg.accepted, out);
    out << "\n";
  }

  // member: stamp
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "stamp:\n";
    to_block_style_yaml(msg.stamp, out, indentation + 2);
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ExecuteKnifeCut_SendGoal_Response & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace action

}  // namespace cuttofo_lbot_interfaces

namespace rosidl_generator_traits
{

[[deprecated("use cuttofo_lbot_interfaces::action::to_block_style_yaml() instead")]]
inline void to_yaml(
  const cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  cuttofo_lbot_interfaces::action::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use cuttofo_lbot_interfaces::action::to_yaml() instead")]]
inline std::string to_yaml(const cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Response & msg)
{
  return cuttofo_lbot_interfaces::action::to_yaml(msg);
}

template<>
inline const char * data_type<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Response>()
{
  return "cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Response";
}

template<>
inline const char * name<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Response>()
{
  return "cuttofo_lbot_interfaces/action/ExecuteKnifeCut_SendGoal_Response";
}

template<>
struct has_fixed_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Response>
  : std::integral_constant<bool, has_fixed_size<builtin_interfaces::msg::Time>::value> {};

template<>
struct has_bounded_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Response>
  : std::integral_constant<bool, has_bounded_size<builtin_interfaces::msg::Time>::value> {};

template<>
struct is_message<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Response>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace rosidl_generator_traits
{

template<>
inline const char * data_type<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal>()
{
  return "cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal";
}

template<>
inline const char * name<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal>()
{
  return "cuttofo_lbot_interfaces/action/ExecuteKnifeCut_SendGoal";
}

template<>
struct has_fixed_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal>
  : std::integral_constant<
    bool,
    has_fixed_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Request>::value &&
    has_fixed_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Response>::value
  >
{
};

template<>
struct has_bounded_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal>
  : std::integral_constant<
    bool,
    has_bounded_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Request>::value &&
    has_bounded_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Response>::value
  >
{
};

template<>
struct is_service<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal>
  : std::true_type
{
};

template<>
struct is_service_request<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Request>
  : std::true_type
{
};

template<>
struct is_service_response<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Response>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits

// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__traits.hpp"

namespace cuttofo_lbot_interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const ExecuteKnifeCut_GetResult_Request & msg,
  std::ostream & out)
{
  out << "{";
  // member: goal_id
  {
    out << "goal_id: ";
    to_flow_style_yaml(msg.goal_id, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ExecuteKnifeCut_GetResult_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: goal_id
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "goal_id:\n";
    to_block_style_yaml(msg.goal_id, out, indentation + 2);
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ExecuteKnifeCut_GetResult_Request & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace action

}  // namespace cuttofo_lbot_interfaces

namespace rosidl_generator_traits
{

[[deprecated("use cuttofo_lbot_interfaces::action::to_block_style_yaml() instead")]]
inline void to_yaml(
  const cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  cuttofo_lbot_interfaces::action::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use cuttofo_lbot_interfaces::action::to_yaml() instead")]]
inline std::string to_yaml(const cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Request & msg)
{
  return cuttofo_lbot_interfaces::action::to_yaml(msg);
}

template<>
inline const char * data_type<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Request>()
{
  return "cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Request";
}

template<>
inline const char * name<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Request>()
{
  return "cuttofo_lbot_interfaces/action/ExecuteKnifeCut_GetResult_Request";
}

template<>
struct has_fixed_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Request>
  : std::integral_constant<bool, has_fixed_size<unique_identifier_msgs::msg::UUID>::value> {};

template<>
struct has_bounded_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Request>
  : std::integral_constant<bool, has_bounded_size<unique_identifier_msgs::msg::UUID>::value> {};

template<>
struct is_message<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Request>
  : std::true_type {};

}  // namespace rosidl_generator_traits

// Include directives for member types
// Member 'result'
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/execute_knife_cut__traits.hpp"

namespace cuttofo_lbot_interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const ExecuteKnifeCut_GetResult_Response & msg,
  std::ostream & out)
{
  out << "{";
  // member: status
  {
    out << "status: ";
    rosidl_generator_traits::value_to_yaml(msg.status, out);
    out << ", ";
  }

  // member: result
  {
    out << "result: ";
    to_flow_style_yaml(msg.result, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ExecuteKnifeCut_GetResult_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: status
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "status: ";
    rosidl_generator_traits::value_to_yaml(msg.status, out);
    out << "\n";
  }

  // member: result
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "result:\n";
    to_block_style_yaml(msg.result, out, indentation + 2);
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ExecuteKnifeCut_GetResult_Response & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace action

}  // namespace cuttofo_lbot_interfaces

namespace rosidl_generator_traits
{

[[deprecated("use cuttofo_lbot_interfaces::action::to_block_style_yaml() instead")]]
inline void to_yaml(
  const cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  cuttofo_lbot_interfaces::action::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use cuttofo_lbot_interfaces::action::to_yaml() instead")]]
inline std::string to_yaml(const cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Response & msg)
{
  return cuttofo_lbot_interfaces::action::to_yaml(msg);
}

template<>
inline const char * data_type<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Response>()
{
  return "cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Response";
}

template<>
inline const char * name<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Response>()
{
  return "cuttofo_lbot_interfaces/action/ExecuteKnifeCut_GetResult_Response";
}

template<>
struct has_fixed_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Response>
  : std::integral_constant<bool, has_fixed_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Result>::value> {};

template<>
struct has_bounded_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Response>
  : std::integral_constant<bool, has_bounded_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Result>::value> {};

template<>
struct is_message<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Response>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace rosidl_generator_traits
{

template<>
inline const char * data_type<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult>()
{
  return "cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult";
}

template<>
inline const char * name<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult>()
{
  return "cuttofo_lbot_interfaces/action/ExecuteKnifeCut_GetResult";
}

template<>
struct has_fixed_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult>
  : std::integral_constant<
    bool,
    has_fixed_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Request>::value &&
    has_fixed_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Response>::value
  >
{
};

template<>
struct has_bounded_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult>
  : std::integral_constant<
    bool,
    has_bounded_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Request>::value &&
    has_bounded_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Response>::value
  >
{
};

template<>
struct is_service<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult>
  : std::true_type
{
};

template<>
struct is_service_request<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Request>
  : std::true_type
{
};

template<>
struct is_service_response<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Response>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits

// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__traits.hpp"
// Member 'feedback'
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/execute_knife_cut__traits.hpp"

namespace cuttofo_lbot_interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const ExecuteKnifeCut_FeedbackMessage & msg,
  std::ostream & out)
{
  out << "{";
  // member: goal_id
  {
    out << "goal_id: ";
    to_flow_style_yaml(msg.goal_id, out);
    out << ", ";
  }

  // member: feedback
  {
    out << "feedback: ";
    to_flow_style_yaml(msg.feedback, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ExecuteKnifeCut_FeedbackMessage & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: goal_id
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "goal_id:\n";
    to_block_style_yaml(msg.goal_id, out, indentation + 2);
  }

  // member: feedback
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "feedback:\n";
    to_block_style_yaml(msg.feedback, out, indentation + 2);
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ExecuteKnifeCut_FeedbackMessage & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace action

}  // namespace cuttofo_lbot_interfaces

namespace rosidl_generator_traits
{

[[deprecated("use cuttofo_lbot_interfaces::action::to_block_style_yaml() instead")]]
inline void to_yaml(
  const cuttofo_lbot_interfaces::action::ExecuteKnifeCut_FeedbackMessage & msg,
  std::ostream & out, size_t indentation = 0)
{
  cuttofo_lbot_interfaces::action::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use cuttofo_lbot_interfaces::action::to_yaml() instead")]]
inline std::string to_yaml(const cuttofo_lbot_interfaces::action::ExecuteKnifeCut_FeedbackMessage & msg)
{
  return cuttofo_lbot_interfaces::action::to_yaml(msg);
}

template<>
inline const char * data_type<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_FeedbackMessage>()
{
  return "cuttofo_lbot_interfaces::action::ExecuteKnifeCut_FeedbackMessage";
}

template<>
inline const char * name<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_FeedbackMessage>()
{
  return "cuttofo_lbot_interfaces/action/ExecuteKnifeCut_FeedbackMessage";
}

template<>
struct has_fixed_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_FeedbackMessage>
  : std::integral_constant<bool, has_fixed_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Feedback>::value && has_fixed_size<unique_identifier_msgs::msg::UUID>::value> {};

template<>
struct has_bounded_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_FeedbackMessage>
  : std::integral_constant<bool, has_bounded_size<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Feedback>::value && has_bounded_size<unique_identifier_msgs::msg::UUID>::value> {};

template<>
struct is_message<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_FeedbackMessage>
  : std::true_type {};

}  // namespace rosidl_generator_traits


namespace rosidl_generator_traits
{

template<>
struct is_action<cuttofo_lbot_interfaces::action::ExecuteKnifeCut>
  : std::true_type
{
};

template<>
struct is_action_goal<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Goal>
  : std::true_type
{
};

template<>
struct is_action_result<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Result>
  : std::true_type
{
};

template<>
struct is_action_feedback<cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Feedback>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits


#endif  // CUTTOFO_LBOT_INTERFACES__ACTION__DETAIL__EXECUTE_KNIFE_CUT__TRAITS_HPP_
