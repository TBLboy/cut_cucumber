// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from dexbot_interfaces_low:srv/ValidateTrajectory.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__VALIDATE_TRAJECTORY__TRAITS_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__VALIDATE_TRAJECTORY__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "dexbot_interfaces_low/srv/detail/validate_trajectory__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__traits.hpp"
// Member 'trajectory'
#include "dexbot_interfaces_low/msg/detail/trajectory_command__traits.hpp"

namespace dexbot_interfaces_low
{

namespace srv
{

inline void to_flow_style_yaml(
  const ValidateTrajectory_Request & msg,
  std::ostream & out)
{
  out << "{";
  // member: header
  {
    out << "header: ";
    to_flow_style_yaml(msg.header, out);
    out << ", ";
  }

  // member: trajectory
  {
    out << "trajectory: ";
    to_flow_style_yaml(msg.trajectory, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ValidateTrajectory_Request & msg,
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

  // member: trajectory
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "trajectory:\n";
    to_block_style_yaml(msg.trajectory, out, indentation + 2);
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ValidateTrajectory_Request & msg, bool use_flow_style = false)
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
  const dexbot_interfaces_low::srv::ValidateTrajectory_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_low::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_low::srv::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_low::srv::ValidateTrajectory_Request & msg)
{
  return dexbot_interfaces_low::srv::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_low::srv::ValidateTrajectory_Request>()
{
  return "dexbot_interfaces_low::srv::ValidateTrajectory_Request";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::ValidateTrajectory_Request>()
{
  return "dexbot_interfaces_low/srv/ValidateTrajectory_Request";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::ValidateTrajectory_Request>
  : std::integral_constant<bool, has_fixed_size<dexbot_interfaces_low::msg::TrajectoryCommand>::value && has_fixed_size<std_msgs::msg::Header>::value> {};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::ValidateTrajectory_Request>
  : std::integral_constant<bool, has_bounded_size<dexbot_interfaces_low::msg::TrajectoryCommand>::value && has_bounded_size<std_msgs::msg::Header>::value> {};

template<>
struct is_message<dexbot_interfaces_low::srv::ValidateTrajectory_Request>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace dexbot_interfaces_low
{

namespace srv
{

inline void to_flow_style_yaml(
  const ValidateTrajectory_Response & msg,
  std::ostream & out)
{
  out << "{";
  // member: valid
  {
    out << "valid: ";
    rosidl_generator_traits::value_to_yaml(msg.valid, out);
    out << ", ";
  }

  // member: message
  {
    out << "message: ";
    rosidl_generator_traits::value_to_yaml(msg.message, out);
    out << ", ";
  }

  // member: violations
  {
    if (msg.violations.size() == 0) {
      out << "violations: []";
    } else {
      out << "violations: [";
      size_t pending_items = msg.violations.size();
      for (auto item : msg.violations) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: validation_time_ms
  {
    out << "validation_time_ms: ";
    rosidl_generator_traits::value_to_yaml(msg.validation_time_ms, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ValidateTrajectory_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: valid
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "valid: ";
    rosidl_generator_traits::value_to_yaml(msg.valid, out);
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

  // member: violations
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.violations.size() == 0) {
      out << "violations: []\n";
    } else {
      out << "violations:\n";
      for (auto item : msg.violations) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: validation_time_ms
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "validation_time_ms: ";
    rosidl_generator_traits::value_to_yaml(msg.validation_time_ms, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ValidateTrajectory_Response & msg, bool use_flow_style = false)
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
  const dexbot_interfaces_low::srv::ValidateTrajectory_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_low::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_low::srv::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_low::srv::ValidateTrajectory_Response & msg)
{
  return dexbot_interfaces_low::srv::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_low::srv::ValidateTrajectory_Response>()
{
  return "dexbot_interfaces_low::srv::ValidateTrajectory_Response";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::ValidateTrajectory_Response>()
{
  return "dexbot_interfaces_low/srv/ValidateTrajectory_Response";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::ValidateTrajectory_Response>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::ValidateTrajectory_Response>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<dexbot_interfaces_low::srv::ValidateTrajectory_Response>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace rosidl_generator_traits
{

template<>
inline const char * data_type<dexbot_interfaces_low::srv::ValidateTrajectory>()
{
  return "dexbot_interfaces_low::srv::ValidateTrajectory";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::ValidateTrajectory>()
{
  return "dexbot_interfaces_low/srv/ValidateTrajectory";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::ValidateTrajectory>
  : std::integral_constant<
    bool,
    has_fixed_size<dexbot_interfaces_low::srv::ValidateTrajectory_Request>::value &&
    has_fixed_size<dexbot_interfaces_low::srv::ValidateTrajectory_Response>::value
  >
{
};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::ValidateTrajectory>
  : std::integral_constant<
    bool,
    has_bounded_size<dexbot_interfaces_low::srv::ValidateTrajectory_Request>::value &&
    has_bounded_size<dexbot_interfaces_low::srv::ValidateTrajectory_Response>::value
  >
{
};

template<>
struct is_service<dexbot_interfaces_low::srv::ValidateTrajectory>
  : std::true_type
{
};

template<>
struct is_service_request<dexbot_interfaces_low::srv::ValidateTrajectory_Request>
  : std::true_type
{
};

template<>
struct is_service_response<dexbot_interfaces_low::srv::ValidateTrajectory_Response>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__VALIDATE_TRAJECTORY__TRAITS_HPP_
