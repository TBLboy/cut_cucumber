// NOLINT: This file starts with a BOM since it contain non-ASCII characters
// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_tool:msg/PerceptionOrientationError.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_ORIENTATION_ERROR__STRUCT_H_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_ORIENTATION_ERROR__STRUCT_H_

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
// Member 'object_id'
#include "rosidl_runtime_c/string.h"

/// Struct defined in msg/PerceptionOrientationError in the package dexbot_interfaces_tool.
/**
  * 感知层指标消息
  * 姿态误差 (轴角表示)
 */
typedef struct dexbot_interfaces_tool__msg__PerceptionOrientationError
{
  std_msgs__msg__Header header;
  /// 算法输出的旋转矩阵 (3x3, 行优先)
  double predicted_rotation[9];
  /// 真实旋转矩阵 (3x3, 行优先)
  double ground_truth_rotation[9];
  /// 姿态误差角 (单位: rad)
  double orientation_error_rad;
  /// 姿态误差角 (单位: degree)
  double orientation_error_deg;
  /// 物体ID
  rosidl_runtime_c__String object_id;
} dexbot_interfaces_tool__msg__PerceptionOrientationError;

// Struct for a sequence of dexbot_interfaces_tool__msg__PerceptionOrientationError.
typedef struct dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence
{
  dexbot_interfaces_tool__msg__PerceptionOrientationError * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_ORIENTATION_ERROR__STRUCT_H_
