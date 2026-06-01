// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from dexbot_interfaces_low:srv/HandListActions.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__HAND_LIST_ACTIONS__TRAITS_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__HAND_LIST_ACTIONS__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "dexbot_interfaces_low/srv/detail/hand_list_actions__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace dexbot_interfaces_low
{

namespace srv
{

inline void to_flow_style_yaml(
  const HandListActions_Request & msg,
  std::ostream & out)
{
  (void)msg;
  out << "null";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const HandListActions_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  (void)msg;
  (void)indentation;
  out << "null\n";
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const HandListActions_Request & msg, bool use_flow_style = false)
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
  const dexbot_interfaces_low::srv::HandListActions_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_low::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_low::srv::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_low::srv::HandListActions_Request & msg)
{
  return dexbot_interfaces_low::srv::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_low::srv::HandListActions_Request>()
{
  return "dexbot_interfaces_low::srv::HandListActions_Request";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::HandListActions_Request>()
{
  return "dexbot_interfaces_low/srv/HandListActions_Request";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::HandListActions_Request>
  : std::integral_constant<bool, true> {};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::HandListActions_Request>
  : std::integral_constant<bool, true> {};

template<>
struct is_message<dexbot_interfaces_low::srv::HandListActions_Request>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace dexbot_interfaces_low
{

namespace srv
{

inline void to_flow_style_yaml(
  const HandListActions_Response & msg,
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

  // member: actions
  {
    if (msg.actions.size() == 0) {
      out << "actions: []";
    } else {
      out << "actions: [";
      size_t pending_items = msg.actions.size();
      for (auto item : msg.actions) {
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
  const HandListActions_Response & msg,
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

  // member: actions
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.actions.size() == 0) {
      out << "actions: []\n";
    } else {
      out << "actions:\n";
      for (auto item : msg.actions) {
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

inline std::string to_yaml(const HandListActions_Response & msg, bool use_flow_style = false)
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
  const dexbot_interfaces_low::srv::HandListActions_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_low::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_low::srv::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_low::srv::HandListActions_Response & msg)
{
  return dexbot_interfaces_low::srv::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_low::srv::HandListActions_Response>()
{
  return "dexbot_interfaces_low::srv::HandListActions_Response";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::HandListActions_Response>()
{
  return "dexbot_interfaces_low/srv/HandListActions_Response";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::HandListActions_Response>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::HandListActions_Response>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<dexbot_interfaces_low::srv::HandListActions_Response>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace rosidl_generator_traits
{

template<>
inline const char * data_type<dexbot_interfaces_low::srv::HandListActions>()
{
  return "dexbot_interfaces_low::srv::HandListActions";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::HandListActions>()
{
  return "dexbot_interfaces_low/srv/HandListActions";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::HandListActions>
  : std::integral_constant<
    bool,
    has_fixed_size<dexbot_interfaces_low::srv::HandListActions_Request>::value &&
    has_fixed_size<dexbot_interfaces_low::srv::HandListActions_Response>::value
  >
{
};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::HandListActions>
  : std::integral_constant<
    bool,
    has_bounded_size<dexbot_interfaces_low::srv::HandListActions_Request>::value &&
    has_bounded_size<dexbot_interfaces_low::srv::HandListActions_Response>::value
  >
{
};

template<>
struct is_service<dexbot_interfaces_low::srv::HandListActions>
  : std::true_type
{
};

template<>
struct is_service_request<dexbot_interfaces_low::srv::HandListActions_Request>
  : std::true_type
{
};

template<>
struct is_service_response<dexbot_interfaces_low::srv::HandListActions_Response>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__HAND_LIST_ACTIONS__TRAITS_HPP_
