// generated from rosidl_typesupport_fastrtps_c/resource/idl__type_support_c.cpp.em
// with input from dexbot_interfaces_low:srv/OptimizeJointComfort.idl
// generated code does not contain a copyright notice
#include "dexbot_interfaces_low/srv/detail/optimize_joint_comfort__rosidl_typesupport_fastrtps_c.h"


#include <cassert>
#include <limits>
#include <string>
#include "rosidl_typesupport_fastrtps_c/identifier.h"
#include "rosidl_typesupport_fastrtps_c/wstring_conversion.hpp"
#include "rosidl_typesupport_fastrtps_cpp/message_type_support.h"
#include "dexbot_interfaces_low/msg/rosidl_typesupport_fastrtps_c__visibility_control.h"
#include "dexbot_interfaces_low/srv/detail/optimize_joint_comfort__struct.h"
#include "dexbot_interfaces_low/srv/detail/optimize_joint_comfort__functions.h"
#include "fastcdr/Cdr.h"

#ifndef _WIN32
# pragma GCC diagnostic push
# pragma GCC diagnostic ignored "-Wunused-parameter"
# ifdef __clang__
#  pragma clang diagnostic ignored "-Wdeprecated-register"
#  pragma clang diagnostic ignored "-Wreturn-type-c-linkage"
# endif
#endif
#ifndef _WIN32
# pragma GCC diagnostic pop
#endif

// includes and forward declarations of message dependencies and their conversion functions

