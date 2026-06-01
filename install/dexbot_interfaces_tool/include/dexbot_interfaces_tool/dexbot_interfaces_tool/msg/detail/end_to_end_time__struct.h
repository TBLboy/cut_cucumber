// NOLINT: This file starts with a BOM since it contain non-ASCII characters
// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_tool:msg/EndToEndTime.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__END_TO_END_TIME__STRUCT_H_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__END_TO_END_TIME__STRUCT_H_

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
// Member 'task_id'
#include "rosidl_runtime_c/string.h"

/// Struct defined in msg/EndToEndTime in the package dexbot_interfaces_tool.
/**
  * 抓取执行层指标消息
  * 端到端执行时间
 */
typedef struct dexbot_interfaces_tool__msg__EndToEndTime
{
  std_msgs__msg__Header header;
  /// 接收抓取指令时刻 (纳秒时间戳)
  int64_t command_received_time_ns;
  /// 机械臂复位/准备好下一次抓取时刻 (纳秒时间戳)
  int64_t ready_for_next_time_ns;
  /// 端到端执行时间 (单位: s)
  double execution_time_s;
  /// 任务ID
  rosidl_runtime_c__String task_id;
  /// 阶段耗时分解 (可选)
  double perception_time_s;
  double planning_time_s;
  double execution_time_s_detail;
  double placement_time_s;
} dexbot_interfaces_tool__msg__EndToEndTime;

// Struct for a sequence of dexbot_interfaces_tool__msg__EndToEndTime.
typedef struct dexbot_interfaces_tool__msg__EndToEndTime__Sequence
{
  dexbot_interfaces_tool__msg__EndToEndTime * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_tool__msg__EndToEndTime__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__END_TO_END_TIME__STRUCT_H_
