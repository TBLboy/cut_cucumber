// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from dexbot_interfaces_tool:msg/PerceptionLatency.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_LATENCY__TRAITS_HPP_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_LATENCY__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "dexbot_interfaces_tool/msg/detail/perception_latency__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__traits.hpp"

namespace dexbot_interfaces_tool
{

namespace msg
{

inline void to_flow_style_yaml(
  const PerceptionLatency & msg,
  std::ostream & out)
{
  out << "{";
  // member: header
  {
    out << "header: ";
    to_flow_style_yaml(msg.header, out);
    out << ", ";
  }

  // member: image_capture_time_ns
  {
    out << "image_capture_time_ns: ";
    rosidl_generator_traits::value_to_yaml(msg.image_capture_time_ns, out);
    out << ", ";
  }

  // member: perception_output_time_ns
  {
    out << "perception_output_time_ns: ";
    rosidl_generator_traits::value_to_yaml(msg.perception_output_time_ns, out);
    out << ", ";
  }

  // member: latency_ms
  {
    out << "latency_ms: ";
    rosidl_generator_traits::value_to_yaml(msg.latency_ms, out);
    out << ", ";
  }

  // member: num_objects
  {
    out << "num_objects: ";
    rosidl_generator_traits::value_to_yaml(msg.num_objects, out);
    out << ", ";
  }

  // member: frame_id
  {
    out << "frame_id: ";
    rosidl_generator_traits::value_to_yaml(msg.frame_id, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const PerceptionLatency & msg,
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

  // member: image_capture_time_ns
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "image_capture_time_ns: ";
    rosidl_generator_traits::value_to_yaml(msg.image_capture_time_ns, out);
    out << "\n";
  }

  // member: perception_output_time_ns
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "perception_output_time_ns: ";
    rosidl_generator_traits::value_to_yaml(msg.perception_output_time_ns, out);
    out << "\n";
  }

  // member: latency_ms
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "latency_ms: ";
    rosidl_generator_traits::value_to_yaml(msg.latency_ms, out);
    out << "\n";
  }

  // member: num_objects
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "num_objects: ";
    rosidl_generator_traits::value_to_yaml(msg.num_objects, out);
    out << "\n";
  }

  // member: frame_id
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "frame_id: ";
    rosidl_generator_traits::value_to_yaml(msg.frame_id, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const PerceptionLatency & msg, bool use_flow_style = false)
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

}  // namespace dexbot_interfaces_tool

namespace rosidl_generator_traits
{

[[deprecated("use dexbot_interfaces_tool::msg::to_block_style_yaml() instead")]]
inline void to_yaml(
  const dexbot_interfaces_tool::msg::PerceptionLatency & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_tool::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_tool::msg::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_tool::msg::PerceptionLatency & msg)
{
  return dexbot_interfaces_tool::msg::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_tool::msg::PerceptionLatency>()
{
  return "dexbot_interfaces_tool::msg::PerceptionLatency";
}

template<>
inline const char * name<dexbot_interfaces_tool::msg::PerceptionLatency>()
{
  return "dexbot_interfaces_tool/msg/PerceptionLatency";
}

template<>
struct has_fixed_size<dexbot_interfaces_tool::msg::PerceptionLatency>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<dexbot_interfaces_tool::msg::PerceptionLatency>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<dexbot_interfaces_tool::msg::PerceptionLatency>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_LATENCY__TRAITS_HPP_
