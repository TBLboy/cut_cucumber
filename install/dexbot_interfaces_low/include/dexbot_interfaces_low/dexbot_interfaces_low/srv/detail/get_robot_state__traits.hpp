// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from dexbot_interfaces_low:srv/GetRobotState.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__GET_ROBOT_STATE__TRAITS_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__GET_ROBOT_STATE__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "dexbot_interfaces_low/srv/detail/get_robot_state__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace dexbot_interfaces_low
{

namespace srv
{

inline void to_flow_style_yaml(
  const GetRobotState_Request & msg,
  std::ostream & out)
{
  (void)msg;
  out << "null";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const GetRobotState_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  (void)msg;
  (void)indentation;
  out << "null\n";
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const GetRobotState_Request & msg, bool use_flow_style = false)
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
  const dexbot_interfaces_low::srv::GetRobotState_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_low::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_low::srv::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_low::srv::GetRobotState_Request & msg)
{
  return dexbot_interfaces_low::srv::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_low::srv::GetRobotState_Request>()
{
  return "dexbot_interfaces_low::srv::GetRobotState_Request";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::GetRobotState_Request>()
{
  return "dexbot_interfaces_low/srv/GetRobotState_Request";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::GetRobotState_Request>
  : std::integral_constant<bool, true> {};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::GetRobotState_Request>
  : std::integral_constant<bool, true> {};

template<>
struct is_message<dexbot_interfaces_low::srv::GetRobotState_Request>
  : std::true_type {};

}  // namespace rosidl_generator_traits

// Include directives for member types
// Member 'cartesian_pose'
#include "geometry_msgs/msg/detail/pose__traits.hpp"

namespace dexbot_interfaces_low
{

namespace srv
{

inline void to_flow_style_yaml(
  const GetRobotState_Response & msg,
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

  // member: joint_positions
  {
    if (msg.joint_positions.size() == 0) {
      out << "joint_positions: []";
    } else {
      out << "joint_positions: [";
      size_t pending_items = msg.joint_positions.size();
      for (auto item : msg.joint_positions) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: cartesian_pose
  {
    out << "cartesian_pose: ";
    to_flow_style_yaml(msg.cartesian_pose, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const GetRobotState_Response & msg,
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

  // member: joint_positions
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.joint_positions.size() == 0) {
      out << "joint_positions: []\n";
    } else {
      out << "joint_positions:\n";
      for (auto item : msg.joint_positions) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: cartesian_pose
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "cartesian_pose:\n";
    to_block_style_yaml(msg.cartesian_pose, out, indentation + 2);
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const GetRobotState_Response & msg, bool use_flow_style = false)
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
  const dexbot_interfaces_low::srv::GetRobotState_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_low::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_low::srv::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_low::srv::GetRobotState_Response & msg)
{
  return dexbot_interfaces_low::srv::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_low::srv::GetRobotState_Response>()
{
  return "dexbot_interfaces_low::srv::GetRobotState_Response";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::GetRobotState_Response>()
{
  return "dexbot_interfaces_low/srv/GetRobotState_Response";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::GetRobotState_Response>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::GetRobotState_Response>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<dexbot_interfaces_low::srv::GetRobotState_Response>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace rosidl_generator_traits
{

template<>
inline const char * data_type<dexbot_interfaces_low::srv::GetRobotState>()
{
  return "dexbot_interfaces_low::srv::GetRobotState";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::GetRobotState>()
{
  return "dexbot_interfaces_low/srv/GetRobotState";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::GetRobotState>
  : std::integral_constant<
    bool,
    has_fixed_size<dexbot_interfaces_low::srv::GetRobotState_Request>::value &&
    has_fixed_size<dexbot_interfaces_low::srv::GetRobotState_Response>::value
  >
{
};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::GetRobotState>
  : std::integral_constant<
    bool,
    has_bounded_size<dexbot_interfaces_low::srv::GetRobotState_Request>::value &&
    has_bounded_size<dexbot_interfaces_low::srv::GetRobotState_Response>::value
  >
{
};

template<>
struct is_service<dexbot_interfaces_low::srv::GetRobotState>
  : std::true_type
{
};

template<>
struct is_service_request<dexbot_interfaces_low::srv::GetRobotState_Request>
  : std::true_type
{
};

template<>
struct is_service_response<dexbot_interfaces_low::srv::GetRobotState_Response>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__GET_ROBOT_STATE__TRAITS_HPP_
