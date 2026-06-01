// NOLINT: This file starts with a BOM since it contain non-ASCII characters
// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_low:srv/ValidateTrajectory.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__VALIDATE_TRAJECTORY__STRUCT_H_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__VALIDATE_TRAJECTORY__STRUCT_H_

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
// Member 'trajectory'
#include "dexbot_interfaces_low/msg/detail/trajectory_command__struct.h"

/// Struct defined in srv/ValidateTrajectory in the package dexbot_interfaces_low.
typedef struct dexbot_interfaces_low__srv__ValidateTrajectory_Request
{
  /// Request
  std_msgs__msg__Header header;
  /// 待验证轨迹
  dexbot_interfaces_low__msg__TrajectoryCommand trajectory;
} dexbot_interfaces_low__srv__ValidateTrajectory_Request;

// Struct for a sequence of dexbot_interfaces_low__srv__ValidateTrajectory_Request.
typedef struct dexbot_interfaces_low__srv__ValidateTrajectory_Request__Sequence
{
  dexbot_interfaces_low__srv__ValidateTrajectory_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_low__srv__ValidateTrajectory_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'message'
// Member 'violations'
#include "rosidl_runtime_c/string.h"

/// Struct defined in srv/ValidateTrajectory in the package dexbot_interfaces_low.
typedef struct dexbot_interfaces_low__srv__ValidateTrajectory_Response
{
  /// Response
  /// 轨迹是否有效
  bool valid;
  /// 验证消息
  rosidl_runtime_c__String message;
  /// 违规项列表 (e.g., "joint_limit", "velocity_limit")
  rosidl_runtime_c__String__Sequence violations;
  /// 验证耗时
  float validation_time_ms;
} dexbot_interfaces_low__srv__ValidateTrajectory_Response;

// Struct for a sequence of dexbot_interfaces_low__srv__ValidateTrajectory_Response.
typedef struct dexbot_interfaces_low__srv__ValidateTrajectory_Response__Sequence
{
  dexbot_interfaces_low__srv__ValidateTrajectory_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_low__srv__ValidateTrajectory_Response__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__VALIDATE_TRAJECTORY__STRUCT_H_
