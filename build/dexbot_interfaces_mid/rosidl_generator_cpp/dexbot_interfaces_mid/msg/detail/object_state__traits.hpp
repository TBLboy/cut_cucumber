// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from dexbot_interfaces_mid:msg/ObjectState.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_MID__MSG__DETAIL__OBJECT_STATE__TRAITS_HPP_
#define DEXBOT_INTERFACES_MID__MSG__DETAIL__OBJECT_STATE__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "dexbot_interfaces_mid/msg/detail/object_state__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__traits.hpp"
// Member 'pose'
#include "geometry_msgs/msg/detail/pose__traits.hpp"
// Member 'principal_axis'
#include "geometry_msgs/msg/detail/vector3__traits.hpp"
// Member 'mask_image'
#include "sensor_msgs/msg/detail/image__traits.hpp"
// Member 'point_cloud_fragment'
#include "sensor_msgs/msg/detail/point_cloud2__traits.hpp"
// Member 'contact_points'
#include "geometry_msgs/msg/detail/point__traits.hpp"

namespace dexbot_interfaces_mid
{

namespace msg
{

inline void to_flow_style_yaml(
  const ObjectState & msg,
  std::ostream & out)
{
  out << "{";
  // member: header
  {
    out << "header: ";
    to_flow_style_yaml(msg.header, out);
    out << ", ";
  }

  // member: id
  {
    out << "id: ";
    rosidl_generator_traits::value_to_yaml(msg.id, out);
    out << ", ";
  }

  // member: class_id
  {
    out << "class_id: ";
    rosidl_generator_traits::value_to_yaml(msg.class_id, out);
    out << ", ";
  }

  // member: confidence
  {
    out << "confidence: ";
    rosidl_generator_traits::value_to_yaml(msg.confidence, out);
    out << ", ";
  }

  // member: pose
  {
    out << "pose: ";
    to_flow_style_yaml(msg.pose, out);
    out << ", ";
  }

  // member: principal_axis
  {
    out << "principal_axis: ";
    to_flow_style_yaml(msg.principal_axis, out);
    out << ", ";
  }

  // member: mask_image
  {
    out << "mask_image: ";
    to_flow_style_yaml(msg.mask_image, out);
    out << ", ";
  }

  // member: point_cloud_fragment
  {
    out << "point_cloud_fragment: ";
    to_flow_style_yaml(msg.point_cloud_fragment, out);
    out << ", ";
  }

  // member: geometric_features
  {
    if (msg.geometric_features.size() == 0) {
      out << "geometric_features: []";
    } else {
      out << "geometric_features: [";
      size_t pending_items = msg.geometric_features.size();
      for (auto item : msg.geometric_features) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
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

  // member: algorithm_version
  {
    out << "algorithm_version: ";
    rosidl_generator_traits::value_to_yaml(msg.algorithm_version, out);
    out << ", ";
  }

  // member: processing_time_ms
  {
    out << "processing_time_ms: ";
    rosidl_generator_traits::value_to_yaml(msg.processing_time_ms, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ObjectState & msg,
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

  // member: id
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "id: ";
    rosidl_generator_traits::value_to_yaml(msg.id, out);
    out << "\n";
  }

  // member: class_id
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "class_id: ";
    rosidl_generator_traits::value_to_yaml(msg.class_id, out);
    out << "\n";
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

  // member: pose
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "pose:\n";
    to_block_style_yaml(msg.pose, out, indentation + 2);
  }

  // member: principal_axis
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "principal_axis:\n";
    to_block_style_yaml(msg.principal_axis, out, indentation + 2);
  }

  // member: mask_image
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "mask_image:\n";
    to_block_style_yaml(msg.mask_image, out, indentation + 2);
  }

  // member: point_cloud_fragment
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "point_cloud_fragment:\n";
    to_block_style_yaml(msg.point_cloud_fragment, out, indentation + 2);
  }

  // member: geometric_features
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.geometric_features.size() == 0) {
      out << "geometric_features: []\n";
    } else {
      out << "geometric_features:\n";
      for (auto item : msg.geometric_features) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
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

  // member: algorithm_version
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "algorithm_version: ";
    rosidl_generator_traits::value_to_yaml(msg.algorithm_version, out);
    out << "\n";
  }

  // member: processing_time_ms
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "processing_time_ms: ";
    rosidl_generator_traits::value_to_yaml(msg.processing_time_ms, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ObjectState & msg, bool use_flow_style = false)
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
  const dexbot_interfaces_mid::msg::ObjectState & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_mid::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_mid::msg::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_mid::msg::ObjectState & msg)
{
  return dexbot_interfaces_mid::msg::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_mid::msg::ObjectState>()
{
  return "dexbot_interfaces_mid::msg::ObjectState";
}

template<>
inline const char * name<dexbot_interfaces_mid::msg::ObjectState>()
{
  return "dexbot_interfaces_mid/msg/ObjectState";
}

template<>
struct has_fixed_size<dexbot_interfaces_mid::msg::ObjectState>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<dexbot_interfaces_mid::msg::ObjectState>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<dexbot_interfaces_mid::msg::ObjectState>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // DEXBOT_INTERFACES_MID__MSG__DETAIL__OBJECT_STATE__TRAITS_HPP_
