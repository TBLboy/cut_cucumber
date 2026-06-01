// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from dexbot_interfaces_low:srv/MoveRtCartesianPath.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_RT_CARTESIAN_PATH__TRAITS_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_RT_CARTESIAN_PATH__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "dexbot_interfaces_low/srv/detail/move_rt_cartesian_path__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

// Include directives for member types
// Member 'waypoints'
#include "geometry_msgs/msg/detail/pose__traits.hpp"

namespace dexbot_interfaces_low
{

namespace srv
{

inline void to_flow_style_yaml(
  const MoveRtCartesianPath_Request & msg,
  std::ostream & out)
{
  out << "{";
  // member: waypoints
  {
    if (msg.waypoints.size() == 0) {
      out << "waypoints: []";
    } else {
      out << "waypoints: [";
      size_t pending_items = msg.waypoints.size();
      for (auto item : msg.waypoints) {
        to_flow_style_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: duration_s
  {
    out << "duration_s: ";
    rosidl_generator_traits::value_to_yaml(msg.duration_s, out);
    out << ", ";
  }

  // member: speed_scale
  {
    out << "speed_scale: ";
    rosidl_generator_traits::value_to_yaml(msg.speed_scale, out);
    out << ", ";
  }

  // member: max_linear_velocity
  {
    out << "max_linear_velocity: ";
    rosidl_generator_traits::value_to_yaml(msg.max_linear_velocity, out);
    out << ", ";
  }

  // member: max_acceleration
  {
    out << "max_acceleration: ";
    rosidl_generator_traits::value_to_yaml(msg.max_acceleration, out);
    out << ", ";
  }

  // member: max_angular_velocity
  {
    out << "max_angular_velocity: ";
    rosidl_generator_traits::value_to_yaml(msg.max_angular_velocity, out);
    out << ", ";
  }

  // member: use_impedance
  {
    out << "use_impedance: ";
    rosidl_generator_traits::value_to_yaml(msg.use_impedance, out);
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
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const MoveRtCartesianPath_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: waypoints
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.waypoints.size() == 0) {
      out << "waypoints: []\n";
    } else {
      out << "waypoints:\n";
      for (auto item : msg.waypoints) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "-\n";
        to_block_style_yaml(item, out, indentation + 2);
      }
    }
  }

  // member: duration_s
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "duration_s: ";
    rosidl_generator_traits::value_to_yaml(msg.duration_s, out);
    out << "\n";
  }

  // member: speed_scale
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "speed_scale: ";
    rosidl_generator_traits::value_to_yaml(msg.speed_scale, out);
    out << "\n";
  }

  // member: max_linear_velocity
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "max_linear_velocity: ";
    rosidl_generator_traits::value_to_yaml(msg.max_linear_velocity, out);
    out << "\n";
  }

  // member: max_acceleration
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "max_acceleration: ";
    rosidl_generator_traits::value_to_yaml(msg.max_acceleration, out);
    out << "\n";
  }

  // member: max_angular_velocity
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "max_angular_velocity: ";
    rosidl_generator_traits::value_to_yaml(msg.max_angular_velocity, out);
    out << "\n";
  }

  // member: use_impedance
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "use_impedance: ";
    rosidl_generator_traits::value_to_yaml(msg.use_impedance, out);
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
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const MoveRtCartesianPath_Request & msg, bool use_flow_style = false)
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
  const dexbot_interfaces_low::srv::MoveRtCartesianPath_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_low::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_low::srv::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_low::srv::MoveRtCartesianPath_Request & msg)
{
  return dexbot_interfaces_low::srv::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_low::srv::MoveRtCartesianPath_Request>()
{
  return "dexbot_interfaces_low::srv::MoveRtCartesianPath_Request";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::MoveRtCartesianPath_Request>()
{
  return "dexbot_interfaces_low/srv/MoveRtCartesianPath_Request";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::MoveRtCartesianPath_Request>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::MoveRtCartesianPath_Request>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<dexbot_interfaces_low::srv::MoveRtCartesianPath_Request>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace dexbot_interfaces_low
{

namespace srv
{

inline void to_flow_style_yaml(
  const MoveRtCartesianPath_Response & msg,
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
    out << ", ";
  }

  // member: executed_steps
  {
    out << "executed_steps: ";
    rosidl_generator_traits::value_to_yaml(msg.executed_steps, out);
    out << ", ";
  }

  // member: elapsed_s
  {
    out << "elapsed_s: ";
    rosidl_generator_traits::value_to_yaml(msg.elapsed_s, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const MoveRtCartesianPath_Response & msg,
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

  // member: executed_steps
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "executed_steps: ";
    rosidl_generator_traits::value_to_yaml(msg.executed_steps, out);
    out << "\n";
  }

  // member: elapsed_s
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "elapsed_s: ";
    rosidl_generator_traits::value_to_yaml(msg.elapsed_s, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const MoveRtCartesianPath_Response & msg, bool use_flow_style = false)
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
  const dexbot_interfaces_low::srv::MoveRtCartesianPath_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_low::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_low::srv::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_low::srv::MoveRtCartesianPath_Response & msg)
{
  return dexbot_interfaces_low::srv::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_low::srv::MoveRtCartesianPath_Response>()
{
  return "dexbot_interfaces_low::srv::MoveRtCartesianPath_Response";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::MoveRtCartesianPath_Response>()
{
  return "dexbot_interfaces_low/srv/MoveRtCartesianPath_Response";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::MoveRtCartesianPath_Response>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::MoveRtCartesianPath_Response>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<dexbot_interfaces_low::srv::MoveRtCartesianPath_Response>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace rosidl_generator_traits
{

template<>
inline const char * data_type<dexbot_interfaces_low::srv::MoveRtCartesianPath>()
{
  return "dexbot_interfaces_low::srv::MoveRtCartesianPath";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::MoveRtCartesianPath>()
{
  return "dexbot_interfaces_low/srv/MoveRtCartesianPath";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::MoveRtCartesianPath>
  : std::integral_constant<
    bool,
    has_fixed_size<dexbot_interfaces_low::srv::MoveRtCartesianPath_Request>::value &&
    has_fixed_size<dexbot_interfaces_low::srv::MoveRtCartesianPath_Response>::value
  >
{
};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::MoveRtCartesianPath>
  : std::integral_constant<
    bool,
    has_bounded_size<dexbot_interfaces_low::srv::MoveRtCartesianPath_Request>::value &&
    has_bounded_size<dexbot_interfaces_low::srv::MoveRtCartesianPath_Response>::value
  >
{
};

template<>
struct is_service<dexbot_interfaces_low::srv::MoveRtCartesianPath>
  : std::true_type
{
};

template<>
struct is_service_request<dexbot_interfaces_low::srv::MoveRtCartesianPath_Request>
  : std::true_type
{
};

template<>
struct is_service_response<dexbot_interfaces_low::srv::MoveRtCartesianPath_Response>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_RT_CARTESIAN_PATH__TRAITS_HPP_
