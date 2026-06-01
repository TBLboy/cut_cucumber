// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from cuttofo_lbot_interfaces:action/MoveToPreparePose.idl
// generated code does not contain a copyright notice

#ifndef CUTTOFO_LBOT_INTERFACES__ACTION__DETAIL__MOVE_TO_PREPARE_POSE__TRAITS_HPP_
#define CUTTOFO_LBOT_INTERFACES__ACTION__DETAIL__MOVE_TO_PREPARE_POSE__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

// Include directives for member types
// Member 'manual_target_pose'
#include "geometry_msgs/msg/detail/pose__traits.hpp"

namespace cuttofo_lbot_interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const MoveToPreparePose_Goal & msg,
  std::ostream & out)
{
  out << "{";
  // member: plane_angle_deg
  {
    out << "plane_angle_deg: ";
    rosidl_generator_traits::value_to_yaml(msg.plane_angle_deg, out);
    out << ", ";
  }

  // member: use_vision
  {
    out << "use_vision: ";
    rosidl_generator_traits::value_to_yaml(msg.use_vision, out);
    out << ", ";
  }

  // member: manual_target_pose
  {
    out << "manual_target_pose: ";
    to_flow_style_yaml(msg.manual_target_pose, out);
    out << ", ";
  }

  // member: offset_a
  {
    out << "offset_a: ";
    rosidl_generator_traits::value_to_yaml(msg.offset_a, out);
    out << ", ";
  }

  // member: vertical_offset
  {
    out << "vertical_offset: ";
    rosidl_generator_traits::value_to_yaml(msg.vertical_offset, out);
    out << ", ";
  }

  // member: edge_align
  {
    out << "edge_align: ";
    rosidl_generator_traits::value_to_yaml(msg.edge_align, out);
    out << ", ";
  }

  // member: timeout_s
  {
    out << "timeout_s: ";
    rosidl_generator_traits::value_to_yaml(msg.timeout_s, out);
    out << ", ";
  }

  // member: candidate_count
  {
    out << "candidate_count: ";
    rosidl_generator_traits::value_to_yaml(msg.candidate_count, out);
    out << ", ";
  }

  // member: preview_steps
  {
    out << "preview_steps: ";
    rosidl_generator_traits::value_to_yaml(msg.preview_steps, out);
    out << ", ";
  }

  // member: cut_depth
  {
    out << "cut_depth: ";
    rosidl_generator_traits::value_to_yaml(msg.cut_depth, out);
    out << ", ";
  }

  // member: safety_margin_deg
  {
    out << "safety_margin_deg: ";
    rosidl_generator_traits::value_to_yaml(msg.safety_margin_deg, out);
    out << ", ";
  }

  // member: joint_speed
  {
    out << "joint_speed: ";
    rosidl_generator_traits::value_to_yaml(msg.joint_speed, out);
    out << ", ";
  }

  // member: arrival_tolerance_deg
  {
    out << "arrival_tolerance_deg: ";
    rosidl_generator_traits::value_to_yaml(msg.arrival_tolerance_deg, out);
    out << ", ";
  }

  // member: arrival_timeout_s
  {
    out << "arrival_timeout_s: ";
    rosidl_generator_traits::value_to_yaml(msg.arrival_timeout_s, out);
    out << ", ";
  }

  // member: staged_motion_enable
  {
    out << "staged_motion_enable: ";
    rosidl_generator_traits::value_to_yaml(msg.staged_motion_enable, out);
    out << ", ";
  }

  // member: staged_via_progress
  {
    out << "staged_via_progress: ";
    rosidl_generator_traits::value_to_yaml(msg.staged_via_progress, out);
    out << ", ";
  }

  // member: staged_orientation_slerp
  {
    out << "staged_orientation_slerp: ";
    rosidl_generator_traits::value_to_yaml(msg.staged_orientation_slerp, out);
    out << ", ";
  }

  // member: staged_zone_mm
  {
    out << "staged_zone_mm: ";
    rosidl_generator_traits::value_to_yaml(msg.staged_zone_mm, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const MoveToPreparePose_Goal & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: plane_angle_deg
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "plane_angle_deg: ";
    rosidl_generator_traits::value_to_yaml(msg.plane_angle_deg, out);
    out << "\n";
  }

  // member: use_vision
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "use_vision: ";
    rosidl_generator_traits::value_to_yaml(msg.use_vision, out);
    out << "\n";
  }

  // member: manual_target_pose
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "manual_target_pose:\n";
    to_block_style_yaml(msg.manual_target_pose, out, indentation + 2);
  }

  // member: offset_a
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "offset_a: ";
    rosidl_generator_traits::value_to_yaml(msg.offset_a, out);
    out << "\n";
  }

  // member: vertical_offset
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "vertical_offset: ";
    rosidl_generator_traits::value_to_yaml(msg.vertical_offset, out);
    out << "\n";
  }

  // member: edge_align
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "edge_align: ";
    rosidl_generator_traits::value_to_yaml(msg.edge_align, out);
    out << "\n";
  }

  // member: timeout_s
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "timeout_s: ";
    rosidl_generator_traits::value_to_yaml(msg.timeout_s, out);
    out << "\n";
  }

  // member: candidate_count
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "candidate_count: ";
    rosidl_generator_traits::value_to_yaml(msg.candidate_count, out);
    out << "\n";
  }

  // member: preview_steps
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "preview_steps: ";
    rosidl_generator_traits::value_to_yaml(msg.preview_steps, out);
    out << "\n";
  }

  // member: cut_depth
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "cut_depth: ";
    rosidl_generator_traits::value_to_yaml(msg.cut_depth, out);
    out << "\n";
  }

  // member: safety_margin_deg
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "safety_margin_deg: ";
    rosidl_generator_traits::value_to_yaml(msg.safety_margin_deg, out);
    out << "\n";
  }

  // member: joint_speed
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "joint_speed: ";
    rosidl_generator_traits::value_to_yaml(msg.joint_speed, out);
    out << "\n";
  }

  // member: arrival_tolerance_deg
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "arrival_tolerance_deg: ";
    rosidl_generator_traits::value_to_yaml(msg.arrival_tolerance_deg, out);
    out << "\n";
  }

  // member: arrival_timeout_s
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "arrival_timeout_s: ";
    rosidl_generator_traits::value_to_yaml(msg.arrival_timeout_s, out);
    out << "\n";
  }

  // member: staged_motion_enable
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "staged_motion_enable: ";
    rosidl_generator_traits::value_to_yaml(msg.staged_motion_enable, out);
    out << "\n";
  }

  // member: staged_via_progress
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "staged_via_progress: ";
    rosidl_generator_traits::value_to_yaml(msg.staged_via_progress, out);
    out << "\n";
  }

  // member: staged_orientation_slerp
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "staged_orientation_slerp: ";
    rosidl_generator_traits::value_to_yaml(msg.staged_orientation_slerp, out);
    out << "\n";
  }

  // member: staged_zone_mm
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "staged_zone_mm: ";
    rosidl_generator_traits::value_to_yaml(msg.staged_zone_mm, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const MoveToPreparePose_Goal & msg, bool use_flow_style = false)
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
  const cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal & msg,
  std::ostream & out, size_t indentation = 0)
{
  cuttofo_lbot_interfaces::action::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use cuttofo_lbot_interfaces::action::to_yaml() instead")]]
inline std::string to_yaml(const cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal & msg)
{
  return cuttofo_lbot_interfaces::action::to_yaml(msg);
}

template<>
inline const char * data_type<cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal>()
{
  return "cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal";
}

template<>
inline const char * name<cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal>()
{
  return "cuttofo_lbot_interfaces/action/MoveToPreparePose_Goal";
}

template<>
struct has_fixed_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal>
  : std::integral_constant<bool, has_fixed_size<geometry_msgs::msg::Pose>::value> {};

template<>
struct has_bounded_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal>
  : std::integral_constant<bool, has_bounded_size<geometry_msgs::msg::Pose>::value> {};

template<>
struct is_message<cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal>
  : std::true_type {};

}  // namespace rosidl_generator_traits

