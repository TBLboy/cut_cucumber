// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from dexbot_interfaces_low:srv/StartRtFollow.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_RT_FOLLOW__TRAITS_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_RT_FOLLOW__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "dexbot_interfaces_low/srv/detail/start_rt_follow__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace dexbot_interfaces_low
{

namespace srv
{

inline void to_flow_style_yaml(
  const StartRtFollow_Request & msg,
  std::ostream & out)
{
  out << "{";
  // member: seq
  {
    out << "seq: ";
    rosidl_generator_traits::value_to_yaml(msg.seq, out);
    out << ", ";
  }

  // member: hz
  {
    out << "hz: ";
    rosidl_generator_traits::value_to_yaml(msg.hz, out);
    out << ", ";
  }

  // member: segment_s
  {
    out << "segment_s: ";
    rosidl_generator_traits::value_to_yaml(msg.segment_s, out);
    out << ", ";
  }

  // member: state_ms
  {
    out << "state_ms: ";
    rosidl_generator_traits::value_to_yaml(msg.state_ms, out);
    out << ", ";
  }

  // member: speed
  {
    out << "speed: ";
    rosidl_generator_traits::value_to_yaml(msg.speed, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const StartRtFollow_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: seq
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "seq: ";
    rosidl_generator_traits::value_to_yaml(msg.seq, out);
    out << "\n";
  }

  // member: hz
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "hz: ";
    rosidl_generator_traits::value_to_yaml(msg.hz, out);
    out << "\n";
  }

  // member: segment_s
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "segment_s: ";
    rosidl_generator_traits::value_to_yaml(msg.segment_s, out);
    out << "\n";
  }

  // member: state_ms
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "state_ms: ";
    rosidl_generator_traits::value_to_yaml(msg.state_ms, out);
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
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const StartRtFollow_Request & msg, bool use_flow_style = false)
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
  const dexbot_interfaces_low::srv::StartRtFollow_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_low::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_low::srv::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_low::srv::StartRtFollow_Request & msg)
{
  return dexbot_interfaces_low::srv::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_low::srv::StartRtFollow_Request>()
{
  return "dexbot_interfaces_low::srv::StartRtFollow_Request";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::StartRtFollow_Request>()
{
  return "dexbot_interfaces_low/srv/StartRtFollow_Request";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::StartRtFollow_Request>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::StartRtFollow_Request>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<dexbot_interfaces_low::srv::StartRtFollow_Request>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace dexbot_interfaces_low
{

namespace srv
{

inline void to_flow_style_yaml(
  const StartRtFollow_Response & msg,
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
  const StartRtFollow_Response & msg,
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

inline std::string to_yaml(const StartRtFollow_Response & msg, bool use_flow_style = false)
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
  const dexbot_interfaces_low::srv::StartRtFollow_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_low::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_low::srv::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_low::srv::StartRtFollow_Response & msg)
{
  return dexbot_interfaces_low::srv::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_low::srv::StartRtFollow_Response>()
{
  return "dexbot_interfaces_low::srv::StartRtFollow_Response";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::StartRtFollow_Response>()
{
  return "dexbot_interfaces_low/srv/StartRtFollow_Response";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::StartRtFollow_Response>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::StartRtFollow_Response>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<dexbot_interfaces_low::srv::StartRtFollow_Response>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace rosidl_generator_traits
{

template<>
inline const char * data_type<dexbot_interfaces_low::srv::StartRtFollow>()
{
  return "dexbot_interfaces_low::srv::StartRtFollow";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::StartRtFollow>()
{
  return "dexbot_interfaces_low/srv/StartRtFollow";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::StartRtFollow>
  : std::integral_constant<
    bool,
    has_fixed_size<dexbot_interfaces_low::srv::StartRtFollow_Request>::value &&
    has_fixed_size<dexbot_interfaces_low::srv::StartRtFollow_Response>::value
  >
{
};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::StartRtFollow>
  : std::integral_constant<
    bool,
    has_bounded_size<dexbot_interfaces_low::srv::StartRtFollow_Request>::value &&
    has_bounded_size<dexbot_interfaces_low::srv::StartRtFollow_Response>::value
  >
{
};

template<>
struct is_service<dexbot_interfaces_low::srv::StartRtFollow>
  : std::true_type
{
};

template<>
struct is_service_request<dexbot_interfaces_low::srv::StartRtFollow_Request>
  : std::true_type
{
};

template<>
struct is_service_response<dexbot_interfaces_low::srv::StartRtFollow_Response>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_RT_FOLLOW__TRAITS_HPP_