#if defined(__cplusplus)
extern "C"
{
#endif

#include "rosidl_runtime_c/primitives_sequence.h"  // margins_deg
#include "rosidl_runtime_c/primitives_sequence_functions.h"  // margins_deg

// forward declare type support functions


using _OptimizeJointComfort_Request__ros_msg_type = dexbot_interfaces_low__srv__OptimizeJointComfort_Request;

static bool _OptimizeJointComfort_Request__cdr_serialize(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  const _OptimizeJointComfort_Request__ros_msg_type * ros_message = static_cast<const _OptimizeJointComfort_Request__ros_msg_type *>(untyped_ros_message);
  // Field name: margins_deg
  {
    size_t size = ros_message->margins_deg.size;
    auto array_ptr = ros_message->margins_deg.data;
    cdr << static_cast<uint32_t>(size);
    cdr.serializeArray(array_ptr, size);
  }

  // Field name: max_iterations
  {
    cdr << ros_message->max_iterations;
  }

  // Field name: learning_rate
  {
    cdr << ros_message->learning_rate;
  }

  // Field name: weight_limit
  {
    cdr << ros_message->weight_limit;
  }

  // Field name: weight_mid
  {
    cdr << ros_message->weight_mid;
  }

  // Field name: weight_smooth
  {
    cdr << ros_message->weight_smooth;
  }

  // Field name: pose_tolerance_m
  {
    cdr << ros_message->pose_tolerance_m;
  }

  // Field name: pose_tolerance_rad
  {
    cdr << ros_message->pose_tolerance_rad;
  }

  // Field name: speed
  {
    cdr << ros_message->speed;
  }

  // Field name: zone_mm
  {
    cdr << ros_message->zone_mm;
  }

  // Field name: move
  {
    cdr << (ros_message->move ? true : false);
  }

  return true;
}

static bool _OptimizeJointComfort_Request__cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  _OptimizeJointComfort_Request__ros_msg_type * ros_message = static_cast<_OptimizeJointComfort_Request__ros_msg_type *>(untyped_ros_message);
  // Field name: margins_deg
  {
    uint32_t cdrSize;
    cdr >> cdrSize;
    size_t size = static_cast<size_t>(cdrSize);

    // Check there are at least 'size' remaining bytes in the CDR stream before resizing
    auto old_state = cdr.getState();
    bool correct_size = cdr.jump(size);
    cdr.setState(old_state);
    if (!correct_size) {
      fprintf(stderr, "sequence size exceeds remaining buffer\n");
      return false;
    }

    if (ros_message->margins_deg.data) {
      rosidl_runtime_c__float__Sequence__fini(&ros_message->margins_deg);
    }
    if (!rosidl_runtime_c__float__Sequence__init(&ros_message->margins_deg, size)) {
      fprintf(stderr, "failed to create array for field 'margins_deg'");
      return false;
    }
    auto array_ptr = ros_message->margins_deg.data;
    cdr.deserializeArray(array_ptr, size);
  }

  // Field name: max_iterations
  {
    cdr >> ros_message->max_iterations;
  }

  // Field name: learning_rate
  {
    cdr >> ros_message->learning_rate;
  }

  // Field name: weight_limit
  {
    cdr >> ros_message->weight_limit;
  }

  // Field name: weight_mid
  {
    cdr >> ros_message->weight_mid;
  }

  // Field name: weight_smooth
  {
    cdr >> ros_message->weight_smooth;
  }

  // Field name: pose_tolerance_m
  {
    cdr >> ros_message->pose_tolerance_m;
  }

  // Field name: pose_tolerance_rad
  {
    cdr >> ros_message->pose_tolerance_rad;
  }

  // Field name: speed
  {
    cdr >> ros_message->speed;
  }

  // Field name: zone_mm
  {
    cdr >> ros_message->zone_mm;
  }

  // Field name: move
  {
    uint8_t tmp;
    cdr >> tmp;
    ros_message->move = tmp ? true : false;
  }

  return true;
}  // NOLINT(readability/fn_size)

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_dexbot_interfaces_low
size_t get_serialized_size_dexbot_interfaces_low__srv__OptimizeJointComfort_Request(
  const void * untyped_ros_message,
  size_t current_alignment)
{
  const _OptimizeJointComfort_Request__ros_msg_type * ros_message = static_cast<const _OptimizeJointComfort_Request__ros_msg_type *>(untyped_ros_message);
  (void)ros_message;
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // field.name margins_deg
  {
    size_t array_size = ros_message->margins_deg.size;
    auto array_ptr = ros_message->margins_deg.data;
    current_alignment += padding +
      eprosima::fastcdr::Cdr::alignment(current_alignment, padding);
    (void)array_ptr;
    size_t item_size = sizeof(array_ptr[0]);
    current_alignment += array_size * item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name max_iterations
  {
    size_t item_size = sizeof(ros_message->max_iterations);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name learning_rate
  {
    size_t item_size = sizeof(ros_message->learning_rate);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name weight_limit
  {
    size_t item_size = sizeof(ros_message->weight_limit);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name weight_mid
  {
    size_t item_size = sizeof(ros_message->weight_mid);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name weight_smooth
  {
    size_t item_size = sizeof(ros_message->weight_smooth);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name pose_tolerance_m
  {
    size_t item_size = sizeof(ros_message->pose_tolerance_m);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name pose_tolerance_rad
  {
    size_t item_size = sizeof(ros_message->pose_tolerance_rad);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name speed
  {
    size_t item_size = sizeof(ros_message->speed);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name zone_mm
  {
    size_t item_size = sizeof(ros_message->zone_mm);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name move
  {
    size_t item_size = sizeof(ros_message->move);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  return current_alignment - initial_alignment;
}

static uint32_t _OptimizeJointComfort_Request__get_serialized_size(const void * untyped_ros_message)
{
  return static_cast<uint32_t>(
    get_serialized_size_dexbot_interfaces_low__srv__OptimizeJointComfort_Request(
      untyped_ros_message, 0));
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_dexbot_interfaces_low
size_t max_serialized_size_dexbot_interfaces_low__srv__OptimizeJointComfort_Request(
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

  // member: margins_deg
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
  // member: max_iterations
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }
  // member: learning_rate
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }
  // member: weight_limit
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }
  // member: weight_mid
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }
  // member: weight_smooth
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }
  // member: pose_tolerance_m
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }
  // member: pose_tolerance_rad
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }
  // member: speed
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }
  // member: zone_mm
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }
  // member: move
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
    using DataType = dexbot_interfaces_low__srv__OptimizeJointComfort_Request;
    is_plain =
      (
      offsetof(DataType, move) +
      last_member_size
      ) == ret_val;
  }

  return ret_val;
}

static size_t _OptimizeJointComfort_Request__max_serialized_size(char & bounds_info)
{
  bool full_bounded;
  bool is_plain;
  size_t ret_val;

  ret_val = max_serialized_size_dexbot_interfaces_low__srv__OptimizeJointComfort_Request(
    full_bounded, is_plain, 0);

  bounds_info =
    is_plain ? ROSIDL_TYPESUPPORT_FASTRTPS_PLAIN_TYPE :
    full_bounded ? ROSIDL_TYPESUPPORT_FASTRTPS_BOUNDED_TYPE : ROSIDL_TYPESUPPORT_FASTRTPS_UNBOUNDED_TYPE;
  return ret_val;
}


static message_type_support_callbacks_t __callbacks_OptimizeJointComfort_Request = {
  "dexbot_interfaces_low::srv",
  "OptimizeJointComfort_Request",
  _OptimizeJointComfort_Request__cdr_serialize,
  _OptimizeJointComfort_Request__cdr_deserialize,
  _OptimizeJointComfort_Request__get_serialized_size,
  _OptimizeJointComfort_Request__max_serialized_size
};

static rosidl_message_type_support_t _OptimizeJointComfort_Request__type_support = {
  rosidl_typesupport_fastrtps_c__identifier,
  &__callbacks_OptimizeJointComfort_Request,
  get_message_typesupport_handle_function,
};

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, dexbot_interfaces_low, srv, OptimizeJointComfort_Request)() {
  return &_OptimizeJointComfort_Request__type_support;
}

#if defined(__cplusplus)
}
#endif

