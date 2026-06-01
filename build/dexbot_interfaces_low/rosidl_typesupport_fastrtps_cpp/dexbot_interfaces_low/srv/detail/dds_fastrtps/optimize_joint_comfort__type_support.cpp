// generated from rosidl_typesupport_fastrtps_cpp/resource/idl__type_support.cpp.em
// with input from dexbot_interfaces_low:srv/OptimizeJointComfort.idl
// generated code does not contain a copyright notice
#include "dexbot_interfaces_low/srv/detail/optimize_joint_comfort__rosidl_typesupport_fastrtps_cpp.hpp"
#include "dexbot_interfaces_low/srv/detail/optimize_joint_comfort__struct.hpp"

#include <limits>
#include <stdexcept>
#include <string>
#include "rosidl_typesupport_cpp/message_type_support.hpp"
#include "rosidl_typesupport_fastrtps_cpp/identifier.hpp"
#include "rosidl_typesupport_fastrtps_cpp/message_type_support.h"
#include "rosidl_typesupport_fastrtps_cpp/message_type_support_decl.hpp"
#include "rosidl_typesupport_fastrtps_cpp/wstring_conversion.hpp"
#include "fastcdr/Cdr.h"


// forward declaration of message dependencies and their conversion functions

namespace dexbot_interfaces_low
{

namespace srv
{

namespace typesupport_fastrtps_cpp
{

bool
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_dexbot_interfaces_low
cdr_serialize(
  const dexbot_interfaces_low::srv::OptimizeJointComfort_Request & ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  // Member: margins_deg
  {
    cdr << ros_message.margins_deg;
  }
  // Member: max_iterations
  cdr << ros_message.max_iterations;
  // Member: learning_rate
  cdr << ros_message.learning_rate;
  // Member: weight_limit
  cdr << ros_message.weight_limit;
  // Member: weight_mid
  cdr << ros_message.weight_mid;
  // Member: weight_smooth
  cdr << ros_message.weight_smooth;
  // Member: pose_tolerance_m
  cdr << ros_message.pose_tolerance_m;
  // Member: pose_tolerance_rad
  cdr << ros_message.pose_tolerance_rad;
  // Member: speed
  cdr << ros_message.speed;
  // Member: zone_mm
  cdr << ros_message.zone_mm;
  // Member: move
  cdr << (ros_message.move ? true : false);
  return true;
}

bool
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_dexbot_interfaces_low
cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  dexbot_interfaces_low::srv::OptimizeJointComfort_Request & ros_message)
{
  // Member: margins_deg
  {
    cdr >> ros_message.margins_deg;
  }

  // Member: max_iterations
  cdr >> ros_message.max_iterations;

  // Member: learning_rate
  cdr >> ros_message.learning_rate;

  // Member: weight_limit
  cdr >> ros_message.weight_limit;

  // Member: weight_mid
  cdr >> ros_message.weight_mid;

  // Member: weight_smooth
  cdr >> ros_message.weight_smooth;

  // Member: pose_tolerance_m
  cdr >> ros_message.pose_tolerance_m;

  // Member: pose_tolerance_rad
  cdr >> ros_message.pose_tolerance_rad;

  // Member: speed
  cdr >> ros_message.speed;

  // Member: zone_mm
  cdr >> ros_message.zone_mm;

  // Member: move
  {
    uint8_t tmp;
    cdr >> tmp;
    ros_message.move = tmp ? true : false;
  }

  return true;
}  // NOLINT(readability/fn_size)

size_t
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_dexbot_interfaces_low
get_serialized_size(
  const dexbot_interfaces_low::srv::OptimizeJointComfort_Request & ros_message,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // Member: margins_deg
  {
    size_t array_size = ros_message.margins_deg.size();

    current_alignment += padding +
      eprosima::fastcdr::Cdr::alignment(current_alignment, padding);
    size_t item_size = sizeof(ros_message.margins_deg[0]);
    current_alignment += array_size * item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: max_iterations
  {
    size_t item_size = sizeof(ros_message.max_iterations);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: learning_rate
  {
    size_t item_size = sizeof(ros_message.learning_rate);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: weight_limit
  {
    size_t item_size = sizeof(ros_message.weight_limit);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: weight_mid
  {
    size_t item_size = sizeof(ros_message.weight_mid);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: weight_smooth
  {
    size_t item_size = sizeof(ros_message.weight_smooth);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: pose_tolerance_m
  {
    size_t item_size = sizeof(ros_message.pose_tolerance_m);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: pose_tolerance_rad
  {
    size_t item_size = sizeof(ros_message.pose_tolerance_rad);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: speed
  {
    size_t item_size = sizeof(ros_message.speed);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: zone_mm
  {
    size_t item_size = sizeof(ros_message.zone_mm);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: move
  {
    size_t item_size = sizeof(ros_message.move);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  return current_alignment - initial_alignment;
}

size_t
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_dexbot_interfaces_low
max_serialized_size_OptimizeJointComfort_Request(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  size_t last_member_size = 0;
  (void)last_member_size;
  (void)padding;
  (void)wchar_size;

  full_bounded = true;
  is_plain = true;


  // Member: margins_deg
  {
    size_t array_size = 0;
    full_bounded = false;
    is_plain = false;
    current_alignment += padding +
      eprosima::fastcdr::Cdr::alignment(current_alignment, padding);

    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }

  // Member: max_iterations
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }

  // Member: learning_rate
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }

  // Member: weight_limit
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }

  // Member: weight_mid
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }

  // Member: weight_smooth
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }

  // Member: pose_tolerance_m
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }

  // Member: pose_tolerance_rad
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }

  // Member: speed
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }

  // Member: zone_mm
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }

  // Member: move
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint8_t);
    current_alignment += array_size * sizeof(uint8_t);
  }

  size_t ret_val = current_alignment - initial_alignment;
  if (is_plain) {
    // All members are plain, and type is not empty.
    // We still need to check that the in-memory alignment
    // is the same as the CDR mandated alignment.
    using DataType = dexbot_interfaces_low::srv::OptimizeJointComfort_Request;
    is_plain =
      (
      offsetof(DataType, move) +
      last_member_size
      ) == ret_val;
  }

  return ret_val;
}

static bool _OptimizeJointComfort_Request__cdr_serialize(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  auto typed_message =
    static_cast<const dexbot_interfaces_low::srv::OptimizeJointComfort_Request *>(
    untyped_ros_message);
  return cdr_serialize(*typed_message, cdr);
}

static bool _OptimizeJointComfort_Request__cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message)
{
  auto typed_message =
    static_cast<dexbot_interfaces_low::srv::OptimizeJointComfort_Request *>(
    untyped_ros_message);
  return cdr_deserialize(cdr, *typed_message);
}

static uint32_t _OptimizeJointComfort_Request__get_serialized_size(
  const void * untyped_ros_message)
{
  auto typed_message =
    static_cast<const dexbot_interfaces_low::srv::OptimizeJointComfort_Request *>(
    untyped_ros_message);
  return static_cast<uint32_t>(get_serialized_size(*typed_message, 0));
}

static size_t _OptimizeJointComfort_Request__max_serialized_size(char & bounds_info)
{
  bool full_bounded;
  bool is_plain;
  size_t ret_val;

  ret_val = max_serialized_size_OptimizeJointComfort_Request(full_bounded, is_plain, 0);

  bounds_info =
    is_plain ? ROSIDL_TYPESUPPORT_FASTRTPS_PLAIN_TYPE :
    full_bounded ? ROSIDL_TYPESUPPORT_FASTRTPS_BOUNDED_TYPE : ROSIDL_TYPESUPPORT_FASTRTPS_UNBOUNDED_TYPE;
  return ret_val;
}

static message_type_support_callbacks_t _OptimizeJointComfort_Request__callbacks = {
  "dexbot_interfaces_low::srv",
  "OptimizeJointComfort_Request",
  _OptimizeJointComfort_Request__cdr_serialize,
  _OptimizeJointComfort_Request__cdr_deserialize,
  _OptimizeJointComfort_Request__get_serialized_size,
  _OptimizeJointComfort_Request__max_serialized_size
};

static rosidl_message_type_support_t _OptimizeJointComfort_Request__handle = {
  rosidl_typesupport_fastrtps_cpp::typesupport_identifier,
  &_OptimizeJointComfort_Request__callbacks,
  get_message_typesupport_handle_function,
};

}  // namespace typesupport_fastrtps_cpp

}  // namespace srv

}  // namespace dexbot_interfaces_low

