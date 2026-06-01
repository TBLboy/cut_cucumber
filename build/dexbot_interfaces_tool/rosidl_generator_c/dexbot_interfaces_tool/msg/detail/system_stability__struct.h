// NOLINT: This file starts with a BOM since it contain non-ASCII characters
// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_tool:msg/SystemStability.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__SYSTEM_STABILITY__STRUCT_H_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__SYSTEM_STABILITY__STRUCT_H_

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
// Member 'start_time'
// Member 'end_time'
#include "builtin_interfaces/msg/detail/time__struct.h"

/// Struct defined in msg/SystemStability in the package dexbot_interfaces_tool.
/**
  * 抓取执行层指标消息
  * 系统稳定性 (MTBF)
 */
typedef struct dexbot_interfaces_tool__msg__SystemStability
{
  std_msgs__msg__Header header;
  /// 总运行时间 (单位: 小时)
  double total_runtime_hours;
  /// 故障次数 (需要人工介入)
  int32_t num_failures;
  /// 平均无故障时间 MTBF (单位: 小时)
  double mtbf_hours;
  /// 干预频率 (每小时)
  double intervention_frequency;
  /// 故障类型统计
  int32_t software_crashes;
  int32_t hardware_failures;
  int32_t emergency_stops;
  int32_t manual_resets;
  /// 评估时间段
  builtin_interfaces__msg__Time start_time;
  builtin_interfaces__msg__Time end_time;
} dexbot_interfaces_tool__msg__SystemStability;

// Struct for a sequence of dexbot_interfaces_tool__msg__SystemStability.
typedef struct dexbot_interfaces_tool__msg__SystemStability__Sequence
{
  dexbot_interfaces_tool__msg__SystemStability * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_tool__msg__SystemStability__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__SYSTEM_STABILITY__STRUCT_H_