// already included above
// #include <cassert>
// already included above
// #include <limits>
// already included above
// #include <string>
// already included above
// #include "rosidl_typesupport_fastrtps_c/identifier.h"
// already included above
// #include "rosidl_typesupport_fastrtps_c/wstring_conversion.hpp"
// already included above
// #include "rosidl_typesupport_fastrtps_cpp/message_type_support.h"
// already included above
// #include "dexbot_interfaces_low/msg/rosidl_typesupport_fastrtps_c__visibility_control.h"
// already included above
// #include "dexbot_interfaces_low/srv/detail/optimize_joint_comfort__struct.h"
// already included above
// #include "dexbot_interfaces_low/srv/detail/optimize_joint_comfort__functions.h"
// already included above
// #include "fastcdr/Cdr.h"

#ifndef _WIN32
# pragma GCC diagnostic push
# pragma GCC diagnostic ignored "-Wunused-parameter"
# ifdef __clang__
#  pragma clang diagnostic ignored "-Wdeprecated-register"
#  pragma clang diagnostic ignored "-Wreturn-type-c-linkage"
# endif
#endif
#ifndef _WIN32
# pragma GCC diagnostic pop
#endif

// includes and forward declarations of message dependencies and their conversion functions

#if defined(__cplusplus)
extern "C"
{
#endif

#include "rosidl_runtime_c/string.h"  // message
#include "rosidl_runtime_c/string_functions.h"  // message

// forward declare type support functions


using _OptimizeJointComfort_Response__ros_msg_type = dexbot_interfaces_low__srv__OptimizeJointComfort_Response;

static bool _OptimizeJointComfort_Response__cdr_serialize(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  const _OptimizeJointComfort_Response__ros_msg_type * ros_message = static_cast<const _OptimizeJointComfort_Response__ros_msg_type *>(untyped_ros_message);
  // Field name: success
  {
    cdr << (ros_message->success ? true : false);
  }

  // Field name: message
  {
    const rosidl_runtime_c__String * str = &ros_message->message;
    if (str->capacity == 0 || str->capacity <= str->size) {
      fprintf(stderr, "string capacity not greater than size\n");
      return false;
    }
    if (str->data[str->size] != '\0') {
      fprintf(stderr, "string not null-terminated\n");
      return false;
    }
    cdr << str->data;
  }

  // Field name: min_distance_before_deg
  {
    cdr << ros_message->min_distance_before_deg;
  }

  // Field name: min_distance_after_deg
  {
    cdr << ros_message->min_distance_after_deg;
  }

  // Field name: all_satisfied
  {
    cdr << (ros_message->all_satisfied ? true : false);
  }

  // Field name: iterations
  {
    cdr << ros_message->iterations;
  }

  return true;
}

static bool _OptimizeJointComfort_Response__cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  _OptimizeJointComfort_Response__ros_msg_type * ros_message = static_cast<_OptimizeJointComfort_Response__ros_msg_type *>(untyped_ros_message);
  // Field name: success
  {
    uint8_t tmp;
    cdr >> tmp;
    ros_message->success = tmp ? true : false;
  }

  // Field name: message
  {
    std::string tmp;
    cdr >> tmp;
    if (!ros_message->message.data) {
      rosidl_runtime_c__String__init(&ros_message->message);
    }
    bool succeeded = rosidl_runtime_c__String__assign(
      &ros_message->message,
      tmp.c_str());
    if (!succeeded) {
      fprintf(stderr, "failed to assign string into field 'message'\n");
      return false;
    }
  }

  // Field name: min_distance_before_deg
  {
    cdr >> ros_message->min_distance_before_deg;
  }

  // Field name: min_distance_after_deg
  {
    cdr >> ros_message->min_distance_after_deg;
  }

  // Field name: all_satisfied
  {
    uint8_t tmp;
    cdr >> tmp;
    ros_message->all_satisfied = tmp ? true : false;
  }

  // Field name: iterations
  {
    cdr >> ros_message->iterations;
  }

  return true;
}  // NOLINT(readability/fn_size)

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_dexbot_interfaces_low
size_t get_serialized_size_dexbot_interfaces_low__srv__OptimizeJointComfort_Response(
  const void * untyped_ros_message,
  size_t current_alignment)
{
  const _OptimizeJointComfort_Response__ros_msg_type * ros_message = static_cast<const _OptimizeJointComfort_Response__ros_msg_type *>(untyped_ros_message);
  (void)ros_message;
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // field.name success
  {
    size_t item_size = sizeof(ros_message->success);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name message
  current_alignment += padding +
    eprosima::fastcdr::Cdr::alignment(current_alignment, padding) +
    (ros_message->message.size + 1);
  // field.name min_distance_before_deg
  {
    size_t item_size = sizeof(ros_message->min_distance_before_deg);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name min_distance_after_deg
  {
    size_t item_size = sizeof(ros_message->min_distance_after_deg);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name all_satisfied
  {
    size_t item_size = sizeof(ros_message->all_satisfied);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name iterations
  {
    size_t item_size = sizeof(ros_message->iterations);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  return current_alignment - initial_alignment;
}

static uint32_t _OptimizeJointComfort_Response__get_serialized_size(const void * untyped_ros_message)
{
  return static_cast<uint32_t>(
    get_serialized_size_dexbot_interfaces_low__srv__OptimizeJointComfort_Response(
      untyped_ros_message, 0));
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_dexbot_interfaces_low
size_t max_serialized_size_dexbot_interfaces_low__srv__OptimizeJointComfort_Response(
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

  // member: success
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint8_t);
    current_alignment += array_size * sizeof(uint8_t);
  }
  // member: message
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
  // member: min_distance_before_deg
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }
  // member: min_distance_after_deg
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }
  // member: all_satisfied
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint8_t);
    current_alignment += array_size * sizeof(uint8_t);
  }
  // member: iterations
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
    using DataType = dexbot_interfaces_low__srv__OptimizeJointComfort_Response;
    is_plain =
      (
      offsetof(DataType, iterations) +
      last_member_size
      ) == ret_val;
  }

  return ret_val;
}