namespace rosidl_typesupport_fastrtps_cpp
{

template<>
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_EXPORT_dexbot_interfaces_low
const rosidl_message_type_support_t *
get_message_type_support_handle<dexbot_interfaces_low::srv::OptimizeJointComfort_Request>()
{
  return &dexbot_interfaces_low::srv::typesupport_fastrtps_cpp::_OptimizeJointComfort_Request__handle;
}

}  // namespace rosidl_typesupport_fastrtps_cpp

#ifdef __cplusplus
extern "C"
{
#endif

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, dexbot_interfaces_low, srv, OptimizeJointComfort_Request)() {
  return &dexbot_interfaces_low::srv::typesupport_fastrtps_cpp::_OptimizeJointComfort_Request__handle;
}

#ifdef __cplusplus
}
#endif

// already included above
// #include <limits>
// already included above
// #include <stdexcept>
// already included above
// #include <string>
// already included above
// #include "rosidl_typesupport_cpp/message_type_support.hpp"
// already included above
// #include "rosidl_typesupport_fastrtps_cpp/identifier.hpp"
// already included above
// #include "rosidl_typesupport_fastrtps_cpp/message_type_support.h"
// already included above
// #include "rosidl_typesupport_fastrtps_cpp/message_type_support_decl.hpp"
// already included above
// #include "rosidl_typesupport_fastrtps_cpp/wstring_conversion.hpp"
// already included above
// #include "fastcdr/Cdr.h"


