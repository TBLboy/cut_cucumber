// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_low:srv/MoveJointSequence.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_JOINT_SEQUENCE__STRUCT_H_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_JOINT_SEQUENCE__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

// Include directives for member types
// Member 'target_joints_flat'
#include "rosidl_runtime_c/primitives_sequence.h"
// Member 'label'
#include "rosidl_runtime_c/string.h"

/// Struct defined in srv/MoveJointSequence in the package dexbot_interfaces_low.
typedef struct dexbot_interfaces_low__srv__MoveJointSequence_Request
{
  /// Concatenated joint targets, 7 values per point, radians
  rosidl_runtime_c__double__Sequence target_joints_flat;
  /// Speed factor (0.0-1.0), 0 uses default
  float speed;
  /// Default zone / blend radius in mm for queued motion
  int32_t zone_mm;
  /// Optional label for logging
  rosidl_runtime_c__String label;
} dexbot_interfaces_low__srv__MoveJointSequence_Request;

// Struct for a sequence of dexbot_interfaces_low__srv__MoveJointSequence_Request.
typedef struct dexbot_interfaces_low__srv__MoveJointSequence_Request__Sequence
{
  dexbot_interfaces_low__srv__MoveJointSequence_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_low__srv__MoveJointSequence_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'message'
// already included above
// #include "rosidl_runtime_c/string.h"

/// Struct defined in srv/MoveJointSequence in the package dexbot_interfaces_low.
typedef struct dexbot_interfaces_low__srv__MoveJointSequence_Response
{
  bool success;
  rosidl_runtime_c__String message;
} dexbot_interfaces_low__srv__MoveJointSequence_Response;

// Struct for a sequence of dexbot_interfaces_low__srv__MoveJointSequence_Response.
typedef struct dexbot_interfaces_low__srv__MoveJointSequence_Response__Sequence
{
  dexbot_interfaces_low__srv__MoveJointSequence_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_low__srv__MoveJointSequence_Response__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_JOINT_SEQUENCE__STRUCT_H_
