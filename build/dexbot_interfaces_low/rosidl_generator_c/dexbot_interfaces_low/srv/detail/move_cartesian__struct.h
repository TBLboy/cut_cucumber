// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_low:srv/MoveCartesian.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_CARTESIAN__STRUCT_H_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_CARTESIAN__STRUCT_H_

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
// Member 'label'
#include "rosidl_runtime_c/string.h"

/// Struct defined in srv/MoveCartesian in the package dexbot_interfaces_low.
typedef struct dexbot_interfaces_low__srv__MoveCartesian_Request
{
  geometry_msgs__msg__Pose target_pose;
  /// If false, only position is constrained (orientation free)
  bool use_orientation;
  /// Speed factor (0.0-1.0), 0 uses default
  float speed;
  /// Optional label for logging
  rosidl_runtime_c__String label;
  /// Z floor limit (m), 0 means disabled
  double z_floor;
  /// Skip trajectory validation (for pre-motion moves)
  bool skip_validation;
} dexbot_interfaces_low__srv__MoveCartesian_Request;

// Struct for a sequence of dexbot_interfaces_low__srv__MoveCartesian_Request.
typedef struct dexbot_interfaces_low__srv__MoveCartesian_Request__Sequence
{
  dexbot_interfaces_low__srv__MoveCartesian_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_low__srv__MoveCartesian_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'message'
// already included above
// #include "rosidl_runtime_c/string.h"

/// Struct defined in srv/MoveCartesian in the package dexbot_interfaces_low.
typedef struct dexbot_interfaces_low__srv__MoveCartesian_Response
{
  bool success;
  rosidl_runtime_c__String message;
} dexbot_interfaces_low__srv__MoveCartesian_Response;

// Struct for a sequence of dexbot_interfaces_low__srv__MoveCartesian_Response.
typedef struct dexbot_interfaces_low__srv__MoveCartesian_Response__Sequence
{
  dexbot_interfaces_low__srv__MoveCartesian_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_low__srv__MoveCartesian_Response__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_CARTESIAN__STRUCT_H_
