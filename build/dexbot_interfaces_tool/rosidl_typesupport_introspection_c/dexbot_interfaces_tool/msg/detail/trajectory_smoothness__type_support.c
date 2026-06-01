// generated from rosidl_typesupport_introspection_c/resource/idl__type_support.c.em
// with input from dexbot_interfaces_tool:msg/TrajectorySmoothness.idl
// generated code does not contain a copyright notice

#include <stddef.h>
#include "dexbot_interfaces_tool/msg/detail/trajectory_smoothness__rosidl_typesupport_introspection_c.h"
#include "dexbot_interfaces_tool/msg/rosidl_typesupport_introspection_c__visibility_control.h"
#include "rosidl_typesupport_introspection_c/field_types.h"
#include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/message_introspection.h"
#include "dexbot_interfaces_tool/msg/detail/trajectory_smoothness__functions.h"
#include "dexbot_interfaces_tool/msg/detail/trajectory_smoothness__struct.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/header.h"
// Member `header`
#include "std_msgs/msg/detail/header__rosidl_typesupport_introspection_c.h"
// Member `trajectory_id`
#include "rosidl_runtime_c/string_functions.h"

#ifdef __cplusplus
extern "C"
{
#endif

void dexbot_interfaces_tool__msg__TrajectorySmoothness__rosidl_typesupport_introspection_c__TrajectorySmoothness_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  dexbot_interfaces_tool__msg__TrajectorySmoothness__init(message_memory);
}

void dexbot_interfaces_tool__msg__TrajectorySmoothness__rosidl_typesupport_introspection_c__TrajectorySmoothness_fini_function(void * message_memory)
{
  dexbot_interfaces_tool__msg__TrajectorySmoothness__fini(message_memory);
}

static rosidl_typesupport_introspection_c__MessageMember dexbot_interfaces_tool__msg__TrajectorySmoothness__rosidl_typesupport_introspection_c__TrajectorySmoothness_message_member_array[7] = {
  {
    "header",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_tool__msg__TrajectorySmoothness, header),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "jerk_rms",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_tool__msg__TrajectorySmoothness, jerk_rms),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "num_samples",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_INT32,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_tool__msg__TrajectorySmoothness, num_samples),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "sampling_interval_s",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_tool__msg__TrajectorySmoothness, sampling_interval_s),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "trajectory_id",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_STRING,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_tool__msg__TrajectorySmoothness, trajectory_id),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "max_jerk",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_tool__msg__TrajectorySmoothness, max_jerk),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "mean_jerk",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_tool__msg__TrajectorySmoothness, mean_jerk),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers dexbot_interfaces_tool__msg__TrajectorySmoothness__rosidl_typesupport_introspection_c__TrajectorySmoothness_message_members = {
  "dexbot_interfaces_tool__msg",  // message namespace
  "TrajectorySmoothness",  // message name
  7,  // number of fields
  sizeof(dexbot_interfaces_tool__msg__TrajectorySmoothness),
  dexbot_interfaces_tool__msg__TrajectorySmoothness__rosidl_typesupport_introspection_c__TrajectorySmoothness_message_member_array,  // message members
  dexbot_interfaces_tool__msg__TrajectorySmoothness__rosidl_typesupport_introspection_c__TrajectorySmoothness_init_function,  // function to initialize message memory (memory has to be allocated)
  dexbot_interfaces_tool__msg__TrajectorySmoothness__rosidl_typesupport_introspection_c__TrajectorySmoothness_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t dexbot_interfaces_tool__msg__TrajectorySmoothness__rosidl_typesupport_introspection_c__TrajectorySmoothness_message_type_support_handle = {
  0,
  &dexbot_interfaces_tool__msg__TrajectorySmoothness__rosidl_typesupport_introspection_c__TrajectorySmoothness_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_dexbot_interfaces_tool
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_tool, msg, TrajectorySmoothness)() {
  dexbot_interfaces_tool__msg__TrajectorySmoothness__rosidl_typesupport_introspection_c__TrajectorySmoothness_message_member_array[0].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, std_msgs, msg, Header)();
  if (!dexbot_interfaces_tool__msg__TrajectorySmoothness__rosidl_typesupport_introspection_c__TrajectorySmoothness_message_type_support_handle.typesupport_identifier) {
    dexbot_interfaces_tool__msg__TrajectorySmoothness__rosidl_typesupport_introspection_c__TrajectorySmoothness_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &dexbot_interfaces_tool__msg__TrajectorySmoothness__rosidl_typesupport_introspection_c__TrajectorySmoothness_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif
