// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_low:srv/SetCollisionDetection.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__SET_COLLISION_DETECTION__STRUCT_H_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__SET_COLLISION_DETECTION__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

// Include directives for member types
// Member 'sensitivity'
#include "rosidl_runtime_c/primitives_sequence.h"
// Member 'behaviour'
#include "rosidl_runtime_c/string.h"

/// Struct defined in srv/SetCollisionDetection in the package dexbot_interfaces_low.
typedef struct dexbot_interfaces_low__srv__SetCollisionDetection_Request
{
  bool enable;
  /// seconds or vendor-specific; 0 uses node default
  float fallback;
  /// optional (vendor-defined), empty uses SDK defaults
  rosidl_runtime_c__float__Sequence sensitivity;
  /// optional (e.g. "stop0"/"stop1"); empty uses SDK default
  rosidl_runtime_c__String behaviour;
} dexbot_interfaces_low__srv__SetCollisionDetection_Request;

// Struct for a sequence of dexbot_interfaces_low__srv__SetCollisionDetection_Request.
typedef struct dexbot_interfaces_low__srv__SetCollisionDetection_Request__Sequence
{
  dexbot_interfaces_low__srv__SetCollisionDetection_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_low__srv__SetCollisionDetection_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'message'
// already included above
// #include "rosidl_runtime_c/string.h"

/// Struct defined in srv/SetCollisionDetection in the package dexbot_interfaces_low.
typedef struct dexbot_interfaces_low__srv__SetCollisionDetection_Response
{
  bool success;
  rosidl_runtime_c__String message;
} dexbot_interfaces_low__srv__SetCollisionDetection_Response;

// Struct for a sequence of dexbot_interfaces_low__srv__SetCollisionDetection_Response.
typedef struct dexbot_interfaces_low__srv__SetCollisionDetection_Response__Sequence
{
  dexbot_interfaces_low__srv__SetCollisionDetection_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_low__srv__SetCollisionDetection_Response__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__SET_COLLISION_DETECTION__STRUCT_H_
