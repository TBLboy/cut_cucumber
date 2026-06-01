// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from cuttofo_skill_interfaces:action/ExecuteTofuCutRound.idl
// generated code does not contain a copyright notice

#ifndef CUTTOFO_SKILL_INTERFACES__ACTION__DETAIL__EXECUTE_TOFU_CUT_ROUND__TRAITS_HPP_
#define CUTTOFO_SKILL_INTERFACES__ACTION__DETAIL__EXECUTE_TOFU_CUT_ROUND__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "cuttofo_skill_interfaces/action/detail/execute_tofu_cut_round__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace cuttofo_skill_interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const ExecuteTofuCutRound_Goal & msg,
  std::ostream & out)
{
  out << "{";
  // member: profile
  {
    out << "profile: ";
    rosidl_generator_traits::value_to_yaml(msg.profile, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ExecuteTofuCutRound_Goal & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: profile
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "profile: ";
    rosidl_generator_traits::value_to_yaml(msg.profile, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ExecuteTofuCutRound_Goal & msg, bool use_flow_style = false)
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

}  // namespace cuttofo_skill_interfaces

namespace rosidl_generator_traits
{

[[deprecated("use cuttofo_skill_interfaces::action::to_block_style_yaml() instead")]]
inline void to_yaml(
  const cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Goal & msg,
  std::ostream & out, size_t indentation = 0)
{
  cuttofo_skill_interfaces::action::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use cuttofo_skill_interfaces::action::to_yaml() instead")]]
inline std::string to_yaml(const cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Goal & msg)
{
  return cuttofo_skill_interfaces::action::to_yaml(msg);
}

template<>
inline const char * data_type<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Goal>()
{
  return "cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Goal";
}

template<>
inline const char * name<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Goal>()
{
  return "cuttofo_skill_interfaces/action/ExecuteTofuCutRound_Goal";
}

template<>
struct has_fixed_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Goal>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Goal>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Goal>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace cuttofo_skill_interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const ExecuteTofuCutRound_Result & msg,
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

  // member: error_code
  {
    out << "error_code: ";
    rosidl_generator_traits::value_to_yaml(msg.error_code, out);
    out << ", ";
  }

  // member: error_tag
  {
    out << "error_tag: ";
    rosidl_generator_traits::value_to_yaml(msg.error_tag, out);
    out << ", ";
  }

  // member: stage_path
  {
    out << "stage_path: ";
    rosidl_generator_traits::value_to_yaml(msg.stage_path, out);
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
  const ExecuteTofuCutRound_Result & msg,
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

  // member: error_code
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "error_code: ";
    rosidl_generator_traits::value_to_yaml(msg.error_code, out);
    out << "\n";
  }

  // member: error_tag
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "error_tag: ";
    rosidl_generator_traits::value_to_yaml(msg.error_tag, out);
    out << "\n";
  }

  // member: stage_path
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "stage_path: ";
    rosidl_generator_traits::value_to_yaml(msg.stage_path, out);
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

inline std::string to_yaml(const ExecuteTofuCutRound_Result & msg, bool use_flow_style = false)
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

}  // namespace cuttofo_skill_interfaces

namespace rosidl_generator_traits
{

[[deprecated("use cuttofo_skill_interfaces::action::to_block_style_yaml() instead")]]
inline void to_yaml(
  const cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Result & msg,
  std::ostream & out, size_t indentation = 0)
{
  cuttofo_skill_interfaces::action::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use cuttofo_skill_interfaces::action::to_yaml() instead")]]
inline std::string to_yaml(const cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Result & msg)
{
  return cuttofo_skill_interfaces::action::to_yaml(msg);
}

template<>
inline const char * data_type<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Result>()
{
  return "cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Result";
}

template<>
inline const char * name<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Result>()
{
  return "cuttofo_skill_interfaces/action/ExecuteTofuCutRound_Result";
}

template<>
struct has_fixed_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Result>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Result>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Result>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace cuttofo_skill_interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const ExecuteTofuCutRound_Feedback & msg,
  std::ostream & out)
{
  out << "{";
  // member: current_stage
  {
    out << "current_stage: ";
    rosidl_generator_traits::value_to_yaml(msg.current_stage, out);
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
    out << ", ";
  }

  // member: waiting_for_resume
  {
    out << "waiting_for_resume: ";
    rosidl_generator_traits::value_to_yaml(msg.waiting_for_resume, out);
    out << ", ";
  }

  // member: round_index
  {
    out << "round_index: ";
    rosidl_generator_traits::value_to_yaml(msg.round_index, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ExecuteTofuCutRound_Feedback & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: current_stage
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "current_stage: ";
    rosidl_generator_traits::value_to_yaml(msg.current_stage, out);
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

  // member: waiting_for_resume
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "waiting_for_resume: ";
    rosidl_generator_traits::value_to_yaml(msg.waiting_for_resume, out);
    out << "\n";
  }

  // member: round_index
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "round_index: ";
    rosidl_generator_traits::value_to_yaml(msg.round_index, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ExecuteTofuCutRound_Feedback & msg, bool use_flow_style = false)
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

}  // namespace cuttofo_skill_interfaces

namespace rosidl_generator_traits
{

[[deprecated("use cuttofo_skill_interfaces::action::to_block_style_yaml() instead")]]
inline void to_yaml(
  const cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Feedback & msg,
  std::ostream & out, size_t indentation = 0)
{
  cuttofo_skill_interfaces::action::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use cuttofo_skill_interfaces::action::to_yaml() instead")]]
inline std::string to_yaml(const cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Feedback & msg)
{
  return cuttofo_skill_interfaces::action::to_yaml(msg);
}

template<>
inline const char * data_type<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Feedback>()
{
  return "cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Feedback";
}

template<>
inline const char * name<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Feedback>()
{
  return "cuttofo_skill_interfaces/action/ExecuteTofuCutRound_Feedback";
}

template<>
struct has_fixed_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Feedback>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Feedback>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Feedback>
  : std::true_type {};

}  // namespace rosidl_generator_traits

// Include directives for member types
// Member 'goal_id'
#include "unique_identifier_msgs/msg/detail/uuid__traits.hpp"
// Member 'goal'
#include "cuttofo_skill_interfaces/action/detail/execute_tofu_cut_round__traits.hpp"

namespace cuttofo_skill_interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const ExecuteTofuCutRound_SendGoal_Request & msg,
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
  const ExecuteTofuCutRound_SendGoal_Request & msg,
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

inline std::string to_yaml(const ExecuteTofuCutRound_SendGoal_Request & msg, bool use_flow_style = false)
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

}  // namespace cuttofo_skill_interfaces

namespace rosidl_generator_traits
{

[[deprecated("use cuttofo_skill_interfaces::action::to_block_style_yaml() instead")]]
inline void to_yaml(
  const cuttofo_skill_interfaces::action::ExecuteTofuCutRound_SendGoal_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  cuttofo_skill_interfaces::action::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use cuttofo_skill_interfaces::action::to_yaml() instead")]]
inline std::string to_yaml(const cuttofo_skill_interfaces::action::ExecuteTofuCutRound_SendGoal_Request & msg)
{
  return cuttofo_skill_interfaces::action::to_yaml(msg);
}

template<>
inline const char * data_type<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_SendGoal_Request>()
{
  return "cuttofo_skill_interfaces::action::ExecuteTofuCutRound_SendGoal_Request";
}

template<>
inline const char * name<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_SendGoal_Request>()
{
  return "cuttofo_skill_interfaces/action/ExecuteTofuCutRound_SendGoal_Request";
}

template<>
struct has_fixed_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_SendGoal_Request>
  : std::integral_constant<bool, has_fixed_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Goal>::value && has_fixed_size<unique_identifier_msgs::msg::UUID>::value> {};

template<>
struct has_bounded_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_SendGoal_Request>
  : std::integral_constant<bool, has_bounded_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Goal>::value && has_bounded_size<unique_identifier_msgs::msg::UUID>::value> {};

template<>
struct is_message<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_SendGoal_Request>
  : std::true_type {};

}  // namespace rosidl_generator_traits

// Include directives for member types
// Member 'stamp'
#include "builtin_interfaces/msg/detail/time__traits.hpp"

namespace cuttofo_skill_interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const ExecuteTofuCutRound_SendGoal_Response & msg,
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
  const ExecuteTofuCutRound_SendGoal_Response & msg,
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

inline std::string to_yaml(const ExecuteTofuCutRound_SendGoal_Response & msg, bool use_flow_style = false)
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

}  // namespace cuttofo_skill_interfaces

namespace rosidl_generator_traits
{

[[deprecated("use cuttofo_skill_interfaces::action::to_block_style_yaml() instead")]]
inline void to_yaml(
  const cuttofo_skill_interfaces::action::ExecuteTofuCutRound_SendGoal_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  cuttofo_skill_interfaces::action::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use cuttofo_skill_interfaces::action::to_yaml() instead")]]
inline std::string to_yaml(const cuttofo_skill_interfaces::action::ExecuteTofuCutRound_SendGoal_Response & msg)
{
  return cuttofo_skill_interfaces::action::to_yaml(msg);
}

template<>
inline const char * data_type<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_SendGoal_Response>()
{
  return "cuttofo_skill_interfaces::action::ExecuteTofuCutRound_SendGoal_Response";
}

template<>
inline const char * name<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_SendGoal_Response>()
{
  return "cuttofo_skill_interfaces/action/ExecuteTofuCutRound_SendGoal_Response";
}

template<>
struct has_fixed_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_SendGoal_Response>
  : std::integral_constant<bool, has_fixed_size<builtin_interfaces::msg::Time>::value> {};

template<>
struct has_bounded_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_SendGoal_Response>
  : std::integral_constant<bool, has_bounded_size<builtin_interfaces::msg::Time>::value> {};

template<>
struct is_message<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_SendGoal_Response>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace rosidl_generator_traits
{

template<>
inline const char * data_type<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_SendGoal>()
{
  return "cuttofo_skill_interfaces::action::ExecuteTofuCutRound_SendGoal";
}

template<>
inline const char * name<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_SendGoal>()
{
  return "cuttofo_skill_interfaces/action/ExecuteTofuCutRound_SendGoal";
}

template<>
struct has_fixed_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_SendGoal>
  : std::integral_constant<
    bool,
    has_fixed_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_SendGoal_Request>::value &&
    has_fixed_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_SendGoal_Response>::value
  >
{
};

template<>
struct has_bounded_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_SendGoal>
  : std::integral_constant<
    bool,
    has_bounded_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_SendGoal_Request>::value &&
    has_bounded_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_SendGoal_Response>::value
  >
{
};

template<>
struct is_service<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_SendGoal>
  : std::true_type
{
};

template<>
struct is_service_request<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_SendGoal_Request>
  : std::true_type
{
};

template<>
struct is_service_response<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_SendGoal_Response>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits

// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__traits.hpp"

namespace cuttofo_skill_interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const ExecuteTofuCutRound_GetResult_Request & msg,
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
  const ExecuteTofuCutRound_GetResult_Request & msg,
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

inline std::string to_yaml(const ExecuteTofuCutRound_GetResult_Request & msg, bool use_flow_style = false)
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

}  // namespace cuttofo_skill_interfaces

namespace rosidl_generator_traits
{

[[deprecated("use cuttofo_skill_interfaces::action::to_block_style_yaml() instead")]]
inline void to_yaml(
  const cuttofo_skill_interfaces::action::ExecuteTofuCutRound_GetResult_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  cuttofo_skill_interfaces::action::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use cuttofo_skill_interfaces::action::to_yaml() instead")]]
inline std::string to_yaml(const cuttofo_skill_interfaces::action::ExecuteTofuCutRound_GetResult_Request & msg)
{
  return cuttofo_skill_interfaces::action::to_yaml(msg);
}

template<>
inline const char * data_type<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_GetResult_Request>()
{
  return "cuttofo_skill_interfaces::action::ExecuteTofuCutRound_GetResult_Request";
}

template<>
inline const char * name<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_GetResult_Request>()
{
  return "cuttofo_skill_interfaces/action/ExecuteTofuCutRound_GetResult_Request";
}

template<>
struct has_fixed_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_GetResult_Request>
  : std::integral_constant<bool, has_fixed_size<unique_identifier_msgs::msg::UUID>::value> {};

template<>
struct has_bounded_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_GetResult_Request>
  : std::integral_constant<bool, has_bounded_size<unique_identifier_msgs::msg::UUID>::value> {};

template<>
struct is_message<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_GetResult_Request>
  : std::true_type {};

}  // namespace rosidl_generator_traits

// Include directives for member types
// Member 'result'
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_cut_round__traits.hpp"

namespace cuttofo_skill_interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const ExecuteTofuCutRound_GetResult_Response & msg,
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
  const ExecuteTofuCutRound_GetResult_Response & msg,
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

inline std::string to_yaml(const ExecuteTofuCutRound_GetResult_Response & msg, bool use_flow_style = false)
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

}  // namespace cuttofo_skill_interfaces

namespace rosidl_generator_traits
{

[[deprecated("use cuttofo_skill_interfaces::action::to_block_style_yaml() instead")]]
inline void to_yaml(
  const cuttofo_skill_interfaces::action::ExecuteTofuCutRound_GetResult_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  cuttofo_skill_interfaces::action::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use cuttofo_skill_interfaces::action::to_yaml() instead")]]
inline std::string to_yaml(const cuttofo_skill_interfaces::action::ExecuteTofuCutRound_GetResult_Response & msg)
{
  return cuttofo_skill_interfaces::action::to_yaml(msg);
}

template<>
inline const char * data_type<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_GetResult_Response>()
{
  return "cuttofo_skill_interfaces::action::ExecuteTofuCutRound_GetResult_Response";
}

template<>
inline const char * name<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_GetResult_Response>()
{
  return "cuttofo_skill_interfaces/action/ExecuteTofuCutRound_GetResult_Response";
}

template<>
struct has_fixed_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_GetResult_Response>
  : std::integral_constant<bool, has_fixed_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Result>::value> {};

template<>
struct has_bounded_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_GetResult_Response>
  : std::integral_constant<bool, has_bounded_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Result>::value> {};

template<>
struct is_message<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_GetResult_Response>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace rosidl_generator_traits
{

template<>
inline const char * data_type<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_GetResult>()
{
  return "cuttofo_skill_interfaces::action::ExecuteTofuCutRound_GetResult";
}

template<>
inline const char * name<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_GetResult>()
{
  return "cuttofo_skill_interfaces/action/ExecuteTofuCutRound_GetResult";
}

template<>
struct has_fixed_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_GetResult>
  : std::integral_constant<
    bool,
    has_fixed_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_GetResult_Request>::value &&
    has_fixed_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_GetResult_Response>::value
  >
{
};

template<>
struct has_bounded_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_GetResult>
  : std::integral_constant<
    bool,
    has_bounded_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_GetResult_Request>::value &&
    has_bounded_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_GetResult_Response>::value
  >
{
};

template<>
struct is_service<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_GetResult>
  : std::true_type
{
};

template<>
struct is_service_request<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_GetResult_Request>
  : std::true_type
{
};

template<>
struct is_service_response<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_GetResult_Response>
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
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_cut_round__traits.hpp"

namespace cuttofo_skill_interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const ExecuteTofuCutRound_FeedbackMessage & msg,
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
  const ExecuteTofuCutRound_FeedbackMessage & msg,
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

inline std::string to_yaml(const ExecuteTofuCutRound_FeedbackMessage & msg, bool use_flow_style = false)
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

}  // namespace cuttofo_skill_interfaces

namespace rosidl_generator_traits
{

[[deprecated("use cuttofo_skill_interfaces::action::to_block_style_yaml() instead")]]
inline void to_yaml(
  const cuttofo_skill_interfaces::action::ExecuteTofuCutRound_FeedbackMessage & msg,
  std::ostream & out, size_t indentation = 0)
{
  cuttofo_skill_interfaces::action::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use cuttofo_skill_interfaces::action::to_yaml() instead")]]
inline std::string to_yaml(const cuttofo_skill_interfaces::action::ExecuteTofuCutRound_FeedbackMessage & msg)
{
  return cuttofo_skill_interfaces::action::to_yaml(msg);
}

template<>
inline const char * data_type<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_FeedbackMessage>()
{
  return "cuttofo_skill_interfaces::action::ExecuteTofuCutRound_FeedbackMessage";
}

template<>
inline const char * name<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_FeedbackMessage>()
{
  return "cuttofo_skill_interfaces/action/ExecuteTofuCutRound_FeedbackMessage";
}

template<>
struct has_fixed_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_FeedbackMessage>
  : std::integral_constant<bool, has_fixed_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Feedback>::value && has_fixed_size<unique_identifier_msgs::msg::UUID>::value> {};

template<>
struct has_bounded_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_FeedbackMessage>
  : std::integral_constant<bool, has_bounded_size<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Feedback>::value && has_bounded_size<unique_identifier_msgs::msg::UUID>::value> {};

template<>
struct is_message<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_FeedbackMessage>
  : std::true_type {};

}  // namespace rosidl_generator_traits


namespace rosidl_generator_traits
{

template<>
struct is_action<cuttofo_skill_interfaces::action::ExecuteTofuCutRound>
  : std::true_type
{
};

template<>
struct is_action_goal<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Goal>
  : std::true_type
{
};

template<>
struct is_action_result<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Result>
  : std::true_type
{
};

template<>
struct is_action_feedback<cuttofo_skill_interfaces::action::ExecuteTofuCutRound_Feedback>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits


#endif  // CUTTOFO_SKILL_INTERFACES__ACTION__DETAIL__EXECUTE_TOFU_CUT_ROUND__TRAITS_HPP_