static size_t _OptimizeJointComfort_Response__max_serialized_size(char & bounds_info)
{
  bool full_bounded;
  bool is_plain;
  size_t ret_val;

  ret_val = max_serialized_size_dexbot_interfaces_low__srv__OptimizeJointComfort_Response(
    full_bounded, is_plain, 0);

  bounds_info =
    is_plain ? ROSIDL_TYPESUPPORT_FASTRTPS_PLAIN_TYPE :
    full_bounded ? ROSIDL_TYPESUPPORT_FASTRTPS_BOUNDED_TYPE : ROSIDL_TYPESUPPORT_FASTRTPS_UNBOUNDED_TYPE;
  return ret_val;
}


static message_type_support_callbacks_t __callbacks_OptimizeJointComfort_Response = {
  "dexbot_interfaces_low::srv",
  "OptimizeJointComfort_Response",
  _OptimizeJointComfort_Response__cdr_serialize,
  _OptimizeJointComfort_Response__cdr_deserialize,
  _OptimizeJointComfort_Response__get_serialized_size,
  _OptimizeJointComfort_Response__max_serialized_size
};

static rosidl_message_type_support_t _OptimizeJointComfort_Response__type_support = {
  rosidl_typesupport_fastrtps_c__identifier,
  &__callbacks_OptimizeJointComfort_Response,
  get_message_typesupport_handle_function,
};

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, dexbot_interfaces_low, srv, OptimizeJointComfort_Response)() {
  return &_OptimizeJointComfort_Response__type_support;
}

#if defined(__cplusplus)
}
#endif

#include "rosidl_typesupport_fastrtps_cpp/service_type_support.h"
#include "rosidl_typesupport_cpp/service_type_support.hpp"
// already included above
// #include "rosidl_typesupport_fastrtps_c/identifier.h"
// already included above
// #include "dexbot_interfaces_low/msg/rosidl_typesupport_fastrtps_c__visibility_control.h"
#include "dexbot_interfaces_low/srv/optimize_joint_comfort.h"

#if defined(__cplusplus)
extern "C"
{
#endif

static service_type_support_callbacks_t OptimizeJointComfort__callbacks = {
  "dexbot_interfaces_low::srv",
  "OptimizeJointComfort",
  ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, dexbot_interfaces_low, srv, OptimizeJointComfort_Request)(),
  ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, dexbot_interfaces_low, srv, OptimizeJointComfort_Response)(),
};

static rosidl_service_type_support_t OptimizeJointComfort__handle = {
  rosidl_typesupport_fastrtps_c__identifier,
  &OptimizeJointComfort__callbacks,
  get_service_typesupport_handle_function,
};

const rosidl_service_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, dexbot_interfaces_low, srv, OptimizeJointComfort)() {
  return &OptimizeJointComfort__handle;
}

#if defined(__cplusplus)
}
#endif
