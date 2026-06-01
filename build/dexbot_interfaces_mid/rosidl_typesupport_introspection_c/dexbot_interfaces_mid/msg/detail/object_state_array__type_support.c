// generated from rosidl_typesupport_introspection_c/resource/idl__type_support.c.em
// with input from dexbot_interfaces_mid:msg/ObjectStateArray.idl
// generated code does not contain a copyright notice

#include <stddef.h>
#include "dexbot_interfaces_mid/msg/detail/object_state_array__rosidl_typesupport_introspection_c.h"
#include "dexbot_interfaces_mid/msg/rosidl_typesupport_introspection_c__visibility_control.h"
#include "rosidl_typesupport_introspection_c/field_types.h"
#include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/message_introspection.h"
#include "dexbot_interfaces_mid/msg/detail/object_state_array__functions.h"
#include "dexbot_interfaces_mid/msg/detail/object_state_array__struct.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/header.h"
// Member `header`
#include "std_msgs/msg/detail/header__rosidl_typesupport_introspection_c.h"
// Member `objects`
#include "dexbot_interfaces_mid/msg/object_state.h"
// Member `objects`
#include "dexbot_interfaces_mid/msg/detail/object_state__rosidl_typesupport_introspection_c.h"

#ifdef __cplusplus
extern "C"
{
#endif

void dexbot_interfaces_mid__msg__ObjectStateArray__rosidl_typesupport_introspection_c__ObjectStateArray_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  dexbot_interfaces_mid__msg__ObjectStateArray__init(message_memory);
}

void dexbot_interfaces_mid__msg__ObjectStateArray__rosidl_typesupport_introspection_c__ObjectStateArray_fini_function(void * message_memory)
{
  dexbot_interfaces_mid__msg__ObjectStateArray__fini(message_memory);
}

size_t dexbot_interfaces_mid__msg__ObjectStateArray__rosidl_typesupport_introspection_c__size_function__ObjectStateArray__objects(
  const void * untyped_member)
{
  const dexbot_interfaces_mid__msg__ObjectState__Sequence * member =
    (const dexbot_interfaces_mid__msg__ObjectState__Sequence *)(untyped_member);
  return member->size;
}

const void * dexbot_interfaces_mid__msg__ObjectStateArray__rosidl_typesupport_introspection_c__get_const_function__ObjectStateArray__objects(
  const void * untyped_member, size_t index)
{
  const dexbot_interfaces_mid__msg__ObjectState__Sequence * member =
    (const dexbot_interfaces_mid__msg__ObjectState__Sequence *)(untyped_member);
  return &member->data[index];
}

void * dexbot_interfaces_mid__msg__ObjectStateArray__rosidl_typesupport_introspection_c__get_function__ObjectStateArray__objects(
  void * untyped_member, size_t index)
{
  dexbot_interfaces_mid__msg__ObjectState__Sequence * member =
    (dexbot_interfaces_mid__msg__ObjectState__Sequence *)(untyped_member);
  return &member->data[index];
}

void dexbot_interfaces_mid__msg__ObjectStateArray__rosidl_typesupport_introspection_c__fetch_function__ObjectStateArray__objects(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const dexbot_interfaces_mid__msg__ObjectState * item =
    ((const dexbot_interfaces_mid__msg__ObjectState *)
    dexbot_interfaces_mid__msg__ObjectStateArray__rosidl_typesupport_introspection_c__get_const_function__ObjectStateArray__objects(untyped_member, index));
  dexbot_interfaces_mid__msg__ObjectState * value =
    (dexbot_interfaces_mid__msg__ObjectState *)(untyped_value);
  *value = *item;
}

void dexbot_interfaces_mid__msg__ObjectStateArray__rosidl_typesupport_introspection_c__assign_function__ObjectStateArray__objects(
  void * untyped_member, size_t index, const void * untyped_value)
{
  dexbot_interfaces_mid__msg__ObjectState * item =
    ((dexbot_interfaces_mid__msg__ObjectState *)
    dexbot_interfaces_mid__msg__ObjectStateArray__rosidl_typesupport_introspection_c__get_function__ObjectStateArray__objects(untyped_member, index));
  const dexbot_interfaces_mid__msg__ObjectState * value =
    (const dexbot_interfaces_mid__msg__ObjectState *)(untyped_value);
  *item = *value;
}

