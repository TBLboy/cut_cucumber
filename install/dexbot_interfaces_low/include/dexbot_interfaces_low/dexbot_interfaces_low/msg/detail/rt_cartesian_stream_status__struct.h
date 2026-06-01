// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_low:msg/RtCartesianStreamStatus.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__MSG__DETAIL__RT_CARTESIAN_STREAM_STATUS__STRUCT_H_
#define DEXBOT_INTERFACES_LOW__MSG__DETAIL__RT_CARTESIAN_STREAM_STATUS__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__struct.h"
// Member 'state'
// Member 'message'
#include "rosidl_runtime_c/string.h"
// Member 'target_pose'
#include "geometry_msgs/msg/detail/pose__struct.h"

/// Struct defined in msg/RtCartesianStreamStatus in the package dexbot_interfaces_low.
typedef struct dexbot_interfaces_low__msg__RtCartesianStreamStatus
{
  std_msgs__msg__Header header;
  bool active;
  rosidl_runtime_c__String state;
  bool use_impedance;
  bool position_only;
  bool timed_out;
  uint32_t timeout_ms;
  double last_target_age_ms;
  geometry_msgs__msg__Pose target_pose;
  rosidl_runtime_c__String message;
} dexbot_interfaces_low__msg__RtCartesianStreamStatus;

// Struct for a sequence of dexbot_interfaces_low__msg__RtCartesianStreamStatus.
typedef struct dexbot_interfaces_low__msg__RtCartesianStreamStatus__Sequence
{
  dexbot_interfaces_low__msg__RtCartesianStreamStatus * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_low__msg__RtCartesianStreamStatus__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_LOW__MSG__DETAIL__RT_CARTESIAN_STREAM_STATUS__STRUCT_H_
