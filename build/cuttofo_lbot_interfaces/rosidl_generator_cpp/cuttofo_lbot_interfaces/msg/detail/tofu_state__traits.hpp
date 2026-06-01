// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from cuttofo_lbot_interfaces:msg/TofuState.idl
// generated code does not contain a copyright notice

#ifndef CUTTOFO_LBOT_INTERFACES__MSG__DETAIL__TOFU_STATE__TRAITS_HPP_
#define CUTTOFO_LBOT_INTERFACES__MSG__DETAIL__TOFU_STATE__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "cuttofo_lbot_interfaces/msg/detail/tofu_state__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__traits.hpp"
// Member 'pose'
#include "geometry_msgs/msg/detail/pose__traits.hpp"
// Member 'top_corners'
// Member 'tcp_target'
#include "geometry_msgs/msg/detail/point__traits.hpp"
// Member 'edge_dir'
#include "geometry_msgs/msg/detail/vector3__traits.hpp"

namespace cuttofo_lbot_interfaces
{

namespace msg
{

inline void to_flow_style_yaml(
  const TofuState & msg,
  std::ostream & out)
{
  out << "{";
  // member: header
  {
    out << "header: ";
    to_flow_style_yaml(msg.header, out);
    out << ", ";
  }

  // member: pose
  {
    out << "pose: ";
    to_flow_style_yaml(msg.pose, out);
    out << ", ";
  }

  // member: extents
  {
    if (msg.extents.size() == 0) {
      out << "extents: []";
    } else {
      out << "extents: [";
      size_t pending_items = msg.extents.size();
      for (auto item : msg.extents) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: confidence
  {
    out << "confidence: ";
    rosidl_generator_traits::value_to_yaml(msg.confidence, out);
    out << ", ";
  }

  // member: top_corners
  {
    if (msg.top_corners.size() == 0) {
      out << "top_corners: []";
    } else {
      out << "top_corners: [";
      size_t pending_items = msg.top_corners.size();
      for (auto item : msg.top_corners) {
        to_flow_style_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: edge_dir
  {
    out << "edge_dir: ";
    to_flow_style_yaml(msg.edge_dir, out);
    out << ", ";
  }

  // member: tcp_target
  {
    out << "tcp_target: ";
    to_flow_style_yaml(msg.tcp_target, out);
    out << ", ";
  }

  // member: top_y
  {
    out << "top_y: ";
    rosidl_generator_traits::value_to_yaml(msg.top_y, out);
    out << ", ";
  }

  // member: health_state
  {
    out << "health_state: ";
    rosidl_generator_traits::value_to_yaml(msg.health_state, out);
    out << ", ";
  }

  // member: last_update_age
  {
    out << "last_update_age: ";
    rosidl_generator_traits::value_to_yaml(msg.last_update_age, out);
    out << ", ";
  }

  // member: stable_frames
  {
    out << "stable_frames: ";
    rosidl_generator_traits::value_to_yaml(msg.stable_frames, out);
    out << ", ";
  }

  // member: source_status
  {
    out << "source_status: ";
    rosidl_generator_traits::value_to_yaml(msg.source_status, out);
    out << ", ";
  }

  // member: lost_reason
  {
    out << "lost_reason: ";
    rosidl_generator_traits::value_to_yaml(msg.lost_reason, out);
    out << ", ";
  }

  // member: is_valid
  {
    out << "is_valid: ";
    rosidl_generator_traits::value_to_yaml(msg.is_valid, out);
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
  const TofuState & msg,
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

  // member: pose
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "pose:\n";
    to_block_style_yaml(msg.pose, out, indentation + 2);
  }

  // member: extents
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.extents.size() == 0) {
      out << "extents: []\n";
    } else {
      out << "extents:\n";
      for (auto item : msg.extents) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: confidence
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "confidence: ";
    rosidl_generator_traits::value_to_yaml(msg.confidence, out);
    out << "\n";
  }

  // member: top_corners
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.top_corners.size() == 0) {
      out << "top_corners: []\n";
    } else {
      out << "top_corners:\n";
      for (auto item : msg.top_corners) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "-\n";
        to_block_style_yaml(item, out, indentation + 2);
      }
    }
  }

  // member: edge_dir
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "edge_dir:\n";
    to_block_style_yaml(msg.edge_dir, out, indentation + 2);
  }

  // member: tcp_target
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "tcp_target:\n";
    to_block_style_yaml(msg.tcp_target, out, indentation + 2);
  }

  // member: top_y
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "top_y: ";
    rosidl_generator_traits::value_to_yaml(msg.top_y, out);
    out << "\n";
  }

  // member: health_state
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "health_state: ";
    rosidl_generator_traits::value_to_yaml(msg.health_state, out);
    out << "\n";
  }

  // member: last_update_age
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "last_update_age: ";
    rosidl_generator_traits::value_to_yaml(msg.last_update_age, out);
    out << "\n";
  }

  // member: stable_frames
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "stable_frames: ";
    rosidl_generator_traits::value_to_yaml(msg.stable_frames, out);
    out << "\n";
  }

  // member: source_status
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "source_status: ";
    rosidl_generator_traits::value_to_yaml(msg.source_status, out);
    out << "\n";
  }

  // member: lost_reason
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "lost_reason: ";
    rosidl_generator_traits::value_to_yaml(msg.lost_reason, out);
    out << "\n";
  }

  // member: is_valid
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "is_valid: ";
    rosidl_generator_traits::value_to_yaml(msg.is_valid, out);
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

inline std::string to_yaml(const TofuState & msg, bool use_flow_style = false)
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

}  // namespace cuttofo_lbot_interfaces

namespace rosidl_generator_traits
{

[[deprecated("use cuttofo_lbot_interfaces::msg::to_block_style_yaml() instead")]]
inline void to_yaml(
  const cuttofo_lbot_interfaces::msg::TofuState & msg,
  std::ostream & out, size_t indentation = 0)
{
  cuttofo_lbot_interfaces::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use cuttofo_lbot_interfaces::msg::to_yaml() instead")]]
inline std::string to_yaml(const cuttofo_lbot_interfaces::msg::TofuState & msg)
{
  return cuttofo_lbot_interfaces::msg::to_yaml(msg);
}

template<>
inline const char * data_type<cuttofo_lbot_interfaces::msg::TofuState>()
{
  return "cuttofo_lbot_interfaces::msg::TofuState";
}

template<>
inline const char * name<cuttofo_lbot_interfaces::msg::TofuState>()
{
  return "cuttofo_lbot_interfaces/msg/TofuState";
}

template<>
struct has_fixed_size<cuttofo_lbot_interfaces::msg::TofuState>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<cuttofo_lbot_interfaces::msg::TofuState>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<cuttofo_lbot_interfaces::msg::TofuState>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // CUTTOFO_LBOT_INTERFACES__MSG__DETAIL__TOFU_STATE__TRAITS_HPP_
