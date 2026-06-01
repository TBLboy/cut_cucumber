// NOLINT: This file starts with a BOM since it contain non-ASCII characters
// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_tool:msg/PlacementAccuracy.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PLACEMENT_ACCURACY__STRUCT_H_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PLACEMENT_ACCURACY__STRUCT_H_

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
// Member 'target_position'
// Member 'actual_position'
#include "geometry_msgs/msg/detail/point__struct.h"
// Member 'task_id'
#include "rosidl_runtime_c/string.h"

/// Struct defined in msg/PlacementAccuracy in the package dexbot_interfaces_tool.
/**
  * 抓取执行层指标消息
  * 放置精度
 */
typedef struct dexbot_interfaces_tool__msg__PlacementAccuracy
{
  std_msgs__msg__Header header;
  /// 目标位置
  geometry_msgs__msg__Point target_position;
  /// 实际位置
  geometry_msgs__msg__Point actual_position;
  /// 位置误差 (单位: m)
  double position_error_m;
  /// 目标角度 (绕Z轴, 单位: rad)
  double target_angle_rad;
  /// 实际角度 (绕Z轴, 单位: rad)
  double actual_angle_rad;
  /// 角度误差 (单位: rad)
  double angle_error_rad;
  /// 角度误差 (单位: degree)
  double angle_error_deg;
  /// 是否达标 (根据阈值判定)
  bool meets_threshold;
  /// 任务ID
  rosidl_runtime_c__String task_id;
} dexbot_interfaces_tool__msg__PlacementAccuracy;

// Struct for a sequence of dexbot_interfaces_tool__msg__PlacementAccuracy.
typedef struct dexbot_interfaces_tool__msg__PlacementAccuracy__Sequence
{
  dexbot_interfaces_tool__msg__PlacementAccuracy * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_tool__msg__PlacementAccuracy__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PLACEMENT_ACCURACY__STRUCT_H_
