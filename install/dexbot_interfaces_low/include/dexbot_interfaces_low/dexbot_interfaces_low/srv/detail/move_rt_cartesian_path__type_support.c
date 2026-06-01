// generated from rosidl_typesupport_introspection_c/resource/idl__type_support.c.em
// with input from dexbot_interfaces_low:srv/MoveRtCartesianPath.idl
// generated code does not contain a copyright notice

#include <stddef.h>
#include "dexbot_interfaces_low/srv/detail/move_rt_cartesian_path__rosidl_typesupport_introspection_c.h"
#include "dexbot_interfaces_low/msg/rosidl_typesupport_introspection_c__visibility_control.h"
#include "rosidl_typesupport_introspection_c/field_types.h"
#include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/message_introspection.h"
#include "dexbot_interfaces_low/srv/detail/move_rt_cartesian_path__functions.h"
#include "dexbot_interfaces_low/srv/detail/move_rt_cartesian_path__struct.h"


// Include directives for member types
// Member `waypoints`
#include "geometry_msgs/msg/pose.h"
// Member `waypoints`
#include "geometry_msgs/msg/detail/pose__rosidl_typesupport_introspection_c.h"
// Member `stiffness`
#include "rosidl_runtime_c/primitives_sequence_functions.h"

#ifdef __cplusplus
extern "C"
{
#endif

void dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__MoveRtCartesianPath_Request_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__init(message_memory);
}

void dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__MoveRtCartesianPath_Request_fini_function(void * message_memory)
{
  dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__fini(message_memory);
}

size_t dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__size_function__MoveRtCartesianPath_Request__waypoints(
  const void * untyped_member)
{
  const geometry_msgs__msg__Pose__Sequence * member =
    (const geometry_msgs__msg__Pose__Sequence *)(untyped_member);
  return member->size;
}

const void * dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__get_const_function__MoveRtCartesianPath_Request__waypoints(
  const void * untyped_member, size_t index)
{
  const geometry_msgs__msg__Pose__Sequence * member =
    (const geometry_msgs__msg__Pose__Sequence *)(untyped_member);
  return &member->data[index];
}

void * dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__get_function__MoveRtCartesianPath_Request__waypoints(
  void * untyped_member, size_t index)
{
  geometry_msgs__msg__Pose__Sequence * member =
    (geometry_msgs__msg__Pose__Sequence *)(untyped_member);
  return &member->data[index];
}

void dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__fetch_function__MoveRtCartesianPath_Request__waypoints(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const geometry_msgs__msg__Pose * item =
    ((const geometry_msgs__msg__Pose *)
    dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__get_const_function__MoveRtCartesianPath_Request__waypoints(untyped_member, index));
  geometry_msgs__msg__Pose * value =
    (geometry_msgs__msg__Pose *)(untyped_value);
  *value = *item;
}

void dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__assign_function__MoveRtCartesianPath_Request__waypoints(
  void * untyped_member, size_t index, const void * untyped_value)
{
  geometry_msgs__msg__Pose * item =
    ((geometry_msgs__msg__Pose *)
    dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__get_function__MoveRtCartesianPath_Request__waypoints(untyped_member, index));
  const geometry_msgs__msg__Pose * value =
    (const geometry_msgs__msg__Pose *)(untyped_value);
  *item = *value;
}

bool dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__resize_function__MoveRtCartesianPath_Request__waypoints(
  void * untyped_member, size_t size)
{
  geometry_msgs__msg__Pose__Sequence * member =
    (geometry_msgs__msg__Pose__Sequence *)(untyped_member);
  geometry_msgs__msg__Pose__Sequence__fini(member);
  return geometry_msgs__msg__Pose__Sequence__init(member, size);
}

size_t dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__size_function__MoveRtCartesianPath_Request__stiffness(
  const void * untyped_member)
{
  const rosidl_runtime_c__double__Sequence * member =
    (const rosidl_runtime_c__double__Sequence *)(untyped_member);
  return member->size;
}

