// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from dexbot_interfaces_mid:msg/EpisodeMetrics.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_MID__MSG__DETAIL__EPISODE_METRICS__TRAITS_HPP_
#define DEXBOT_INTERFACES_MID__MSG__DETAIL__EPISODE_METRICS__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "dexbot_interfaces_mid/msg/detail/episode_metrics__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__traits.hpp"

namespace dexbot_interfaces_mid
{

namespace msg
{

inline void to_flow_style_yaml(
  const EpisodeMetrics & msg,
  std::ostream & out)
{
  out << "{";
  // member: header
  {
    out << "header: ";
    to_flow_style_yaml(msg.header, out);
    out << ", ";
  }

  // member: pick_success
  {
    out << "pick_success: ";
    rosidl_generator_traits::value_to_yaml(msg.pick_success, out);
    out << ", ";
  }

  // member: place_success
  {
    out << "place_success: ";
    rosidl_generator_traits::value_to_yaml(msg.place_success, out);
    out << ", ";
  }

  // member: failure_code
  {
    out << "failure_code: ";
    rosidl_generator_traits::value_to_yaml(msg.failure_code, out);
    out << ", ";
  }

  // member: execution_time_ms
  {
    out << "execution_time_ms: ";
    rosidl_generator_traits::value_to_yaml(msg.execution_time_ms, out);
    out << ", ";
  }

  // member: peak_force
  {
    out << "peak_force: ";
    rosidl_generator_traits::value_to_yaml(msg.peak_force, out);
    out << ", ";
  }

  // member: peak_jerk
  {
    out << "peak_jerk: ";
    rosidl_generator_traits::value_to_yaml(msg.peak_jerk, out);
    out << ", ";
  }

  // member: placement_error_m
  {
    out << "placement_error_m: ";
    rosidl_generator_traits::value_to_yaml(msg.placement_error_m, out);
    out << ", ";
  }

  // member: placement_error_rad
  {
    out << "placement_error_rad: ";
    rosidl_generator_traits::value_to_yaml(msg.placement_error_rad, out);
    out << ", ";
  }

  // member: experiment_id
  {
    out << "experiment_id: ";
    rosidl_generator_traits::value_to_yaml(msg.experiment_id, out);
    out << ", ";
  }

  // member: template_id
  {
    out << "template_id: ";
    rosidl_generator_traits::value_to_yaml(msg.template_id, out);
    out << ", ";
  }

  // member: fruit_class
  {
    out << "fruit_class: ";
    rosidl_generator_traits::value_to_yaml(msg.fruit_class, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const EpisodeMetrics & msg,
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

  // member: pick_success
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "pick_success: ";
    rosidl_generator_traits::value_to_yaml(msg.pick_success, out);
    out << "\n";
  }

  // member: place_success
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "place_success: ";
    rosidl_generator_traits::value_to_yaml(msg.place_success, out);
    out << "\n";
  }

  // member: failure_code
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "failure_code: ";
    rosidl_generator_traits::value_to_yaml(msg.failure_code, out);
    out << "\n";
  }

  // member: execution_time_ms
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "execution_time_ms: ";
    rosidl_generator_traits::value_to_yaml(msg.execution_time_ms, out);
    out << "\n";
  }

  // member: peak_force
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "peak_force: ";
    rosidl_generator_traits::value_to_yaml(msg.peak_force, out);
    out << "\n";
  }

  // member: peak_jerk
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "peak_jerk: ";
    rosidl_generator_traits::value_to_yaml(msg.peak_jerk, out);
    out << "\n";
  }

  // member: placement_error_m
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "placement_error_m: ";
    rosidl_generator_traits::value_to_yaml(msg.placement_error_m, out);
    out << "\n";
  }

  // member: placement_error_rad
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "placement_error_rad: ";
    rosidl_generator_traits::value_to_yaml(msg.placement_error_rad, out);
    out << "\n";
  }

  // member: experiment_id
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "experiment_id: ";
    rosidl_generator_traits::value_to_yaml(msg.experiment_id, out);
    out << "\n";
  }

  // member: template_id
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "template_id: ";
    rosidl_generator_traits::value_to_yaml(msg.template_id, out);
    out << "\n";
  }

  // member: fruit_class
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "fruit_class: ";
    rosidl_generator_traits::value_to_yaml(msg.fruit_class, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const EpisodeMetrics & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace msg

}  // namespace dexbot_interfaces_mid

namespace rosidl_generator_traits
{

[[deprecated("use dexbot_interfaces_mid::msg::to_block_style_yaml() instead")]]
inline void to_yaml(
  const dexbot_interfaces_mid::msg::EpisodeMetrics & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_mid::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_mid::msg::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_mid::msg::EpisodeMetrics & msg)
{
  return dexbot_interfaces_mid::msg::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_mid::msg::EpisodeMetrics>()
{
  return "dexbot_interfaces_mid::msg::EpisodeMetrics";
}

template<>
inline const char * name<dexbot_interfaces_mid::msg::EpisodeMetrics>()
{
  return "dexbot_interfaces_mid/msg/EpisodeMetrics";
}

template<>
struct has_fixed_size<dexbot_interfaces_mid::msg::EpisodeMetrics>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<dexbot_interfaces_mid::msg::EpisodeMetrics>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<dexbot_interfaces_mid::msg::EpisodeMetrics>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // DEXBOT_INTERFACES_MID__MSG__DETAIL__EPISODE_METRICS__TRAITS_HPP_
