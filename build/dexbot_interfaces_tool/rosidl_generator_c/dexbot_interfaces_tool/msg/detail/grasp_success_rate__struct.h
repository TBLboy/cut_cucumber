// NOLINT: This file starts with a BOM since it contain non-ASCII characters
// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_tool:msg/GraspSuccessRate.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__GRASP_SUCCESS_RATE__STRUCT_H_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__GRASP_SUCCESS_RATE__STRUCT_H_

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

/// Struct defined in msg/GraspSuccessRate in the package dexbot_interfaces_tool.
/**
  * 抓取执行层指标消息
  * 抓取成功率
 */
typedef struct dexbot_interfaces_tool__msg__GraspSuccessRate
{
  std_msgs__msg__Header header;
  /// 总尝试次数
  int32_t total_attempts;
  /// 成功次数
  int32_t successful_grasps;
  /// 失败次数
  int32_t failed_grasps;
  /// 失败类型统计
  /// 空抓
  int32_t missed_grasps;
  /// 掉落
  int32_t drops;
  /// 损伤
  int32_t damages;
  /// 放置偏差
  int32_t placement_errors;
  /// 抓取成功率
  double success_rate;
  /// 评估时间段
  builtin_interfaces__msg__Time start_time;
  builtin_interfaces__msg__Time end_time;
} dexbot_interfaces_tool__msg__GraspSuccessRate;

// Struct for a sequence of dexbot_interfaces_tool__msg__GraspSuccessRate.
typedef struct dexbot_interfaces_tool__msg__GraspSuccessRate__Sequence
{
  dexbot_interfaces_tool__msg__GraspSuccessRate * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_tool__msg__GraspSuccessRate__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__GRASP_SUCCESS_RATE__STRUCT_H_