const void * dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__get_const_function__MoveRtCartesianPath_Request__stiffness(
  const void * untyped_member, size_t index)
{
  const rosidl_runtime_c__double__Sequence * member =
    (const rosidl_runtime_c__double__Sequence *)(untyped_member);
  return &member->data[index];
}

void * dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__get_function__MoveRtCartesianPath_Request__stiffness(
  void * untyped_member, size_t index)
{
  rosidl_runtime_c__double__Sequence * member =
    (rosidl_runtime_c__double__Sequence *)(untyped_member);
  return &member->data[index];
}

void dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__fetch_function__MoveRtCartesianPath_Request__stiffness(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const double * item =
    ((const double *)
    dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__get_const_function__MoveRtCartesianPath_Request__stiffness(untyped_member, index));
  double * value =
    (double *)(untyped_value);
  *value = *item;
}

void dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__assign_function__MoveRtCartesianPath_Request__stiffness(
  void * untyped_member, size_t index, const void * untyped_value)
{
  double * item =
    ((double *)
    dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__get_function__MoveRtCartesianPath_Request__stiffness(untyped_member, index));
  const double * value =
    (const double *)(untyped_value);
  *item = *value;
}

bool dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__resize_function__MoveRtCartesianPath_Request__stiffness(
  void * untyped_member, size_t size)
{
  rosidl_runtime_c__double__Sequence * member =
    (rosidl_runtime_c__double__Sequence *)(untyped_member);
  rosidl_runtime_c__double__Sequence__fini(member);
  return rosidl_runtime_c__double__Sequence__init(member, size);
}

