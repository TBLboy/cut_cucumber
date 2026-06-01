// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from dexbot_interfaces_low:srv/HandExecuteAction.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__HAND_EXECUTE_ACTION__TRAITS_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__HAND_EXECUTE_ACTION__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "dexbot_interfaces_low/srv/detail/hand_execute_action__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace dexbot_interfaces_low
{

namespace srv
{

inline void to_flow_style_yaml(
  const HandExecuteAction_Request & msg,
  std::ostream & out)
{
  out << "{";
  // member: action_name
  {
    out << "action_name: ";
    rosidl_generator_traits::value_to_yaml(msg.action_name, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const HandExecuteAction_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: action_name
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "action_name: ";
    rosidl_generator_traits::value_to_yaml(msg.action_name, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const HandExecuteAction_Request & msg, bool use_flow_style = false)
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
  const dexbot_interfaces_low::srv::HandExecuteAction_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_low::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_low::srv::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_low::srv::HandExecuteAction_Request & msg)
{
  return dexbot_interfaces_low::srv::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_low::srv::HandExecuteAction_Request>()
{
  return "dexbot_interfaces_low::srv::HandExecuteAction_Request";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::HandExecuteAction_Request>()
{
  return "dexbot_interfaces_low/srv/HandExecuteAction_Request";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::HandExecuteAction_Request>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::HandExecuteAction_Request>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<dexbot_interfaces_low::srv::HandExecuteAction_Request>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace dexbot_interfaces_low
{

namespace srv
{

inline void to_flow_style_yaml(
  const HandExecuteAction_Response & msg,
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
  const HandExecuteAction_Response & msg,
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

inline std::string to_yaml(const HandExecuteAction_Response & msg, bool use_flow_style = false)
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
  const dexbot_interfaces_low::srv::HandExecuteAction_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_low::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_low::srv::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_low::srv::HandExecuteAction_Response & msg)
{
  return dexbot_interfaces_low::srv::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_low::srv::HandExecuteAction_Response>()
{
  return "dexbot_interfaces_low::srv::HandExecuteAction_Response";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::HandExecuteAction_Response>()
{
  return "dexbot_interfaces_low/srv/HandExecuteAction_Response";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::HandExecuteAction_Response>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::HandExecuteAction_Response>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<dexbot_interfaces_low::srv::HandExecuteAction_Response>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace rosidl_generator_traits
{

template<>
inline const char * data_type<dexbot_interfaces_low::srv::HandExecuteAction>()
{
  return "dexbot_interfaces_low::srv::HandExecuteAction";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::HandExecuteAction>()
{
  return "dexbot_interfaces_low/srv/HandExecuteAction";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::HandExecuteAction>
  : std::integral_constant<
    bool,
    has_fixed_size<dexbot_interfaces_low::srv::HandExecuteAction_Request>::value &&
    has_fixed_size<dexbot_interfaces_low::srv::HandExecuteAction_Response>::value
  >
{
};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::HandExecuteAction>
  : std::integral_constant<
    bool,
    has_bounded_size<dexbot_interfaces_low::srv::HandExecuteAction_Request>::value &&
    has_bounded_size<dexbot_interfaces_low::srv::HandExecuteAction_Response>::value
  >
{
};

template<>
struct is_service<dexbot_interfaces_low::srv::HandExecuteAction>
  : std::true_type
{
};

template<>
struct is_service_request<dexbot_interfaces_low::srv::HandExecuteAction_Request>
  : std::true_type
{
};

template<>
struct is_service_response<dexbot_interfaces_low::srv::HandExecuteAction_Response>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__HAND_EXECUTE_ACTION__TRAITS_HPP_