// forward declaration of message dependencies and their conversion functions

namespace dexbot_interfaces_low
{

namespace srv
{

namespace typesupport_fastrtps_cpp
{

bool
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_dexbot_interfaces_low
cdr_serialize(
  const dexbot_interfaces_low::srv::OptimizeJointComfort_Response & ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  // Member: success
  cdr << (ros_message.success ? true : false);
  // Member: message
  cdr << ros_message.message;
  // Member: min_distance_before_deg
  cdr << ros_message.min_distance_before_deg;
  // Member: min_distance_after_deg
  cdr << ros_message.min_distance_after_deg;
  // Member: all_satisfied
  cdr << (ros_message.all_satisfied ? true : false);
  // Member: iterations
  cdr << ros_message.iterations;
  return true;
}

bool
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_dexbot_interfaces_low
cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  dexbot_interfaces_low::srv::OptimizeJointComfort_Response & ros_message)
{
  // Member: success
  {
    uint8_t tmp;
    cdr >> tmp;
    ros_message.success = tmp ? true : false;
  }

  // Member: message
  cdr >> ros_message.message;

  // Member: min_distance_before_deg
  cdr >> ros_message.min_distance_before_deg;

  // Member: min_distance_after_deg
  cdr >> ros_message.min_distance_after_deg;

  // Member: all_satisfied
  {
    uint8_t tmp;
    cdr >> tmp;
    ros_message.all_satisfied = tmp ? true : false;
  }

  // Member: iterations
  cdr >> ros_message.iterations;

  return true;
}  // NOLINT(readability/fn_size)

size_t
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_dexbot_interfaces_low
get_serialized_size(
  const dexbot_interfaces_low::srv::OptimizeJointComfort_Response & ros_message,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // Member: success
  {
    size_t item_size = sizeof(ros_message.success);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: message
  current_alignment += padding +
    eprosima::fastcdr::Cdr::alignment(current_alignment, padding) +
    (ros_message.message.size() + 1);
  // Member: min_distance_before_deg
  {
    size_t item_size = sizeof(ros_message.min_distance_before_deg);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: min_distance_after_deg
  {
    size_t item_size = sizeof(ros_message.min_distance_after_deg);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: all_satisfied
  {
    size_t item_size = sizeof(ros_message.all_satisfied);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: iterations
  {
    size_t item_size = sizeof(ros_message.iterations);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  return current_alignment - initial_alignment;
}

size_t
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_dexbot_interfaces_low
max_serialized_size_OptimizeJointComfort_Response(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  size_t last_member_size = 0;
  (void)last_member_size;
  (void)padding;
  (void)wchar_size;

  full_bounded = true;
  is_plain = true;


  // Member: success
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint8_t);
    current_alignment += array_size * sizeof(uint8_t);
  }

  // Member: message
  {
    size_t array_size = 1;

    full_bounded = false;
    is_plain = false;
    for (size_t index = 0; index < array_size; ++index) {
      current_alignment += padding +
        eprosima::fastcdr::Cdr::alignment(current_alignment, padding) +
        1;
    }
  }

  // Member: min_distance_before_deg
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }

  // Member: min_distance_after_deg
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }

  // Member: all_satisfied
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint8_t);
    current_alignment += array_size * sizeof(uint8_t);
  }

  // Member: iterations
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }

  size_t ret_val = current_alignment - initial_alignment;
  if (is_plain) {
    // All members are plain, and type is not empty.
    // We still need to check that the in-memory alignment
    // is the same as the CDR mandated alignment.
    using DataType = dexbot_interfaces_low::srv::OptimizeJointComfort_Response;
    is_plain =
      (
      offsetof(DataType, iterations) +
      last_member_size
      ) == ret_val;
  }

  return ret_val;
}

static bool _OptimizeJointComfort_Response__cdr_serialize(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  auto typed_message =
    static_cast<const dexbot_interfaces_low::srv::OptimizeJointComfort_Response *>(
    untyped_ros_message);
  return cdr_serialize(*typed_message, cdr);
}

