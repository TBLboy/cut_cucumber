// generated from rosidl_typesupport_introspection_c/resource/idl__type_support.c.em
// with input from cuttofo_skill_interfaces:action/ExecuteTofuPrepare.idl
// generated code does not contain a copyright notice

#include <stddef.h>
#include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__rosidl_typesupport_introspection_c.h"
#include "cuttofo_skill_interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
#include "rosidl_typesupport_introspection_c/field_types.h"
#include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/message_introspection.h"
#include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__functions.h"
#include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__struct.h"


// Include directives for member types
// Member `profile`
#include "rosidl_runtime_c/string_functions.h"
// Member `manual_target_pose`
#include "geometry_msgs/msg/pose.h"
// Member `manual_target_pose`
#include "geometry_msgs/msg/detail/pose__rosidl_typesupport_introspection_c.h"

#ifdef __cplusplus
extern "C"
{
#endif

void cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Goal_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal__init(message_memory);
}

void cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Goal_fini_function(void * message_memory)
{
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal__fini(message_memory);
}

static rosidl_typesupport_introspection_c__MessageMember cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Goal_message_member_array[16] = {
  {
    "profile",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_STRING,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal, profile),  // bytes offset in struct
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
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal, use_vision),  // bytes offset in struct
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
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal, manual_target_pose),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "plane_angle_deg",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal, plane_angle_deg),  // bytes offset in struct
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
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal, offset_a),  // bytes offset in struct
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
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal, vertical_offset),  // bytes offset in struct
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
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal, edge_align),  // bytes offset in struct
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
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal, timeout_s),  // bytes offset in struct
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
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal, candidate_count),  // bytes offset in struct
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
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal, preview_steps),  // bytes offset in struct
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
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal, cut_depth),  // bytes offset in struct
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
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal, safety_margin_deg),  // bytes offset in struct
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
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal, joint_speed),  // bytes offset in struct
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
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal, arrival_tolerance_deg),  // bytes offset in struct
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
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal, arrival_timeout_s),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "fk_verify",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_BOOLEAN,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal, fk_verify),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Goal_message_members = {
  "cuttofo_skill_interfaces__action",  // message namespace
  "ExecuteTofuPrepare_Goal",  // message name
  16,  // number of fields
  sizeof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal),
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Goal_message_member_array,  // message members
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Goal_init_function,  // function to initialize message memory (memory has to be allocated)
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Goal_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Goal_message_type_support_handle = {
  0,
  &cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Goal_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_cuttofo_skill_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_skill_interfaces, action, ExecuteTofuPrepare_Goal)() {
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Goal_message_member_array[2].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, geometry_msgs, msg, Pose)();
  if (!cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Goal_message_type_support_handle.typesupport_identifier) {
    cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Goal_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Goal_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif

// already included above
// #include <stddef.h>
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__rosidl_typesupport_introspection_c.h"
// already included above
// #include "cuttofo_skill_interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
// already included above
// #include "rosidl_typesupport_introspection_c/field_types.h"
// already included above
// #include "rosidl_typesupport_introspection_c/identifier.h"
// already included above
// #include "rosidl_typesupport_introspection_c/message_introspection.h"
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__functions.h"
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__struct.h"


// Include directives for member types
// Member `message`
// Member `error_tag`
// Member `stage_path`
// already included above
// #include "rosidl_runtime_c/string_functions.h"
// Member `reached_tcp_pose`
// already included above
// #include "geometry_msgs/msg/pose.h"
// Member `reached_tcp_pose`
// already included above
// #include "geometry_msgs/msg/detail/pose__rosidl_typesupport_introspection_c.h"
// Member `reached_joints`
#include "rosidl_runtime_c/primitives_sequence_functions.h"

#ifdef __cplusplus
extern "C"
{
#endif

void cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Result_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__init(message_memory);
}

void cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Result_fini_function(void * message_memory)
{
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__fini(message_memory);
}

size_t cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__rosidl_typesupport_introspection_c__size_function__ExecuteTofuPrepare_Result__reached_joints(
  const void * untyped_member)
{
  const rosidl_runtime_c__double__Sequence * member =
    (const rosidl_runtime_c__double__Sequence *)(untyped_member);
  return member->size;
}

const void * cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__rosidl_typesupport_introspection_c__get_const_function__ExecuteTofuPrepare_Result__reached_joints(
  const void * untyped_member, size_t index)
{
  const rosidl_runtime_c__double__Sequence * member =
    (const rosidl_runtime_c__double__Sequence *)(untyped_member);
  return &member->data[index];
}

void * cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__rosidl_typesupport_introspection_c__get_function__ExecuteTofuPrepare_Result__reached_joints(
  void * untyped_member, size_t index)
{
  rosidl_runtime_c__double__Sequence * member =
    (rosidl_runtime_c__double__Sequence *)(untyped_member);
  return &member->data[index];
}

void cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__rosidl_typesupport_introspection_c__fetch_function__ExecuteTofuPrepare_Result__reached_joints(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const double * item =
    ((const double *)
    cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__rosidl_typesupport_introspection_c__get_const_function__ExecuteTofuPrepare_Result__reached_joints(untyped_member, index));
  double * value =
    (double *)(untyped_value);
  *value = *item;
}

void cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__rosidl_typesupport_introspection_c__assign_function__ExecuteTofuPrepare_Result__reached_joints(
  void * untyped_member, size_t index, const void * untyped_value)
{
  double * item =
    ((double *)
    cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__rosidl_typesupport_introspection_c__get_function__ExecuteTofuPrepare_Result__reached_joints(untyped_member, index));
  const double * value =
    (const double *)(untyped_value);
  *item = *value;
}

bool cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__rosidl_typesupport_introspection_c__resize_function__ExecuteTofuPrepare_Result__reached_joints(
  void * untyped_member, size_t size)
{
  rosidl_runtime_c__double__Sequence * member =
    (rosidl_runtime_c__double__Sequence *)(untyped_member);
  rosidl_runtime_c__double__Sequence__fini(member);
  return rosidl_runtime_c__double__Sequence__init(member, size);
}

static rosidl_typesupport_introspection_c__MessageMember cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Result_message_member_array[8] = {
  {
    "success",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_BOOLEAN,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result, success),  // bytes offset in struct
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
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result, message),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "error_code",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_INT32,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result, error_code),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "error_tag",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_STRING,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result, error_tag),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "stage_path",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_STRING,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result, stage_path),  // bytes offset in struct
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
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result, reached_tcp_pose),  // bytes offset in struct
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
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result, reached_joints),  // bytes offset in struct
    NULL,  // default value
    cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__rosidl_typesupport_introspection_c__size_function__ExecuteTofuPrepare_Result__reached_joints,  // size() function pointer
    cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__rosidl_typesupport_introspection_c__get_const_function__ExecuteTofuPrepare_Result__reached_joints,  // get_const(index) function pointer
    cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__rosidl_typesupport_introspection_c__get_function__ExecuteTofuPrepare_Result__reached_joints,  // get(index) function pointer
    cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__rosidl_typesupport_introspection_c__fetch_function__ExecuteTofuPrepare_Result__reached_joints,  // fetch(index, &value) function pointer
    cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__rosidl_typesupport_introspection_c__assign_function__ExecuteTofuPrepare_Result__reached_joints,  // assign(index, value) function pointer
    cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__rosidl_typesupport_introspection_c__resize_function__ExecuteTofuPrepare_Result__reached_joints  // resize(index) function pointer
  },
  {
    "position_error_mm",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result, position_error_mm),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Result_message_members = {
  "cuttofo_skill_interfaces__action",  // message namespace
  "ExecuteTofuPrepare_Result",  // message name
  8,  // number of fields
  sizeof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result),
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Result_message_member_array,  // message members
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Result_init_function,  // function to initialize message memory (memory has to be allocated)
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Result_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Result_message_type_support_handle = {
  0,
  &cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Result_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_cuttofo_skill_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_skill_interfaces, action, ExecuteTofuPrepare_Result)() {
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Result_message_member_array[5].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, geometry_msgs, msg, Pose)();
  if (!cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Result_message_type_support_handle.typesupport_identifier) {
    cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Result_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Result_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif

// already included above
// #include <stddef.h>
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__rosidl_typesupport_introspection_c.h"
// already included above
// #include "cuttofo_skill_interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
// already included above
// #include "rosidl_typesupport_introspection_c/field_types.h"
// already included above
// #include "rosidl_typesupport_introspection_c/identifier.h"
// already included above
// #include "rosidl_typesupport_introspection_c/message_introspection.h"
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__functions.h"
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__struct.h"


// Include directives for member types
// Member `current_stage`
// already included above
// #include "rosidl_runtime_c/string_functions.h"
// Member `current_joints`
// already included above
// #include "rosidl_runtime_c/primitives_sequence_functions.h"

#ifdef __cplusplus
extern "C"
{
#endif

void cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Feedback_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__init(message_memory);
}

void cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Feedback_fini_function(void * message_memory)
{
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__fini(message_memory);
}

size_t cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__rosidl_typesupport_introspection_c__size_function__ExecuteTofuPrepare_Feedback__current_joints(
  const void * untyped_member)
{
  const rosidl_runtime_c__double__Sequence * member =
    (const rosidl_runtime_c__double__Sequence *)(untyped_member);
  return member->size;
}

const void * cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__rosidl_typesupport_introspection_c__get_const_function__ExecuteTofuPrepare_Feedback__current_joints(
  const void * untyped_member, size_t index)
{
  const rosidl_runtime_c__double__Sequence * member =
    (const rosidl_runtime_c__double__Sequence *)(untyped_member);
  return &member->data[index];
}

void * cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__rosidl_typesupport_introspection_c__get_function__ExecuteTofuPrepare_Feedback__current_joints(
  void * untyped_member, size_t index)
{
  rosidl_runtime_c__double__Sequence * member =
    (rosidl_runtime_c__double__Sequence *)(untyped_member);
  return &member->data[index];
}

void cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__rosidl_typesupport_introspection_c__fetch_function__ExecuteTofuPrepare_Feedback__current_joints(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const double * item =
    ((const double *)
    cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__rosidl_typesupport_introspection_c__get_const_function__ExecuteTofuPrepare_Feedback__current_joints(untyped_member, index));
  double * value =
    (double *)(untyped_value);
  *value = *item;
}

void cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__rosidl_typesupport_introspection_c__assign_function__ExecuteTofuPrepare_Feedback__current_joints(
  void * untyped_member, size_t index, const void * untyped_value)
{
  double * item =
    ((double *)
    cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__rosidl_typesupport_introspection_c__get_function__ExecuteTofuPrepare_Feedback__current_joints(untyped_member, index));
  const double * value =
    (const double *)(untyped_value);
  *item = *value;
}

bool cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__rosidl_typesupport_introspection_c__resize_function__ExecuteTofuPrepare_Feedback__current_joints(
  void * untyped_member, size_t size)
{
  rosidl_runtime_c__double__Sequence * member =
    (rosidl_runtime_c__double__Sequence *)(untyped_member);
  rosidl_runtime_c__double__Sequence__fini(member);
  return rosidl_runtime_c__double__Sequence__init(member, size);
}

static rosidl_typesupport_introspection_c__MessageMember cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Feedback_message_member_array[3] = {
  {
    "current_stage",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_STRING,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback, current_stage),  // bytes offset in struct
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
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback, progress),  // bytes offset in struct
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
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback, current_joints),  // bytes offset in struct
    NULL,  // default value
    cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__rosidl_typesupport_introspection_c__size_function__ExecuteTofuPrepare_Feedback__current_joints,  // size() function pointer
    cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__rosidl_typesupport_introspection_c__get_const_function__ExecuteTofuPrepare_Feedback__current_joints,  // get_const(index) function pointer
    cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__rosidl_typesupport_introspection_c__get_function__ExecuteTofuPrepare_Feedback__current_joints,  // get(index) function pointer
    cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__rosidl_typesupport_introspection_c__fetch_function__ExecuteTofuPrepare_Feedback__current_joints,  // fetch(index, &value) function pointer
    cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__rosidl_typesupport_introspection_c__assign_function__ExecuteTofuPrepare_Feedback__current_joints,  // assign(index, value) function pointer
    cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__rosidl_typesupport_introspection_c__resize_function__ExecuteTofuPrepare_Feedback__current_joints  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Feedback_message_members = {
  "cuttofo_skill_interfaces__action",  // message namespace
  "ExecuteTofuPrepare_Feedback",  // message name
  3,  // number of fields
  sizeof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback),
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Feedback_message_member_array,  // message members
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Feedback_init_function,  // function to initialize message memory (memory has to be allocated)
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Feedback_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Feedback_message_type_support_handle = {
  0,
  &cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Feedback_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_cuttofo_skill_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_skill_interfaces, action, ExecuteTofuPrepare_Feedback)() {
  if (!cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Feedback_message_type_support_handle.typesupport_identifier) {
    cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Feedback_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_Feedback_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif

// already included above
// #include <stddef.h>
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__rosidl_typesupport_introspection_c.h"
// already included above
// #include "cuttofo_skill_interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
// already included above
// #include "rosidl_typesupport_introspection_c/field_types.h"
// already included above
// #include "rosidl_typesupport_introspection_c/identifier.h"
// already included above
// #include "rosidl_typesupport_introspection_c/message_introspection.h"
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__functions.h"
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__struct.h"


// Include directives for member types
// Member `goal_id`
#include "unique_identifier_msgs/msg/uuid.h"
// Member `goal_id`
#include "unique_identifier_msgs/msg/detail/uuid__rosidl_typesupport_introspection_c.h"
// Member `goal`
#include "cuttofo_skill_interfaces/action/execute_tofu_prepare.h"
// Member `goal`
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__rosidl_typesupport_introspection_c.h"

#ifdef __cplusplus
extern "C"
{
#endif

void cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_Request_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request__init(message_memory);
}

void cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_Request_fini_function(void * message_memory)
{
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request__fini(message_memory);
}

static rosidl_typesupport_introspection_c__MessageMember cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_Request_message_member_array[2] = {
  {
    "goal_id",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request, goal_id),  // bytes offset in struct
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
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request, goal),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_Request_message_members = {
  "cuttofo_skill_interfaces__action",  // message namespace
  "ExecuteTofuPrepare_SendGoal_Request",  // message name
  2,  // number of fields
  sizeof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request),
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_Request_message_member_array,  // message members
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_Request_init_function,  // function to initialize message memory (memory has to be allocated)
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_Request_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_Request_message_type_support_handle = {
  0,
  &cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_Request_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_cuttofo_skill_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_skill_interfaces, action, ExecuteTofuPrepare_SendGoal_Request)() {
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_Request_message_member_array[0].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, unique_identifier_msgs, msg, UUID)();
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_Request_message_member_array[1].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_skill_interfaces, action, ExecuteTofuPrepare_Goal)();
  if (!cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_Request_message_type_support_handle.typesupport_identifier) {
    cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_Request_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_Request_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif

// already included above
// #include <stddef.h>
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__rosidl_typesupport_introspection_c.h"
// already included above
// #include "cuttofo_skill_interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
// already included above
// #include "rosidl_typesupport_introspection_c/field_types.h"
// already included above
// #include "rosidl_typesupport_introspection_c/identifier.h"
// already included above
// #include "rosidl_typesupport_introspection_c/message_introspection.h"
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__functions.h"
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__struct.h"


// Include directives for member types
// Member `stamp`
#include "builtin_interfaces/msg/time.h"
// Member `stamp`
#include "builtin_interfaces/msg/detail/time__rosidl_typesupport_introspection_c.h"

#ifdef __cplusplus
extern "C"
{
#endif

void cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_Response_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response__init(message_memory);
}

void cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_Response_fini_function(void * message_memory)
{
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response__fini(message_memory);
}

static rosidl_typesupport_introspection_c__MessageMember cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_Response_message_member_array[2] = {
  {
    "accepted",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_BOOLEAN,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response, accepted),  // bytes offset in struct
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
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response, stamp),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_Response_message_members = {
  "cuttofo_skill_interfaces__action",  // message namespace
  "ExecuteTofuPrepare_SendGoal_Response",  // message name
  2,  // number of fields
  sizeof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response),
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_Response_message_member_array,  // message members
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_Response_init_function,  // function to initialize message memory (memory has to be allocated)
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_Response_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_Response_message_type_support_handle = {
  0,
  &cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_Response_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_cuttofo_skill_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_skill_interfaces, action, ExecuteTofuPrepare_SendGoal_Response)() {
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_Response_message_member_array[1].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, builtin_interfaces, msg, Time)();
  if (!cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_Response_message_type_support_handle.typesupport_identifier) {
    cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_Response_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_Response_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif

#include "rosidl_runtime_c/service_type_support_struct.h"
// already included above
// #include "cuttofo_skill_interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__rosidl_typesupport_introspection_c.h"
// already included above
// #include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/service_introspection.h"

// this is intentionally not const to allow initialization later to prevent an initialization race
static rosidl_typesupport_introspection_c__ServiceMembers cuttofo_skill_interfaces__action__detail__execute_tofu_prepare__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_service_members = {
  "cuttofo_skill_interfaces__action",  // service namespace
  "ExecuteTofuPrepare_SendGoal",  // service name
  // these two fields are initialized below on the first access
  NULL,  // request message
  // cuttofo_skill_interfaces__action__detail__execute_tofu_prepare__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_Request_message_type_support_handle,
  NULL  // response message
  // cuttofo_skill_interfaces__action__detail__execute_tofu_prepare__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_Response_message_type_support_handle
};

static rosidl_service_type_support_t cuttofo_skill_interfaces__action__detail__execute_tofu_prepare__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_service_type_support_handle = {
  0,
  &cuttofo_skill_interfaces__action__detail__execute_tofu_prepare__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_service_members,
  get_service_typesupport_handle_function,
};

// Forward declaration of request/response type support functions
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_skill_interfaces, action, ExecuteTofuPrepare_SendGoal_Request)();

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_skill_interfaces, action, ExecuteTofuPrepare_SendGoal_Response)();

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_cuttofo_skill_interfaces
const rosidl_service_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_skill_interfaces, action, ExecuteTofuPrepare_SendGoal)() {
  if (!cuttofo_skill_interfaces__action__detail__execute_tofu_prepare__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_service_type_support_handle.typesupport_identifier) {
    cuttofo_skill_interfaces__action__detail__execute_tofu_prepare__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_service_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  rosidl_typesupport_introspection_c__ServiceMembers * service_members =
    (rosidl_typesupport_introspection_c__ServiceMembers *)cuttofo_skill_interfaces__action__detail__execute_tofu_prepare__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_service_type_support_handle.data;

  if (!service_members->request_members_) {
    service_members->request_members_ =
      (const rosidl_typesupport_introspection_c__MessageMembers *)
      ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_skill_interfaces, action, ExecuteTofuPrepare_SendGoal_Request)()->data;
  }
  if (!service_members->response_members_) {
    service_members->response_members_ =
      (const rosidl_typesupport_introspection_c__MessageMembers *)
      ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_skill_interfaces, action, ExecuteTofuPrepare_SendGoal_Response)()->data;
  }

  return &cuttofo_skill_interfaces__action__detail__execute_tofu_prepare__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_SendGoal_service_type_support_handle;
}

