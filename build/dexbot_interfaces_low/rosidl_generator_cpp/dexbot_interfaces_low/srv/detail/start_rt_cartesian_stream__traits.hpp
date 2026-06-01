// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from dexbot_interfaces_low:srv/StartRtCartesianStream.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_RT_CARTESIAN_STREAM__TRAITS_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_RT_CARTESIAN_STREAM__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "dexbot_interfaces_low/srv/detail/start_rt_cartesian_stream__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace dexbot_interfaces_low
{

namespace srv
{

inline void to_flow_style_yaml(
  const StartRtCartesianStream_Request & msg,
  std::ostream & out)
{
  out << "{";
  // member: use_impedance
  {
    out << "use_impedance: ";
    rosidl_generator_traits::value_to_yaml(msg.use_impedance, out);
    out << ", ";
  }

  // member: position_only
  {
    out << "position_only: ";
    rosidl_generator_traits::value_to_yaml(msg.position_only, out);
    out << ", ";
  }

  // member: timeout_ms
  {
    out << "timeout_ms: ";
    rosidl_generator_traits::value_to_yaml(msg.timeout_ms, out);
    out << ", ";
  }

  // member: stiffness
  {
    if (msg.stiffness.size() == 0) {
      out << "stiffness: []";
    } else {
      out << "stiffness: [";
      size_t pending_items = msg.stiffness.size();
      for (auto item : msg.stiffness) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: desired_force
  {
    if (msg.desired_force.size() == 0) {
      out << "desired_force: []";
    } else {
      out << "desired_force: [";
      size_t pending_items = msg.desired_force.size();
      for (auto item : msg.desired_force) {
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
  const StartRtCartesianStream_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: use_impedance
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "use_impedance: ";
    rosidl_generator_traits::value_to_yaml(msg.use_impedance, out);
    out << "\n";
  }

  // member: position_only
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "position_only: ";
    rosidl_generator_traits::value_to_yaml(msg.position_only, out);
    out << "\n";
  }

  // member: timeout_ms
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "timeout_ms: ";
    rosidl_generator_traits::value_to_yaml(msg.timeout_ms, out);
    out << "\n";
  }

  // member: stiffness
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.stiffness.size() == 0) {
      out << "stiffness: []\n";
    } else {
      out << "stiffness:\n";
      for (auto item : msg.stiffness) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: desired_force
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.desired_force.size() == 0) {
      out << "desired_force: []\n";
    } else {
      out << "desired_force:\n";
      for (auto item : msg.desired_force) {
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

inline std::string to_yaml(const StartRtCartesianStream_Request & msg, bool use_flow_style = false)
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
  const dexbot_interfaces_low::srv::StartRtCartesianStream_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_low::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_low::srv::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_low::srv::StartRtCartesianStream_Request & msg)
{
  return dexbot_interfaces_low::srv::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_low::srv::StartRtCartesianStream_Request>()
{
  return "dexbot_interfaces_low::srv::StartRtCartesianStream_Request";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::StartRtCartesianStream_Request>()
{
  return "dexbot_interfaces_low/srv/StartRtCartesianStream_Request";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::StartRtCartesianStream_Request>
  : std::integral_constant<bool, true> {};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::StartRtCartesianStream_Request>
  : std::integral_constant<bool, true> {};

template<>
struct is_message<dexbot_interfaces_low::srv::StartRtCartesianStream_Request>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace dexbot_interfaces_low
{

namespace srv
{

inline void to_flow_style_yaml(
  const StartRtCartesianStream_Response & msg,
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
  const StartRtCartesianStream_Response & msg,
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

inline std::string to_yaml(const StartRtCartesianStream_Response & msg, bool use_flow_style = false)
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
  const dexbot_interfaces_low::srv::StartRtCartesianStream_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_low::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_low::srv::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_low::srv::StartRtCartesianStream_Response & msg)
{
  return dexbot_interfaces_low::srv::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_low::srv::StartRtCartesianStream_Response>()
{
  return "dexbot_interfaces_low::srv::StartRtCartesianStream_Response";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::StartRtCartesianStream_Response>()
{
  return "dexbot_interfaces_low/srv/StartRtCartesianStream_Response";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::StartRtCartesianStream_Response>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::StartRtCartesianStream_Response>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<dexbot_interfaces_low::srv::StartRtCartesianStream_Response>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace rosidl_generator_traits
{

template<>
inline const char * data_type<dexbot_interfaces_low::srv::StartRtCartesianStream>()
{
  return "dexbot_interfaces_low::srv::StartRtCartesianStream";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::StartRtCartesianStream>()
{
  return "dexbot_interfaces_low/srv/StartRtCartesianStream";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::StartRtCartesianStream>
  : std::integral_constant<
    bool,
    has_fixed_size<dexbot_interfaces_low::srv::StartRtCartesianStream_Request>::value &&
    has_fixed_size<dexbot_interfaces_low::srv::StartRtCartesianStream_Response>::value
  >
{
};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::StartRtCartesianStream>
  : std::integral_constant<
    bool,
    has_bounded_size<dexbot_interfaces_low::srv::StartRtCartesianStream_Request>::value &&
    has_bounded_size<dexbot_interfaces_low::srv::StartRtCartesianStream_Response>::value
  >
{
};

template<>
struct is_service<dexbot_interfaces_low::srv::StartRtCartesianStream>
  : std::true_type
{
};

template<>
struct is_service_request<dexbot_interfaces_low::srv::StartRtCartesianStream_Request>
  : std::true_type
{
};

template<>
struct is_service_response<dexbot_interfaces_low::srv::StartRtCartesianStream_Response>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_RT_CARTESIAN_STREAM__TRAITS_HPP_