// Include directives for member types
// Member 'reached_tcp_pose'
// already included above
// #include "geometry_msgs/msg/detail/pose__traits.hpp"

namespace cuttofo_lbot_interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const MoveToPreparePose_Result & msg,
  std::ostream & out)
{
  out << "{";
  // member: success
  {
    out << "success: ";
    rosidl_generator_traits::value_to_yaml(msg.success, out);
    out << ", ";
  }

  // member: reached_tcp_pose
  {
    out << "reached_tcp_pose: ";
    to_flow_style_yaml(msg.reached_tcp_pose, out);
    out << ", ";
  }

  // member: reached_joints
  {
    if (msg.reached_joints.size() == 0) {
      out << "reached_joints: []";
    } else {
      out << "reached_joints: [";
      size_t pending_items = msg.reached_joints.size();
      for (auto item : msg.reached_joints) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: position_error_mm
  {
    out << "position_error_mm: ";
    rosidl_generator_traits::value_to_yaml(msg.position_error_mm, out);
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
  const MoveToPreparePose_Result & msg,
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

  // member: reached_tcp_pose
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "reached_tcp_pose:\n";
    to_block_style_yaml(msg.reached_tcp_pose, out, indentation + 2);
  }

  // member: reached_joints
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.reached_joints.size() == 0) {
      out << "reached_joints: []\n";
    } else {
      out << "reached_joints:\n";
      for (auto item : msg.reached_joints) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: position_error_mm
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "position_error_mm: ";
    rosidl_generator_traits::value_to_yaml(msg.position_error_mm, out);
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
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const MoveToPreparePose_Result & msg, bool use_flow_style = false)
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
  const cuttofo_lbot_interfaces::action::MoveToPreparePose_Result & msg,
  std::ostream & out, size_t indentation = 0)
{
  cuttofo_lbot_interfaces::action::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use cuttofo_lbot_interfaces::action::to_yaml() instead")]]
inline std::string to_yaml(const cuttofo_lbot_interfaces::action::MoveToPreparePose_Result & msg)
{
  return cuttofo_lbot_interfaces::action::to_yaml(msg);
}

template<>
inline const char * data_type<cuttofo_lbot_interfaces::action::MoveToPreparePose_Result>()
{
  return "cuttofo_lbot_interfaces::action::MoveToPreparePose_Result";
}

template<>
inline const char * name<cuttofo_lbot_interfaces::action::MoveToPreparePose_Result>()
{
  return "cuttofo_lbot_interfaces/action/MoveToPreparePose_Result";
}

template<>
struct has_fixed_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_Result>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_Result>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<cuttofo_lbot_interfaces::action::MoveToPreparePose_Result>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace cuttofo_lbot_interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const MoveToPreparePose_Feedback & msg,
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

  // member: position_error_mm
  {
    out << "position_error_mm: ";
    rosidl_generator_traits::value_to_yaml(msg.position_error_mm, out);
    out << ", ";
  }

  // member: current_joints
  {
    if (msg.current_joints.size() == 0) {
      out << "current_joints: []";
    } else {
      out << "current_joints: [";
      size_t pending_items = msg.current_joints.size();
      for (auto item : msg.current_joints) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const MoveToPreparePose_Feedback & msg,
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

  // member: position_error_mm
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "position_error_mm: ";
    rosidl_generator_traits::value_to_yaml(msg.position_error_mm, out);
    out << "\n";
  }

  // member: current_joints
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.current_joints.size() == 0) {
      out << "current_joints: []\n";
    } else {
      out << "current_joints:\n";
      for (auto item : msg.current_joints) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const MoveToPreparePose_Feedback & msg, bool use_flow_style = false)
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
  const cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback & msg,
  std::ostream & out, size_t indentation = 0)
{
  cuttofo_lbot_interfaces::action::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use cuttofo_lbot_interfaces::action::to_yaml() instead")]]
inline std::string to_yaml(const cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback & msg)
{
  return cuttofo_lbot_interfaces::action::to_yaml(msg);
}

template<>
inline const char * data_type<cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback>()
{
  return "cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback";
}

template<>
inline const char * name<cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback>()
{
  return "cuttofo_lbot_interfaces/action/MoveToPreparePose_Feedback";
}

template<>
struct has_fixed_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback>
  : std::true_type {};

}  // namespace rosidl_generator_traits

// Include directives for member types
// Member 'goal_id'
#include "unique_identifier_msgs/msg/detail/uuid__traits.hpp"
// Member 'goal'
#include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__traits.hpp"

namespace cuttofo_lbot_interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const MoveToPreparePose_SendGoal_Request & msg,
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
  const MoveToPreparePose_SendGoal_Request & msg,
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

inline std::string to_yaml(const MoveToPreparePose_SendGoal_Request & msg, bool use_flow_style = false)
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
  const cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  cuttofo_lbot_interfaces::action::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use cuttofo_lbot_interfaces::action::to_yaml() instead")]]
inline std::string to_yaml(const cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Request & msg)
{
  return cuttofo_lbot_interfaces::action::to_yaml(msg);
}

template<>
inline const char * data_type<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Request>()
{
  return "cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Request";
}

template<>
inline const char * name<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Request>()
{
  return "cuttofo_lbot_interfaces/action/MoveToPreparePose_SendGoal_Request";
}

template<>
struct has_fixed_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Request>
  : std::integral_constant<bool, has_fixed_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal>::value && has_fixed_size<unique_identifier_msgs::msg::UUID>::value> {};

template<>
struct has_bounded_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Request>
  : std::integral_constant<bool, has_bounded_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal>::value && has_bounded_size<unique_identifier_msgs::msg::UUID>::value> {};

template<>
struct is_message<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Request>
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
  const MoveToPreparePose_SendGoal_Response & msg,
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
  const MoveToPreparePose_SendGoal_Response & msg,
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

inline std::string to_yaml(const MoveToPreparePose_SendGoal_Response & msg, bool use_flow_style = false)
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
  const cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  cuttofo_lbot_interfaces::action::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use cuttofo_lbot_interfaces::action::to_yaml() instead")]]
inline std::string to_yaml(const cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Response & msg)
{
  return cuttofo_lbot_interfaces::action::to_yaml(msg);
}

template<>
inline const char * data_type<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Response>()
{
  return "cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Response";
}

template<>
inline const char * name<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Response>()
{
  return "cuttofo_lbot_interfaces/action/MoveToPreparePose_SendGoal_Response";
}

template<>
struct has_fixed_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Response>
  : std::integral_constant<bool, has_fixed_size<builtin_interfaces::msg::Time>::value> {};

template<>
struct has_bounded_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Response>
  : std::integral_constant<bool, has_bounded_size<builtin_interfaces::msg::Time>::value> {};

template<>
struct is_message<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Response>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace rosidl_generator_traits
{

template<>
inline const char * data_type<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal>()
{
  return "cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal";
}

template<>
inline const char * name<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal>()
{
  return "cuttofo_lbot_interfaces/action/MoveToPreparePose_SendGoal";
}

template<>
struct has_fixed_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal>
  : std::integral_constant<
    bool,
    has_fixed_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Request>::value &&
    has_fixed_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Response>::value
  >
{
};

template<>
struct has_bounded_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal>
  : std::integral_constant<
    bool,
    has_bounded_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Request>::value &&
    has_bounded_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Response>::value
  >
{
};

template<>
struct is_service<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal>
  : std::true_type
{
};

template<>
struct is_service_request<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Request>
  : std::true_type
{
};

template<>
struct is_service_response<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Response>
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
  const MoveToPreparePose_GetResult_Request & msg,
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
  const MoveToPreparePose_GetResult_Request & msg,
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

inline std::string to_yaml(const MoveToPreparePose_GetResult_Request & msg, bool use_flow_style = false)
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
  const cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  cuttofo_lbot_interfaces::action::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use cuttofo_lbot_interfaces::action::to_yaml() instead")]]
inline std::string to_yaml(const cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Request & msg)
{
  return cuttofo_lbot_interfaces::action::to_yaml(msg);
}

template<>
inline const char * data_type<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Request>()
{
  return "cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Request";
}

template<>
inline const char * name<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Request>()
{
  return "cuttofo_lbot_interfaces/action/MoveToPreparePose_GetResult_Request";
}

template<>
struct has_fixed_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Request>
  : std::integral_constant<bool, has_fixed_size<unique_identifier_msgs::msg::UUID>::value> {};

template<>
struct has_bounded_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Request>
  : std::integral_constant<bool, has_bounded_size<unique_identifier_msgs::msg::UUID>::value> {};

template<>
struct is_message<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Request>
  : std::true_type {};

}  // namespace rosidl_generator_traits

// Include directives for member types
// Member 'result'
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__traits.hpp"

namespace cuttofo_lbot_interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const MoveToPreparePose_GetResult_Response & msg,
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
  const MoveToPreparePose_GetResult_Response & msg,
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

inline std::string to_yaml(const MoveToPreparePose_GetResult_Response & msg, bool use_flow_style = false)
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
  const cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  cuttofo_lbot_interfaces::action::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use cuttofo_lbot_interfaces::action::to_yaml() instead")]]
inline std::string to_yaml(const cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Response & msg)
{
  return cuttofo_lbot_interfaces::action::to_yaml(msg);
}

template<>
inline const char * data_type<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Response>()
{
  return "cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Response";
}

template<>
inline const char * name<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Response>()
{
  return "cuttofo_lbot_interfaces/action/MoveToPreparePose_GetResult_Response";
}

template<>
struct has_fixed_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Response>
  : std::integral_constant<bool, has_fixed_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_Result>::value> {};

template<>
struct has_bounded_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Response>
  : std::integral_constant<bool, has_bounded_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_Result>::value> {};

template<>
struct is_message<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Response>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace rosidl_generator_traits
{

template<>
inline const char * data_type<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult>()
{
  return "cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult";
}

template<>
inline const char * name<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult>()
{
  return "cuttofo_lbot_interfaces/action/MoveToPreparePose_GetResult";
}

template<>
struct has_fixed_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult>
  : std::integral_constant<
    bool,
    has_fixed_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Request>::value &&
    has_fixed_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Response>::value
  >
{
};

template<>
struct has_bounded_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult>
  : std::integral_constant<
    bool,
    has_bounded_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Request>::value &&
    has_bounded_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Response>::value
  >
{
};

template<>
struct is_service<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult>
  : std::true_type
{
};

template<>
struct is_service_request<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Request>
  : std::true_type
{
};

template<>
struct is_service_response<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Response>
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
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__traits.hpp"

namespace cuttofo_lbot_interfaces
{

namespace action
{

inline void to_flow_style_yaml(
  const MoveToPreparePose_FeedbackMessage & msg,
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
  const MoveToPreparePose_FeedbackMessage & msg,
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

inline std::string to_yaml(const MoveToPreparePose_FeedbackMessage & msg, bool use_flow_style = false)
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
  const cuttofo_lbot_interfaces::action::MoveToPreparePose_FeedbackMessage & msg,
  std::ostream & out, size_t indentation = 0)
{
  cuttofo_lbot_interfaces::action::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use cuttofo_lbot_interfaces::action::to_yaml() instead")]]
inline std::string to_yaml(const cuttofo_lbot_interfaces::action::MoveToPreparePose_FeedbackMessage & msg)
{
  return cuttofo_lbot_interfaces::action::to_yaml(msg);
}

template<>
inline const char * data_type<cuttofo_lbot_interfaces::action::MoveToPreparePose_FeedbackMessage>()
{
  return "cuttofo_lbot_interfaces::action::MoveToPreparePose_FeedbackMessage";
}

template<>
inline const char * name<cuttofo_lbot_interfaces::action::MoveToPreparePose_FeedbackMessage>()
{
  return "cuttofo_lbot_interfaces/action/MoveToPreparePose_FeedbackMessage";
}

template<>
struct has_fixed_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_FeedbackMessage>
  : std::integral_constant<bool, has_fixed_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback>::value && has_fixed_size<unique_identifier_msgs::msg::UUID>::value> {};

template<>
struct has_bounded_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_FeedbackMessage>
  : std::integral_constant<bool, has_bounded_size<cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback>::value && has_bounded_size<unique_identifier_msgs::msg::UUID>::value> {};

template<>
struct is_message<cuttofo_lbot_interfaces::action::MoveToPreparePose_FeedbackMessage>
  : std::true_type {};

}  // namespace rosidl_generator_traits


namespace rosidl_generator_traits
{

template<>
struct is_action<cuttofo_lbot_interfaces::action::MoveToPreparePose>
  : std::true_type
{
};

template<>
struct is_action_goal<cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal>
  : std::true_type
{
};

template<>
struct is_action_result<cuttofo_lbot_interfaces::action::MoveToPreparePose_Result>
  : std::true_type
{
};

template<>
struct is_action_feedback<cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits


#endif  // CUTTOFO_LBOT_INTERFACES__ACTION__DETAIL__MOVE_TO_PREPARE_POSE__TRAITS_HPP_
