// NOLINT: This file starts with a BOM since it contain non-ASCII characters
// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_tool:msg/TrajectorySmoothness.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__TRAJECTORY_SMOOTHNESS__STRUCT_H_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__TRAJECTORY_SMOOTHNESS__STRUCT_H_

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
// Member 'trajectory_id'
#include "rosidl_runtime_c/string.h"

/// Struct defined in msg/TrajectorySmoothness in the package dexbot_interfaces_tool.
/**
  * 抓取执行层指标消息
  * 机械臂轨迹平滑度
 */
typedef struct dexbot_interfaces_tool__msg__TrajectorySmoothness
{
  std_msgs__msg__Header header;
  /// 加加速度 RMS 值 (单位: m/s^3)
  double jerk_rms;
  /// 轨迹采样点数量
  int32_t num_samples;
  /// 采样时间间隔 (单位: s)
  double sampling_interval_s;
  /// 轨迹ID
  rosidl_runtime_c__String trajectory_id;
  /// 最大加加速度 (单位: m/s^3)
  double max_jerk;
  /// 平均加加速度 (单位: m/s^3)
  double mean_jerk;
} dexbot_interfaces_tool__msg__TrajectorySmoothness;

// Struct for a sequence of dexbot_interfaces_tool__msg__TrajectorySmoothness.
typedef struct dexbot_interfaces_tool__msg__TrajectorySmoothness__Sequence
{
  dexbot_interfaces_tool__msg__TrajectorySmoothness * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_tool__msg__TrajectorySmoothness__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__TRAJECTORY_SMOOTHNESS__STRUCT_H_
