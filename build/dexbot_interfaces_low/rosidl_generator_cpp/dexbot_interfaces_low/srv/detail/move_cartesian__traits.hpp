// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from dexbot_interfaces_low:srv/MoveCartesian.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_CARTESIAN__TRAITS_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_CARTESIAN__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "dexbot_interfaces_low/srv/detail/move_cartesian__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

// Include directives for member types
// Member 'target_pose'
#include "geometry_msgs/msg/detail/pose__traits.hpp"

namespace dexbot_interfaces_low
{

namespace srv
{

inline void to_flow_style_yaml(
  const MoveCartesian_Request & msg,
  std::ostream & out)
{
  out << "{";
  // member: target_pose
  {
    out << "target_pose: ";
    to_flow_style_yaml(msg.target_pose, out);
    out << ", ";
  }

  // member: use_orientation
  {
    out << "use_orientation: ";
    rosidl_generator_traits::value_to_yaml(msg.use_orientation, out);
    out << ", ";
  }

  // member: speed
  {
    out << "speed: ";
    rosidl_generator_traits::value_to_yaml(msg.speed, out);
    out << ", ";
  }

  // member: label
  {
    out << "label: ";
    rosidl_generator_traits::value_to_yaml(msg.label, out);
    out << ", ";
  }

  // member: z_floor
  {
    out << "z_floor: ";
    rosidl_generator_traits::value_to_yaml(msg.z_floor, out);
    out << ", ";
  }

  // member: skip_validation
  {
    out << "skip_validation: ";
    rosidl_generator_traits::value_to_yaml(msg.skip_validation, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const MoveCartesian_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: target_pose
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "target_pose:\n";
    to_block_style_yaml(msg.target_pose, out, indentation + 2);
  }

  // member: use_orientation
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "use_orientation: ";
    rosidl_generator_traits::value_to_yaml(msg.use_orientation, out);
    out << "\n";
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

  // member: label
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "label: ";
    rosidl_generator_traits::value_to_yaml(msg.label, out);
    out << "\n";
  }

  // member: z_floor
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "z_floor: ";
    rosidl_generator_traits::value_to_yaml(msg.z_floor, out);
    out << "\n";
  }

  // member: skip_validation
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "skip_validation: ";
    rosidl_generator_traits::value_to_yaml(msg.skip_validation, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const MoveCartesian_Request & msg, bool use_flow_style = false)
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
  const dexbot_interfaces_low::srv::MoveCartesian_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_low::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_low::srv::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_low::srv::MoveCartesian_Request & msg)
{
  return dexbot_interfaces_low::srv::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_low::srv::MoveCartesian_Request>()
{
  return "dexbot_interfaces_low::srv::MoveCartesian_Request";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::MoveCartesian_Request>()
{
  return "dexbot_interfaces_low/srv/MoveCartesian_Request";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::MoveCartesian_Request>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::MoveCartesian_Request>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<dexbot_interfaces_low::srv::MoveCartesian_Request>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace dexbot_interfaces_low
{

namespace srv
{

inline void to_flow_style_yaml(
  const MoveCartesian_Response & msg,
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
  const MoveCartesian_Response & msg,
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

inline std::string to_yaml(const MoveCartesian_Response & msg, bool use_flow_style = false)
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
  const dexbot_interfaces_low::srv::MoveCartesian_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_low::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_low::srv::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_low::srv::MoveCartesian_Response & msg)
{
  return dexbot_interfaces_low::srv::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_low::srv::MoveCartesian_Response>()
{
  return "dexbot_interfaces_low::srv::MoveCartesian_Response";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::MoveCartesian_Response>()
{
  return "dexbot_interfaces_low/srv/MoveCartesian_Response";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::MoveCartesian_Response>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::MoveCartesian_Response>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<dexbot_interfaces_low::srv::MoveCartesian_Response>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace rosidl_generator_traits
{

template<>
inline const char * data_type<dexbot_interfaces_low::srv::MoveCartesian>()
{
  return "dexbot_interfaces_low::srv::MoveCartesian";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::MoveCartesian>()
{
  return "dexbot_interfaces_low/srv/MoveCartesian";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::MoveCartesian>
  : std::integral_constant<
    bool,
    has_fixed_size<dexbot_interfaces_low::srv::MoveCartesian_Request>::value &&
    has_fixed_size<dexbot_interfaces_low::srv::MoveCartesian_Response>::value
  >
{
};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::MoveCartesian>
  : std::integral_constant<
    bool,
    has_bounded_size<dexbot_interfaces_low::srv::MoveCartesian_Request>::value &&
    has_bounded_size<dexbot_interfaces_low::srv::MoveCartesian_Response>::value
  >
{
};

template<>
struct is_service<dexbot_interfaces_low::srv::MoveCartesian>
  : std::true_type
{
};

template<>
struct is_service_request<dexbot_interfaces_low::srv::MoveCartesian_Request>
  : std::true_type
{
};

template<>
struct is_service_response<dexbot_interfaces_low::srv::MoveCartesian_Response>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_CARTESIAN__TRAITS_HPP_
