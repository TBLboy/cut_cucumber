// generated from rosidl_typesupport_introspection_c/resource/idl__type_support.c.em
// with input from dexbot_interfaces_low:srv/OptimizeJointComfort.idl
// generated code does not contain a copyright notice

#include <stddef.h>
#include "dexbot_interfaces_low/srv/detail/optimize_joint_comfort__rosidl_typesupport_introspection_c.h"
#include "dexbot_interfaces_low/msg/rosidl_typesupport_introspection_c__visibility_control.h"
#include "rosidl_typesupport_introspection_c/field_types.h"
#include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/message_introspection.h"
#include "dexbot_interfaces_low/srv/detail/optimize_joint_comfort__functions.h"
#include "dexbot_interfaces_low/srv/detail/optimize_joint_comfort__struct.h"


// Include directives for member types
// Member `margins_deg`
#include "rosidl_runtime_c/primitives_sequence_functions.h"

#ifdef __cplusplus
extern "C"
{
#endif

void dexbot_interfaces_low__srv__OptimizeJointComfort_Request__rosidl_typesupport_introspection_c__OptimizeJointComfort_Request_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  dexbot_interfaces_low__srv__OptimizeJointComfort_Request__init(message_memory);
}

void dexbot_interfaces_low__srv__OptimizeJointComfort_Request__rosidl_typesupport_introspection_c__OptimizeJointComfort_Request_fini_function(void * message_memory)
{
  dexbot_interfaces_low__srv__OptimizeJointComfort_Request__fini(message_memory);
}

size_t dexbot_interfaces_low__srv__OptimizeJointComfort_Request__rosidl_typesupport_introspection_c__size_function__OptimizeJointComfort_Request__margins_deg(
  const void * untyped_member)
{
  const rosidl_runtime_c__float__Sequence * member =
    (const rosidl_runtime_c__float__Sequence *)(untyped_member);
  return member->size;
}

const void * dexbot_interfaces_low__srv__OptimizeJointComfort_Request__rosidl_typesupport_introspection_c__get_const_function__OptimizeJointComfort_Request__margins_deg(
  const void * untyped_member, size_t index)
{
  const rosidl_runtime_c__float__Sequence * member =
    (const rosidl_runtime_c__float__Sequence *)(untyped_member);
  return &member->data[index];
}

void * dexbot_interfaces_low__srv__OptimizeJointComfort_Request__rosidl_typesupport_introspection_c__get_function__OptimizeJointComfort_Request__margins_deg(
  void * untyped_member, size_t index)
{
  rosidl_runtime_c__float__Sequence * member =
    (rosidl_runtime_c__float__Sequence *)(untyped_member);
  return &member->data[index];
}

void dexbot_interfaces_low__srv__OptimizeJointComfort_Request__rosidl_typesupport_introspection_c__fetch_function__OptimizeJointComfort_Request__margins_deg(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const float * item =
    ((const float *)
    dexbot_interfaces_low__srv__OptimizeJointComfort_Request__rosidl_typesupport_introspection_c__get_const_function__OptimizeJointComfort_Request__margins_deg(untyped_member, index));
  float * value =
    (float *)(untyped_value);
  *value = *item;
}

void dexbot_interfaces_low__srv__OptimizeJointComfort_Request__rosidl_typesupport_introspection_c__assign_function__OptimizeJointComfort_Request__margins_deg(
  void * untyped_member, size_t index, const void * untyped_value)
{
  float * item =
    ((float *)
    dexbot_interfaces_low__srv__OptimizeJointComfort_Request__rosidl_typesupport_introspection_c__get_function__OptimizeJointComfort_Request__margins_deg(untyped_member, index));
  const float * value =
    (const float *)(untyped_value);
  *item = *value;
}

bool dexbot_interfaces_low__srv__OptimizeJointComfort_Request__rosidl_typesupport_introspection_c__resize_function__OptimizeJointComfort_Request__margins_deg(
  void * untyped_member, size_t size)
{
  rosidl_runtime_c__float__Sequence * member =
    (rosidl_runtime_c__float__Sequence *)(untyped_member);
  rosidl_runtime_c__float__Sequence__fini(member);
  return rosidl_runtime_c__float__Sequence__init(member, size);
}

