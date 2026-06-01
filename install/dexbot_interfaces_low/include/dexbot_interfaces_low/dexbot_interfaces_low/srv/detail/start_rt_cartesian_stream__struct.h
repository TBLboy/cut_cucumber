// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_low:srv/StartRtCartesianStream.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_RT_CARTESIAN_STREAM__STRUCT_H_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_RT_CARTESIAN_STREAM__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

/// Struct defined in srv/StartRtCartesianStream in the package dexbot_interfaces_low.
typedef struct dexbot_interfaces_low__srv__StartRtCartesianStream_Request
{
  bool use_impedance;
  bool position_only;
  uint32_t timeout_ms;
  double stiffness[6];
  double desired_force[6];
} dexbot_interfaces_low__srv__StartRtCartesianStream_Request;

// Struct for a sequence of dexbot_interfaces_low__srv__StartRtCartesianStream_Request.
typedef struct dexbot_interfaces_low__srv__StartRtCartesianStream_Request__Sequence
{
  dexbot_interfaces_low__srv__StartRtCartesianStream_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_low__srv__StartRtCartesianStream_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'message'
#include "rosidl_runtime_c/string.h"

/// Struct defined in srv/StartRtCartesianStream in the package dexbot_interfaces_low.
typedef struct dexbot_interfaces_low__srv__StartRtCartesianStream_Response
{
  bool success;
  rosidl_runtime_c__String message;
} dexbot_interfaces_low__srv__StartRtCartesianStream_Response;

// Struct for a sequence of dexbot_interfaces_low__srv__StartRtCartesianStream_Response.
typedef struct dexbot_interfaces_low__srv__StartRtCartesianStream_Response__Sequence
{
  dexbot_interfaces_low__srv__StartRtCartesianStream_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_low__srv__StartRtCartesianStream_Response__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_RT_CARTESIAN_STREAM__STRUCT_H_