// already included above
// #include <stddef.h>
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__rosidl_typesupport_introspection_c.h"
// already included above
// #include "cuttofo_skill_interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
// already included above
// #include "rosidl_typesupport_introspection_c/field_types.h"
// already included above
// #include "rosidl_typesupport_introspection_c/identifier.h"
// already included above
// #include "rosidl_typesupport_introspection_c/message_introspection.h"
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__functions.h"
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__struct.h"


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

void cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_Request_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request__init(message_memory);
}

void cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_Request_fini_function(void * message_memory)
{
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request__fini(message_memory);
}

static rosidl_typesupport_introspection_c__MessageMember cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_Request_message_member_array[1] = {
  {
    "goal_id",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request, goal_id),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_Request_message_members = {
  "cuttofo_skill_interfaces__action",  // message namespace
  "ExecuteTofuPrepare_GetResult_Request",  // message name
  1,  // number of fields
  sizeof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request),
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_Request_message_member_array,  // message members
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_Request_init_function,  // function to initialize message memory (memory has to be allocated)
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_Request_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_Request_message_type_support_handle = {
  0,
  &cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_Request_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_cuttofo_skill_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_skill_interfaces, action, ExecuteTofuPrepare_GetResult_Request)() {
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_Request_message_member_array[0].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, unique_identifier_msgs, msg, UUID)();
  if (!cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_Request_message_type_support_handle.typesupport_identifier) {
    cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_Request_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_Request_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif

// already included above
// #include <stddef.h>
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__rosidl_typesupport_introspection_c.h"
// already included above
// #include "cuttofo_skill_interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
// already included above
// #include "rosidl_typesupport_introspection_c/field_types.h"
// already included above
// #include "rosidl_typesupport_introspection_c/identifier.h"
// already included above
// #include "rosidl_typesupport_introspection_c/message_introspection.h"
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__functions.h"
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__struct.h"


// Include directives for member types
// Member `result`
// already included above
// #include "cuttofo_skill_interfaces/action/execute_tofu_prepare.h"
// Member `result`
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__rosidl_typesupport_introspection_c.h"

#ifdef __cplusplus
extern "C"
{
#endif

void cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_Response_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response__init(message_memory);
}

void cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_Response_fini_function(void * message_memory)
{
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response__fini(message_memory);
}

static rosidl_typesupport_introspection_c__MessageMember cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_Response_message_member_array[2] = {
  {
    "status",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_INT8,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response, status),  // bytes offset in struct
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
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response, result),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_Response_message_members = {
  "cuttofo_skill_interfaces__action",  // message namespace
  "ExecuteTofuPrepare_GetResult_Response",  // message name
  2,  // number of fields
  sizeof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response),
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_Response_message_member_array,  // message members
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_Response_init_function,  // function to initialize message memory (memory has to be allocated)
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_Response_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_Response_message_type_support_handle = {
  0,
  &cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_Response_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_cuttofo_skill_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_skill_interfaces, action, ExecuteTofuPrepare_GetResult_Response)() {
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_Response_message_member_array[1].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_skill_interfaces, action, ExecuteTofuPrepare_Result)();
  if (!cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_Response_message_type_support_handle.typesupport_identifier) {
    cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_Response_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_Response_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif

// already included above
// #include "rosidl_runtime_c/service_type_support_struct.h"
// already included above
// #include "cuttofo_skill_interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__rosidl_typesupport_introspection_c.h"
// already included above
// #include "rosidl_typesupport_introspection_c/identifier.h"
// already included above
// #include "rosidl_typesupport_introspection_c/service_introspection.h"

// this is intentionally not const to allow initialization later to prevent an initialization race
static rosidl_typesupport_introspection_c__ServiceMembers cuttofo_skill_interfaces__action__detail__execute_tofu_prepare__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_service_members = {
  "cuttofo_skill_interfaces__action",  // service namespace
  "ExecuteTofuPrepare_GetResult",  // service name
  // these two fields are initialized below on the first access
  NULL,  // request message
  // cuttofo_skill_interfaces__action__detail__execute_tofu_prepare__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_Request_message_type_support_handle,
  NULL  // response message
  // cuttofo_skill_interfaces__action__detail__execute_tofu_prepare__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_Response_message_type_support_handle
};

static rosidl_service_type_support_t cuttofo_skill_interfaces__action__detail__execute_tofu_prepare__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_service_type_support_handle = {
  0,
  &cuttofo_skill_interfaces__action__detail__execute_tofu_prepare__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_service_members,
  get_service_typesupport_handle_function,
};

// Forward declaration of request/response type support functions
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_skill_interfaces, action, ExecuteTofuPrepare_GetResult_Request)();

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_skill_interfaces, action, ExecuteTofuPrepare_GetResult_Response)();

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_cuttofo_skill_interfaces
const rosidl_service_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_skill_interfaces, action, ExecuteTofuPrepare_GetResult)() {
  if (!cuttofo_skill_interfaces__action__detail__execute_tofu_prepare__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_service_type_support_handle.typesupport_identifier) {
    cuttofo_skill_interfaces__action__detail__execute_tofu_prepare__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_service_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  rosidl_typesupport_introspection_c__ServiceMembers * service_members =
    (rosidl_typesupport_introspection_c__ServiceMembers *)cuttofo_skill_interfaces__action__detail__execute_tofu_prepare__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_service_type_support_handle.data;

  if (!service_members->request_members_) {
    service_members->request_members_ =
      (const rosidl_typesupport_introspection_c__MessageMembers *)
      ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_skill_interfaces, action, ExecuteTofuPrepare_GetResult_Request)()->data;
  }
  if (!service_members->response_members_) {
    service_members->response_members_ =
      (const rosidl_typesupport_introspection_c__MessageMembers *)
      ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_skill_interfaces, action, ExecuteTofuPrepare_GetResult_Response)()->data;
  }

  return &cuttofo_skill_interfaces__action__detail__execute_tofu_prepare__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_GetResult_service_type_support_handle;
}

