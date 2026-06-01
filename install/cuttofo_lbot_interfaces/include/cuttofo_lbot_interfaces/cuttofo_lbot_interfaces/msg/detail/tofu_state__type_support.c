// generated from rosidl_typesupport_introspection_c/resource/idl__type_support.c.em
// with input from cuttofo_lbot_interfaces:msg/TofuState.idl
// generated code does not contain a copyright notice

#include <stddef.h>
#include "cuttofo_lbot_interfaces/msg/detail/tofu_state__rosidl_typesupport_introspection_c.h"
#include "cuttofo_lbot_interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
#include "rosidl_typesupport_introspection_c/field_types.h"
#include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/message_introspection.h"
#include "cuttofo_lbot_interfaces/msg/detail/tofu_state__functions.h"
#include "cuttofo_lbot_interfaces/msg/detail/tofu_state__struct.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/header.h"
// Member `header`
#include "std_msgs/msg/detail/header__rosidl_typesupport_introspection_c.h"
// Member `pose`
#include "geometry_msgs/msg/pose.h"
// Member `pose`
#include "geometry_msgs/msg/detail/pose__rosidl_typesupport_introspection_c.h"
// Member `top_corners`
// Member `tcp_target`
#include "geometry_msgs/msg/point.h"
// Member `top_corners`
// Member `tcp_target`
#include "geometry_msgs/msg/detail/point__rosidl_typesupport_introspection_c.h"
// Member `edge_dir`
#include "geometry_msgs/msg/vector3.h"
// Member `edge_dir`
#include "geometry_msgs/msg/detail/vector3__rosidl_typesupport_introspection_c.h"
// Member `source_status`
// Member `lost_reason`
#include "rosidl_runtime_c/string_functions.h"

#ifdef __cplusplus
extern "C"
{
#endif

void cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__TofuState_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  cuttofo_lbot_interfaces__msg__TofuState__init(message_memory);
}

void cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__TofuState_fini_function(void * message_memory)
{
  cuttofo_lbot_interfaces__msg__TofuState__fini(message_memory);
}

size_t cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__size_function__TofuState__extents(
  const void * untyped_member)
{
  (void)untyped_member;
  return 3;
}

const void * cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__get_const_function__TofuState__extents(
  const void * untyped_member, size_t index)
{
  const float * member =
    (const float *)(untyped_member);
  return &member[index];
}

void * cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__get_function__TofuState__extents(
  void * untyped_member, size_t index)
{
  float * member =
    (float *)(untyped_member);
  return &member[index];
}

void cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__fetch_function__TofuState__extents(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const float * item =
    ((const float *)
    cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__get_const_function__TofuState__extents(untyped_member, index));
  float * value =
    (float *)(untyped_value);
  *value = *item;
}

void cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__assign_function__TofuState__extents(
  void * untyped_member, size_t index, const void * untyped_value)
{
  float * item =
    ((float *)
    cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__get_function__TofuState__extents(untyped_member, index));
  const float * value =
    (const float *)(untyped_value);
  *item = *value;
}

size_t cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__size_function__TofuState__top_corners(
  const void * untyped_member)
{
  const geometry_msgs__msg__Point__Sequence * member =
    (const geometry_msgs__msg__Point__Sequence *)(untyped_member);
  return member->size;
}

const void * cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__get_const_function__TofuState__top_corners(
  const void * untyped_member, size_t index)
{
  const geometry_msgs__msg__Point__Sequence * member =
    (const geometry_msgs__msg__Point__Sequence *)(untyped_member);
  return &member->data[index];
}

void * cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__get_function__TofuState__top_corners(
  void * untyped_member, size_t index)
{
  geometry_msgs__msg__Point__Sequence * member =
    (geometry_msgs__msg__Point__Sequence *)(untyped_member);
  return &member->data[index];
}

void cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__fetch_function__TofuState__top_corners(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const geometry_msgs__msg__Point * item =
    ((const geometry_msgs__msg__Point *)
    cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__get_const_function__TofuState__top_corners(untyped_member, index));
  geometry_msgs__msg__Point * value =
    (geometry_msgs__msg__Point *)(untyped_value);
  *value = *item;
}

void cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__assign_function__TofuState__top_corners(
  void * untyped_member, size_t index, const void * untyped_value)
{
  geometry_msgs__msg__Point * item =
    ((geometry_msgs__msg__Point *)
    cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__get_function__TofuState__top_corners(untyped_member, index));
  const geometry_msgs__msg__Point * value =
    (const geometry_msgs__msg__Point *)(untyped_value);
  *item = *value;
}

bool cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__resize_function__TofuState__top_corners(
  void * untyped_member, size_t size)
{
  geometry_msgs__msg__Point__Sequence * member =
    (geometry_msgs__msg__Point__Sequence *)(untyped_member);
  geometry_msgs__msg__Point__Sequence__fini(member);
  return geometry_msgs__msg__Point__Sequence__init(member, size);
}

static rosidl_typesupport_introspection_c__MessageMember cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__TofuState_message_member_array[15] = {
  {
    "header",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__msg__TofuState, header),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "pose",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__msg__TofuState, pose),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "extents",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    true,  // is array
    3,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__msg__TofuState, extents),  // bytes offset in struct
    NULL,  // default value
    cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__size_function__TofuState__extents,  // size() function pointer
    cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__get_const_function__TofuState__extents,  // get_const(index) function pointer
    cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__get_function__TofuState__extents,  // get(index) function pointer
    cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__fetch_function__TofuState__extents,  // fetch(index, &value) function pointer
    cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__assign_function__TofuState__extents,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "confidence",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__msg__TofuState, confidence),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "top_corners",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    true,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__msg__TofuState, top_corners),  // bytes offset in struct
    NULL,  // default value
    cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__size_function__TofuState__top_corners,  // size() function pointer
    cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__get_const_function__TofuState__top_corners,  // get_const(index) function pointer
    cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__get_function__TofuState__top_corners,  // get(index) function pointer
    cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__fetch_function__TofuState__top_corners,  // fetch(index, &value) function pointer
    cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__assign_function__TofuState__top_corners,  // assign(index, value) function pointer
    cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__resize_function__TofuState__top_corners  // resize(index) function pointer
  },
  {
    "edge_dir",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__msg__TofuState, edge_dir),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "tcp_target",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__msg__TofuState, tcp_target),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "top_y",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__msg__TofuState, top_y),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "health_state",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_UINT8,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__msg__TofuState, health_state),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "last_update_age",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__msg__TofuState, last_update_age),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "stable_frames",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_UINT32,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__msg__TofuState, stable_frames),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "source_status",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_STRING,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__msg__TofuState, source_status),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "lost_reason",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_STRING,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__msg__TofuState, lost_reason),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "is_valid",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_BOOLEAN,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__msg__TofuState, is_valid),  // bytes offset in struct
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
    rosidl_typesupport_introspection_c__ROS_TYPE_UINT32,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__msg__TofuState, object_id),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__TofuState_message_members = {
  "cuttofo_lbot_interfaces__msg",  // message namespace
  "TofuState",  // message name
  15,  // number of fields
  sizeof(cuttofo_lbot_interfaces__msg__TofuState),
  cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__TofuState_message_member_array,  // message members
  cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__TofuState_init_function,  // function to initialize message memory (memory has to be allocated)
  cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__TofuState_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__TofuState_message_type_support_handle = {
  0,
  &cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__TofuState_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_cuttofo_lbot_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_lbot_interfaces, msg, TofuState)() {
  cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__TofuState_message_member_array[0].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, std_msgs, msg, Header)();
  cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__TofuState_message_member_array[1].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, geometry_msgs, msg, Pose)();
  cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__TofuState_message_member_array[4].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, geometry_msgs, msg, Point)();
  cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__TofuState_message_member_array[5].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, geometry_msgs, msg, Vector3)();
  cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__TofuState_message_member_array[6].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, geometry_msgs, msg, Point)();
  if (!cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__TofuState_message_type_support_handle.typesupport_identifier) {
    cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__TofuState_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &cuttofo_lbot_interfaces__msg__TofuState__rosidl_typesupport_introspection_c__TofuState_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif
