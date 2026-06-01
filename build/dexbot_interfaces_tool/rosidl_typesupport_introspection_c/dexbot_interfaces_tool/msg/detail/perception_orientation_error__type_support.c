// generated from rosidl_typesupport_introspection_c/resource/idl__type_support.c.em
// with input from dexbot_interfaces_tool:msg/PerceptionOrientationError.idl
// generated code does not contain a copyright notice

#include <stddef.h>
#include "dexbot_interfaces_tool/msg/detail/perception_orientation_error__rosidl_typesupport_introspection_c.h"
#include "dexbot_interfaces_tool/msg/rosidl_typesupport_introspection_c__visibility_control.h"
#include "rosidl_typesupport_introspection_c/field_types.h"
#include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/message_introspection.h"
#include "dexbot_interfaces_tool/msg/detail/perception_orientation_error__functions.h"
#include "dexbot_interfaces_tool/msg/detail/perception_orientation_error__struct.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/header.h"
// Member `header`
#include "std_msgs/msg/detail/header__rosidl_typesupport_introspection_c.h"
// Member `object_id`
#include "rosidl_runtime_c/string_functions.h"

#ifdef __cplusplus
extern "C"
{
#endif

void dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__PerceptionOrientationError_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  dexbot_interfaces_tool__msg__PerceptionOrientationError__init(message_memory);
}

void dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__PerceptionOrientationError_fini_function(void * message_memory)
{
  dexbot_interfaces_tool__msg__PerceptionOrientationError__fini(message_memory);
}

size_t dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__size_function__PerceptionOrientationError__predicted_rotation(
  const void * untyped_member)
{
  (void)untyped_member;
  return 9;
}

const void * dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__get_const_function__PerceptionOrientationError__predicted_rotation(
  const void * untyped_member, size_t index)
{
  const double * member =
    (const double *)(untyped_member);
  return &member[index];
}

void * dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__get_function__PerceptionOrientationError__predicted_rotation(
  void * untyped_member, size_t index)
{
  double * member =
    (double *)(untyped_member);
  return &member[index];
}

void dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__fetch_function__PerceptionOrientationError__predicted_rotation(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const double * item =
    ((const double *)
    dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__get_const_function__PerceptionOrientationError__predicted_rotation(untyped_member, index));
  double * value =
    (double *)(untyped_value);
  *value = *item;
}

void dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__assign_function__PerceptionOrientationError__predicted_rotation(
  void * untyped_member, size_t index, const void * untyped_value)
{
  double * item =
    ((double *)
    dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__get_function__PerceptionOrientationError__predicted_rotation(untyped_member, index));
  const double * value =
    (const double *)(untyped_value);
  *item = *value;
}

size_t dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__size_function__PerceptionOrientationError__ground_truth_rotation(
  const void * untyped_member)
{
  (void)untyped_member;
  return 9;
}

const void * dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__get_const_function__PerceptionOrientationError__ground_truth_rotation(
  const void * untyped_member, size_t index)
{
  const double * member =
    (const double *)(untyped_member);
  return &member[index];
}

void * dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__get_function__PerceptionOrientationError__ground_truth_rotation(
  void * untyped_member, size_t index)
{
  double * member =
    (double *)(untyped_member);
  return &member[index];
}

void dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__fetch_function__PerceptionOrientationError__ground_truth_rotation(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const double * item =
    ((const double *)
    dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__get_const_function__PerceptionOrientationError__ground_truth_rotation(untyped_member, index));
  double * value =
    (double *)(untyped_value);
  *value = *item;
}

void dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__assign_function__PerceptionOrientationError__ground_truth_rotation(
  void * untyped_member, size_t index, const void * untyped_value)
{
  double * item =
    ((double *)
    dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__get_function__PerceptionOrientationError__ground_truth_rotation(untyped_member, index));
  const double * value =
    (const double *)(untyped_value);
  *item = *value;
}

static rosidl_typesupport_introspection_c__MessageMember dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__PerceptionOrientationError_message_member_array[6] = {
  {
    "header",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_tool__msg__PerceptionOrientationError, header),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "predicted_rotation",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    true,  // is array
    9,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_tool__msg__PerceptionOrientationError, predicted_rotation),  // bytes offset in struct
    NULL,  // default value
    dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__size_function__PerceptionOrientationError__predicted_rotation,  // size() function pointer
    dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__get_const_function__PerceptionOrientationError__predicted_rotation,  // get_const(index) function pointer
    dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__get_function__PerceptionOrientationError__predicted_rotation,  // get(index) function pointer
    dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__fetch_function__PerceptionOrientationError__predicted_rotation,  // fetch(index, &value) function pointer
    dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__assign_function__PerceptionOrientationError__predicted_rotation,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "ground_truth_rotation",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    true,  // is array
    9,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_tool__msg__PerceptionOrientationError, ground_truth_rotation),  // bytes offset in struct
    NULL,  // default value
    dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__size_function__PerceptionOrientationError__ground_truth_rotation,  // size() function pointer
    dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__get_const_function__PerceptionOrientationError__ground_truth_rotation,  // get_const(index) function pointer
    dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__get_function__PerceptionOrientationError__ground_truth_rotation,  // get(index) function pointer
    dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__fetch_function__PerceptionOrientationError__ground_truth_rotation,  // fetch(index, &value) function pointer
    dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__assign_function__PerceptionOrientationError__ground_truth_rotation,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "orientation_error_rad",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_tool__msg__PerceptionOrientationError, orientation_error_rad),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "orientation_error_deg",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_tool__msg__PerceptionOrientationError, orientation_error_deg),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "object_id",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_STRING,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_tool__msg__PerceptionOrientationError, object_id),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__PerceptionOrientationError_message_members = {
  "dexbot_interfaces_tool__msg",  // message namespace
  "PerceptionOrientationError",  // message name
  6,  // number of fields
  sizeof(dexbot_interfaces_tool__msg__PerceptionOrientationError),
  dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__PerceptionOrientationError_message_member_array,  // message members
  dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__PerceptionOrientationError_init_function,  // function to initialize message memory (memory has to be allocated)
  dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__PerceptionOrientationError_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__PerceptionOrientationError_message_type_support_handle = {
  0,
  &dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__PerceptionOrientationError_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_dexbot_interfaces_tool
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_tool, msg, PerceptionOrientationError)() {
  dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__PerceptionOrientationError_message_member_array[0].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, std_msgs, msg, Header)();
  if (!dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__PerceptionOrientationError_message_type_support_handle.typesupport_identifier) {
    dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__PerceptionOrientationError_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &dexbot_interfaces_tool__msg__PerceptionOrientationError__rosidl_typesupport_introspection_c__PerceptionOrientationError_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif
