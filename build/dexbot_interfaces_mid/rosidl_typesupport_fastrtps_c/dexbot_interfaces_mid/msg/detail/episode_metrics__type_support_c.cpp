// generated from rosidl_typesupport_fastrtps_c/resource/idl__type_support_c.cpp.em
// with input from dexbot_interfaces_mid:msg/EpisodeMetrics.idl
// generated code does not contain a copyright notice
#include "dexbot_interfaces_mid/msg/detail/episode_metrics__rosidl_typesupport_fastrtps_c.h"


#include <cassert>
#include <limits>
#include <string>
#include "rosidl_typesupport_fastrtps_c/identifier.h"
#include "rosidl_typesupport_fastrtps_c/wstring_conversion.hpp"
#include "rosidl_typesupport_fastrtps_cpp/message_type_support.h"
#include "dexbot_interfaces_mid/msg/rosidl_typesupport_fastrtps_c__visibility_control.h"
#include "dexbot_interfaces_mid/msg/detail/episode_metrics__struct.h"
#include "dexbot_interfaces_mid/msg/detail/episode_metrics__functions.h"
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

#include "rosidl_runtime_c/string.h"  // experiment_id, fruit_class, template_id
#include "rosidl_runtime_c/string_functions.h"  // experiment_id, fruit_class, template_id
#include "std_msgs/msg/detail/header__functions.h"  // header

// forward declare type support functions
ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_dexbot_interfaces_mid
size_t get_serialized_size_std_msgs__msg__Header(
  const void * untyped_ros_message,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_dexbot_interfaces_mid
size_t max_serialized_size_std_msgs__msg__Header(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_IMPORT_dexbot_interfaces_mid
const rosidl_message_type_support_t *
  ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, std_msgs, msg, Header)();


using _EpisodeMetrics__ros_msg_type = dexbot_interfaces_mid__msg__EpisodeMetrics;

static bool _EpisodeMetrics__cdr_serialize(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  const _EpisodeMetrics__ros_msg_type * ros_message = static_cast<const _EpisodeMetrics__ros_msg_type *>(untyped_ros_message);
  // Field name: header
  {
    const message_type_support_callbacks_t * callbacks =
      static_cast<const message_type_support_callbacks_t *>(
      ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(
        rosidl_typesupport_fastrtps_c, std_msgs, msg, Header
      )()->data);
    if (!callbacks->cdr_serialize(
        &ros_message->header, cdr))
    {
      return false;
    }
  }

  // Field name: pick_success
  {
    cdr << (ros_message->pick_success ? true : false);
  }

  // Field name: place_success
  {
    cdr << (ros_message->place_success ? true : false);
  }

  // Field name: failure_code
  {
    cdr << ros_message->failure_code;
  }

  // Field name: execution_time_ms
  {
    cdr << ros_message->execution_time_ms;
  }

  // Field name: peak_force
  {
    cdr << ros_message->peak_force;
  }

  // Field name: peak_jerk
  {
    cdr << ros_message->peak_jerk;
  }

  // Field name: placement_error_m
  {
    cdr << ros_message->placement_error_m;
  }

  // Field name: placement_error_rad
  {
    cdr << ros_message->placement_error_rad;
  }

  // Field name: experiment_id
  {
    const rosidl_runtime_c__String * str = &ros_message->experiment_id;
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

  // Field name: template_id
  {
    const rosidl_runtime_c__String * str = &ros_message->template_id;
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

  // Field name: fruit_class
  {
    const rosidl_runtime_c__String * str = &ros_message->fruit_class;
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

  return true;
}

static bool _EpisodeMetrics__cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  _EpisodeMetrics__ros_msg_type * ros_message = static_cast<_EpisodeMetrics__ros_msg_type *>(untyped_ros_message);
  // Field name: header
  {
    const message_type_support_callbacks_t * callbacks =
      static_cast<const message_type_support_callbacks_t *>(
      ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(
        rosidl_typesupport_fastrtps_c, std_msgs, msg, Header
      )()->data);
    if (!callbacks->cdr_deserialize(
        cdr, &ros_message->header))
    {
      return false;
    }
  }

  // Field name: pick_success
  {
    uint8_t tmp;
    cdr >> tmp;
    ros_message->pick_success = tmp ? true : false;
  }

  // Field name: place_success
  {
    uint8_t tmp;
    cdr >> tmp;
    ros_message->place_success = tmp ? true : false;
  }

  // Field name: failure_code
  {
    cdr >> ros_message->failure_code;
  }

  // Field name: execution_time_ms
  {
    cdr >> ros_message->execution_time_ms;
  }

  // Field name: peak_force
  {
    cdr >> ros_message->peak_force;
  }

  // Field name: peak_jerk
  {
    cdr >> ros_message->peak_jerk;
  }

  // Field name: placement_error_m
  {
    cdr >> ros_message->placement_error_m;
  }

  // Field name: placement_error_rad
  {
    cdr >> ros_message->placement_error_rad;
  }

  // Field name: experiment_id
  {
    std::string tmp;
    cdr >> tmp;
    if (!ros_message->experiment_id.data) {
      rosidl_runtime_c__String__init(&ros_message->experiment_id);
    }
    bool succeeded = rosidl_runtime_c__String__assign(
      &ros_message->experiment_id,
      tmp.c_str());
    if (!succeeded) {
      fprintf(stderr, "failed to assign string into field 'experiment_id'\n");
      return false;
    }
  }

  // Field name: template_id
  {
    std::string tmp;
    cdr >> tmp;
    if (!ros_message->template_id.data) {
      rosidl_runtime_c__String__init(&ros_message->template_id);
    }
    bool succeeded = rosidl_runtime_c__String__assign(
      &ros_message->template_id,
      tmp.c_str());
    if (!succeeded) {
      fprintf(stderr, "failed to assign string into field 'template_id'\n");
      return false;
    }
  }

  // Field name: fruit_class
  {
    std::string tmp;
    cdr >> tmp;
    if (!ros_message->fruit_class.data) {
      rosidl_runtime_c__String__init(&ros_message->fruit_class);
    }
    bool succeeded = rosidl_runtime_c__String__assign(
      &ros_message->fruit_class,
      tmp.c_str());
    if (!succeeded) {
      fprintf(stderr, "failed to assign string into field 'fruit_class'\n");
      return false;
    }
  }

  return true;
}  // NOLINT(readability/fn_size)

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_dexbot_interfaces_mid
size_t get_serialized_size_dexbot_interfaces_mid__msg__EpisodeMetrics(
  const void * untyped_ros_message,
  size_t current_alignment)
{
  const _EpisodeMetrics__ros_msg_type * ros_message = static_cast<const _EpisodeMetrics__ros_msg_type *>(untyped_ros_message);
  (void)ros_message;
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // field.name header

  current_alignment += get_serialized_size_std_msgs__msg__Header(
    &(ros_message->header), current_alignment);
  // field.name pick_success
  {
    size_t item_size = sizeof(ros_message->pick_success);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name place_success
  {
    size_t item_size = sizeof(ros_message->place_success);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name failure_code
  {
    size_t item_size = sizeof(ros_message->failure_code);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name execution_time_ms
  {
    size_t item_size = sizeof(ros_message->execution_time_ms);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name peak_force
  {
    size_t item_size = sizeof(ros_message->peak_force);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name peak_jerk
  {
    size_t item_size = sizeof(ros_message->peak_jerk);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name placement_error_m
  {
    size_t item_size = sizeof(ros_message->placement_error_m);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name placement_error_rad
  {
    size_t item_size = sizeof(ros_message->placement_error_rad);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name experiment_id
  current_alignment += padding +
    eprosima::fastcdr::Cdr::alignment(current_alignment, padding) +
    (ros_message->experiment_id.size + 1);
  // field.name template_id
  current_alignment += padding +
    eprosima::fastcdr::Cdr::alignment(current_alignment, padding) +
    (ros_message->template_id.size + 1);
  // field.name fruit_class
  current_alignment += padding +
    eprosima::fastcdr::Cdr::alignment(current_alignment, padding) +
    (ros_message->fruit_class.size + 1);

  return current_alignment - initial_alignment;
}

static uint32_t _EpisodeMetrics__get_serialized_size(const void * untyped_ros_message)
{
  return static_cast<uint32_t>(
    get_serialized_size_dexbot_interfaces_mid__msg__EpisodeMetrics(
      untyped_ros_message, 0));
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_dexbot_interfaces_mid
size_t max_serialized_size_dexbot_interfaces_mid__msg__EpisodeMetrics(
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

  // member: header
  {
    size_t array_size = 1;


    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size;
      inner_size =
        max_serialized_size_std_msgs__msg__Header(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }
  // member: pick_success
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint8_t);
    current_alignment += array_size * sizeof(uint8_t);
  }
  // member: place_success
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint8_t);
    current_alignment += array_size * sizeof(uint8_t);
  }
  // member: failure_code
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint16_t);
    current_alignment += array_size * sizeof(uint16_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint16_t));
  }
  // member: execution_time_ms
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }
  // member: peak_force
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }
  // member: peak_jerk
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }
  // member: placement_error_m
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }
  // member: placement_error_rad
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }
  // member: experiment_id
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
  // member: template_id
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
  // member: fruit_class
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

  size_t ret_val = current_alignment - initial_alignment;
  if (is_plain) {
    // All members are plain, and type is not empty.
    // We still need to check that the in-memory alignment
    // is the same as the CDR mandated alignment.
    using DataType = dexbot_interfaces_mid__msg__EpisodeMetrics;
    is_plain =
      (
      offsetof(DataType, fruit_class) +
      last_member_size
      ) == ret_val;
  }

  return ret_val;
}

static size_t _EpisodeMetrics__max_serialized_size(char & bounds_info)
{
  bool full_bounded;
  bool is_plain;
  size_t ret_val;

  ret_val = max_serialized_size_dexbot_interfaces_mid__msg__EpisodeMetrics(
    full_bounded, is_plain, 0);

  bounds_info =
    is_plain ? ROSIDL_TYPESUPPORT_FASTRTPS_PLAIN_TYPE :
    full_bounded ? ROSIDL_TYPESUPPORT_FASTRTPS_BOUNDED_TYPE : ROSIDL_TYPESUPPORT_FASTRTPS_UNBOUNDED_TYPE;
  return ret_val;
}


static message_type_support_callbacks_t __callbacks_EpisodeMetrics = {
  "dexbot_interfaces_mid::msg",
  "EpisodeMetrics",
  _EpisodeMetrics__cdr_serialize,
  _EpisodeMetrics__cdr_deserialize,
  _EpisodeMetrics__get_serialized_size,
  _EpisodeMetrics__max_serialized_size
};

static rosidl_message_type_support_t _EpisodeMetrics__type_support = {
  rosidl_typesupport_fastrtps_c__identifier,
  &__callbacks_EpisodeMetrics,
  get_message_typesupport_handle_function,
};

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, dexbot_interfaces_mid, msg, EpisodeMetrics)() {
  return &_EpisodeMetrics__type_support;
}

#if defined(__cplusplus)
}
#endif