static rosidl_typesupport_introspection_c__MessageMember dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__MoveRtCartesianPath_Request_message_member_array[8] = {
  {
    "waypoints",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    true,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__MoveRtCartesianPath_Request, waypoints),  // bytes offset in struct
    NULL,  // default value
    dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__size_function__MoveRtCartesianPath_Request__waypoints,  // size() function pointer
    dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__get_const_function__MoveRtCartesianPath_Request__waypoints,  // get_const(index) function pointer
    dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__get_function__MoveRtCartesianPath_Request__waypoints,  // get(index) function pointer
    dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__fetch_function__MoveRtCartesianPath_Request__waypoints,  // fetch(index, &value) function pointer
    dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__assign_function__MoveRtCartesianPath_Request__waypoints,  // assign(index, value) function pointer
    dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__resize_function__MoveRtCartesianPath_Request__waypoints  // resize(index) function pointer
  },
  {
    "duration_s",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__MoveRtCartesianPath_Request, duration_s),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "speed_scale",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__MoveRtCartesianPath_Request, speed_scale),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "max_linear_velocity",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__MoveRtCartesianPath_Request, max_linear_velocity),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "max_acceleration",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__MoveRtCartesianPath_Request, max_acceleration),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "max_angular_velocity",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__MoveRtCartesianPath_Request, max_angular_velocity),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "use_impedance",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_BOOLEAN,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__MoveRtCartesianPath_Request, use_impedance),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "stiffness",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    true,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__MoveRtCartesianPath_Request, stiffness),  // bytes offset in struct
    NULL,  // default value
    dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__size_function__MoveRtCartesianPath_Request__stiffness,  // size() function pointer
    dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__get_const_function__MoveRtCartesianPath_Request__stiffness,  // get_const(index) function pointer
    dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__get_function__MoveRtCartesianPath_Request__stiffness,  // get(index) function pointer
    dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__fetch_function__MoveRtCartesianPath_Request__stiffness,  // fetch(index, &value) function pointer
    dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__assign_function__MoveRtCartesianPath_Request__stiffness,  // assign(index, value) function pointer
    dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__resize_function__MoveRtCartesianPath_Request__stiffness  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__MoveRtCartesianPath_Request_message_members = {
  "dexbot_interfaces_low__srv",  // message namespace
  "MoveRtCartesianPath_Request",  // message name
  8,  // number of fields
  sizeof(dexbot_interfaces_low__srv__MoveRtCartesianPath_Request),
  dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__MoveRtCartesianPath_Request_message_member_array,  // message members
  dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__MoveRtCartesianPath_Request_init_function,  // function to initialize message memory (memory has to be allocated)
  dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__MoveRtCartesianPath_Request_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__MoveRtCartesianPath_Request_message_type_support_handle = {
  0,
  &dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__MoveRtCartesianPath_Request_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_dexbot_interfaces_low
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_low, srv, MoveRtCartesianPath_Request)() {
  dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__MoveRtCartesianPath_Request_message_member_array[0].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, geometry_msgs, msg, Pose)();
  if (!dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__MoveRtCartesianPath_Request_message_type_support_handle.typesupport_identifier) {
    dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__MoveRtCartesianPath_Request_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__rosidl_typesupport_introspection_c__MoveRtCartesianPath_Request_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif

// already included above
// #include <stddef.h>
// already included above
// #include "dexbot_interfaces_low/srv/detail/move_rt_cartesian_path__rosidl_typesupport_introspection_c.h"
// already included above
// #include "dexbot_interfaces_low/msg/rosidl_typesupport_introspection_c__visibility_control.h"
// already included above
// #include "rosidl_typesupport_introspection_c/field_types.h"
// already included above
// #include "rosidl_typesupport_introspection_c/identifier.h"
// already included above
// #include "rosidl_typesupport_introspection_c/message_introspection.h"
// already included above
// #include "dexbot_interfaces_low/srv/detail/move_rt_cartesian_path__functions.h"
// already included above
// #include "dexbot_interfaces_low/srv/detail/move_rt_cartesian_path__struct.h"


// Include directives for member types
// Member `message`
#include "rosidl_runtime_c/string_functions.h"

#ifdef __cplusplus
extern "C"
{
#endif

void dexbot_interfaces_low__srv__MoveRtCartesianPath_Response__rosidl_typesupport_introspection_c__MoveRtCartesianPath_Response_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  dexbot_interfaces_low__srv__MoveRtCartesianPath_Response__init(message_memory);
}

void dexbot_interfaces_low__srv__MoveRtCartesianPath_Response__rosidl_typesupport_introspection_c__MoveRtCartesianPath_Response_fini_function(void * message_memory)
{
  dexbot_interfaces_low__srv__MoveRtCartesianPath_Response__fini(message_memory);
}

static rosidl_typesupport_introspection_c__MessageMember dexbot_interfaces_low__srv__MoveRtCartesianPath_Response__rosidl_typesupport_introspection_c__MoveRtCartesianPath_Response_message_member_array[4] = {
  {
    "success",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_BOOLEAN,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__MoveRtCartesianPath_Response, success),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "message",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_STRING,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__MoveRtCartesianPath_Response, message),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "executed_steps",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_INT32,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__MoveRtCartesianPath_Response, executed_steps),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "elapsed_s",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__MoveRtCartesianPath_Response, elapsed_s),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers dexbot_interfaces_low__srv__MoveRtCartesianPath_Response__rosidl_typesupport_introspection_c__MoveRtCartesianPath_Response_message_members = {
  "dexbot_interfaces_low__srv",  // message namespace
  "MoveRtCartesianPath_Response",  // message name
  4,  // number of fields
  sizeof(dexbot_interfaces_low__srv__MoveRtCartesianPath_Response),
  dexbot_interfaces_low__srv__MoveRtCartesianPath_Response__rosidl_typesupport_introspection_c__MoveRtCartesianPath_Response_message_member_array,  // message members
  dexbot_interfaces_low__srv__MoveRtCartesianPath_Response__rosidl_typesupport_introspection_c__MoveRtCartesianPath_Response_init_function,  // function to initialize message memory (memory has to be allocated)
  dexbot_interfaces_low__srv__MoveRtCartesianPath_Response__rosidl_typesupport_introspection_c__MoveRtCartesianPath_Response_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t dexbot_interfaces_low__srv__MoveRtCartesianPath_Response__rosidl_typesupport_introspection_c__MoveRtCartesianPath_Response_message_type_support_handle = {
  0,
  &dexbot_interfaces_low__srv__MoveRtCartesianPath_Response__rosidl_typesupport_introspection_c__MoveRtCartesianPath_Response_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_dexbot_interfaces_low
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_low, srv, MoveRtCartesianPath_Response)() {
  if (!dexbot_interfaces_low__srv__MoveRtCartesianPath_Response__rosidl_typesupport_introspection_c__MoveRtCartesianPath_Response_message_type_support_handle.typesupport_identifier) {
    dexbot_interfaces_low__srv__MoveRtCartesianPath_Response__rosidl_typesupport_introspection_c__MoveRtCartesianPath_Response_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &dexbot_interfaces_low__srv__MoveRtCartesianPath_Response__rosidl_typesupport_introspection_c__MoveRtCartesianPath_Response_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif

#include "rosidl_runtime_c/service_type_support_struct.h"
// already included above
// #include "dexbot_interfaces_low/msg/rosidl_typesupport_introspection_c__visibility_control.h"
// already included above
// #include "dexbot_interfaces_low/srv/detail/move_rt_cartesian_path__rosidl_typesupport_introspection_c.h"
// already included above
// #include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/service_introspection.h"

// this is intentionally not const to allow initialization later to prevent an initialization race
static rosidl_typesupport_introspection_c__ServiceMembers dexbot_interfaces_low__srv__detail__move_rt_cartesian_path__rosidl_typesupport_introspection_c__MoveRtCartesianPath_service_members = {
  "dexbot_interfaces_low__srv",  // service namespace
  "MoveRtCartesianPath",  // service name
  // these two fields are initialized below on the first access
  NULL,  // request message
  // dexbot_interfaces_low__srv__detail__move_rt_cartesian_path__rosidl_typesupport_introspection_c__MoveRtCartesianPath_Request_message_type_support_handle,
  NULL  // response message
  // dexbot_interfaces_low__srv__detail__move_rt_cartesian_path__rosidl_typesupport_introspection_c__MoveRtCartesianPath_Response_message_type_support_handle
};

static rosidl_service_type_support_t dexbot_interfaces_low__srv__detail__move_rt_cartesian_path__rosidl_typesupport_introspection_c__MoveRtCartesianPath_service_type_support_handle = {
  0,
  &dexbot_interfaces_low__srv__detail__move_rt_cartesian_path__rosidl_typesupport_introspection_c__MoveRtCartesianPath_service_members,
  get_service_typesupport_handle_function,
};

// Forward declaration of request/response type support functions
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_low, srv, MoveRtCartesianPath_Request)();

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_low, srv, MoveRtCartesianPath_Response)();

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_dexbot_interfaces_low
const rosidl_service_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_low, srv, MoveRtCartesianPath)() {
  if (!dexbot_interfaces_low__srv__detail__move_rt_cartesian_path__rosidl_typesupport_introspection_c__MoveRtCartesianPath_service_type_support_handle.typesupport_identifier) {
    dexbot_interfaces_low__srv__detail__move_rt_cartesian_path__rosidl_typesupport_introspection_c__MoveRtCartesianPath_service_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  rosidl_typesupport_introspection_c__ServiceMembers * service_members =
    (rosidl_typesupport_introspection_c__ServiceMembers *)dexbot_interfaces_low__srv__detail__move_rt_cartesian_path__rosidl_typesupport_introspection_c__MoveRtCartesianPath_service_type_support_handle.data;

  if (!service_members->request_members_) {
    service_members->request_members_ =
      (const rosidl_typesupport_introspection_c__MessageMembers *)
      ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_low, srv, MoveRtCartesianPath_Request)()->data;
  }
  if (!service_members->response_members_) {
    service_members->response_members_ =
      (const rosidl_typesupport_introspection_c__MessageMembers *)
      ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_low, srv, MoveRtCartesianPath_Response)()->data;
  }

  return &dexbot_interfaces_low__srv__detail__move_rt_cartesian_path__rosidl_typesupport_introspection_c__MoveRtCartesianPath_service_type_support_handle;
}