bool dexbot_interfaces_mid__msg__ObjectStateArray__rosidl_typesupport_introspection_c__resize_function__ObjectStateArray__objects(
  void * untyped_member, size_t size)
{
  dexbot_interfaces_mid__msg__ObjectState__Sequence * member =
    (dexbot_interfaces_mid__msg__ObjectState__Sequence *)(untyped_member);
  dexbot_interfaces_mid__msg__ObjectState__Sequence__fini(member);
  return dexbot_interfaces_mid__msg__ObjectState__Sequence__init(member, size);
}

static rosidl_typesupport_introspection_c__MessageMember dexbot_interfaces_mid__msg__ObjectStateArray__rosidl_typesupport_introspection_c__ObjectStateArray_message_member_array[2] = {
  {
    "header",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_mid__msg__ObjectStateArray, header),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "objects",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    true,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_mid__msg__ObjectStateArray, objects),  // bytes offset in struct
    NULL,  // default value
    dexbot_interfaces_mid__msg__ObjectStateArray__rosidl_typesupport_introspection_c__size_function__ObjectStateArray__objects,  // size() function pointer
    dexbot_interfaces_mid__msg__ObjectStateArray__rosidl_typesupport_introspection_c__get_const_function__ObjectStateArray__objects,  // get_const(index) function pointer
    dexbot_interfaces_mid__msg__ObjectStateArray__rosidl_typesupport_introspection_c__get_function__ObjectStateArray__objects,  // get(index) function pointer
    dexbot_interfaces_mid__msg__ObjectStateArray__rosidl_typesupport_introspection_c__fetch_function__ObjectStateArray__objects,  // fetch(index, &value) function pointer
    dexbot_interfaces_mid__msg__ObjectStateArray__rosidl_typesupport_introspection_c__assign_function__ObjectStateArray__objects,  // assign(index, value) function pointer
    dexbot_interfaces_mid__msg__ObjectStateArray__rosidl_typesupport_introspection_c__resize_function__ObjectStateArray__objects  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers dexbot_interfaces_mid__msg__ObjectStateArray__rosidl_typesupport_introspection_c__ObjectStateArray_message_members = {
  "dexbot_interfaces_mid__msg",  // message namespace
  "ObjectStateArray",  // message name
  2,  // number of fields
  sizeof(dexbot_interfaces_mid__msg__ObjectStateArray),
  dexbot_interfaces_mid__msg__ObjectStateArray__rosidl_typesupport_introspection_c__ObjectStateArray_message_member_array,  // message members
  dexbot_interfaces_mid__msg__ObjectStateArray__rosidl_typesupport_introspection_c__ObjectStateArray_init_function,  // function to initialize message memory (memory has to be allocated)
  dexbot_interfaces_mid__msg__ObjectStateArray__rosidl_typesupport_introspection_c__ObjectStateArray_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t dexbot_interfaces_mid__msg__ObjectStateArray__rosidl_typesupport_introspection_c__ObjectStateArray_message_type_support_handle = {
  0,
  &dexbot_interfaces_mid__msg__ObjectStateArray__rosidl_typesupport_introspection_c__ObjectStateArray_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_dexbot_interfaces_mid
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_mid, msg, ObjectStateArray)() {
  dexbot_interfaces_mid__msg__ObjectStateArray__rosidl_typesupport_introspection_c__ObjectStateArray_message_member_array[0].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, std_msgs, msg, Header)();
  dexbot_interfaces_mid__msg__ObjectStateArray__rosidl_typesupport_introspection_c__ObjectStateArray_message_member_array[1].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_mid, msg, ObjectState)();
  if (!dexbot_interfaces_mid__msg__ObjectStateArray__rosidl_typesupport_introspection_c__ObjectStateArray_message_type_support_handle.typesupport_identifier) {
    dexbot_interfaces_mid__msg__ObjectStateArray__rosidl_typesupport_introspection_c__ObjectStateArray_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &dexbot_interfaces_mid__msg__ObjectStateArray__rosidl_typesupport_introspection_c__ObjectStateArray_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif
