// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_low:srv/MoveRtCartesianSegment.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_RT_CARTESIAN_SEGMENT__STRUCT_H_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_RT_CARTESIAN_SEGMENT__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

// Include directives for member types
// Member 'target_pose'
#include "geometry_msgs/msg/detail/pose__struct.h"
// Member 'stiffness'
#include "rosidl_runtime_c/primitives_sequence.h"

/// Struct defined in srv/MoveRtCartesianSegment in the package dexbot_interfaces_low.
typedef struct dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request
{
  geometry_msgs__msg__Pose target_pose;
  double duration_s;
  double speed_scale;
  double max_linear_velocity;
  double max_angular_velocity;
  bool use_impedance;
  rosidl_runtime_c__double__Sequence stiffness;
} dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request;

// Struct for a sequence of dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request.
typedef struct dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__Sequence
{
  dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'message'
#include "rosidl_runtime_c/string.h"

/// Struct defined in srv/MoveRtCartesianSegment in the package dexbot_interfaces_low.
typedef struct dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response
{
  bool success;
  rosidl_runtime_c__String message;
  int32_t executed_steps;
  double elapsed_s;
} dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response;

// Struct for a sequence of dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response.
typedef struct dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__Sequence
{
  dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_RT_CARTESIAN_SEGMENT__STRUCT_H_
