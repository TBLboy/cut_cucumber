// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from dexbot_interfaces_low:srv/HandGetSnapshot.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__HAND_GET_SNAPSHOT__TRAITS_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__HAND_GET_SNAPSHOT__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "dexbot_interfaces_low/srv/detail/hand_get_snapshot__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace dexbot_interfaces_low
{

namespace srv
{

inline void to_flow_style_yaml(
  const HandGetSnapshot_Request & msg,
  std::ostream & out)
{
  (void)msg;
  out << "null";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const HandGetSnapshot_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  (void)msg;
  (void)indentation;
  out << "null\n";
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const HandGetSnapshot_Request & msg, bool use_flow_style = false)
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
  const dexbot_interfaces_low::srv::HandGetSnapshot_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_low::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_low::srv::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_low::srv::HandGetSnapshot_Request & msg)
{
  return dexbot_interfaces_low::srv::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_low::srv::HandGetSnapshot_Request>()
{
  return "dexbot_interfaces_low::srv::HandGetSnapshot_Request";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::HandGetSnapshot_Request>()
{
  return "dexbot_interfaces_low/srv/HandGetSnapshot_Request";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::HandGetSnapshot_Request>
  : std::integral_constant<bool, true> {};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::HandGetSnapshot_Request>
  : std::integral_constant<bool, true> {};

template<>
struct is_message<dexbot_interfaces_low::srv::HandGetSnapshot_Request>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace dexbot_interfaces_low
{

namespace srv
{

inline void to_flow_style_yaml(
  const HandGetSnapshot_Response & msg,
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

  // member: timestamp
  {
    out << "timestamp: ";
    rosidl_generator_traits::value_to_yaml(msg.timestamp, out);
    out << ", ";
  }

  // member: model
  {
    out << "model: ";
    rosidl_generator_traits::value_to_yaml(msg.model, out);
    out << ", ";
  }

  // member: side
  {
    out << "side: ";
    rosidl_generator_traits::value_to_yaml(msg.side, out);
    out << ", ";
  }

  // member: angle_pct
  {
    if (msg.angle_pct.size() == 0) {
      out << "angle_pct: []";
    } else {
      out << "angle_pct: [";
      size_t pending_items = msg.angle_pct.size();
      for (auto item : msg.angle_pct) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: angle_u8
  {
    if (msg.angle_u8.size() == 0) {
      out << "angle_u8: []";
    } else {
      out << "angle_u8: [";
      size_t pending_items = msg.angle_u8.size();
      for (auto item : msg.angle_u8) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: speed_pct
  {
    if (msg.speed_pct.size() == 0) {
      out << "speed_pct: []";
    } else {
      out << "speed_pct: [";
      size_t pending_items = msg.speed_pct.size();
      for (auto item : msg.speed_pct) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: speed_u8
  {
    if (msg.speed_u8.size() == 0) {
      out << "speed_u8: []";
    } else {
      out << "speed_u8: [";
      size_t pending_items = msg.speed_u8.size();
      for (auto item : msg.speed_u8) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: torque_pct
  {
    if (msg.torque_pct.size() == 0) {
      out << "torque_pct: []";
    } else {
      out << "torque_pct: [";
      size_t pending_items = msg.torque_pct.size();
      for (auto item : msg.torque_pct) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: torque_u8
  {
    if (msg.torque_u8.size() == 0) {
      out << "torque_u8: []";
    } else {
      out << "torque_u8: [";
      size_t pending_items = msg.torque_u8.size();
      for (auto item : msg.torque_u8) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: force_rows
  {
    out << "force_rows: ";
    rosidl_generator_traits::value_to_yaml(msg.force_rows, out);
    out << ", ";
  }

  // member: force_cols
  {
    out << "force_cols: ";
    rosidl_generator_traits::value_to_yaml(msg.force_cols, out);
    out << ", ";
  }

  // member: force_thumb_u8
  {
    if (msg.force_thumb_u8.size() == 0) {
      out << "force_thumb_u8: []";
    } else {
      out << "force_thumb_u8: [";
      size_t pending_items = msg.force_thumb_u8.size();
      for (auto item : msg.force_thumb_u8) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: force_index_u8
  {
    if (msg.force_index_u8.size() == 0) {
      out << "force_index_u8: []";
    } else {
      out << "force_index_u8: [";
      size_t pending_items = msg.force_index_u8.size();
      for (auto item : msg.force_index_u8) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: force_middle_u8
  {
    if (msg.force_middle_u8.size() == 0) {
      out << "force_middle_u8: []";
    } else {
      out << "force_middle_u8: [";
      size_t pending_items = msg.force_middle_u8.size();
      for (auto item : msg.force_middle_u8) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: force_ring_u8
  {
    if (msg.force_ring_u8.size() == 0) {
      out << "force_ring_u8: []";
    } else {
      out << "force_ring_u8: [";
      size_t pending_items = msg.force_ring_u8.size();
      for (auto item : msg.force_ring_u8) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: force_pinky_u8
  {
    if (msg.force_pinky_u8.size() == 0) {
      out << "force_pinky_u8: []";
    } else {
      out << "force_pinky_u8: [";
      size_t pending_items = msg.force_pinky_u8.size();
      for (auto item : msg.force_pinky_u8) {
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
  const HandGetSnapshot_Response & msg,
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

  // member: timestamp
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "timestamp: ";
    rosidl_generator_traits::value_to_yaml(msg.timestamp, out);
    out << "\n";
  }

  // member: model
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "model: ";
    rosidl_generator_traits::value_to_yaml(msg.model, out);
    out << "\n";
  }

  // member: side
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "side: ";
    rosidl_generator_traits::value_to_yaml(msg.side, out);
    out << "\n";
  }

  // member: angle_pct
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.angle_pct.size() == 0) {
      out << "angle_pct: []\n";
    } else {
      out << "angle_pct:\n";
      for (auto item : msg.angle_pct) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: angle_u8
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.angle_u8.size() == 0) {
      out << "angle_u8: []\n";
    } else {
      out << "angle_u8:\n";
      for (auto item : msg.angle_u8) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: speed_pct
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.speed_pct.size() == 0) {
      out << "speed_pct: []\n";
    } else {
      out << "speed_pct:\n";
      for (auto item : msg.speed_pct) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: speed_u8
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.speed_u8.size() == 0) {
      out << "speed_u8: []\n";
    } else {
      out << "speed_u8:\n";
      for (auto item : msg.speed_u8) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: torque_pct
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.torque_pct.size() == 0) {
      out << "torque_pct: []\n";
    } else {
      out << "torque_pct:\n";
      for (auto item : msg.torque_pct) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: torque_u8
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.torque_u8.size() == 0) {
      out << "torque_u8: []\n";
    } else {
      out << "torque_u8:\n";
      for (auto item : msg.torque_u8) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: force_rows
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "force_rows: ";
    rosidl_generator_traits::value_to_yaml(msg.force_rows, out);
    out << "\n";
  }

  // member: force_cols
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "force_cols: ";
    rosidl_generator_traits::value_to_yaml(msg.force_cols, out);
    out << "\n";
  }

  // member: force_thumb_u8
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.force_thumb_u8.size() == 0) {
      out << "force_thumb_u8: []\n";
    } else {
      out << "force_thumb_u8:\n";
      for (auto item : msg.force_thumb_u8) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: force_index_u8
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.force_index_u8.size() == 0) {
      out << "force_index_u8: []\n";
    } else {
      out << "force_index_u8:\n";
      for (auto item : msg.force_index_u8) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: force_middle_u8
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.force_middle_u8.size() == 0) {
      out << "force_middle_u8: []\n";
    } else {
      out << "force_middle_u8:\n";
      for (auto item : msg.force_middle_u8) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: force_ring_u8
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.force_ring_u8.size() == 0) {
      out << "force_ring_u8: []\n";
    } else {
      out << "force_ring_u8:\n";
      for (auto item : msg.force_ring_u8) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: force_pinky_u8
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.force_pinky_u8.size() == 0) {
      out << "force_pinky_u8: []\n";
    } else {
      out << "force_pinky_u8:\n";
      for (auto item : msg.force_pinky_u8) {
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

inline std::string to_yaml(const HandGetSnapshot_Response & msg, bool use_flow_style = false)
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
  const dexbot_interfaces_low::srv::HandGetSnapshot_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_low::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_low::srv::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_low::srv::HandGetSnapshot_Response & msg)
{
  return dexbot_interfaces_low::srv::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_low::srv::HandGetSnapshot_Response>()
{
  return "dexbot_interfaces_low::srv::HandGetSnapshot_Response";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::HandGetSnapshot_Response>()
{
  return "dexbot_interfaces_low/srv/HandGetSnapshot_Response";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::HandGetSnapshot_Response>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::HandGetSnapshot_Response>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<dexbot_interfaces_low::srv::HandGetSnapshot_Response>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace rosidl_generator_traits
{

template<>
inline const char * data_type<dexbot_interfaces_low::srv::HandGetSnapshot>()
{
  return "dexbot_interfaces_low::srv::HandGetSnapshot";
}

template<>
inline const char * name<dexbot_interfaces_low::srv::HandGetSnapshot>()
{
  return "dexbot_interfaces_low/srv/HandGetSnapshot";
}

template<>
struct has_fixed_size<dexbot_interfaces_low::srv::HandGetSnapshot>
  : std::integral_constant<
    bool,
    has_fixed_size<dexbot_interfaces_low::srv::HandGetSnapshot_Request>::value &&
    has_fixed_size<dexbot_interfaces_low::srv::HandGetSnapshot_Response>::value
  >
{
};

template<>
struct has_bounded_size<dexbot_interfaces_low::srv::HandGetSnapshot>
  : std::integral_constant<
    bool,
    has_bounded_size<dexbot_interfaces_low::srv::HandGetSnapshot_Request>::value &&
    has_bounded_size<dexbot_interfaces_low::srv::HandGetSnapshot_Response>::value
  >
{
};

template<>
struct is_service<dexbot_interfaces_low::srv::HandGetSnapshot>
  : std::true_type
{
};

template<>
struct is_service_request<dexbot_interfaces_low::srv::HandGetSnapshot_Request>
  : std::true_type
{
};

template<>
struct is_service_response<dexbot_interfaces_low::srv::HandGetSnapshot_Response>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__HAND_GET_SNAPSHOT__TRAITS_HPP_
