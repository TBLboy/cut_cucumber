// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from dexbot_interfaces_mid:msg/GraspCandidate.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_MID__MSG__DETAIL__GRASP_CANDIDATE__TRAITS_HPP_
#define DEXBOT_INTERFACES_MID__MSG__DETAIL__GRASP_CANDIDATE__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "dexbot_interfaces_mid/msg/detail/grasp_candidate__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__traits.hpp"
// Member 'grasp_pose'
#include "geometry_msgs/msg/detail/pose__traits.hpp"
// Member 'approach_vector'
// Member 'retreat_vector'
#include "geometry_msgs/msg/detail/vector3__traits.hpp"
// Member 'contact_points'
#include "geometry_msgs/msg/detail/point__traits.hpp"

namespace dexbot_interfaces_mid
{

namespace msg
{

inline void to_flow_style_yaml(
  const GraspCandidate & msg,
  std::ostream & out)
{
  out << "{";
  // member: header
  {
    out << "header: ";
    to_flow_style_yaml(msg.header, out);
    out << ", ";
  }

  // member: grasp_pose
  {
    out << "grasp_pose: ";
    to_flow_style_yaml(msg.grasp_pose, out);
    out << ", ";
  }

  // member: approach_vector
  {
    out << "approach_vector: ";
    to_flow_style_yaml(msg.approach_vector, out);
    out << ", ";
  }

  // member: retreat_vector
  {
    out << "retreat_vector: ";
    to_flow_style_yaml(msg.retreat_vector, out);
    out << ", ";
  }

  // member: force_threshold
  {
    out << "force_threshold: ";
    rosidl_generator_traits::value_to_yaml(msg.force_threshold, out);
    out << ", ";
  }

  // member: gripper_width
  {
    out << "gripper_width: ";
    rosidl_generator_traits::value_to_yaml(msg.gripper_width, out);
    out << ", ";
  }

  // member: stiffness
  {
    out << "stiffness: ";
    rosidl_generator_traits::value_to_yaml(msg.stiffness, out);
    out << ", ";
  }

  // member: damping
  {
    out << "damping: ";
    rosidl_generator_traits::value_to_yaml(msg.damping, out);
    out << ", ";
  }

  // member: contact_points
  {
    if (msg.contact_points.size() == 0) {
      out << "contact_points: []";
    } else {
      out << "contact_points: [";
      size_t pending_items = msg.contact_points.size();
      for (auto item : msg.contact_points) {
        to_flow_style_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: template_id
  {
    out << "template_id: ";
    rosidl_generator_traits::value_to_yaml(msg.template_id, out);
    out << ", ";
  }

  // member: quality_score
  {
    out << "quality_score: ";
    rosidl_generator_traits::value_to_yaml(msg.quality_score, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const GraspCandidate & msg,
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

  // member: grasp_pose
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "grasp_pose:\n";
    to_block_style_yaml(msg.grasp_pose, out, indentation + 2);
  }

  // member: approach_vector
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "approach_vector:\n";
    to_block_style_yaml(msg.approach_vector, out, indentation + 2);
  }

  // member: retreat_vector
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "retreat_vector:\n";
    to_block_style_yaml(msg.retreat_vector, out, indentation + 2);
  }

  // member: force_threshold
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "force_threshold: ";
    rosidl_generator_traits::value_to_yaml(msg.force_threshold, out);
    out << "\n";
  }

  // member: gripper_width
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "gripper_width: ";
    rosidl_generator_traits::value_to_yaml(msg.gripper_width, out);
    out << "\n";
  }

  // member: stiffness
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "stiffness: ";
    rosidl_generator_traits::value_to_yaml(msg.stiffness, out);
    out << "\n";
  }

  // member: damping
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "damping: ";
    rosidl_generator_traits::value_to_yaml(msg.damping, out);
    out << "\n";
  }

  // member: contact_points
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.contact_points.size() == 0) {
      out << "contact_points: []\n";
    } else {
      out << "contact_points:\n";
      for (auto item : msg.contact_points) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "-\n";
        to_block_style_yaml(item, out, indentation + 2);
      }
    }
  }

  // member: template_id
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "template_id: ";
    rosidl_generator_traits::value_to_yaml(msg.template_id, out);
    out << "\n";
  }

  // member: quality_score
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "quality_score: ";
    rosidl_generator_traits::value_to_yaml(msg.quality_score, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const GraspCandidate & msg, bool use_flow_style = false)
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
  const dexbot_interfaces_mid::msg::GraspCandidate & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_mid::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_mid::msg::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_mid::msg::GraspCandidate & msg)
{
  return dexbot_interfaces_mid::msg::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_mid::msg::GraspCandidate>()
{
  return "dexbot_interfaces_mid::msg::GraspCandidate";
}

template<>
inline const char * name<dexbot_interfaces_mid::msg::GraspCandidate>()
{
  return "dexbot_interfaces_mid/msg/GraspCandidate";
}

template<>
struct has_fixed_size<dexbot_interfaces_mid::msg::GraspCandidate>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<dexbot_interfaces_mid::msg::GraspCandidate>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<dexbot_interfaces_mid::msg::GraspCandidate>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // DEXBOT_INTERFACES_MID__MSG__DETAIL__GRASP_CANDIDATE__TRAITS_HPP_
