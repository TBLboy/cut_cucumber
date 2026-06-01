// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from dexbot_interfaces_low:srv/OptimizeJointComfort.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__OPTIMIZE_JOINT_COMFORT__TRAITS_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__OPTIMIZE_JOINT_COMFORT__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "dexbot_interfaces_low/srv/detail/optimize_joint_comfort__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace dexbot_interfaces_low
{

namespace srv
{

inline void to_flow_style_yaml(
  const OptimizeJointComfort_Request & msg,
  std::ostream & out)
{
  out << "{";
  // member: margins_deg
  {
    if (msg.margins_deg.size() == 0) {
      out << "margins_deg: []";
    } else {
      out << "margins_deg: [";
      size_t pending_items = msg.margins_deg.size();
      for (auto item : msg.margins_deg) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: max_iterations
  {
    out << "max_iterations: ";
    rosidl_generator_traits::value_to_yaml(msg.max_iterations, out);
    out << ", ";
  }

  // member: learning_rate
  {
    out << "learning_rate: ";
    rosidl_generator_traits::value_to_yaml(msg.learning_rate, out);
    out << ", ";
  }

  // member: weight_limit
  {
    out << "weight_limit: ";
    rosidl_generator_traits::value_to_yaml(msg.weight_limit, out);
    out << ", ";
  }

  // member: weight_mid
  {
    out << "weight_mid: ";
    rosidl_generator_traits::value_to_yaml(msg.weight_mid, out);
    out << ", ";
  }

  // member: weight_smooth
  {
    out << "weight_smooth: ";
    rosidl_generator_traits::value_to_yaml(msg.weight_smooth, out);
    out << ", ";
  }

  // member: pose_tolerance_m
  {
    out << "pose_tolerance_m: ";
    rosidl_generator_traits::value_to_yaml(msg.pose_tolerance_m, out);
    out << ", ";
  }

  // member: pose_tolerance_rad
  {
    out << "pose_tolerance_rad: ";
    rosidl_generator_traits::value_to_yaml(msg.pose_tolerance_rad, out);
    out << ", ";
  }

  // member: speed
  {
    out << "speed: ";
    rosidl_generator_traits::value_to_yaml(msg.speed, out);
    out << ", ";
  }

  // member: zone_mm
  {
    out << "zone_mm: ";
    rosidl_generator_traits::value_to_yaml(msg.zone_mm, out);
    out << ", ";
  }

  // member: move
  {
    out << "move: ";
    rosidl_generator_traits::value_to_yaml(msg.move, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const OptimizeJointComfort_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: margins_deg
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.margins_deg.size() == 0) {
      out << "margins_deg: []\n";
    } else {
      out << "margins_deg:\n";
      for (auto item : msg.margins_deg) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: max_iterations
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "max_iterations: ";
    rosidl_generator_traits::value_to_yaml(msg.max_iterations, out);
    out << "\n";
  }

  // member: learning_rate
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "learning_rate: ";
    rosidl_generator_traits::value_to_yaml(msg.learning_rate, out);
    out << "\n";
  }

  // member: weight_limit
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "weight_limit: ";
    rosidl_generator_traits::value_to_yaml(msg.weight_limit, out);
    out << "\n";
  }

  // member: weight_mid
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "weight_mid: ";
    rosidl_generator_traits::value_to_yaml(msg.weight_mid, out);
    out << "\n";
  }

  // member: weight_smooth
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "weight_smooth: ";
    rosidl_generator_traits::value_to_yaml(msg.weight_smooth, out);
    out << "\n";
  }

  // member: pose_tolerance_m
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "pose_tolerance_m: ";
    rosidl_generator_traits::value_to_yaml(msg.pose_tolerance_m, out);
    out << "\n";
  }

  // member: pose_tolerance_rad
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "pose_tolerance_rad: ";
    rosidl_generator_traits::value_to_yaml(msg.pose_tolerance_rad, out);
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

  // member: zone_mm
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "zone_mm: ";
    rosidl_generator_traits::value_to_yaml(msg.zone_mm, out);
    out << "\n";
  }

  // member: move
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "move: ";
    rosidl_generator_traits::value_to_yaml(msg.move, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const OptimizeJointComfort_Request & msg, bool use_flow_style = false)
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
  const dexbot_interfaces_low::srv::OptimizeJointComfort_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_low::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_low::srv::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_low::srv::OptimizeJointComfort_Request & msg)
{
  return dexbot_interfaces_low::srv::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_low::srv::OptimizeJointComfort_Request>()
{
  return "dexbot_interfaces_low::srv::OptimizeJointComfort_Request";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::OptimizeJointComfort_Request>()
{
  return "dexbot_interfaces_low/srv/OptimizeJointComfort_Request";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::OptimizeJointComfort_Request>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::OptimizeJointComfort_Request>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<dexbot_interfaces_low::srv::OptimizeJointComfort_Request>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace dexbot_interfaces_low
{

namespace srv
{

inline void to_flow_style_yaml(
  const OptimizeJointComfort_Response & msg,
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

  // member: min_distance_before_deg
  {
    out << "min_distance_before_deg: ";
    rosidl_generator_traits::value_to_yaml(msg.min_distance_before_deg, out);
    out << ", ";
  }

  // member: min_distance_after_deg
  {
    out << "min_distance_after_deg: ";
    rosidl_generator_traits::value_to_yaml(msg.min_distance_after_deg, out);
    out << ", ";
  }

  // member: all_satisfied
  {
    out << "all_satisfied: ";
    rosidl_generator_traits::value_to_yaml(msg.all_satisfied, out);
    out << ", ";
  }

  // member: iterations
  {
    out << "iterations: ";
    rosidl_generator_traits::value_to_yaml(msg.iterations, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const OptimizeJointComfort_Response & msg,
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

  // member: min_distance_before_deg
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "min_distance_before_deg: ";
    rosidl_generator_traits::value_to_yaml(msg.min_distance_before_deg, out);
    out << "\n";
  }

  // member: min_distance_after_deg
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "min_distance_after_deg: ";
    rosidl_generator_traits::value_to_yaml(msg.min_distance_after_deg, out);
    out << "\n";
  }

  // member: all_satisfied
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "all_satisfied: ";
    rosidl_generator_traits::value_to_yaml(msg.all_satisfied, out);
    out << "\n";
  }

  // member: iterations
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "iterations: ";
    rosidl_generator_traits::value_to_yaml(msg.iterations, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const OptimizeJointComfort_Response & msg, bool use_flow_style = false)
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
  const dexbot_interfaces_low::srv::OptimizeJointComfort_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_low::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_low::srv::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_low::srv::OptimizeJointComfort_Response & msg)
{
  return dexbot_interfaces_low::srv::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_low::srv::OptimizeJointComfort_Response>()
{
  return "dexbot_interfaces_low::srv::OptimizeJointComfort_Response";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::OptimizeJointComfort_Response>()
{
  return "dexbot_interfaces_low/srv/OptimizeJointComfort_Response";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::OptimizeJointComfort_Response>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::OptimizeJointComfort_Response>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<dexbot_interfaces_low::srv::OptimizeJointComfort_Response>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace rosidl_generator_traits
{

template<>
inline const char * data_type<dexbot_interfaces_low::srv::OptimizeJointComfort>()
{
  return "dexbot_interfaces_low::srv::OptimizeJointComfort";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::OptimizeJointComfort>()
{
  return "dexbot_interfaces_low/srv/OptimizeJointComfort";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::OptimizeJointComfort>
  : std::integral_constant<
    bool,
    has_fixed_size<dexbot_interfaces_low::srv::OptimizeJointComfort_Request>::value &&
    has_fixed_size<dexbot_interfaces_low::srv::OptimizeJointComfort_Response>::value
  >
{
};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::OptimizeJointComfort>
  : std::integral_constant<
    bool,
    has_bounded_size<dexbot_interfaces_low::srv::OptimizeJointComfort_Request>::value &&
    has_bounded_size<dexbot_interfaces_low::srv::OptimizeJointComfort_Response>::value
  >
{
};

template<>
struct is_service<dexbot_interfaces_low::srv::OptimizeJointComfort>
  : std::true_type
{
};

template<>
struct is_service_request<dexbot_interfaces_low::srv::OptimizeJointComfort_Request>
  : std::true_type
{
};

template<>
struct is_service_response<dexbot_interfaces_low::srv::OptimizeJointComfort_Response>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__OPTIMIZE_JOINT_COMFORT__TRAITS_HPP_
