// NOLINT: This file starts with a BOM since it contain non-ASCII characters
// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_tool:msg/PerceptionPositionError.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_POSITION_ERROR__STRUCT_H_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_POSITION_ERROR__STRUCT_H_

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
// Member 'predicted_position'
// Member 'ground_truth_position'
#include "geometry_msgs/msg/detail/point__struct.h"
// Member 'object_id'
#include "rosidl_runtime_c/string.h"

/// Struct defined in msg/PerceptionPositionError in the package dexbot_interfaces_tool.
/**
  * 感知层指标消息
  * 物体中心位置误差
 */
typedef struct dexbot_interfaces_tool__msg__PerceptionPositionError
{
  std_msgs__msg__Header header;
  /// 算法输出的物体中心坐标 (相机坐标系)
  geometry_msgs__msg__Point predicted_position;
  /// 真实物体中心坐标 (相机坐标系)
  geometry_msgs__msg__Point ground_truth_position;
  /// 位置误差 (欧氏距离, 单位: m)
  double position_error;
  /// 物体ID (用于追踪)
  rosidl_runtime_c__String object_id;
} dexbot_interfaces_tool__msg__PerceptionPositionError;

// Struct for a sequence of dexbot_interfaces_tool__msg__PerceptionPositionError.
typedef struct dexbot_interfaces_tool__msg__PerceptionPositionError__Sequence
{
  dexbot_interfaces_tool__msg__PerceptionPositionError * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_tool__msg__PerceptionPositionError__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_POSITION_ERROR__STRUCT_H_
