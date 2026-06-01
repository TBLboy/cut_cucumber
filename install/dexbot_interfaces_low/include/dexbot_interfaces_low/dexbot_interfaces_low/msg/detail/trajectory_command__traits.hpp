// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from dexbot_interfaces_low:msg/TrajectoryCommand.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__MSG__DETAIL__TRAJECTORY_COMMAND__TRAITS_HPP_
#define DEXBOT_INTERFACES_LOW__MSG__DETAIL__TRAJECTORY_COMMAND__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "dexbot_interfaces_low/msg/detail/trajectory_command__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__traits.hpp"

namespace dexbot_interfaces_low
{

namespace msg
{

inline void to_flow_style_yaml(
  const TrajectoryCommand & msg,
  std::ostream & out)
{
  out << "{";
  // member: header
  {
    out << "header: ";
    to_flow_style_yaml(msg.header, out);
    out << ", ";
  }

  // member: timestamps
  {
    if (msg.timestamps.size() == 0) {
      out << "timestamps: []";
    } else {
      out << "timestamps: [";
      size_t pending_items = msg.timestamps.size();
      for (auto item : msg.timestamps) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: positions
  {
    if (msg.positions.size() == 0) {
      out << "positions: []";
    } else {
      out << "positions: [";
      size_t pending_items = msg.positions.size();
      for (auto item : msg.positions) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: velocities
  {
    if (msg.velocities.size() == 0) {
      out << "velocities: []";
    } else {
      out << "velocities: [";
      size_t pending_items = msg.velocities.size();
      for (auto item : msg.velocities) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: accelerations
  {
    if (msg.accelerations.size() == 0) {
      out << "accelerations: []";
    } else {
      out << "accelerations: [";
      size_t pending_items = msg.accelerations.size();
      for (auto item : msg.accelerations) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: speed_scaling
  {
    out << "speed_scaling: ";
    rosidl_generator_traits::value_to_yaml(msg.speed_scaling, out);
    out << ", ";
  }

  // member: force_control_enabled
  {
    out << "force_control_enabled: ";
    rosidl_generator_traits::value_to_yaml(msg.force_control_enabled, out);
    out << ", ";
  }

  // member: force_threshold
  {
    out << "force_threshold: ";
    rosidl_generator_traits::value_to_yaml(msg.force_threshold, out);
    out << ", ";
  }

  // member: trajectory_id
  {
    out << "trajectory_id: ";
    rosidl_generator_traits::value_to_yaml(msg.trajectory_id, out);
    out << ", ";
  }

  // member: num_joints
  {
    out << "num_joints: ";
    rosidl_generator_traits::value_to_yaml(msg.num_joints, out);
    out << ", ";
  }

  // member: num_points
  {
    out << "num_points: ";
    rosidl_generator_traits::value_to_yaml(msg.num_points, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const TrajectoryCommand & msg,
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

  // member: timestamps
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.timestamps.size() == 0) {
      out << "timestamps: []\n";
    } else {
      out << "timestamps:\n";
      for (auto item : msg.timestamps) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: positions
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.positions.size() == 0) {
      out << "positions: []\n";
    } else {
      out << "positions:\n";
      for (auto item : msg.positions) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: velocities
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.velocities.size() == 0) {
      out << "velocities: []\n";
    } else {
      out << "velocities:\n";
      for (auto item : msg.velocities) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: accelerations
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.accelerations.size() == 0) {
      out << "accelerations: []\n";
    } else {
      out << "accelerations:\n";
      for (auto item : msg.accelerations) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: speed_scaling
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "speed_scaling: ";
    rosidl_generator_traits::value_to_yaml(msg.speed_scaling, out);
    out << "\n";
  }

  // member: force_control_enabled
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "force_control_enabled: ";
    rosidl_generator_traits::value_to_yaml(msg.force_control_enabled, out);
    out << "\n";
  }

  // member: force_threshold
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "force_threshold: ";
    rosidl_generator_traits::value_to_yaml(msg.force_threshold, out);
    out << "\n";
  }

  // member: trajectory_id
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "trajectory_id: ";
    rosidl_generator_traits::value_to_yaml(msg.trajectory_id, out);
    out << "\n";
  }

  // member: num_joints
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "num_joints: ";
    rosidl_generator_traits::value_to_yaml(msg.num_joints, out);
    out << "\n";
  }

  // member: num_points
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "num_points: ";
    rosidl_generator_traits::value_to_yaml(msg.num_points, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const TrajectoryCommand & msg, bool use_flow_style = false)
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

}  // namespace dexbot_interfaces_low

namespace rosidl_generator_traits
{

[[deprecated("use dexbot_interfaces_low::msg::to_block_style_yaml() instead")]]
inline void to_yaml(
  const dexbot_interfaces_low::msg::TrajectoryCommand & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_low::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_low::msg::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_low::msg::TrajectoryCommand & msg)
{
  return dexbot_interfaces_low::msg::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_low::msg::TrajectoryCommand>()
{
  return "dexbot_interfaces_low::msg::TrajectoryCommand";
}

template<>
inline const char * name<dexbot_interfaces_low::msg::TrajectoryCommand>()
{
  return "dexbot_interfaces_low/msg/TrajectoryCommand";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::msg::TrajectoryCommand>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<dexbot_interfaces_low::msg::TrajectoryCommand>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<dexbot_interfaces_low::msg::TrajectoryCommand>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // DEXBOT_INTERFACES_LOW__MSG__DETAIL__TRAJECTORY_COMMAND__TRAITS_HPP_