static bool _OptimizeJointComfort_Response__cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message)
{
  auto typed_message =
    static_cast<dexbot_interfaces_low::srv::OptimizeJointComfort_Response *>(
    untyped_ros_message);
  return cdr_deserialize(cdr, *typed_message);
}

static uint32_t _OptimizeJointComfort_Response__get_serialized_size(
  const void * untyped_ros_message)
{
  auto typed_message =
    static_cast<const dexbot_interfaces_low::srv::OptimizeJointComfort_Response *>(
    untyped_ros_message);
  return static_cast<uint32_t>(get_serialized_size(*typed_message, 0));
}

static size_t _OptimizeJointComfort_Response__max_serialized_size(char & bounds_info)
{
  bool full_bounded;
  bool is_plain;
  size_t ret_val;

  ret_val = max_serialized_size_OptimizeJointComfort_Response(full_bounded, is_plain, 0);

  bounds_info =
    is_plain ? ROSIDL_TYPESUPPORT_FASTRTPS_PLAIN_TYPE :
    full_bounded ? ROSIDL_TYPESUPPORT_FASTRTPS_BOUNDED_TYPE : ROSIDL_TYPESUPPORT_FASTRTPS_UNBOUNDED_TYPE;
  return ret_val;
}

static message_type_support_callbacks_t _OptimizeJointComfort_Response__callbacks = {
  "dexbot_interfaces_low::srv",
  "OptimizeJointComfort_Response",
  _OptimizeJointComfort_Response__cdr_serialize,
  _OptimizeJointComfort_Response__cdr_deserialize,
  _OptimizeJointComfort_Response__get_serialized_size,
  _OptimizeJointComfort_Response__max_serialized_size
};

static rosidl_message_type_support_t _OptimizeJointComfort_Response__handle = {
  rosidl_typesupport_fastrtps_cpp::typesupport_identifier,
  &_OptimizeJointComfort_Response__callbacks,
  get_message_typesupport_handle_function,
};

}  // namespace typesupport_fastrtps_cpp

}  // namespace srv

}  // namespace dexbot_interfaces_low

namespace rosidl_typesupport_fastrtps_cpp
{

template<>
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_EXPORT_dexbot_interfaces_low
const rosidl_message_type_support_t *
get_message_type_support_handle<dexbot_interfaces_low::srv::OptimizeJointComfort_Response>()
{
  return &dexbot_interfaces_low::srv::typesupport_fastrtps_cpp::_OptimizeJointComfort_Response__handle;
}

}  // namespace rosidl_typesupport_fastrtps_cpp

#ifdef __cplusplus
extern "C"
{
#endif

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, dexbot_interfaces_low, srv, OptimizeJointComfort_Response)() {
  return &dexbot_interfaces_low::srv::typesupport_fastrtps_cpp::_OptimizeJointComfort_Response__handle;
}

#ifdef __cplusplus
}
#endif

#include "rmw/error_handling.h"
// already included above
// #include "rosidl_typesupport_fastrtps_cpp/identifier.hpp"
#include "rosidl_typesupport_fastrtps_cpp/service_type_support.h"
#include "rosidl_typesupport_fastrtps_cpp/service_type_support_decl.hpp"

namespace dexbot_interfaces_low
{

namespace srv
{

namespace typesupport_fastrtps_cpp
{

static service_type_support_callbacks_t _OptimizeJointComfort__callbacks = {
  "dexbot_interfaces_low::srv",
  "OptimizeJointComfort",
  ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, dexbot_interfaces_low, srv, OptimizeJointComfort_Request)(),
  ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, dexbot_interfaces_low, srv, OptimizeJointComfort_Response)(),
};

static rosidl_service_type_support_t _OptimizeJointComfort__handle = {
  rosidl_typesupport_fastrtps_cpp::typesupport_identifier,
  &_OptimizeJointComfort__callbacks,
  get_service_typesupport_handle_function,
};

}  // namespace typesupport_fastrtps_cpp

}  // namespace srv

}  // namespace dexbot_interfaces_low

namespace rosidl_typesupport_fastrtps_cpp
{

template<>
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_EXPORT_dexbot_interfaces_low
const rosidl_service_type_support_t *
get_service_type_support_handle<dexbot_interfaces_low::srv::OptimizeJointComfort>()
{
  return &dexbot_interfaces_low::srv::typesupport_fastrtps_cpp::_OptimizeJointComfort__handle;
}

}  // namespace rosidl_typesupport_fastrtps_cpp

#ifdef __cplusplus
extern "C"
{
#endif

const rosidl_service_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, dexbot_interfaces_low, srv, OptimizeJointComfort)() {
  return &dexbot_interfaces_low::srv::typesupport_fastrtps_cpp::_OptimizeJointComfort__handle;
}

#ifdef __cplusplus
}
#endif