static rosidl_typesupport_introspection_c__MessageMember dexbot_interfaces_low__srv__OptimizeJointComfort_Request__rosidl_typesupport_introspection_c__OptimizeJointComfort_Request_message_member_array[11] = {
  {
    "margins_deg",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    true,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__OptimizeJointComfort_Request, margins_deg),  // bytes offset in struct
    NULL,  // default value
    dexbot_interfaces_low__srv__OptimizeJointComfort_Request__rosidl_typesupport_introspection_c__size_function__OptimizeJointComfort_Request__margins_deg,  // size() function pointer
    dexbot_interfaces_low__srv__OptimizeJointComfort_Request__rosidl_typesupport_introspection_c__get_const_function__OptimizeJointComfort_Request__margins_deg,  // get_const(index) function pointer
    dexbot_interfaces_low__srv__OptimizeJointComfort_Request__rosidl_typesupport_introspection_c__get_function__OptimizeJointComfort_Request__margins_deg,  // get(index) function pointer
    dexbot_interfaces_low__srv__OptimizeJointComfort_Request__rosidl_typesupport_introspection_c__fetch_function__OptimizeJointComfort_Request__margins_deg,  // fetch(index, &value) function pointer
    dexbot_interfaces_low__srv__OptimizeJointComfort_Request__rosidl_typesupport_introspection_c__assign_function__OptimizeJointComfort_Request__margins_deg,  // assign(index, value) function pointer
    dexbot_interfaces_low__srv__OptimizeJointComfort_Request__rosidl_typesupport_introspection_c__resize_function__OptimizeJointComfort_Request__margins_deg  // resize(index) function pointer
  },
  {
    "max_iterations",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_INT32,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__OptimizeJointComfort_Request, max_iterations),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "learning_rate",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__OptimizeJointComfort_Request, learning_rate),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "weight_limit",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__OptimizeJointComfort_Request, weight_limit),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "weight_mid",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__OptimizeJointComfort_Request, weight_mid),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "weight_smooth",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__OptimizeJointComfort_Request, weight_smooth),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "pose_tolerance_m",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__OptimizeJointComfort_Request, pose_tolerance_m),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "pose_tolerance_rad",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__OptimizeJointComfort_Request, pose_tolerance_rad),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "speed",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__OptimizeJointComfort_Request, speed),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "zone_mm",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__OptimizeJointComfort_Request, zone_mm),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "move",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_BOOLEAN,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__OptimizeJointComfort_Request, move),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers dexbot_interfaces_low__srv__OptimizeJointComfort_Request__rosidl_typesupport_introspection_c__OptimizeJointComfort_Request_message_members = {
  "dexbot_interfaces_low__srv",  // message namespace
  "OptimizeJointComfort_Request",  // message name
  11,  // number of fields
  sizeof(dexbot_interfaces_low__srv__OptimizeJointComfort_Request),
  dexbot_interfaces_low__srv__OptimizeJointComfort_Request__rosidl_typesupport_introspection_c__OptimizeJointComfort_Request_message_member_array,  // message members
  dexbot_interfaces_low__srv__OptimizeJointComfort_Request__rosidl_typesupport_introspection_c__OptimizeJointComfort_Request_init_function,  // function to initialize message memory (memory has to be allocated)
  dexbot_interfaces_low__srv__OptimizeJointComfort_Request__rosidl_typesupport_introspection_c__OptimizeJointComfort_Request_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t dexbot_interfaces_low__srv__OptimizeJointComfort_Request__rosidl_typesupport_introspection_c__OptimizeJointComfort_Request_message_type_support_handle = {
  0,
  &dexbot_interfaces_low__srv__OptimizeJointComfort_Request__rosidl_typesupport_introspection_c__OptimizeJointComfort_Request_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_dexbot_interfaces_low
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_low, srv, OptimizeJointComfort_Request)() {
  if (!dexbot_interfaces_low__srv__OptimizeJointComfort_Request__rosidl_typesupport_introspection_c__OptimizeJointComfort_Request_message_type_support_handle.typesupport_identifier) {
    dexbot_interfaces_low__srv__OptimizeJointComfort_Request__rosidl_typesupport_introspection_c__OptimizeJointComfort_Request_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &dexbot_interfaces_low__srv__OptimizeJointComfort_Request__rosidl_typesupport_introspection_c__OptimizeJointComfort_Request_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif

// already included above
// #include <stddef.h>
// already included above
// #include "dexbot_interfaces_low/srv/detail/optimize_joint_comfort__rosidl_typesupport_introspection_c.h"
// already included above
// #include "dexbot_interfaces_low/msg/rosidl_typesupport_introspection_c__visibility_control.h"
// already included above
// #include "rosidl_typesupport_introspection_c/field_types.h"
// already included above
// #include "rosidl_typesupport_introspection_c/identifier.h"
// already included above
// #include "rosidl_typesupport_introspection_c/message_introspection.h"
// already included above
// #include "dexbot_interfaces_low/srv/detail/optimize_joint_comfort__functions.h"
// already included above
// #include "dexbot_interfaces_low/srv/detail/optimize_joint_comfort__struct.h"


// Include directives for member types
// Member `message`
#include "rosidl_runtime_c/string_functions.h"

#ifdef __cplusplus
extern "C"
{
#endif

void dexbot_interfaces_low__srv__OptimizeJointComfort_Response__rosidl_typesupport_introspection_c__OptimizeJointComfort_Response_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  dexbot_interfaces_low__srv__OptimizeJointComfort_Response__init(message_memory);
}

void dexbot_interfaces_low__srv__OptimizeJointComfort_Response__rosidl_typesupport_introspection_c__OptimizeJointComfort_Response_fini_function(void * message_memory)
{
  dexbot_interfaces_low__srv__OptimizeJointComfort_Response__fini(message_memory);
}

static rosidl_typesupport_introspection_c__MessageMember dexbot_interfaces_low__srv__OptimizeJointComfort_Response__rosidl_typesupport_introspection_c__OptimizeJointComfort_Response_message_member_array[6] = {
  {
    "success",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_BOOLEAN,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__OptimizeJointComfort_Response, success),  // bytes offset in struct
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
    offsetof(dexbot_interfaces_low__srv__OptimizeJointComfort_Response, message),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "min_distance_before_deg",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__OptimizeJointComfort_Response, min_distance_before_deg),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "min_distance_after_deg",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__OptimizeJointComfort_Response, min_distance_after_deg),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "all_satisfied",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_BOOLEAN,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__OptimizeJointComfort_Response, all_satisfied),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "iterations",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_INT32,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__OptimizeJointComfort_Response, iterations),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers dexbot_interfaces_low__srv__OptimizeJointComfort_Response__rosidl_typesupport_introspection_c__OptimizeJointComfort_Response_message_members = {
  "dexbot_interfaces_low__srv",  // message namespace
  "OptimizeJointComfort_Response",  // message name
  6,  // number of fields
  sizeof(dexbot_interfaces_low__srv__OptimizeJointComfort_Response),
  dexbot_interfaces_low__srv__OptimizeJointComfort_Response__rosidl_typesupport_introspection_c__OptimizeJointComfort_Response_message_member_array,  // message members
  dexbot_interfaces_low__srv__OptimizeJointComfort_Response__rosidl_typesupport_introspection_c__OptimizeJointComfort_Response_init_function,  // function to initialize message memory (memory has to be allocated)
  dexbot_interfaces_low__srv__OptimizeJointComfort_Response__rosidl_typesupport_introspection_c__OptimizeJointComfort_Response_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t dexbot_interfaces_low__srv__OptimizeJointComfort_Response__rosidl_typesupport_introspection_c__OptimizeJointComfort_Response_message_type_support_handle = {
  0,
  &dexbot_interfaces_low__srv__OptimizeJointComfort_Response__rosidl_typesupport_introspection_c__OptimizeJointComfort_Response_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_dexbot_interfaces_low
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_low, srv, OptimizeJointComfort_Response)() {
  if (!dexbot_interfaces_low__srv__OptimizeJointComfort_Response__rosidl_typesupport_introspection_c__OptimizeJointComfort_Response_message_type_support_handle.typesupport_identifier) {
    dexbot_interfaces_low__srv__OptimizeJointComfort_Response__rosidl_typesupport_introspection_c__OptimizeJointComfort_Response_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &dexbot_interfaces_low__srv__OptimizeJointComfort_Response__rosidl_typesupport_introspection_c__OptimizeJointComfort_Response_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif

#include "rosidl_runtime_c/service_type_support_struct.h"
// already included above
// #include "dexbot_interfaces_low/msg/rosidl_typesupport_introspection_c__visibility_control.h"
// already included above
// #include "dexbot_interfaces_low/srv/detail/optimize_joint_comfort__rosidl_typesupport_introspection_c.h"
// already included above
// #include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/service_introspection.h"

// this is intentionally not const to allow initialization later to prevent an initialization race
static rosidl_typesupport_introspection_c__ServiceMembers dexbot_interfaces_low__srv__detail__optimize_joint_comfort__rosidl_typesupport_introspection_c__OptimizeJointComfort_service_members = {
  "dexbot_interfaces_low__srv",  // service namespace
  "OptimizeJointComfort",  // service name
  // these two fields are initialized below on the first access
  NULL,  // request message
  // dexbot_interfaces_low__srv__detail__optimize_joint_comfort__rosidl_typesupport_introspection_c__OptimizeJointComfort_Request_message_type_support_handle,
  NULL  // response message
  // dexbot_interfaces_low__srv__detail__optimize_joint_comfort__rosidl_typesupport_introspection_c__OptimizeJointComfort_Response_message_type_support_handle
};

static rosidl_service_type_support_t dexbot_interfaces_low__srv__detail__optimize_joint_comfort__rosidl_typesupport_introspection_c__OptimizeJointComfort_service_type_support_handle = {
  0,
  &dexbot_interfaces_low__srv__detail__optimize_joint_comfort__rosidl_typesupport_introspection_c__OptimizeJointComfort_service_members,
  get_service_typesupport_handle_function,
};

// Forward declaration of request/response type support functions
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_low, srv, OptimizeJointComfort_Request)();

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_low, srv, OptimizeJointComfort_Response)();

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_dexbot_interfaces_low
const rosidl_service_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_low, srv, OptimizeJointComfort)() {
  if (!dexbot_interfaces_low__srv__detail__optimize_joint_comfort__rosidl_typesupport_introspection_c__OptimizeJointComfort_service_type_support_handle.typesupport_identifier) {
    dexbot_interfaces_low__srv__detail__optimize_joint_comfort__rosidl_typesupport_introspection_c__OptimizeJointComfort_service_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  rosidl_typesupport_introspection_c__ServiceMembers * service_members =
    (rosidl_typesupport_introspection_c__ServiceMembers *)dexbot_interfaces_low__srv__detail__optimize_joint_comfort__rosidl_typesupport_introspection_c__OptimizeJointComfort_service_type_support_handle.data;

  if (!service_members->request_members_) {
    service_members->request_members_ =
      (const rosidl_typesupport_introspection_c__MessageMembers *)
      ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_low, srv, OptimizeJointComfort_Request)()->data;
  }
  if (!service_members->response_members_) {
    service_members->response_members_ =
      (const rosidl_typesupport_introspection_c__MessageMembers *)
      ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_low, srv, OptimizeJointComfort_Response)()->data;
  }

  return &dexbot_interfaces_low__srv__detail__optimize_joint_comfort__rosidl_typesupport_introspection_c__OptimizeJointComfort_service_type_support_handle;
}
