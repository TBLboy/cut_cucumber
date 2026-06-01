// NOLINT: This file starts with a BOM since it contain non-ASCII characters
// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_low:srv/ComputeIK.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__COMPUTE_IK__STRUCT_H_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__COMPUTE_IK__STRUCT_H_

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
// Member 'target_pose'
#include "geometry_msgs/msg/detail/pose__struct.h"
// Member 'seed_state'
#include "rosidl_runtime_c/primitives_sequence.h"

/// Struct defined in srv/ComputeIK in the package dexbot_interfaces_low.
typedef struct dexbot_interfaces_low__srv__ComputeIK_Request
{
  /// Request
  std_msgs__msg__Header header;
  /// 目标位姿
  geometry_msgs__msg__Pose target_pose;
  /// 种子关节角 (可选)
  rosidl_runtime_c__double__Sequence seed_state;
  /// 位置容差 (m)
  float position_tolerance;
  /// 姿态容差 (rad)
  float orientation_tolerance;
} dexbot_interfaces_low__srv__ComputeIK_Request;

// Struct for a sequence of dexbot_interfaces_low__srv__ComputeIK_Request.
typedef struct dexbot_interfaces_low__srv__ComputeIK_Request__Sequence
{
  dexbot_interfaces_low__srv__ComputeIK_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_low__srv__ComputeIK_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'message'
#include "rosidl_runtime_c/string.h"
// Member 'joint_positions'
// already included above
// #include "rosidl_runtime_c/primitives_sequence.h"

/// Struct defined in srv/ComputeIK in the package dexbot_interfaces_low.
typedef struct dexbot_interfaces_low__srv__ComputeIK_Response
{
  /// Response
  /// 求解是否成功
  bool success;
  /// 状态消息
  rosidl_runtime_c__String message;
  /// 关节角解 (rad)
  rosidl_runtime_c__double__Sequence joint_positions;
  /// 求解耗时
  float solving_time_ms;
} dexbot_interfaces_low__srv__ComputeIK_Response;

// Struct for a sequence of dexbot_interfaces_low__srv__ComputeIK_Response.
typedef struct dexbot_interfaces_low__srv__ComputeIK_Response__Sequence
{
  dexbot_interfaces_low__srv__ComputeIK_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_low__srv__ComputeIK_Response__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__COMPUTE_IK__STRUCT_H_
