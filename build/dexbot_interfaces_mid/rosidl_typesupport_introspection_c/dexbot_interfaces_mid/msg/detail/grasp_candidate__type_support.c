// generated from rosidl_typesupport_introspection_c/resource/idl__type_support.c.em
// with input from dexbot_interfaces_mid:msg/GraspCandidate.idl
// generated code does not contain a copyright notice

#include <stddef.h>
#include "dexbot_interfaces_mid/msg/detail/grasp_candidate__rosidl_typesupport_introspection_c.h"
#include "dexbot_interfaces_mid/msg/rosidl_typesupport_introspection_c__visibility_control.h"
#include "rosidl_typesupport_introspection_c/field_types.h"
#include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/message_introspection.h"
#include "dexbot_interfaces_mid/msg/detail/grasp_candidate__functions.h"
#include "dexbot_interfaces_mid/msg/detail/grasp_candidate__struct.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/header.h"
// Member `header`
#include "std_msgs/msg/detail/header__rosidl_typesupport_introspection_c.h"
// Member `grasp_pose`
#include "geometry_msgs/msg/pose.h"
// Member `grasp_pose`
#include "geometry_msgs/msg/detail/pose__rosidl_typesupport_introspection_c.h"
// Member `approach_vector`
// Member `retreat_vector`
#include "geometry_msgs/msg/vector3.h"
// Member `approach_vector`
// Member `retreat_vector`
#include "geometry_msgs/msg/detail/vector3__rosidl_typesupport_introspection_c.h"
// Member `contact_points`
#include "geometry_msgs/msg/point.h"
// Member `contact_points`
#include "geometry_msgs/msg/detail/point__rosidl_typesupport_introspection_c.h"
// Member `template_id`
#include "rosidl_runtime_c/string_functions.h"

#ifdef __cplusplus
extern "C"
{
#endif

void dexbot_interfaces_mid__msg__GraspCandidate__rosidl_typesupport_introspection_c__GraspCandidate_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  dexbot_interfaces_mid__msg__GraspCandidate__init(message_memory);
}

void dexbot_interfaces_mid__msg__GraspCandidate__rosidl_typesupport_introspection_c__GraspCandidate_fini_function(void * message_memory)
{
  dexbot_interfaces_mid__msg__GraspCandidate__fini(message_memory);
}

size_t dexbot_interfaces_mid__msg__GraspCandidate__rosidl_typesupport_introspection_c__size_function__GraspCandidate__contact_points(
  const void * untyped_member)
{
  const geometry_msgs__msg__Point__Sequence * member =
    (const geometry_msgs__msg__Point__Sequence *)(untyped_member);
  return member->size;
}

const void * dexbot_interfaces_mid__msg__GraspCandidate__rosidl_typesupport_introspection_c__get_const_function__GraspCandidate__contact_points(
  const void * untyped_member, size_t index)
{
  const geometry_msgs__msg__Point__Sequence * member =
    (const geometry_msgs__msg__Point__Sequence *)(untyped_member);
  return &member->data[index];
}

void * dexbot_interfaces_mid__msg__GraspCandidate__rosidl_typesupport_introspection_c__get_function__GraspCandidate__contact_points(
  void * untyped_member, size_t index)
{
  geometry_msgs__msg__Point__Sequence * member =
    (geometry_msgs__msg__Point__Sequence *)(untyped_member);
  return &member->data[index];
}

void dexbot_interfaces_mid__msg__GraspCandidate__rosidl_typesupport_introspection_c__fetch_function__GraspCandidate__contact_points(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const geometry_msgs__msg__Point * item =
    ((const geometry_msgs__msg__Point *)
    dexbot_interfaces_mid__msg__GraspCandidate__rosidl_typesupport_introspection_c__get_const_function__GraspCandidate__contact_points(untyped_member, index));
  geometry_msgs__msg__Point * value =
    (geometry_msgs__msg__Point *)(untyped_value);
  *value = *item;
}

void dexbot_interfaces_mid__msg__GraspCandidate__rosidl_typesupport_introspection_c__assign_function__GraspCandidate__contact_points(
  void * untyped_member, size_t index, const void * untyped_value)
{
  geometry_msgs__msg__Point * item =
    ((geometry_msgs__msg__Point *)
    dexbot_interfaces_mid__msg__GraspCandidate__rosidl_typesupport_introspection_c__get_function__GraspCandidate__contact_points(untyped_member, index));
  const geometry_msgs__msg__Point * value =
    (const geometry_msgs__msg__Point *)(untyped_value);
  *item = *value;
}

bool dexbot_interfaces_mid__msg__GraspCandidate__rosidl_typesupport_introspection_c__resize_function__GraspCandidate__contact_points(
  void * untyped_member, size_t size)
{
  geometry_msgs__msg__Point__Sequence * member =
    (geometry_msgs__msg__Point__Sequence *)(untyped_member);
  geometry_msgs__msg__Point__Sequence__fini(member);
  return geometry_msgs__msg__Point__Sequence__init(member, size);
}

