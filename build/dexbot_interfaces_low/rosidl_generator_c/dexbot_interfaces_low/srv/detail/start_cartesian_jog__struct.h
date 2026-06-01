// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_low:srv/StartCartesianJog.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_CARTESIAN_JOG__STRUCT_H_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_CARTESIAN_JOG__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

// Include directives for member types
// Member 'axis'
#include "rosidl_runtime_c/string.h"

/// Struct defined in srv/StartCartesianJog in the package dexbot_interfaces_low.
typedef struct dexbot_interfaces_low__srv__StartCartesianJog_Request
{
  /// "x"|"y"|"z"
  rosidl_runtime_c__String axis;
  /// +1 / -1
  int32_t direction;
  /// step in millimeters per tick
  float step_mm;
  /// ticks per second
  float rate_hz;
  /// 0.0-1.0, 0 uses default
  float speed;
  /// keep current orientation if true
  bool use_orientation;
  /// Z floor limit (m), 0 means disabled
  double z_floor;
} dexbot_interfaces_low__srv__StartCartesianJog_Request;

// Struct for a sequence of dexbot_interfaces_low__srv__StartCartesianJog_Request.
typedef struct dexbot_interfaces_low__srv__StartCartesianJog_Request__Sequence
{
  dexbot_interfaces_low__srv__StartCartesianJog_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_low__srv__StartCartesianJog_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'message'
// already included above
// #include "rosidl_runtime_c/string.h"

/// Struct defined in srv/StartCartesianJog in the package dexbot_interfaces_low.
typedef struct dexbot_interfaces_low__srv__StartCartesianJog_Response
{
  bool success;
  rosidl_runtime_c__String message;
} dexbot_interfaces_low__srv__StartCartesianJog_Response;

// Struct for a sequence of dexbot_interfaces_low__srv__StartCartesianJog_Response.
typedef struct dexbot_interfaces_low__srv__StartCartesianJog_Response__Sequence
{
  dexbot_interfaces_low__srv__StartCartesianJog_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_low__srv__StartCartesianJog_Response__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_CARTESIAN_JOG__STRUCT_H_
