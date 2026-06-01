// generated from rosidl_typesupport_introspection_c/resource/idl__type_support.c.em
// with input from dexbot_interfaces_low:srv/HandGetSnapshot.idl
// generated code does not contain a copyright notice

#include <stddef.h>
#include "dexbot_interfaces_low/srv/detail/hand_get_snapshot__rosidl_typesupport_introspection_c.h"
#include "dexbot_interfaces_low/msg/rosidl_typesupport_introspection_c__visibility_control.h"
#include "rosidl_typesupport_introspection_c/field_types.h"
#include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/message_introspection.h"
#include "dexbot_interfaces_low/srv/detail/hand_get_snapshot__functions.h"
#include "dexbot_interfaces_low/srv/detail/hand_get_snapshot__struct.h"


#ifdef __cplusplus
extern "C"
{
#endif

void dexbot_interfaces_low__srv__HandGetSnapshot_Request__rosidl_typesupport_introspection_c__HandGetSnapshot_Request_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  dexbot_interfaces_low__srv__HandGetSnapshot_Request__init(message_memory);
}

void dexbot_interfaces_low__srv__HandGetSnapshot_Request__rosidl_typesupport_introspection_c__HandGetSnapshot_Request_fini_function(void * message_memory)
{
  dexbot_interfaces_low__srv__HandGetSnapshot_Request__fini(message_memory);
}

static rosidl_typesupport_introspection_c__MessageMember dexbot_interfaces_low__srv__HandGetSnapshot_Request__rosidl_typesupport_introspection_c__HandGetSnapshot_Request_message_member_array[1] = {
  {
    "structure_needs_at_least_one_member",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_UINT8,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__HandGetSnapshot_Request, structure_needs_at_least_one_member),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers dexbot_interfaces_low__srv__HandGetSnapshot_Request__rosidl_typesupport_introspection_c__HandGetSnapshot_Request_message_members = {
  "dexbot_interfaces_low__srv",  // message namespace
  "HandGetSnapshot_Request",  // message name
  1,  // number of fields
  sizeof(dexbot_interfaces_low__srv__HandGetSnapshot_Request),
  dexbot_interfaces_low__srv__HandGetSnapshot_Request__rosidl_typesupport_introspection_c__HandGetSnapshot_Request_message_member_array,  // message members
  dexbot_interfaces_low__srv__HandGetSnapshot_Request__rosidl_typesupport_introspection_c__HandGetSnapshot_Request_init_function,  // function to initialize message memory (memory has to be allocated)
  dexbot_interfaces_low__srv__HandGetSnapshot_Request__rosidl_typesupport_introspection_c__HandGetSnapshot_Request_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t dexbot_interfaces_low__srv__HandGetSnapshot_Request__rosidl_typesupport_introspection_c__HandGetSnapshot_Request_message_type_support_handle = {
  0,
  &dexbot_interfaces_low__srv__HandGetSnapshot_Request__rosidl_typesupport_introspection_c__HandGetSnapshot_Request_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_dexbot_interfaces_low
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_low, srv, HandGetSnapshot_Request)() {
  if (!dexbot_interfaces_low__srv__HandGetSnapshot_Request__rosidl_typesupport_introspection_c__HandGetSnapshot_Request_message_type_support_handle.typesupport_identifier) {
    dexbot_interfaces_low__srv__HandGetSnapshot_Request__rosidl_typesupport_introspection_c__HandGetSnapshot_Request_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &dexbot_interfaces_low__srv__HandGetSnapshot_Request__rosidl_typesupport_introspection_c__HandGetSnapshot_Request_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif

// already included above
// #include <stddef.h>
// already included above
// #include "dexbot_interfaces_low/srv/detail/hand_get_snapshot__rosidl_typesupport_introspection_c.h"
// already included above
// #include "dexbot_interfaces_low/msg/rosidl_typesupport_introspection_c__visibility_control.h"
// already included above
// #include "rosidl_typesupport_introspection_c/field_types.h"
// already included above
// #include "rosidl_typesupport_introspection_c/identifier.h"
// already included above
// #include "rosidl_typesupport_introspection_c/message_introspection.h"
// already included above
// #include "dexbot_interfaces_low/srv/detail/hand_get_snapshot__functions.h"
// already included above
// #include "dexbot_interfaces_low/srv/detail/hand_get_snapshot__struct.h"


// Include directives for member types
// Member `message`
// Member `model`
// Member `side`
#include "rosidl_runtime_c/string_functions.h"
// Member `angle_pct`
// Member `angle_u8`
// Member `speed_pct`
// Member `speed_u8`
// Member `torque_pct`
// Member `torque_u8`
// Member `force_thumb_u8`
// Member `force_index_u8`
// Member `force_middle_u8`
// Member `force_ring_u8`
// Member `force_pinky_u8`
#include "rosidl_runtime_c/primitives_sequence_functions.h"

#ifdef __cplusplus
extern "C"
{
#endif

void dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__HandGetSnapshot_Response_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  dexbot_interfaces_low__srv__HandGetSnapshot_Response__init(message_memory);
}

void dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__HandGetSnapshot_Response_fini_function(void * message_memory)
{
  dexbot_interfaces_low__srv__HandGetSnapshot_Response__fini(message_memory);
}

size_t dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__size_function__HandGetSnapshot_Response__angle_pct(
  const void * untyped_member)
{
  const rosidl_runtime_c__double__Sequence * member =
    (const rosidl_runtime_c__double__Sequence *)(untyped_member);
  return member->size;
}

const void * dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__angle_pct(
  const void * untyped_member, size_t index)
{
  const rosidl_runtime_c__double__Sequence * member =
    (const rosidl_runtime_c__double__Sequence *)(untyped_member);
  return &member->data[index];
}

void * dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__angle_pct(
  void * untyped_member, size_t index)
{
  rosidl_runtime_c__double__Sequence * member =
    (rosidl_runtime_c__double__Sequence *)(untyped_member);
  return &member->data[index];
}

void dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__fetch_function__HandGetSnapshot_Response__angle_pct(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const double * item =
    ((const double *)
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__angle_pct(untyped_member, index));
  double * value =
    (double *)(untyped_value);
  *value = *item;
}

void dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__assign_function__HandGetSnapshot_Response__angle_pct(
  void * untyped_member, size_t index, const void * untyped_value)
{
  double * item =
    ((double *)
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__angle_pct(untyped_member, index));
  const double * value =
    (const double *)(untyped_value);
  *item = *value;
}

bool dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__resize_function__HandGetSnapshot_Response__angle_pct(
  void * untyped_member, size_t size)
{
  rosidl_runtime_c__double__Sequence * member =
    (rosidl_runtime_c__double__Sequence *)(untyped_member);
  rosidl_runtime_c__double__Sequence__fini(member);
  return rosidl_runtime_c__double__Sequence__init(member, size);
}

size_t dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__size_function__HandGetSnapshot_Response__angle_u8(
  const void * untyped_member)
{
  const rosidl_runtime_c__uint8__Sequence * member =
    (const rosidl_runtime_c__uint8__Sequence *)(untyped_member);
  return member->size;
}

const void * dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__angle_u8(
  const void * untyped_member, size_t index)
{
  const rosidl_runtime_c__uint8__Sequence * member =
    (const rosidl_runtime_c__uint8__Sequence *)(untyped_member);
  return &member->data[index];
}

void * dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__angle_u8(
  void * untyped_member, size_t index)
{
  rosidl_runtime_c__uint8__Sequence * member =
    (rosidl_runtime_c__uint8__Sequence *)(untyped_member);
  return &member->data[index];
}

void dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__fetch_function__HandGetSnapshot_Response__angle_u8(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const uint8_t * item =
    ((const uint8_t *)
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__angle_u8(untyped_member, index));
  uint8_t * value =
    (uint8_t *)(untyped_value);
  *value = *item;
}

void dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__assign_function__HandGetSnapshot_Response__angle_u8(
  void * untyped_member, size_t index, const void * untyped_value)
{
  uint8_t * item =
    ((uint8_t *)
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__angle_u8(untyped_member, index));
  const uint8_t * value =
    (const uint8_t *)(untyped_value);
  *item = *value;
}

bool dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__resize_function__HandGetSnapshot_Response__angle_u8(
  void * untyped_member, size_t size)
{
  rosidl_runtime_c__uint8__Sequence * member =
    (rosidl_runtime_c__uint8__Sequence *)(untyped_member);
  rosidl_runtime_c__uint8__Sequence__fini(member);
  return rosidl_runtime_c__uint8__Sequence__init(member, size);
}

size_t dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__size_function__HandGetSnapshot_Response__speed_pct(
  const void * untyped_member)
{
  const rosidl_runtime_c__double__Sequence * member =
    (const rosidl_runtime_c__double__Sequence *)(untyped_member);
  return member->size;
}

const void * dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__speed_pct(
  const void * untyped_member, size_t index)
{
  const rosidl_runtime_c__double__Sequence * member =
    (const rosidl_runtime_c__double__Sequence *)(untyped_member);
  return &member->data[index];
}

void * dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__speed_pct(
  void * untyped_member, size_t index)
{
  rosidl_runtime_c__double__Sequence * member =
    (rosidl_runtime_c__double__Sequence *)(untyped_member);
  return &member->data[index];
}

void dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__fetch_function__HandGetSnapshot_Response__speed_pct(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const double * item =
    ((const double *)
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__speed_pct(untyped_member, index));
  double * value =
    (double *)(untyped_value);
  *value = *item;
}

void dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__assign_function__HandGetSnapshot_Response__speed_pct(
  void * untyped_member, size_t index, const void * untyped_value)
{
  double * item =
    ((double *)
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__speed_pct(untyped_member, index));
  const double * value =
    (const double *)(untyped_value);
  *item = *value;
}

bool dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__resize_function__HandGetSnapshot_Response__speed_pct(
  void * untyped_member, size_t size)
{
  rosidl_runtime_c__double__Sequence * member =
    (rosidl_runtime_c__double__Sequence *)(untyped_member);
  rosidl_runtime_c__double__Sequence__fini(member);
  return rosidl_runtime_c__double__Sequence__init(member, size);
}

size_t dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__size_function__HandGetSnapshot_Response__speed_u8(
  const void * untyped_member)
{
  const rosidl_runtime_c__uint8__Sequence * member =
    (const rosidl_runtime_c__uint8__Sequence *)(untyped_member);
  return member->size;
}

const void * dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__speed_u8(
  const void * untyped_member, size_t index)
{
  const rosidl_runtime_c__uint8__Sequence * member =
    (const rosidl_runtime_c__uint8__Sequence *)(untyped_member);
  return &member->data[index];
}

void * dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__speed_u8(
  void * untyped_member, size_t index)
{
  rosidl_runtime_c__uint8__Sequence * member =
    (rosidl_runtime_c__uint8__Sequence *)(untyped_member);
  return &member->data[index];
}

void dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__fetch_function__HandGetSnapshot_Response__speed_u8(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const uint8_t * item =
    ((const uint8_t *)
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__speed_u8(untyped_member, index));
  uint8_t * value =
    (uint8_t *)(untyped_value);
  *value = *item;
}

void dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__assign_function__HandGetSnapshot_Response__speed_u8(
  void * untyped_member, size_t index, const void * untyped_value)
{
  uint8_t * item =
    ((uint8_t *)
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__speed_u8(untyped_member, index));
  const uint8_t * value =
    (const uint8_t *)(untyped_value);
  *item = *value;
}

bool dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__resize_function__HandGetSnapshot_Response__speed_u8(
  void * untyped_member, size_t size)
{
  rosidl_runtime_c__uint8__Sequence * member =
    (rosidl_runtime_c__uint8__Sequence *)(untyped_member);
  rosidl_runtime_c__uint8__Sequence__fini(member);
  return rosidl_runtime_c__uint8__Sequence__init(member, size);
}

size_t dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__size_function__HandGetSnapshot_Response__torque_pct(
  const void * untyped_member)
{
  const rosidl_runtime_c__double__Sequence * member =
    (const rosidl_runtime_c__double__Sequence *)(untyped_member);
  return member->size;
}

const void * dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__torque_pct(
  const void * untyped_member, size_t index)
{
  const rosidl_runtime_c__double__Sequence * member =
    (const rosidl_runtime_c__double__Sequence *)(untyped_member);
  return &member->data[index];
}

void * dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__torque_pct(
  void * untyped_member, size_t index)
{
  rosidl_runtime_c__double__Sequence * member =
    (rosidl_runtime_c__double__Sequence *)(untyped_member);
  return &member->data[index];
}

void dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__fetch_function__HandGetSnapshot_Response__torque_pct(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const double * item =
    ((const double *)
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__torque_pct(untyped_member, index));
  double * value =
    (double *)(untyped_value);
  *value = *item;
}

void dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__assign_function__HandGetSnapshot_Response__torque_pct(
  void * untyped_member, size_t index, const void * untyped_value)
{
  double * item =
    ((double *)
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__torque_pct(untyped_member, index));
  const double * value =
    (const double *)(untyped_value);
  *item = *value;
}

bool dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__resize_function__HandGetSnapshot_Response__torque_pct(
  void * untyped_member, size_t size)
{
  rosidl_runtime_c__double__Sequence * member =
    (rosidl_runtime_c__double__Sequence *)(untyped_member);
  rosidl_runtime_c__double__Sequence__fini(member);
  return rosidl_runtime_c__double__Sequence__init(member, size);
}

size_t dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__size_function__HandGetSnapshot_Response__torque_u8(
  const void * untyped_member)
{
  const rosidl_runtime_c__uint8__Sequence * member =
    (const rosidl_runtime_c__uint8__Sequence *)(untyped_member);
  return member->size;
}

const void * dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__torque_u8(
  const void * untyped_member, size_t index)
{
  const rosidl_runtime_c__uint8__Sequence * member =
    (const rosidl_runtime_c__uint8__Sequence *)(untyped_member);
  return &member->data[index];
}

void * dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__torque_u8(
  void * untyped_member, size_t index)
{
  rosidl_runtime_c__uint8__Sequence * member =
    (rosidl_runtime_c__uint8__Sequence *)(untyped_member);
  return &member->data[index];
}

void dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__fetch_function__HandGetSnapshot_Response__torque_u8(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const uint8_t * item =
    ((const uint8_t *)
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__torque_u8(untyped_member, index));
  uint8_t * value =
    (uint8_t *)(untyped_value);
  *value = *item;
}

void dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__assign_function__HandGetSnapshot_Response__torque_u8(
  void * untyped_member, size_t index, const void * untyped_value)
{
  uint8_t * item =
    ((uint8_t *)
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__torque_u8(untyped_member, index));
  const uint8_t * value =
    (const uint8_t *)(untyped_value);
  *item = *value;
}

bool dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__resize_function__HandGetSnapshot_Response__torque_u8(
  void * untyped_member, size_t size)
{
  rosidl_runtime_c__uint8__Sequence * member =
    (rosidl_runtime_c__uint8__Sequence *)(untyped_member);
  rosidl_runtime_c__uint8__Sequence__fini(member);
  return rosidl_runtime_c__uint8__Sequence__init(member, size);
}

size_t dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__size_function__HandGetSnapshot_Response__force_thumb_u8(
  const void * untyped_member)
{
  const rosidl_runtime_c__uint8__Sequence * member =
    (const rosidl_runtime_c__uint8__Sequence *)(untyped_member);
  return member->size;
}

const void * dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__force_thumb_u8(
  const void * untyped_member, size_t index)
{
  const rosidl_runtime_c__uint8__Sequence * member =
    (const rosidl_runtime_c__uint8__Sequence *)(untyped_member);
  return &member->data[index];
}

void * dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__force_thumb_u8(
  void * untyped_member, size_t index)
{
  rosidl_runtime_c__uint8__Sequence * member =
    (rosidl_runtime_c__uint8__Sequence *)(untyped_member);
  return &member->data[index];
}

void dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__fetch_function__HandGetSnapshot_Response__force_thumb_u8(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const uint8_t * item =
    ((const uint8_t *)
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__force_thumb_u8(untyped_member, index));
  uint8_t * value =
    (uint8_t *)(untyped_value);
  *value = *item;
}

void dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__assign_function__HandGetSnapshot_Response__force_thumb_u8(
  void * untyped_member, size_t index, const void * untyped_value)
{
  uint8_t * item =
    ((uint8_t *)
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__force_thumb_u8(untyped_member, index));
  const uint8_t * value =
    (const uint8_t *)(untyped_value);
  *item = *value;
}

bool dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__resize_function__HandGetSnapshot_Response__force_thumb_u8(
  void * untyped_member, size_t size)
{
  rosidl_runtime_c__uint8__Sequence * member =
    (rosidl_runtime_c__uint8__Sequence *)(untyped_member);
  rosidl_runtime_c__uint8__Sequence__fini(member);
  return rosidl_runtime_c__uint8__Sequence__init(member, size);
}

size_t dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__size_function__HandGetSnapshot_Response__force_index_u8(
  const void * untyped_member)
{
  const rosidl_runtime_c__uint8__Sequence * member =
    (const rosidl_runtime_c__uint8__Sequence *)(untyped_member);
  return member->size;
}

const void * dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__force_index_u8(
  const void * untyped_member, size_t index)
{
  const rosidl_runtime_c__uint8__Sequence * member =
    (const rosidl_runtime_c__uint8__Sequence *)(untyped_member);
  return &member->data[index];
}

void * dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__force_index_u8(
  void * untyped_member, size_t index)
{
  rosidl_runtime_c__uint8__Sequence * member =
    (rosidl_runtime_c__uint8__Sequence *)(untyped_member);
  return &member->data[index];
}

void dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__fetch_function__HandGetSnapshot_Response__force_index_u8(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const uint8_t * item =
    ((const uint8_t *)
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__force_index_u8(untyped_member, index));
  uint8_t * value =
    (uint8_t *)(untyped_value);
  *value = *item;
}

void dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__assign_function__HandGetSnapshot_Response__force_index_u8(
  void * untyped_member, size_t index, const void * untyped_value)
{
  uint8_t * item =
    ((uint8_t *)
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__force_index_u8(untyped_member, index));
  const uint8_t * value =
    (const uint8_t *)(untyped_value);
  *item = *value;
}

bool dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__resize_function__HandGetSnapshot_Response__force_index_u8(
  void * untyped_member, size_t size)
{
  rosidl_runtime_c__uint8__Sequence * member =
    (rosidl_runtime_c__uint8__Sequence *)(untyped_member);
  rosidl_runtime_c__uint8__Sequence__fini(member);
  return rosidl_runtime_c__uint8__Sequence__init(member, size);
}

size_t dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__size_function__HandGetSnapshot_Response__force_middle_u8(
  const void * untyped_member)
{
  const rosidl_runtime_c__uint8__Sequence * member =
    (const rosidl_runtime_c__uint8__Sequence *)(untyped_member);
  return member->size;
}

const void * dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__force_middle_u8(
  const void * untyped_member, size_t index)
{
  const rosidl_runtime_c__uint8__Sequence * member =
    (const rosidl_runtime_c__uint8__Sequence *)(untyped_member);
  return &member->data[index];
}

void * dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__force_middle_u8(
  void * untyped_member, size_t index)
{
  rosidl_runtime_c__uint8__Sequence * member =
    (rosidl_runtime_c__uint8__Sequence *)(untyped_member);
  return &member->data[index];
}

void dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__fetch_function__HandGetSnapshot_Response__force_middle_u8(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const uint8_t * item =
    ((const uint8_t *)
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__force_middle_u8(untyped_member, index));
  uint8_t * value =
    (uint8_t *)(untyped_value);
  *value = *item;
}

void dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__assign_function__HandGetSnapshot_Response__force_middle_u8(
  void * untyped_member, size_t index, const void * untyped_value)
{
  uint8_t * item =
    ((uint8_t *)
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__force_middle_u8(untyped_member, index));
  const uint8_t * value =
    (const uint8_t *)(untyped_value);
  *item = *value;
}

bool dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__resize_function__HandGetSnapshot_Response__force_middle_u8(
  void * untyped_member, size_t size)
{
  rosidl_runtime_c__uint8__Sequence * member =
    (rosidl_runtime_c__uint8__Sequence *)(untyped_member);
  rosidl_runtime_c__uint8__Sequence__fini(member);
  return rosidl_runtime_c__uint8__Sequence__init(member, size);
}

size_t dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__size_function__HandGetSnapshot_Response__force_ring_u8(
  const void * untyped_member)
{
  const rosidl_runtime_c__uint8__Sequence * member =
    (const rosidl_runtime_c__uint8__Sequence *)(untyped_member);
  return member->size;
}

const void * dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__force_ring_u8(
  const void * untyped_member, size_t index)
{
  const rosidl_runtime_c__uint8__Sequence * member =
    (const rosidl_runtime_c__uint8__Sequence *)(untyped_member);
  return &member->data[index];
}

void * dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__force_ring_u8(
  void * untyped_member, size_t index)
{
  rosidl_runtime_c__uint8__Sequence * member =
    (rosidl_runtime_c__uint8__Sequence *)(untyped_member);
  return &member->data[index];
}

void dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__fetch_function__HandGetSnapshot_Response__force_ring_u8(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const uint8_t * item =
    ((const uint8_t *)
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__force_ring_u8(untyped_member, index));
  uint8_t * value =
    (uint8_t *)(untyped_value);
  *value = *item;
}

void dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__assign_function__HandGetSnapshot_Response__force_ring_u8(
  void * untyped_member, size_t index, const void * untyped_value)
{
  uint8_t * item =
    ((uint8_t *)
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__force_ring_u8(untyped_member, index));
  const uint8_t * value =
    (const uint8_t *)(untyped_value);
  *item = *value;
}

bool dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__resize_function__HandGetSnapshot_Response__force_ring_u8(
  void * untyped_member, size_t size)
{
  rosidl_runtime_c__uint8__Sequence * member =
    (rosidl_runtime_c__uint8__Sequence *)(untyped_member);
  rosidl_runtime_c__uint8__Sequence__fini(member);
  return rosidl_runtime_c__uint8__Sequence__init(member, size);
}

size_t dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__size_function__HandGetSnapshot_Response__force_pinky_u8(
  const void * untyped_member)
{
  const rosidl_runtime_c__uint8__Sequence * member =
    (const rosidl_runtime_c__uint8__Sequence *)(untyped_member);
  return member->size;
}

const void * dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__force_pinky_u8(
  const void * untyped_member, size_t index)
{
  const rosidl_runtime_c__uint8__Sequence * member =
    (const rosidl_runtime_c__uint8__Sequence *)(untyped_member);
  return &member->data[index];
}

void * dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__force_pinky_u8(
  void * untyped_member, size_t index)
{
  rosidl_runtime_c__uint8__Sequence * member =
    (rosidl_runtime_c__uint8__Sequence *)(untyped_member);
  return &member->data[index];
}

void dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__fetch_function__HandGetSnapshot_Response__force_pinky_u8(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const uint8_t * item =
    ((const uint8_t *)
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__force_pinky_u8(untyped_member, index));
  uint8_t * value =
    (uint8_t *)(untyped_value);
  *value = *item;
}

void dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__assign_function__HandGetSnapshot_Response__force_pinky_u8(
  void * untyped_member, size_t index, const void * untyped_value)
{
  uint8_t * item =
    ((uint8_t *)
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__force_pinky_u8(untyped_member, index));
  const uint8_t * value =
    (const uint8_t *)(untyped_value);
  *item = *value;
}

bool dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__resize_function__HandGetSnapshot_Response__force_pinky_u8(
  void * untyped_member, size_t size)
{
  rosidl_runtime_c__uint8__Sequence * member =
    (rosidl_runtime_c__uint8__Sequence *)(untyped_member);
  rosidl_runtime_c__uint8__Sequence__fini(member);
  return rosidl_runtime_c__uint8__Sequence__init(member, size);
}

static rosidl_typesupport_introspection_c__MessageMember dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__HandGetSnapshot_Response_message_member_array[18] = {
  {
    "success",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_BOOLEAN,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__HandGetSnapshot_Response, success),  // bytes offset in struct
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
    offsetof(dexbot_interfaces_low__srv__HandGetSnapshot_Response, message),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "timestamp",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__HandGetSnapshot_Response, timestamp),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "model",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_STRING,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__HandGetSnapshot_Response, model),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "side",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_STRING,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__HandGetSnapshot_Response, side),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "angle_pct",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    true,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__HandGetSnapshot_Response, angle_pct),  // bytes offset in struct
    NULL,  // default value
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__size_function__HandGetSnapshot_Response__angle_pct,  // size() function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__angle_pct,  // get_const(index) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__angle_pct,  // get(index) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__fetch_function__HandGetSnapshot_Response__angle_pct,  // fetch(index, &value) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__assign_function__HandGetSnapshot_Response__angle_pct,  // assign(index, value) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__resize_function__HandGetSnapshot_Response__angle_pct  // resize(index) function pointer
  },
  {
    "angle_u8",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_UINT8,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    true,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__HandGetSnapshot_Response, angle_u8),  // bytes offset in struct
    NULL,  // default value
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__size_function__HandGetSnapshot_Response__angle_u8,  // size() function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__angle_u8,  // get_const(index) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__angle_u8,  // get(index) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__fetch_function__HandGetSnapshot_Response__angle_u8,  // fetch(index, &value) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__assign_function__HandGetSnapshot_Response__angle_u8,  // assign(index, value) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__resize_function__HandGetSnapshot_Response__angle_u8  // resize(index) function pointer
  },
  {
    "speed_pct",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    true,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__HandGetSnapshot_Response, speed_pct),  // bytes offset in struct
    NULL,  // default value
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__size_function__HandGetSnapshot_Response__speed_pct,  // size() function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__speed_pct,  // get_const(index) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__speed_pct,  // get(index) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__fetch_function__HandGetSnapshot_Response__speed_pct,  // fetch(index, &value) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__assign_function__HandGetSnapshot_Response__speed_pct,  // assign(index, value) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__resize_function__HandGetSnapshot_Response__speed_pct  // resize(index) function pointer
  },
  {
    "speed_u8",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_UINT8,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    true,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__HandGetSnapshot_Response, speed_u8),  // bytes offset in struct
    NULL,  // default value
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__size_function__HandGetSnapshot_Response__speed_u8,  // size() function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__speed_u8,  // get_const(index) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__speed_u8,  // get(index) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__fetch_function__HandGetSnapshot_Response__speed_u8,  // fetch(index, &value) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__assign_function__HandGetSnapshot_Response__speed_u8,  // assign(index, value) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__resize_function__HandGetSnapshot_Response__speed_u8  // resize(index) function pointer
  },
  {
    "torque_pct",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    true,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__HandGetSnapshot_Response, torque_pct),  // bytes offset in struct
    NULL,  // default value
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__size_function__HandGetSnapshot_Response__torque_pct,  // size() function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__torque_pct,  // get_const(index) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__torque_pct,  // get(index) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__fetch_function__HandGetSnapshot_Response__torque_pct,  // fetch(index, &value) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__assign_function__HandGetSnapshot_Response__torque_pct,  // assign(index, value) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__resize_function__HandGetSnapshot_Response__torque_pct  // resize(index) function pointer
  },
  {
    "torque_u8",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_UINT8,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    true,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__HandGetSnapshot_Response, torque_u8),  // bytes offset in struct
    NULL,  // default value
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__size_function__HandGetSnapshot_Response__torque_u8,  // size() function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__torque_u8,  // get_const(index) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__torque_u8,  // get(index) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__fetch_function__HandGetSnapshot_Response__torque_u8,  // fetch(index, &value) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__assign_function__HandGetSnapshot_Response__torque_u8,  // assign(index, value) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__resize_function__HandGetSnapshot_Response__torque_u8  // resize(index) function pointer
  },
  {
    "force_rows",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_UINT32,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__HandGetSnapshot_Response, force_rows),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "force_cols",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_UINT32,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__HandGetSnapshot_Response, force_cols),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "force_thumb_u8",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_UINT8,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    true,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__HandGetSnapshot_Response, force_thumb_u8),  // bytes offset in struct
    NULL,  // default value
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__size_function__HandGetSnapshot_Response__force_thumb_u8,  // size() function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__force_thumb_u8,  // get_const(index) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__force_thumb_u8,  // get(index) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__fetch_function__HandGetSnapshot_Response__force_thumb_u8,  // fetch(index, &value) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__assign_function__HandGetSnapshot_Response__force_thumb_u8,  // assign(index, value) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__resize_function__HandGetSnapshot_Response__force_thumb_u8  // resize(index) function pointer
  },
  {
    "force_index_u8",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_UINT8,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    true,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__HandGetSnapshot_Response, force_index_u8),  // bytes offset in struct
    NULL,  // default value
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__size_function__HandGetSnapshot_Response__force_index_u8,  // size() function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__force_index_u8,  // get_const(index) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__force_index_u8,  // get(index) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__fetch_function__HandGetSnapshot_Response__force_index_u8,  // fetch(index, &value) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__assign_function__HandGetSnapshot_Response__force_index_u8,  // assign(index, value) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__resize_function__HandGetSnapshot_Response__force_index_u8  // resize(index) function pointer
  },
  {
    "force_middle_u8",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_UINT8,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    true,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__HandGetSnapshot_Response, force_middle_u8),  // bytes offset in struct
    NULL,  // default value
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__size_function__HandGetSnapshot_Response__force_middle_u8,  // size() function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__force_middle_u8,  // get_const(index) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__force_middle_u8,  // get(index) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__fetch_function__HandGetSnapshot_Response__force_middle_u8,  // fetch(index, &value) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__assign_function__HandGetSnapshot_Response__force_middle_u8,  // assign(index, value) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__resize_function__HandGetSnapshot_Response__force_middle_u8  // resize(index) function pointer
  },
  {
    "force_ring_u8",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_UINT8,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    true,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__HandGetSnapshot_Response, force_ring_u8),  // bytes offset in struct
    NULL,  // default value
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__size_function__HandGetSnapshot_Response__force_ring_u8,  // size() function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__force_ring_u8,  // get_const(index) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__force_ring_u8,  // get(index) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__fetch_function__HandGetSnapshot_Response__force_ring_u8,  // fetch(index, &value) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__assign_function__HandGetSnapshot_Response__force_ring_u8,  // assign(index, value) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__resize_function__HandGetSnapshot_Response__force_ring_u8  // resize(index) function pointer
  },
  {
    "force_pinky_u8",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_UINT8,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    true,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__HandGetSnapshot_Response, force_pinky_u8),  // bytes offset in struct
    NULL,  // default value
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__size_function__HandGetSnapshot_Response__force_pinky_u8,  // size() function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_const_function__HandGetSnapshot_Response__force_pinky_u8,  // get_const(index) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__get_function__HandGetSnapshot_Response__force_pinky_u8,  // get(index) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__fetch_function__HandGetSnapshot_Response__force_pinky_u8,  // fetch(index, &value) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__assign_function__HandGetSnapshot_Response__force_pinky_u8,  // assign(index, value) function pointer
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__resize_function__HandGetSnapshot_Response__force_pinky_u8  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__HandGetSnapshot_Response_message_members = {
  "dexbot_interfaces_low__srv",  // message namespace
  "HandGetSnapshot_Response",  // message name
  18,  // number of fields
  sizeof(dexbot_interfaces_low__srv__HandGetSnapshot_Response),
  dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__HandGetSnapshot_Response_message_member_array,  // message members
  dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__HandGetSnapshot_Response_init_function,  // function to initialize message memory (memory has to be allocated)
  dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__HandGetSnapshot_Response_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__HandGetSnapshot_Response_message_type_support_handle = {
  0,
  &dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__HandGetSnapshot_Response_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_dexbot_interfaces_low
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_low, srv, HandGetSnapshot_Response)() {
  if (!dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__HandGetSnapshot_Response_message_type_support_handle.typesupport_identifier) {
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__HandGetSnapshot_Response_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &dexbot_interfaces_low__srv__HandGetSnapshot_Response__rosidl_typesupport_introspection_c__HandGetSnapshot_Response_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif

#include "rosidl_runtime_c/service_type_support_struct.h"
// already included above
// #include "dexbot_interfaces_low/msg/rosidl_typesupport_introspection_c__visibility_control.h"
// already included above
// #include "dexbot_interfaces_low/srv/detail/hand_get_snapshot__rosidl_typesupport_introspection_c.h"
// already included above
// #include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/service_introspection.h"

// this is intentionally not const to allow initialization later to prevent an initialization race
static rosidl_typesupport_introspection_c__ServiceMembers dexbot_interfaces_low__srv__detail__hand_get_snapshot__rosidl_typesupport_introspection_c__HandGetSnapshot_service_members = {
  "dexbot_interfaces_low__srv",  // service namespace
  "HandGetSnapshot",  // service name
  // these two fields are initialized below on the first access
  NULL,  // request message
  // dexbot_interfaces_low__srv__detail__hand_get_snapshot__rosidl_typesupport_introspection_c__HandGetSnapshot_Request_message_type_support_handle,
  NULL  // response message
  // dexbot_interfaces_low__srv__detail__hand_get_snapshot__rosidl_typesupport_introspection_c__HandGetSnapshot_Response_message_type_support_handle
};

static rosidl_service_type_support_t dexbot_interfaces_low__srv__detail__hand_get_snapshot__rosidl_typesupport_introspection_c__HandGetSnapshot_service_type_support_handle = {
  0,
  &dexbot_interfaces_low__srv__detail__hand_get_snapshot__rosidl_typesupport_introspection_c__HandGetSnapshot_service_members,
  get_service_typesupport_handle_function,
};

// Forward declaration of request/response type support functions
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_low, srv, HandGetSnapshot_Request)();

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_low, srv, HandGetSnapshot_Response)();

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_dexbot_interfaces_low
const rosidl_service_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_low, srv, HandGetSnapshot)() {
  if (!dexbot_interfaces_low__srv__detail__hand_get_snapshot__rosidl_typesupport_introspection_c__HandGetSnapshot_service_type_support_handle.typesupport_identifier) {
    dexbot_interfaces_low__srv__detail__hand_get_snapshot__rosidl_typesupport_introspection_c__HandGetSnapshot_service_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  rosidl_typesupport_introspection_c__ServiceMembers * service_members =
    (rosidl_typesupport_introspection_c__ServiceMembers *)dexbot_interfaces_low__srv__detail__hand_get_snapshot__rosidl_typesupport_introspection_c__HandGetSnapshot_service_type_support_handle.data;

  if (!service_members->request_members_) {
    service_members->request_members_ =
      (const rosidl_typesupport_introspection_c__MessageMembers *)
      ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_low, srv, HandGetSnapshot_Request)()->data;
  }
  if (!service_members->response_members_) {
    service_members->response_members_ =
      (const rosidl_typesupport_introspection_c__MessageMembers *)
      ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_low, srv, HandGetSnapshot_Response)()->data;
  }

  return &dexbot_interfaces_low__srv__detail__hand_get_snapshot__rosidl_typesupport_introspection_c__HandGetSnapshot_service_type_support_handle;
}
