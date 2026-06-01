// generated from rosidl_typesupport_introspection_c/resource/idl__type_support.c.em
// with input from dexbot_interfaces_low:msg/TrajectoryCommand.idl
// generated code does not contain a copyright notice

#include <stddef.h>
#include "dexbot_interfaces_low/msg/detail/trajectory_command__rosidl_typesupport_introspection_c.h"
#include "dexbot_interfaces_low/msg/rosidl_typesupport_introspection_c__visibility_control.h"
#include "rosidl_typesupport_introspection_c/field_types.h"
#include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/message_introspection.h"
#include "dexbot_interfaces_low/msg/detail/trajectory_command__functions.h"
#include "dexbot_interfaces_low/msg/detail/trajectory_command__struct.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/header.h"
// Member `header`
#include "std_msgs/msg/detail/header__rosidl_typesupport_introspection_c.h"
// Member `timestamps`
// Member `positions`
// Member `velocities`
// Member `accelerations`
#include "rosidl_runtime_c/primitives_sequence_functions.h"
// Member `trajectory_id`
#include "rosidl_runtime_c/string_functions.h"

#ifdef __cplusplus
extern "C"
{
#endif

void dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__TrajectoryCommand_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  dexbot_interfaces_low__msg__TrajectoryCommand__init(message_memory);
}

void dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__TrajectoryCommand_fini_function(void * message_memory)
{
  dexbot_interfaces_low__msg__TrajectoryCommand__fini(message_memory);
}

size_t dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__size_function__TrajectoryCommand__timestamps(
  const void * untyped_member)
{
  const rosidl_runtime_c__double__Sequence * member =
    (const rosidl_runtime_c__double__Sequence *)(untyped_member);
  return member->size;
}

const void * dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__get_const_function__TrajectoryCommand__timestamps(
  const void * untyped_member, size_t index)
{
  const rosidl_runtime_c__double__Sequence * member =
    (const rosidl_runtime_c__double__Sequence *)(untyped_member);
  return &member->data[index];
}

void * dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__get_function__TrajectoryCommand__timestamps(
  void * untyped_member, size_t index)
{
  rosidl_runtime_c__double__Sequence * member =
    (rosidl_runtime_c__double__Sequence *)(untyped_member);
  return &member->data[index];
}

void dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__fetch_function__TrajectoryCommand__timestamps(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const double * item =
    ((const double *)
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__get_const_function__TrajectoryCommand__timestamps(untyped_member, index));
  double * value =
    (double *)(untyped_value);
  *value = *item;
}

void dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__assign_function__TrajectoryCommand__timestamps(
  void * untyped_member, size_t index, const void * untyped_value)
{
  double * item =
    ((double *)
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__get_function__TrajectoryCommand__timestamps(untyped_member, index));
  const double * value =
    (const double *)(untyped_value);
  *item = *value;
}

bool dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__resize_function__TrajectoryCommand__timestamps(
  void * untyped_member, size_t size)
{
  rosidl_runtime_c__double__Sequence * member =
    (rosidl_runtime_c__double__Sequence *)(untyped_member);
  rosidl_runtime_c__double__Sequence__fini(member);
  return rosidl_runtime_c__double__Sequence__init(member, size);
}

size_t dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__size_function__TrajectoryCommand__positions(
  const void * untyped_member)
{
  const rosidl_runtime_c__double__Sequence * member =
    (const rosidl_runtime_c__double__Sequence *)(untyped_member);
  return member->size;
}

const void * dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__get_const_function__TrajectoryCommand__positions(
  const void * untyped_member, size_t index)
{
  const rosidl_runtime_c__double__Sequence * member =
    (const rosidl_runtime_c__double__Sequence *)(untyped_member);
  return &member->data[index];
}

void * dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__get_function__TrajectoryCommand__positions(
  void * untyped_member, size_t index)
{
  rosidl_runtime_c__double__Sequence * member =
    (rosidl_runtime_c__double__Sequence *)(untyped_member);
  return &member->data[index];
}

void dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__fetch_function__TrajectoryCommand__positions(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const double * item =
    ((const double *)
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__get_const_function__TrajectoryCommand__positions(untyped_member, index));
  double * value =
    (double *)(untyped_value);
  *value = *item;
}

void dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__assign_function__TrajectoryCommand__positions(
  void * untyped_member, size_t index, const void * untyped_value)
{
  double * item =
    ((double *)
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__get_function__TrajectoryCommand__positions(untyped_member, index));
  const double * value =
    (const double *)(untyped_value);
  *item = *value;
}

bool dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__resize_function__TrajectoryCommand__positions(
  void * untyped_member, size_t size)
{
  rosidl_runtime_c__double__Sequence * member =
    (rosidl_runtime_c__double__Sequence *)(untyped_member);
  rosidl_runtime_c__double__Sequence__fini(member);
  return rosidl_runtime_c__double__Sequence__init(member, size);
}

size_t dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__size_function__TrajectoryCommand__velocities(
  const void * untyped_member)
{
  const rosidl_runtime_c__double__Sequence * member =
    (const rosidl_runtime_c__double__Sequence *)(untyped_member);
  return member->size;
}

const void * dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__get_const_function__TrajectoryCommand__velocities(
  const void * untyped_member, size_t index)
{
  const rosidl_runtime_c__double__Sequence * member =
    (const rosidl_runtime_c__double__Sequence *)(untyped_member);
  return &member->data[index];
}

void * dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__get_function__TrajectoryCommand__velocities(
  void * untyped_member, size_t index)
{
  rosidl_runtime_c__double__Sequence * member =
    (rosidl_runtime_c__double__Sequence *)(untyped_member);
  return &member->data[index];
}

void dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__fetch_function__TrajectoryCommand__velocities(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const double * item =
    ((const double *)
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__get_const_function__TrajectoryCommand__velocities(untyped_member, index));
  double * value =
    (double *)(untyped_value);
  *value = *item;
}

void dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__assign_function__TrajectoryCommand__velocities(
  void * untyped_member, size_t index, const void * untyped_value)
{
  double * item =
    ((double *)
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__get_function__TrajectoryCommand__velocities(untyped_member, index));
  const double * value =
    (const double *)(untyped_value);
  *item = *value;
}

bool dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__resize_function__TrajectoryCommand__velocities(
  void * untyped_member, size_t size)
{
  rosidl_runtime_c__double__Sequence * member =
    (rosidl_runtime_c__double__Sequence *)(untyped_member);
  rosidl_runtime_c__double__Sequence__fini(member);
  return rosidl_runtime_c__double__Sequence__init(member, size);
}

size_t dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__size_function__TrajectoryCommand__accelerations(
  const void * untyped_member)
{
  const rosidl_runtime_c__double__Sequence * member =
    (const rosidl_runtime_c__double__Sequence *)(untyped_member);
  return member->size;
}

const void * dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__get_const_function__TrajectoryCommand__accelerations(
  const void * untyped_member, size_t index)
{
  const rosidl_runtime_c__double__Sequence * member =
    (const rosidl_runtime_c__double__Sequence *)(untyped_member);
  return &member->data[index];
}

void * dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__get_function__TrajectoryCommand__accelerations(
  void * untyped_member, size_t index)
{
  rosidl_runtime_c__double__Sequence * member =
    (rosidl_runtime_c__double__Sequence *)(untyped_member);
  return &member->data[index];
}

void dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__fetch_function__TrajectoryCommand__accelerations(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const double * item =
    ((const double *)
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__get_const_function__TrajectoryCommand__accelerations(untyped_member, index));
  double * value =
    (double *)(untyped_value);
  *value = *item;
}

void dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__assign_function__TrajectoryCommand__accelerations(
  void * untyped_member, size_t index, const void * untyped_value)
{
  double * item =
    ((double *)
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__get_function__TrajectoryCommand__accelerations(untyped_member, index));
  const double * value =
    (const double *)(untyped_value);
  *item = *value;
}

bool dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__resize_function__TrajectoryCommand__accelerations(
  void * untyped_member, size_t size)
{
  rosidl_runtime_c__double__Sequence * member =
    (rosidl_runtime_c__double__Sequence *)(untyped_member);
  rosidl_runtime_c__double__Sequence__fini(member);
  return rosidl_runtime_c__double__Sequence__init(member, size);
}

