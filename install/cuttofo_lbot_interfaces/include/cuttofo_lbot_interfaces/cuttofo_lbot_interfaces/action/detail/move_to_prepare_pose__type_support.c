// generated from rosidl_typesupport_introspection_c/resource/idl__type_support.c.em
// with input from cuttofo_lbot_interfaces:action/MoveToPreparePose.idl
// generated code does not contain a copyright notice

#include <stddef.h>
#include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__rosidl_typesupport_introspection_c.h"
#include "cuttofo_lbot_interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
#include "rosidl_typesupport_introspection_c/field_types.h"
#include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/message_introspection.h"
#include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__functions.h"
#include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__struct.h"


// Include directives for member types
// Member `manual_target_pose`
#include "geometry_msgs/msg/pose.h"
// Member `manual_target_pose`
#include "geometry_msgs/msg/detail/pose__rosidl_typesupport_introspection_c.h"

#ifdef __cplusplus
extern "C"
{
#endif

void cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__rosidl_typesupport_introspection_c__MoveToPreparePose_Goal_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__init(message_memory);
}

void cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__rosidl_typesupport_introspection_c__MoveToPreparePose_Goal_fini_function(void * message_memory)
{
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__fini(message_memory);
}

static rosidl_typesupport_introspection_c__MessageMember cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__rosidl_typesupport_introspection_c__MoveToPreparePose_Goal_message_member_array[18] = {
  {
    "plane_angle_deg",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal, plane_angle_deg),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "use_vision",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_BOOLEAN,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal, use_vision),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "manual_target_pose",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal, manual_target_pose),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "offset_a",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal, offset_a),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "vertical_offset",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal, vertical_offset),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "edge_align",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_BOOLEAN,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal, edge_align),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "timeout_s",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal, timeout_s),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "candidate_count",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_INT32,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal, candidate_count),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "preview_steps",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_INT32,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal, preview_steps),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "cut_depth",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal, cut_depth),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "safety_margin_deg",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal, safety_margin_deg),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "joint_speed",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal, joint_speed),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "arrival_tolerance_deg",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal, arrival_tolerance_deg),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "arrival_timeout_s",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal, arrival_timeout_s),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "staged_motion_enable",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_BOOLEAN,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal, staged_motion_enable),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "staged_via_progress",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal, staged_via_progress),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "staged_orientation_slerp",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal, staged_orientation_slerp),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "staged_zone_mm",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_INT32,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal, staged_zone_mm),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__rosidl_typesupport_introspection_c__MoveToPreparePose_Goal_message_members = {
  "cuttofo_lbot_interfaces__action",  // message namespace
  "MoveToPreparePose_Goal",  // message name
  18,  // number of fields
  sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal),
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__rosidl_typesupport_introspection_c__MoveToPreparePose_Goal_message_member_array,  // message members
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__rosidl_typesupport_introspection_c__MoveToPreparePose_Goal_init_function,  // function to initialize message memory (memory has to be allocated)
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__rosidl_typesupport_introspection_c__MoveToPreparePose_Goal_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__rosidl_typesupport_introspection_c__MoveToPreparePose_Goal_message_type_support_handle = {
  0,
  &cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__rosidl_typesupport_introspection_c__MoveToPreparePose_Goal_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_cuttofo_lbot_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_lbot_interfaces, action, MoveToPreparePose_Goal)() {
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__rosidl_typesupport_introspection_c__MoveToPreparePose_Goal_message_member_array[2].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, geometry_msgs, msg, Pose)();
  if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__rosidl_typesupport_introspection_c__MoveToPreparePose_Goal_message_type_support_handle.typesupport_identifier) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__rosidl_typesupport_introspection_c__MoveToPreparePose_Goal_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__rosidl_typesupport_introspection_c__MoveToPreparePose_Goal_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif

// already included above
// #include <stddef.h>
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__rosidl_typesupport_introspection_c.h"
// already included above
// #include "cuttofo_lbot_interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
// already included above
// #include "rosidl_typesupport_introspection_c/field_types.h"
// already included above
// #include "rosidl_typesupport_introspection_c/identifier.h"
// already included above
// #include "rosidl_typesupport_introspection_c/message_introspection.h"
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__functions.h"
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__struct.h"


// Include directives for member types
// Member `reached_tcp_pose`
// already included above
// #include "geometry_msgs/msg/pose.h"
// Member `reached_tcp_pose`
// already included above
// #include "geometry_msgs/msg/detail/pose__rosidl_typesupport_introspection_c.h"
// Member `reached_joints`
#include "rosidl_runtime_c/primitives_sequence_functions.h"
// Member `message`
#include "rosidl_runtime_c/string_functions.h"

#ifdef __cplusplus
extern "C"
{
#endif

void cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__rosidl_typesupport_introspection_c__MoveToPreparePose_Result_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__init(message_memory);
}

void cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__rosidl_typesupport_introspection_c__MoveToPreparePose_Result_fini_function(void * message_memory)
{
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__fini(message_memory);
}

size_t cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__rosidl_typesupport_introspection_c__size_function__MoveToPreparePose_Result__reached_joints(
  const void * untyped_member)
{
  const rosidl_runtime_c__double__Sequence * member =
    (const rosidl_runtime_c__double__Sequence *)(untyped_member);
  return member->size;
}

const void * cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__rosidl_typesupport_introspection_c__get_const_function__MoveToPreparePose_Result__reached_joints(
  const void * untyped_member, size_t index)
{
  const rosidl_runtime_c__double__Sequence * member =
    (const rosidl_runtime_c__double__Sequence *)(untyped_member);
  return &member->data[index];
}

void * cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__rosidl_typesupport_introspection_c__get_function__MoveToPreparePose_Result__reached_joints(
  void * untyped_member, size_t index)
{
  rosidl_runtime_c__double__Sequence * member =
    (rosidl_runtime_c__double__Sequence *)(untyped_member);
  return &member->data[index];
}

void cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__rosidl_typesupport_introspection_c__fetch_function__MoveToPreparePose_Result__reached_joints(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const double * item =
    ((const double *)
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__rosidl_typesupport_introspection_c__get_const_function__MoveToPreparePose_Result__reached_joints(untyped_member, index));
  double * value =
    (double *)(untyped_value);
  *value = *item;
}

void cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__rosidl_typesupport_introspection_c__assign_function__MoveToPreparePose_Result__reached_joints(
  void * untyped_member, size_t index, const void * untyped_value)
{
  double * item =
    ((double *)
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__rosidl_typesupport_introspection_c__get_function__MoveToPreparePose_Result__reached_joints(untyped_member, index));
  const double * value =
    (const double *)(untyped_value);
  *item = *value;
}

bool cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__rosidl_typesupport_introspection_c__resize_function__MoveToPreparePose_Result__reached_joints(
  void * untyped_member, size_t size)
{
  rosidl_runtime_c__double__Sequence * member =
    (rosidl_runtime_c__double__Sequence *)(untyped_member);
  rosidl_runtime_c__double__Sequence__fini(member);
  return rosidl_runtime_c__double__Sequence__init(member, size);
}

static rosidl_typesupport_introspection_c__MessageMember cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__rosidl_typesupport_introspection_c__MoveToPreparePose_Result_message_member_array[5] = {
  {
    "success",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_BOOLEAN,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Result, success),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "reached_tcp_pose",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Result, reached_tcp_pose),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "reached_joints",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    true,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Result, reached_joints),  // bytes offset in struct
    NULL,  // default value
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__rosidl_typesupport_introspection_c__size_function__MoveToPreparePose_Result__reached_joints,  // size() function pointer
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__rosidl_typesupport_introspection_c__get_const_function__MoveToPreparePose_Result__reached_joints,  // get_const(index) function pointer
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__rosidl_typesupport_introspection_c__get_function__MoveToPreparePose_Result__reached_joints,  // get(index) function pointer
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__rosidl_typesupport_introspection_c__fetch_function__MoveToPreparePose_Result__reached_joints,  // fetch(index, &value) function pointer
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__rosidl_typesupport_introspection_c__assign_function__MoveToPreparePose_Result__reached_joints,  // assign(index, value) function pointer
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__rosidl_typesupport_introspection_c__resize_function__MoveToPreparePose_Result__reached_joints  // resize(index) function pointer
  },
  {
    "position_error_mm",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Result, position_error_mm),  // bytes offset in struct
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
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Result, message),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__rosidl_typesupport_introspection_c__MoveToPreparePose_Result_message_members = {
  "cuttofo_lbot_interfaces__action",  // message namespace
  "MoveToPreparePose_Result",  // message name
  5,  // number of fields
  sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Result),
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__rosidl_typesupport_introspection_c__MoveToPreparePose_Result_message_member_array,  // message members
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__rosidl_typesupport_introspection_c__MoveToPreparePose_Result_init_function,  // function to initialize message memory (memory has to be allocated)
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__rosidl_typesupport_introspection_c__MoveToPreparePose_Result_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__rosidl_typesupport_introspection_c__MoveToPreparePose_Result_message_type_support_handle = {
  0,
  &cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__rosidl_typesupport_introspection_c__MoveToPreparePose_Result_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_cuttofo_lbot_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_lbot_interfaces, action, MoveToPreparePose_Result)() {
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__rosidl_typesupport_introspection_c__MoveToPreparePose_Result_message_member_array[1].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, geometry_msgs, msg, Pose)();
  if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__rosidl_typesupport_introspection_c__MoveToPreparePose_Result_message_type_support_handle.typesupport_identifier) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__rosidl_typesupport_introspection_c__MoveToPreparePose_Result_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__rosidl_typesupport_introspection_c__MoveToPreparePose_Result_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif

// already included above
// #include <stddef.h>
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__rosidl_typesupport_introspection_c.h"
// already included above
// #include "cuttofo_lbot_interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
// already included above
// #include "rosidl_typesupport_introspection_c/field_types.h"
// already included above
// #include "rosidl_typesupport_introspection_c/identifier.h"
// already included above
// #include "rosidl_typesupport_introspection_c/message_introspection.h"
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__functions.h"
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__struct.h"


// Include directives for member types
// Member `current_phase`
// already included above
// #include "rosidl_runtime_c/string_functions.h"
// Member `current_joints`
// already included above
// #include "rosidl_runtime_c/primitives_sequence_functions.h"

#ifdef __cplusplus
extern "C"
{
#endif

void cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__rosidl_typesupport_introspection_c__MoveToPreparePose_Feedback_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__init(message_memory);
}

void cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__rosidl_typesupport_introspection_c__MoveToPreparePose_Feedback_fini_function(void * message_memory)
{
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__fini(message_memory);
}

size_t cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__rosidl_typesupport_introspection_c__size_function__MoveToPreparePose_Feedback__current_joints(
  const void * untyped_member)
{
  const rosidl_runtime_c__double__Sequence * member =
    (const rosidl_runtime_c__double__Sequence *)(untyped_member);
  return member->size;
}

const void * cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__rosidl_typesupport_introspection_c__get_const_function__MoveToPreparePose_Feedback__current_joints(
  const void * untyped_member, size_t index)
{
  const rosidl_runtime_c__double__Sequence * member =
    (const rosidl_runtime_c__double__Sequence *)(untyped_member);
  return &member->data[index];
}

void * cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__rosidl_typesupport_introspection_c__get_function__MoveToPreparePose_Feedback__current_joints(
  void * untyped_member, size_t index)
{
  rosidl_runtime_c__double__Sequence * member =
    (rosidl_runtime_c__double__Sequence *)(untyped_member);
  return &member->data[index];
}

void cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__rosidl_typesupport_introspection_c__fetch_function__MoveToPreparePose_Feedback__current_joints(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const double * item =
    ((const double *)
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__rosidl_typesupport_introspection_c__get_const_function__MoveToPreparePose_Feedback__current_joints(untyped_member, index));
  double * value =
    (double *)(untyped_value);
  *value = *item;
}

void cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__rosidl_typesupport_introspection_c__assign_function__MoveToPreparePose_Feedback__current_joints(
  void * untyped_member, size_t index, const void * untyped_value)
{
  double * item =
    ((double *)
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__rosidl_typesupport_introspection_c__get_function__MoveToPreparePose_Feedback__current_joints(untyped_member, index));
  const double * value =
    (const double *)(untyped_value);
  *item = *value;
}

bool cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__rosidl_typesupport_introspection_c__resize_function__MoveToPreparePose_Feedback__current_joints(
  void * untyped_member, size_t size)
{
  rosidl_runtime_c__double__Sequence * member =
    (rosidl_runtime_c__double__Sequence *)(untyped_member);
  rosidl_runtime_c__double__Sequence__fini(member);
  return rosidl_runtime_c__double__Sequence__init(member, size);
}

static rosidl_typesupport_introspection_c__MessageMember cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__rosidl_typesupport_introspection_c__MoveToPreparePose_Feedback_message_member_array[4] = {
  {
    "current_phase",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_STRING,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback, current_phase),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "progress",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback, progress),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "position_error_mm",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback, position_error_mm),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "current_joints",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    true,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback, current_joints),  // bytes offset in struct
    NULL,  // default value
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__rosidl_typesupport_introspection_c__size_function__MoveToPreparePose_Feedback__current_joints,  // size() function pointer
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__rosidl_typesupport_introspection_c__get_const_function__MoveToPreparePose_Feedback__current_joints,  // get_const(index) function pointer
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__rosidl_typesupport_introspection_c__get_function__MoveToPreparePose_Feedback__current_joints,  // get(index) function pointer
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__rosidl_typesupport_introspection_c__fetch_function__MoveToPreparePose_Feedback__current_joints,  // fetch(index, &value) function pointer
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__rosidl_typesupport_introspection_c__assign_function__MoveToPreparePose_Feedback__current_joints,  // assign(index, value) function pointer
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__rosidl_typesupport_introspection_c__resize_function__MoveToPreparePose_Feedback__current_joints  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__rosidl_typesupport_introspection_c__MoveToPreparePose_Feedback_message_members = {
  "cuttofo_lbot_interfaces__action",  // message namespace
  "MoveToPreparePose_Feedback",  // message name
  4,  // number of fields
  sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback),
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__rosidl_typesupport_introspection_c__MoveToPreparePose_Feedback_message_member_array,  // message members
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__rosidl_typesupport_introspection_c__MoveToPreparePose_Feedback_init_function,  // function to initialize message memory (memory has to be allocated)
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__rosidl_typesupport_introspection_c__MoveToPreparePose_Feedback_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__rosidl_typesupport_introspection_c__MoveToPreparePose_Feedback_message_type_support_handle = {
  0,
  &cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__rosidl_typesupport_introspection_c__MoveToPreparePose_Feedback_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_cuttofo_lbot_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_lbot_interfaces, action, MoveToPreparePose_Feedback)() {
  if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__rosidl_typesupport_introspection_c__MoveToPreparePose_Feedback_message_type_support_handle.typesupport_identifier) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__rosidl_typesupport_introspection_c__MoveToPreparePose_Feedback_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__rosidl_typesupport_introspection_c__MoveToPreparePose_Feedback_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif

// already included above
// #include <stddef.h>
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__rosidl_typesupport_introspection_c.h"
// already included above
// #include "cuttofo_lbot_interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
// already included above
// #include "rosidl_typesupport_introspection_c/field_types.h"
// already included above
// #include "rosidl_typesupport_introspection_c/identifier.h"
// already included above
// #include "rosidl_typesupport_introspection_c/message_introspection.h"
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__functions.h"
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__struct.h"


// Include directives for member types
// Member `goal_id`
#include "unique_identifier_msgs/msg/uuid.h"
// Member `goal_id`
#include "unique_identifier_msgs/msg/detail/uuid__rosidl_typesupport_introspection_c.h"
// Member `goal`
#include "cuttofo_lbot_interfaces/action/move_to_prepare_pose.h"
// Member `goal`
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__rosidl_typesupport_introspection_c.h"

#ifdef __cplusplus
extern "C"
{
#endif

void cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_Request_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__init(message_memory);
}

void cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_Request_fini_function(void * message_memory)
{
  cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__fini(message_memory);
}

static rosidl_typesupport_introspection_c__MessageMember cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_Request_message_member_array[2] = {
  {
    "goal_id",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request, goal_id),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "goal",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request, goal),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_Request_message_members = {
  "cuttofo_lbot_interfaces__action",  // message namespace
  "MoveToPreparePose_SendGoal_Request",  // message name
  2,  // number of fields
  sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request),
  cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_Request_message_member_array,  // message members
  cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_Request_init_function,  // function to initialize message memory (memory has to be allocated)
  cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_Request_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_Request_message_type_support_handle = {
  0,
  &cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_Request_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_cuttofo_lbot_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_lbot_interfaces, action, MoveToPreparePose_SendGoal_Request)() {
  cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_Request_message_member_array[0].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, unique_identifier_msgs, msg, UUID)();
  cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_Request_message_member_array[1].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_lbot_interfaces, action, MoveToPreparePose_Goal)();
  if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_Request_message_type_support_handle.typesupport_identifier) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_Request_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_Request_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif

// already included above
// #include <stddef.h>
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__rosidl_typesupport_introspection_c.h"
// already included above
// #include "cuttofo_lbot_interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
// already included above
// #include "rosidl_typesupport_introspection_c/field_types.h"
// already included above
// #include "rosidl_typesupport_introspection_c/identifier.h"
// already included above
// #include "rosidl_typesupport_introspection_c/message_introspection.h"
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__functions.h"
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__struct.h"


// Include directives for member types
// Member `stamp`
#include "builtin_interfaces/msg/time.h"
// Member `stamp`
#include "builtin_interfaces/msg/detail/time__rosidl_typesupport_introspection_c.h"

#ifdef __cplusplus
extern "C"
{
#endif

void cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_Response_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__init(message_memory);
}

void cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_Response_fini_function(void * message_memory)
{
  cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__fini(message_memory);
}

static rosidl_typesupport_introspection_c__MessageMember cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_Response_message_member_array[2] = {
  {
    "accepted",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_BOOLEAN,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response, accepted),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "stamp",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response, stamp),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_Response_message_members = {
  "cuttofo_lbot_interfaces__action",  // message namespace
  "MoveToPreparePose_SendGoal_Response",  // message name
  2,  // number of fields
  sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response),
  cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_Response_message_member_array,  // message members
  cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_Response_init_function,  // function to initialize message memory (memory has to be allocated)
  cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_Response_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_Response_message_type_support_handle = {
  0,
  &cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_Response_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_cuttofo_lbot_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_lbot_interfaces, action, MoveToPreparePose_SendGoal_Response)() {
  cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_Response_message_member_array[1].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, builtin_interfaces, msg, Time)();
  if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_Response_message_type_support_handle.typesupport_identifier) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_Response_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_Response_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif

#include "rosidl_runtime_c/service_type_support_struct.h"
// already included above
// #include "cuttofo_lbot_interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__rosidl_typesupport_introspection_c.h"
// already included above
// #include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/service_introspection.h"