static rosidl_typesupport_introspection_c__MessageMember dexbot_interfaces_mid__msg__GraspCandidate__rosidl_typesupport_introspection_c__GraspCandidate_message_member_array[11] = {
  {
    "header",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_mid__msg__GraspCandidate, header),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "grasp_pose",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_mid__msg__GraspCandidate, grasp_pose),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "approach_vector",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_mid__msg__GraspCandidate, approach_vector),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "retreat_vector",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_mid__msg__GraspCandidate, retreat_vector),  // bytes offset in struct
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
    offsetof(dexbot_interfaces_mid__msg__GraspCandidate, force_threshold),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "gripper_width",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_mid__msg__GraspCandidate, gripper_width),  // bytes offset in struct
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
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_mid__msg__GraspCandidate, stiffness),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "damping",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_mid__msg__GraspCandidate, damping),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "contact_points",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    true,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_mid__msg__GraspCandidate, contact_points),  // bytes offset in struct
    NULL,  // default value
    dexbot_interfaces_mid__msg__GraspCandidate__rosidl_typesupport_introspection_c__size_function__GraspCandidate__contact_points,  // size() function pointer
    dexbot_interfaces_mid__msg__GraspCandidate__rosidl_typesupport_introspection_c__get_const_function__GraspCandidate__contact_points,  // get_const(index) function pointer
    dexbot_interfaces_mid__msg__GraspCandidate__rosidl_typesupport_introspection_c__get_function__GraspCandidate__contact_points,  // get(index) function pointer
    dexbot_interfaces_mid__msg__GraspCandidate__rosidl_typesupport_introspection_c__fetch_function__GraspCandidate__contact_points,  // fetch(index, &value) function pointer
    dexbot_interfaces_mid__msg__GraspCandidate__rosidl_typesupport_introspection_c__assign_function__GraspCandidate__contact_points,  // assign(index, value) function pointer
    dexbot_interfaces_mid__msg__GraspCandidate__rosidl_typesupport_introspection_c__resize_function__GraspCandidate__contact_points  // resize(index) function pointer
  },
  {
    "template_id",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_STRING,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_mid__msg__GraspCandidate, template_id),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "quality_score",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_mid__msg__GraspCandidate, quality_score),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers dexbot_interfaces_mid__msg__GraspCandidate__rosidl_typesupport_introspection_c__GraspCandidate_message_members = {
  "dexbot_interfaces_mid__msg",  // message namespace
  "GraspCandidate",  // message name
  11,  // number of fields
  sizeof(dexbot_interfaces_mid__msg__GraspCandidate),
  dexbot_interfaces_mid__msg__GraspCandidate__rosidl_typesupport_introspection_c__GraspCandidate_message_member_array,  // message members
  dexbot_interfaces_mid__msg__GraspCandidate__rosidl_typesupport_introspection_c__GraspCandidate_init_function,  // function to initialize message memory (memory has to be allocated)
  dexbot_interfaces_mid__msg__GraspCandidate__rosidl_typesupport_introspection_c__GraspCandidate_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t dexbot_interfaces_mid__msg__GraspCandidate__rosidl_typesupport_introspection_c__GraspCandidate_message_type_support_handle = {
  0,
  &dexbot_interfaces_mid__msg__GraspCandidate__rosidl_typesupport_introspection_c__GraspCandidate_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_dexbot_interfaces_mid
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_mid, msg, GraspCandidate)() {
  dexbot_interfaces_mid__msg__GraspCandidate__rosidl_typesupport_introspection_c__GraspCandidate_message_member_array[0].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, std_msgs, msg, Header)();
  dexbot_interfaces_mid__msg__GraspCandidate__rosidl_typesupport_introspection_c__GraspCandidate_message_member_array[1].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, geometry_msgs, msg, Pose)();
  dexbot_interfaces_mid__msg__GraspCandidate__rosidl_typesupport_introspection_c__GraspCandidate_message_member_array[2].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, geometry_msgs, msg, Vector3)();
  dexbot_interfaces_mid__msg__GraspCandidate__rosidl_typesupport_introspection_c__GraspCandidate_message_member_array[3].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, geometry_msgs, msg, Vector3)();
  dexbot_interfaces_mid__msg__GraspCandidate__rosidl_typesupport_introspection_c__GraspCandidate_message_member_array[8].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, geometry_msgs, msg, Point)();
  if (!dexbot_interfaces_mid__msg__GraspCandidate__rosidl_typesupport_introspection_c__GraspCandidate_message_type_support_handle.typesupport_identifier) {
    dexbot_interfaces_mid__msg__GraspCandidate__rosidl_typesupport_introspection_c__GraspCandidate_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &dexbot_interfaces_mid__msg__GraspCandidate__rosidl_typesupport_introspection_c__GraspCandidate_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif
