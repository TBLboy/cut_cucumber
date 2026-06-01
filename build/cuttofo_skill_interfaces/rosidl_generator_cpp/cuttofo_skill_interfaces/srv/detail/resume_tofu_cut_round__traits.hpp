// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from cuttofo_skill_interfaces:srv/ResumeTofuCutRound.idl
// generated code does not contain a copyright notice

#ifndef CUTTOFO_SKILL_INTERFACES__SRV__DETAIL__RESUME_TOFU_CUT_ROUND__TRAITS_HPP_
#define CUTTOFO_SKILL_INTERFACES__SRV__DETAIL__RESUME_TOFU_CUT_ROUND__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "cuttofo_skill_interfaces/srv/detail/resume_tofu_cut_round__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace cuttofo_skill_interfaces
{

namespace srv
{

inline void to_flow_style_yaml(
  const ResumeTofuCutRound_Request & msg,
  std::ostream & out)
{
  out << "{";
  // member: round_index
  {
    out << "round_index: ";
    rosidl_generator_traits::value_to_yaml(msg.round_index, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ResumeTofuCutRound_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: round_index
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "round_index: ";
    rosidl_generator_traits::value_to_yaml(msg.round_index, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ResumeTofuCutRound_Request & msg, bool use_flow_style = false)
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

}  // namespace cuttofo_skill_interfaces

namespace rosidl_generator_traits
{

[[deprecated("use cuttofo_skill_interfaces::srv::to_block_style_yaml() instead")]]
inline void to_yaml(
  const cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  cuttofo_skill_interfaces::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use cuttofo_skill_interfaces::srv::to_yaml() instead")]]
inline std::string to_yaml(const cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Request & msg)
{
  return cuttofo_skill_interfaces::srv::to_yaml(msg);
}

template<>
inline const char * data_type<cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Request>()
{
  return "cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Request";
}

template<>
inline const char * name<cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Request>()
{
  return "cuttofo_skill_interfaces/srv/ResumeTofuCutRound_Request";
}

template<>
struct has_fixed_size<cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Request>
  : std::integral_constant<bool, true> {};

template<>
struct has_bounded_size<cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Request>
  : std::integral_constant<bool, true> {};

template<>
struct is_message<cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Request>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace cuttofo_skill_interfaces
{

namespace srv
{

inline void to_flow_style_yaml(
  const ResumeTofuCutRound_Response & msg,
  std::ostream & out)
{
  out << "{";
  // member: accepted
  {
    out << "accepted: ";
    rosidl_generator_traits::value_to_yaml(msg.accepted, out);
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
  const ResumeTofuCutRound_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: accepted
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "accepted: ";
    rosidl_generator_traits::value_to_yaml(msg.accepted, out);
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

inline std::string to_yaml(const ResumeTofuCutRound_Response & msg, bool use_flow_style = false)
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

}  // namespace cuttofo_skill_interfaces

namespace rosidl_generator_traits
{

[[deprecated("use cuttofo_skill_interfaces::srv::to_block_style_yaml() instead")]]
inline void to_yaml(
  const cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  cuttofo_skill_interfaces::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use cuttofo_skill_interfaces::srv::to_yaml() instead")]]
inline std::string to_yaml(const cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Response & msg)
{
  return cuttofo_skill_interfaces::srv::to_yaml(msg);
}

template<>
inline const char * data_type<cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Response>()
{
  return "cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Response";
}

template<>
inline const char * name<cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Response>()
{
  return "cuttofo_skill_interfaces/srv/ResumeTofuCutRound_Response";
}

template<>
struct has_fixed_size<cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Response>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Response>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Response>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace rosidl_generator_traits
{

template<>
inline const char * data_type<cuttofo_skill_interfaces::srv::ResumeTofuCutRound>()
{
  return "cuttofo_skill_interfaces::srv::ResumeTofuCutRound";
}

template<>
inline const char * name<cuttofo_skill_interfaces::srv::ResumeTofuCutRound>()
{
  return "cuttofo_skill_interfaces/srv/ResumeTofuCutRound";
}

template<>
struct has_fixed_size<cuttofo_skill_interfaces::srv::ResumeTofuCutRound>
  : std::integral_constant<
    bool,
    has_fixed_size<cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Request>::value &&
    has_fixed_size<cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Response>::value
  >
{
};

template<>
struct has_bounded_size<cuttofo_skill_interfaces::srv::ResumeTofuCutRound>
  : std::integral_constant<
    bool,
    has_bounded_size<cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Request>::value &&
    has_bounded_size<cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Response>::value
  >
{
};

template<>
struct is_service<cuttofo_skill_interfaces::srv::ResumeTofuCutRound>
  : std::true_type
{
};

template<>
struct is_service_request<cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Request>
  : std::true_type
{
};

template<>
struct is_service_response<cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Response>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits

#endif  // CUTTOFO_SKILL_INTERFACES__SRV__DETAIL__RESUME_TOFU_CUT_ROUND__TRAITS_HPP_