// this is intentionally not const to allow initialization later to prevent an initialization race
static rosidl_typesupport_introspection_c__ServiceMembers cuttofo_lbot_interfaces__action__detail__move_to_prepare_pose__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_service_members = {
  "cuttofo_lbot_interfaces__action",  // service namespace
  "MoveToPreparePose_SendGoal",  // service name
  // these two fields are initialized below on the first access
  NULL,  // request message
  // cuttofo_lbot_interfaces__action__detail__move_to_prepare_pose__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_Request_message_type_support_handle,
  NULL  // response message
  // cuttofo_lbot_interfaces__action__detail__move_to_prepare_pose__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_Response_message_type_support_handle
};

static rosidl_service_type_support_t cuttofo_lbot_interfaces__action__detail__move_to_prepare_pose__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_service_type_support_handle = {
  0,
  &cuttofo_lbot_interfaces__action__detail__move_to_prepare_pose__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_service_members,
  get_service_typesupport_handle_function,
};

// Forward declaration of request/response type support functions
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_lbot_interfaces, action, MoveToPreparePose_SendGoal_Request)();

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_lbot_interfaces, action, MoveToPreparePose_SendGoal_Response)();

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_cuttofo_lbot_interfaces
const rosidl_service_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_lbot_interfaces, action, MoveToPreparePose_SendGoal)() {
  if (!cuttofo_lbot_interfaces__action__detail__move_to_prepare_pose__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_service_type_support_handle.typesupport_identifier) {
    cuttofo_lbot_interfaces__action__detail__move_to_prepare_pose__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_service_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  rosidl_typesupport_introspection_c__ServiceMembers * service_members =
    (rosidl_typesupport_introspection_c__ServiceMembers *)cuttofo_lbot_interfaces__action__detail__move_to_prepare_pose__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_service_type_support_handle.data;

  if (!service_members->request_members_) {
    service_members->request_members_ =
      (const rosidl_typesupport_introspection_c__MessageMembers *)
      ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_lbot_interfaces, action, MoveToPreparePose_SendGoal_Request)()->data;
  }
  if (!service_members->response_members_) {
    service_members->response_members_ =
      (const rosidl_typesupport_introspection_c__MessageMembers *)
      ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_lbot_interfaces, action, MoveToPreparePose_SendGoal_Response)()->data;
  }

  return &cuttofo_lbot_interfaces__action__detail__move_to_prepare_pose__rosidl_typesupport_introspection_c__MoveToPreparePose_SendGoal_service_type_support_handle;
}

// already included above
// #include <stddef.h>
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__rosidl_typesupport_introspection_c.h"
// already included above
// #include "cuttofo_lbot_interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
// already included above
// #include "rosidl_typesupport_introspection_c/field_types.h"
// already included above
// #include "rosidl_typesupport_introspection_c/identifier.h"
// already included above
// #include "rosidl_typesupport_introspection_c/message_introspection.h"
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__functions.h"
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__struct.h"


// Include directives for member types
// Member `goal_id`
// already included above
// #include "unique_identifier_msgs/msg/uuid.h"
// Member `goal_id`
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__rosidl_typesupport_introspection_c.h"

#ifdef __cplusplus
extern "C"
{
#endif

void cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_Request_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__init(message_memory);
}

void cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_Request_fini_function(void * message_memory)
{
  cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__fini(message_memory);
}

static rosidl_typesupport_introspection_c__MessageMember cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_Request_message_member_array[1] = {
  {
    "goal_id",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request, goal_id),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_Request_message_members = {
  "cuttofo_lbot_interfaces__action",  // message namespace
  "MoveToPreparePose_GetResult_Request",  // message name
  1,  // number of fields
  sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request),
  cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_Request_message_member_array,  // message members
  cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_Request_init_function,  // function to initialize message memory (memory has to be allocated)
  cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_Request_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_Request_message_type_support_handle = {
  0,
  &cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_Request_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_cuttofo_lbot_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_lbot_interfaces, action, MoveToPreparePose_GetResult_Request)() {
  cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_Request_message_member_array[0].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, unique_identifier_msgs, msg, UUID)();
  if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_Request_message_type_support_handle.typesupport_identifier) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_Request_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_Request_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif

// already included above
// #include <stddef.h>
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__rosidl_typesupport_introspection_c.h"
// already included above
// #include "cuttofo_lbot_interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
// already included above
// #include "rosidl_typesupport_introspection_c/field_types.h"
// already included above
// #include "rosidl_typesupport_introspection_c/identifier.h"
// already included above
// #include "rosidl_typesupport_introspection_c/message_introspection.h"
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__functions.h"
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__struct.h"


// Include directives for member types
// Member `result`
// already included above
// #include "cuttofo_lbot_interfaces/action/move_to_prepare_pose.h"
// Member `result`
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__rosidl_typesupport_introspection_c.h"

#ifdef __cplusplus
extern "C"
{
#endif

void cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_Response_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__init(message_memory);
}

void cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_Response_fini_function(void * message_memory)
{
  cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__fini(message_memory);
}

static rosidl_typesupport_introspection_c__MessageMember cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_Response_message_member_array[2] = {
  {
    "status",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_INT8,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response, status),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "result",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response, result),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_Response_message_members = {
  "cuttofo_lbot_interfaces__action",  // message namespace
  "MoveToPreparePose_GetResult_Response",  // message name
  2,  // number of fields
  sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response),
  cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_Response_message_member_array,  // message members
  cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_Response_init_function,  // function to initialize message memory (memory has to be allocated)
  cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_Response_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_Response_message_type_support_handle = {
  0,
  &cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_Response_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_cuttofo_lbot_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_lbot_interfaces, action, MoveToPreparePose_GetResult_Response)() {
  cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_Response_message_member_array[1].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_lbot_interfaces, action, MoveToPreparePose_Result)();
  if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_Response_message_type_support_handle.typesupport_identifier) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_Response_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_Response_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif

// already included above
// #include "rosidl_runtime_c/service_type_support_struct.h"
// already included above
// #include "cuttofo_lbot_interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__rosidl_typesupport_introspection_c.h"
// already included above
// #include "rosidl_typesupport_introspection_c/identifier.h"
// already included above
// #include "rosidl_typesupport_introspection_c/service_introspection.h"

// this is intentionally not const to allow initialization later to prevent an initialization race
static rosidl_typesupport_introspection_c__ServiceMembers cuttofo_lbot_interfaces__action__detail__move_to_prepare_pose__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_service_members = {
  "cuttofo_lbot_interfaces__action",  // service namespace
  "MoveToPreparePose_GetResult",  // service name
  // these two fields are initialized below on the first access
  NULL,  // request message
  // cuttofo_lbot_interfaces__action__detail__move_to_prepare_pose__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_Request_message_type_support_handle,
  NULL  // response message
  // cuttofo_lbot_interfaces__action__detail__move_to_prepare_pose__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_Response_message_type_support_handle
};

static rosidl_service_type_support_t cuttofo_lbot_interfaces__action__detail__move_to_prepare_pose__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_service_type_support_handle = {
  0,
  &cuttofo_lbot_interfaces__action__detail__move_to_prepare_pose__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_service_members,
  get_service_typesupport_handle_function,
};

// Forward declaration of request/response type support functions
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_lbot_interfaces, action, MoveToPreparePose_GetResult_Request)();

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_lbot_interfaces, action, MoveToPreparePose_GetResult_Response)();

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_cuttofo_lbot_interfaces
const rosidl_service_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_lbot_interfaces, action, MoveToPreparePose_GetResult)() {
  if (!cuttofo_lbot_interfaces__action__detail__move_to_prepare_pose__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_service_type_support_handle.typesupport_identifier) {
    cuttofo_lbot_interfaces__action__detail__move_to_prepare_pose__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_service_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  rosidl_typesupport_introspection_c__ServiceMembers * service_members =
    (rosidl_typesupport_introspection_c__ServiceMembers *)cuttofo_lbot_interfaces__action__detail__move_to_prepare_pose__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_service_type_support_handle.data;

  if (!service_members->request_members_) {
    service_members->request_members_ =
      (const rosidl_typesupport_introspection_c__MessageMembers *)
      ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_lbot_interfaces, action, MoveToPreparePose_GetResult_Request)()->data;
  }
  if (!service_members->response_members_) {
    service_members->response_members_ =
      (const rosidl_typesupport_introspection_c__MessageMembers *)
      ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_lbot_interfaces, action, MoveToPreparePose_GetResult_Response)()->data;
  }

  return &cuttofo_lbot_interfaces__action__detail__move_to_prepare_pose__rosidl_typesupport_introspection_c__MoveToPreparePose_GetResult_service_type_support_handle;
}

// already included above
// #include <stddef.h>
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__rosidl_typesupport_introspection_c.h"
// already included above
// #include "cuttofo_lbot_interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
// already included above
// #include "rosidl_typesupport_introspection_c/field_types.h"
// already included above
// #include "rosidl_typesupport_introspection_c/identifier.h"
// already included above
// #include "rosidl_typesupport_introspection_c/message_introspection.h"
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__functions.h"
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__struct.h"


// Include directives for member types
// Member `goal_id`
// already included above
// #include "unique_identifier_msgs/msg/uuid.h"
// Member `goal_id`
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__rosidl_typesupport_introspection_c.h"
// Member `feedback`
// already included above
// #include "cuttofo_lbot_interfaces/action/move_to_prepare_pose.h"
// Member `feedback`
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__rosidl_typesupport_introspection_c.h"

#ifdef __cplusplus
extern "C"
{
#endif

void cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__rosidl_typesupport_introspection_c__MoveToPreparePose_FeedbackMessage_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__init(message_memory);
}

void cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__rosidl_typesupport_introspection_c__MoveToPreparePose_FeedbackMessage_fini_function(void * message_memory)
{
  cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__fini(message_memory);
}

static rosidl_typesupport_introspection_c__MessageMember cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__rosidl_typesupport_introspection_c__MoveToPreparePose_FeedbackMessage_message_member_array[2] = {
  {
    "goal_id",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage, goal_id),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "feedback",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage, feedback),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__rosidl_typesupport_introspection_c__MoveToPreparePose_FeedbackMessage_message_members = {
  "cuttofo_lbot_interfaces__action",  // message namespace
  "MoveToPreparePose_FeedbackMessage",  // message name
  2,  // number of fields
  sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage),
  cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__rosidl_typesupport_introspection_c__MoveToPreparePose_FeedbackMessage_message_member_array,  // message members
  cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__rosidl_typesupport_introspection_c__MoveToPreparePose_FeedbackMessage_init_function,  // function to initialize message memory (memory has to be allocated)
  cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__rosidl_typesupport_introspection_c__MoveToPreparePose_FeedbackMessage_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__rosidl_typesupport_introspection_c__MoveToPreparePose_FeedbackMessage_message_type_support_handle = {
  0,
  &cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__rosidl_typesupport_introspection_c__MoveToPreparePose_FeedbackMessage_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_cuttofo_lbot_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_lbot_interfaces, action, MoveToPreparePose_FeedbackMessage)() {
  cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__rosidl_typesupport_introspection_c__MoveToPreparePose_FeedbackMessage_message_member_array[0].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, unique_identifier_msgs, msg, UUID)();
  cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__rosidl_typesupport_introspection_c__MoveToPreparePose_FeedbackMessage_message_member_array[1].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_lbot_interfaces, action, MoveToPreparePose_Feedback)();
  if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__rosidl_typesupport_introspection_c__MoveToPreparePose_FeedbackMessage_message_type_support_handle.typesupport_identifier) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__rosidl_typesupport_introspection_c__MoveToPreparePose_FeedbackMessage_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__rosidl_typesupport_introspection_c__MoveToPreparePose_FeedbackMessage_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif
