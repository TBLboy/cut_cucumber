// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_low:srv/HandGetSnapshot.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__HAND_GET_SNAPSHOT__STRUCT_H_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__HAND_GET_SNAPSHOT__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

/// Struct defined in srv/HandGetSnapshot in the package dexbot_interfaces_low.
typedef struct dexbot_interfaces_low__srv__HandGetSnapshot_Request
{
  uint8_t structure_needs_at_least_one_member;
} dexbot_interfaces_low__srv__HandGetSnapshot_Request;

// Struct for a sequence of dexbot_interfaces_low__srv__HandGetSnapshot_Request.
typedef struct dexbot_interfaces_low__srv__HandGetSnapshot_Request__Sequence
{
  dexbot_interfaces_low__srv__HandGetSnapshot_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_low__srv__HandGetSnapshot_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'message'
// Member 'model'
// Member 'side'
#include "rosidl_runtime_c/string.h"
// Member 'angle_pct'
// Member 'angle_u8'
// Member 'speed_pct'
// Member 'speed_u8'
// Member 'torque_pct'
// Member 'torque_u8'
// Member 'force_thumb_u8'
// Member 'force_index_u8'
// Member 'force_middle_u8'
// Member 'force_ring_u8'
// Member 'force_pinky_u8'
#include "rosidl_runtime_c/primitives_sequence.h"

/// Struct defined in srv/HandGetSnapshot in the package dexbot_interfaces_low.
typedef struct dexbot_interfaces_low__srv__HandGetSnapshot_Response
{
  bool success;
  rosidl_runtime_c__String message;
  double timestamp;
  rosidl_runtime_c__String model;
  rosidl_runtime_c__String side;
  rosidl_runtime_c__double__Sequence angle_pct;
  rosidl_runtime_c__uint8__Sequence angle_u8;
  rosidl_runtime_c__double__Sequence speed_pct;
  rosidl_runtime_c__uint8__Sequence speed_u8;
  rosidl_runtime_c__double__Sequence torque_pct;
  rosidl_runtime_c__uint8__Sequence torque_u8;
  uint32_t force_rows;
  uint32_t force_cols;
  rosidl_runtime_c__uint8__Sequence force_thumb_u8;
  rosidl_runtime_c__uint8__Sequence force_index_u8;
  rosidl_runtime_c__uint8__Sequence force_middle_u8;
  rosidl_runtime_c__uint8__Sequence force_ring_u8;
  rosidl_runtime_c__uint8__Sequence force_pinky_u8;
} dexbot_interfaces_low__srv__HandGetSnapshot_Response;

// Struct for a sequence of dexbot_interfaces_low__srv__HandGetSnapshot_Response.
typedef struct dexbot_interfaces_low__srv__HandGetSnapshot_Response__Sequence
{
  dexbot_interfaces_low__srv__HandGetSnapshot_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_low__srv__HandGetSnapshot_Response__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__HAND_GET_SNAPSHOT__STRUCT_H_
