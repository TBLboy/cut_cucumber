// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from dexbot_interfaces_low:srv/MoveJointSequence.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_JOINT_SEQUENCE__TRAITS_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_JOINT_SEQUENCE__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "dexbot_interfaces_low/srv/detail/move_joint_sequence__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace dexbot_interfaces_low
{

namespace srv
{

inline void to_flow_style_yaml(
  const MoveJointSequence_Request & msg,
  std::ostream & out)
{
  out << "{";
  // member: target_joints_flat
  {
    if (msg.target_joints_flat.size() == 0) {
      out << "target_joints_flat: []";
    } else {
      out << "target_joints_flat: [";
      size_t pending_items = msg.target_joints_flat.size();
      for (auto item : msg.target_joints_flat) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: speed
  {
    out << "speed: ";
    rosidl_generator_traits::value_to_yaml(msg.speed, out);
    out << ", ";
  }

  // member: zone_mm
  {
    out << "zone_mm: ";
    rosidl_generator_traits::value_to_yaml(msg.zone_mm, out);
    out << ", ";
  }

  // member: label
  {
    out << "label: ";
    rosidl_generator_traits::value_to_yaml(msg.label, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const MoveJointSequence_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: target_joints_flat
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.target_joints_flat.size() == 0) {
      out << "target_joints_flat: []\n";
    } else {
      out << "target_joints_flat:\n";
      for (auto item : msg.target_joints_flat) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: speed
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "speed: ";
    rosidl_generator_traits::value_to_yaml(msg.speed, out);
    out << "\n";
  }

  // member: zone_mm
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "zone_mm: ";
    rosidl_generator_traits::value_to_yaml(msg.zone_mm, out);
    out << "\n";
  }

  // member: label
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "label: ";
    rosidl_generator_traits::value_to_yaml(msg.label, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const MoveJointSequence_Request & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace srv

}  // namespace dexbot_interfaces_low

namespace rosidl_generator_traits
{

[[deprecated("use dexbot_interfaces_low::srv::to_block_style_yaml() instead")]]
inline void to_yaml(
  const dexbot_interfaces_low::srv::MoveJointSequence_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_low::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_low::srv::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_low::srv::MoveJointSequence_Request & msg)
{
  return dexbot_interfaces_low::srv::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_low::srv::MoveJointSequence_Request>()
{
  return "dexbot_interfaces_low::srv::MoveJointSequence_Request";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::MoveJointSequence_Request>()
{
  return "dexbot_interfaces_low/srv/MoveJointSequence_Request";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::MoveJointSequence_Request>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::MoveJointSequence_Request>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<dexbot_interfaces_low::srv::MoveJointSequence_Request>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace dexbot_interfaces_low
{

namespace srv
{

inline void to_flow_style_yaml(
  const MoveJointSequence_Response & msg,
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
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const MoveJointSequence_Response & msg,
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
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const MoveJointSequence_Response & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace srv

}  // namespace dexbot_interfaces_low

namespace rosidl_generator_traits
{

[[deprecated("use dexbot_interfaces_low::srv::to_block_style_yaml() instead")]]
inline void to_yaml(
  const dexbot_interfaces_low::srv::MoveJointSequence_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_low::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_low::srv::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_low::srv::MoveJointSequence_Response & msg)
{
  return dexbot_interfaces_low::srv::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_low::srv::MoveJointSequence_Response>()
{
  return "dexbot_interfaces_low::srv::MoveJointSequence_Response";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::MoveJointSequence_Response>()
{
  return "dexbot_interfaces_low/srv/MoveJointSequence_Response";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::MoveJointSequence_Response>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::MoveJointSequence_Response>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<dexbot_interfaces_low::srv::MoveJointSequence_Response>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace rosidl_generator_traits
{

template<>
inline const char * data_type<dexbot_interfaces_low::srv::MoveJointSequence>()
{
  return "dexbot_interfaces_low::srv::MoveJointSequence";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::MoveJointSequence>()
{
  return "dexbot_interfaces_low/srv/MoveJointSequence";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::MoveJointSequence>
  : std::integral_constant<
    bool,
    has_fixed_size<dexbot_interfaces_low::srv::MoveJointSequence_Request>::value &&
    has_fixed_size<dexbot_interfaces_low::srv::MoveJointSequence_Response>::value
  >
{
};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::MoveJointSequence>
  : std::integral_constant<
    bool,
    has_bounded_size<dexbot_interfaces_low::srv::MoveJointSequence_Request>::value &&
    has_bounded_size<dexbot_interfaces_low::srv::MoveJointSequence_Response>::value
  >
{
};

template<>
struct is_service<dexbot_interfaces_low::srv::MoveJointSequence>
  : std::true_type
{
};

template<>
struct is_service_request<dexbot_interfaces_low::srv::MoveJointSequence_Request>
  : std::true_type
{
};

template<>
struct is_service_response<dexbot_interfaces_low::srv::MoveJointSequence_Response>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_JOINT_SEQUENCE__TRAITS_HPP_