// already included above
// #include <stddef.h>
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__rosidl_typesupport_introspection_c.h"
// already included above
// #include "cuttofo_skill_interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
// already included above
// #include "rosidl_typesupport_introspection_c/field_types.h"
// already included above
// #include "rosidl_typesupport_introspection_c/identifier.h"
// already included above
// #include "rosidl_typesupport_introspection_c/message_introspection.h"
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__functions.h"
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__struct.h"


// Include directives for member types
// Member `goal_id`
// already included above
// #include "unique_identifier_msgs/msg/uuid.h"
// Member `goal_id`
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__rosidl_typesupport_introspection_c.h"
// Member `feedback`
// already included above
// #include "cuttofo_skill_interfaces/action/execute_tofu_prepare.h"
// Member `feedback`
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__rosidl_typesupport_introspection_c.h"

#ifdef __cplusplus
extern "C"
{
#endif

void cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_FeedbackMessage_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage__init(message_memory);
}

void cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_FeedbackMessage_fini_function(void * message_memory)
{
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage__fini(message_memory);
}

static rosidl_typesupport_introspection_c__MessageMember cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_FeedbackMessage_message_member_array[2] = {
  {
    "goal_id",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage, goal_id),  // bytes offset in struct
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
    offsetof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage, feedback),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_FeedbackMessage_message_members = {
  "cuttofo_skill_interfaces__action",  // message namespace
  "ExecuteTofuPrepare_FeedbackMessage",  // message name
  2,  // number of fields
  sizeof(cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage),
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_FeedbackMessage_message_member_array,  // message members
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_FeedbackMessage_init_function,  // function to initialize message memory (memory has to be allocated)
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_FeedbackMessage_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_FeedbackMessage_message_type_support_handle = {
  0,
  &cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_FeedbackMessage_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_cuttofo_skill_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_skill_interfaces, action, ExecuteTofuPrepare_FeedbackMessage)() {
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_FeedbackMessage_message_member_array[0].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, unique_identifier_msgs, msg, UUID)();
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_FeedbackMessage_message_member_array[1].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, cuttofo_skill_interfaces, action, ExecuteTofuPrepare_Feedback)();
  if (!cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_FeedbackMessage_message_type_support_handle.typesupport_identifier) {
    cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_FeedbackMessage_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage__rosidl_typesupport_introspection_c__ExecuteTofuPrepare_FeedbackMessage_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif
