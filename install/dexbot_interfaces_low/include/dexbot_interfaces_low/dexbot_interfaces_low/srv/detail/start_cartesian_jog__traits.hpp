// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from dexbot_interfaces_low:srv/StartCartesianJog.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_CARTESIAN_JOG__TRAITS_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_CARTESIAN_JOG__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "dexbot_interfaces_low/srv/detail/start_cartesian_jog__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace dexbot_interfaces_low
{

namespace srv
{

inline void to_flow_style_yaml(
  const StartCartesianJog_Request & msg,
  std::ostream & out)
{
  out << "{";
  // member: axis
  {
    out << "axis: ";
    rosidl_generator_traits::value_to_yaml(msg.axis, out);
    out << ", ";
  }

  // member: direction
  {
    out << "direction: ";
    rosidl_generator_traits::value_to_yaml(msg.direction, out);
    out << ", ";
  }

  // member: step_mm
  {
    out << "step_mm: ";
    rosidl_generator_traits::value_to_yaml(msg.step_mm, out);
    out << ", ";
  }

  // member: rate_hz
  {
    out << "rate_hz: ";
    rosidl_generator_traits::value_to_yaml(msg.rate_hz, out);
    out << ", ";
  }

  // member: speed
  {
    out << "speed: ";
    rosidl_generator_traits::value_to_yaml(msg.speed, out);
    out << ", ";
  }

  // member: use_orientation
  {
    out << "use_orientation: ";
    rosidl_generator_traits::value_to_yaml(msg.use_orientation, out);
    out << ", ";
  }

  // member: z_floor
  {
    out << "z_floor: ";
    rosidl_generator_traits::value_to_yaml(msg.z_floor, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const StartCartesianJog_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: axis
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "axis: ";
    rosidl_generator_traits::value_to_yaml(msg.axis, out);
    out << "\n";
  }

  // member: direction
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "direction: ";
    rosidl_generator_traits::value_to_yaml(msg.direction, out);
    out << "\n";
  }

  // member: step_mm
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "step_mm: ";
    rosidl_generator_traits::value_to_yaml(msg.step_mm, out);
    out << "\n";
  }

  // member: rate_hz
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "rate_hz: ";
    rosidl_generator_traits::value_to_yaml(msg.rate_hz, out);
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

  // member: use_orientation
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "use_orientation: ";
    rosidl_generator_traits::value_to_yaml(msg.use_orientation, out);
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
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const StartCartesianJog_Request & msg, bool use_flow_style = false)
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
  const dexbot_interfaces_low::srv::StartCartesianJog_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_low::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_low::srv::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_low::srv::StartCartesianJog_Request & msg)
{
  return dexbot_interfaces_low::srv::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_low::srv::StartCartesianJog_Request>()
{
  return "dexbot_interfaces_low::srv::StartCartesianJog_Request";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::StartCartesianJog_Request>()
{
  return "dexbot_interfaces_low/srv/StartCartesianJog_Request";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::StartCartesianJog_Request>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::StartCartesianJog_Request>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<dexbot_interfaces_low::srv::StartCartesianJog_Request>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace dexbot_interfaces_low
{

namespace srv
{

inline void to_flow_style_yaml(
  const StartCartesianJog_Response & msg,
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
  const StartCartesianJog_Response & msg,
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

inline std::string to_yaml(const StartCartesianJog_Response & msg, bool use_flow_style = false)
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
  const dexbot_interfaces_low::srv::StartCartesianJog_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_low::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_low::srv::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_low::srv::StartCartesianJog_Response & msg)
{
  return dexbot_interfaces_low::srv::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_low::srv::StartCartesianJog_Response>()
{
  return "dexbot_interfaces_low::srv::StartCartesianJog_Response";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::StartCartesianJog_Response>()
{
  return "dexbot_interfaces_low/srv/StartCartesianJog_Response";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::StartCartesianJog_Response>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::StartCartesianJog_Response>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<dexbot_interfaces_low::srv::StartCartesianJog_Response>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace rosidl_generator_traits
{

template<>
inline const char * data_type<dexbot_interfaces_low::srv::StartCartesianJog>()
{
  return "dexbot_interfaces_low::srv::StartCartesianJog";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::StartCartesianJog>()
{
  return "dexbot_interfaces_low/srv/StartCartesianJog";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::StartCartesianJog>
  : std::integral_constant<
    bool,
    has_fixed_size<dexbot_interfaces_low::srv::StartCartesianJog_Request>::value &&
    has_fixed_size<dexbot_interfaces_low::srv::StartCartesianJog_Response>::value
  >
{
};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::StartCartesianJog>
  : std::integral_constant<
    bool,
    has_bounded_size<dexbot_interfaces_low::srv::StartCartesianJog_Request>::value &&
    has_bounded_size<dexbot_interfaces_low::srv::StartCartesianJog_Response>::value
  >
{
};

template<>
struct is_service<dexbot_interfaces_low::srv::StartCartesianJog>
  : std::true_type
{
};

template<>
struct is_service_request<dexbot_interfaces_low::srv::StartCartesianJog_Request>
  : std::true_type
{
};

template<>
struct is_service_response<dexbot_interfaces_low::srv::StartCartesianJog_Response>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_CARTESIAN_JOG__TRAITS_HPP_