static rosidl_typesupport_introspection_c__MessageMember dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__TrajectoryCommand_message_member_array[11] = {
  {
    "header",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__msg__TrajectoryCommand, header),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "timestamps",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    true,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__msg__TrajectoryCommand, timestamps),  // bytes offset in struct
    NULL,  // default value
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__size_function__TrajectoryCommand__timestamps,  // size() function pointer
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__get_const_function__TrajectoryCommand__timestamps,  // get_const(index) function pointer
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__get_function__TrajectoryCommand__timestamps,  // get(index) function pointer
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__fetch_function__TrajectoryCommand__timestamps,  // fetch(index, &value) function pointer
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__assign_function__TrajectoryCommand__timestamps,  // assign(index, value) function pointer
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__resize_function__TrajectoryCommand__timestamps  // resize(index) function pointer
  },
  {
    "positions",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    true,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__msg__TrajectoryCommand, positions),  // bytes offset in struct
    NULL,  // default value
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__size_function__TrajectoryCommand__positions,  // size() function pointer
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__get_const_function__TrajectoryCommand__positions,  // get_const(index) function pointer
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__get_function__TrajectoryCommand__positions,  // get(index) function pointer
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__fetch_function__TrajectoryCommand__positions,  // fetch(index, &value) function pointer
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__assign_function__TrajectoryCommand__positions,  // assign(index, value) function pointer
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__resize_function__TrajectoryCommand__positions  // resize(index) function pointer
  },
  {
    "velocities",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    true,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__msg__TrajectoryCommand, velocities),  // bytes offset in struct
    NULL,  // default value
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__size_function__TrajectoryCommand__velocities,  // size() function pointer
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__get_const_function__TrajectoryCommand__velocities,  // get_const(index) function pointer
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__get_function__TrajectoryCommand__velocities,  // get(index) function pointer
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__fetch_function__TrajectoryCommand__velocities,  // fetch(index, &value) function pointer
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__assign_function__TrajectoryCommand__velocities,  // assign(index, value) function pointer
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__resize_function__TrajectoryCommand__velocities  // resize(index) function pointer
  },
  {
    "accelerations",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    true,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__msg__TrajectoryCommand, accelerations),  // bytes offset in struct
    NULL,  // default value
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__size_function__TrajectoryCommand__accelerations,  // size() function pointer
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__get_const_function__TrajectoryCommand__accelerations,  // get_const(index) function pointer
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__get_function__TrajectoryCommand__accelerations,  // get(index) function pointer
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__fetch_function__TrajectoryCommand__accelerations,  // fetch(index, &value) function pointer
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__assign_function__TrajectoryCommand__accelerations,  // assign(index, value) function pointer
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__resize_function__TrajectoryCommand__accelerations  // resize(index) function pointer
  },
  {
    "speed_scaling",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__msg__TrajectoryCommand, speed_scaling),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "force_control_enabled",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_BOOLEAN,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__msg__TrajectoryCommand, force_control_enabled),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "force_threshold",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__msg__TrajectoryCommand, force_threshold),  // bytes offset in struct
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
    offsetof(dexbot_interfaces_low__msg__TrajectoryCommand, trajectory_id),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "num_joints",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_UINT32,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__msg__TrajectoryCommand, num_joints),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "num_points",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_UINT32,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__msg__TrajectoryCommand, num_points),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__TrajectoryCommand_message_members = {
  "dexbot_interfaces_low__msg",  // message namespace
  "TrajectoryCommand",  // message name
  11,  // number of fields
  sizeof(dexbot_interfaces_low__msg__TrajectoryCommand),
  dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__TrajectoryCommand_message_member_array,  // message members
  dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__TrajectoryCommand_init_function,  // function to initialize message memory (memory has to be allocated)
  dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__TrajectoryCommand_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__TrajectoryCommand_message_type_support_handle = {
  0,
  &dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__TrajectoryCommand_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_dexbot_interfaces_low
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_low, msg, TrajectoryCommand)() {
  dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__TrajectoryCommand_message_member_array[0].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, std_msgs, msg, Header)();
  if (!dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__TrajectoryCommand_message_type_support_handle.typesupport_identifier) {
    dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__TrajectoryCommand_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &dexbot_interfaces_low__msg__TrajectoryCommand__rosidl_typesupport_introspection_c__TrajectoryCommand_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif
