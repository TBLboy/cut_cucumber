// NOLINT: This file starts with a BOM since it contain non-ASCII characters
// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_tool:msg/FruitLossRate.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__FRUIT_LOSS_RATE__STRUCT_H_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__FRUIT_LOSS_RATE__STRUCT_H_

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

/// Struct defined in msg/FruitLossRate in the package dexbot_interfaces_tool.
/**
  * 抓取执行层指标消息
  * 水果损失率
 */
typedef struct dexbot_interfaces_tool__msg__FruitLossRate
{
  std_msgs__msg__Header header;
  /// 总处理水果数量
  int32_t total_fruits;
  /// 损坏水果数量
  int32_t damaged_fruits;
  /// 损坏类型统计
  /// 抓烂
  int32_t crushed_fruits;
  /// 摔坏
  int32_t dropped_fruits;
  /// 水果损失率
  double loss_rate;
  /// 评估时间段
  builtin_interfaces__msg__Time start_time;
  builtin_interfaces__msg__Time end_time;
} dexbot_interfaces_tool__msg__FruitLossRate;

// Struct for a sequence of dexbot_interfaces_tool__msg__FruitLossRate.
typedef struct dexbot_interfaces_tool__msg__FruitLossRate__Sequence
{
  dexbot_interfaces_tool__msg__FruitLossRate * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_tool__msg__FruitLossRate__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__FRUIT_LOSS_RATE__STRUCT_H_
