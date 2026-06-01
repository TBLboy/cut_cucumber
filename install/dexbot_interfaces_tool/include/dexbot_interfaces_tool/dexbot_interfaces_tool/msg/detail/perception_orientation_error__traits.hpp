// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from dexbot_interfaces_tool:msg/PerceptionOrientationError.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_ORIENTATION_ERROR__TRAITS_HPP_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_ORIENTATION_ERROR__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "dexbot_interfaces_tool/msg/detail/perception_orientation_error__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__traits.hpp"

namespace dexbot_interfaces_tool
{

namespace msg
{

inline void to_flow_style_yaml(
  const PerceptionOrientationError & msg,
  std::ostream & out)
{
  out << "{";
  // member: header
  {
    out << "header: ";
    to_flow_style_yaml(msg.header, out);
    out << ", ";
  }

  // member: predicted_rotation
  {
    if (msg.predicted_rotation.size() == 0) {
      out << "predicted_rotation: []";
    } else {
      out << "predicted_rotation: [";
      size_t pending_items = msg.predicted_rotation.size();
      for (auto item : msg.predicted_rotation) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: ground_truth_rotation
  {
    if (msg.ground_truth_rotation.size() == 0) {
      out << "ground_truth_rotation: []";
    } else {
      out << "ground_truth_rotation: [";
      size_t pending_items = msg.ground_truth_rotation.size();
      for (auto item : msg.ground_truth_rotation) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: orientation_error_rad
  {
    out << "orientation_error_rad: ";
    rosidl_generator_traits::value_to_yaml(msg.orientation_error_rad, out);
    out << ", ";
  }

  // member: orientation_error_deg
  {
    out << "orientation_error_deg: ";
    rosidl_generator_traits::value_to_yaml(msg.orientation_error_deg, out);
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
  const PerceptionOrientationError & msg,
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

  // member: predicted_rotation
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.predicted_rotation.size() == 0) {
      out << "predicted_rotation: []\n";
    } else {
      out << "predicted_rotation:\n";
      for (auto item : msg.predicted_rotation) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: ground_truth_rotation
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.ground_truth_rotation.size() == 0) {
      out << "ground_truth_rotation: []\n";
    } else {
      out << "ground_truth_rotation:\n";
      for (auto item : msg.ground_truth_rotation) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: orientation_error_rad
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "orientation_error_rad: ";
    rosidl_generator_traits::value_to_yaml(msg.orientation_error_rad, out);
    out << "\n";
  }

  // member: orientation_error_deg
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "orientation_error_deg: ";
    rosidl_generator_traits::value_to_yaml(msg.orientation_error_deg, out);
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

inline std::string to_yaml(const PerceptionOrientationError & msg, bool use_flow_style = false)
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
  const dexbot_interfaces_tool::msg::PerceptionOrientationError & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_tool::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_tool::msg::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_tool::msg::PerceptionOrientationError & msg)
{
  return dexbot_interfaces_tool::msg::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_tool::msg::PerceptionOrientationError>()
{
  return "dexbot_interfaces_tool::msg::PerceptionOrientationError";
}

template<>
inline const char * name<dexbot_interfaces_tool::msg::PerceptionOrientationError>()
{
  return "dexbot_interfaces_tool/msg/PerceptionOrientationError";
}

template<>
struct has_fixed_size<dexbot_interfaces_tool::msg::PerceptionOrientationError>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<dexbot_interfaces_tool::msg::PerceptionOrientationError>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<dexbot_interfaces_tool::msg::PerceptionOrientationError>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_ORIENTATION_ERROR__TRAITS_HPP_
