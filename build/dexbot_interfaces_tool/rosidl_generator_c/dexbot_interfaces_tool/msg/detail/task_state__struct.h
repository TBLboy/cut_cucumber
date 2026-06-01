// NOLINT: This file starts with a BOM since it contain non-ASCII characters
// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_tool:msg/TaskState.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__TASK_STATE__STRUCT_H_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__TASK_STATE__STRUCT_H_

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
// Member 'state'
// Member 'previous_state'
// Member 'task_id'
#include "rosidl_runtime_c/string.h"
// Member 'state_entry_time'
#include "builtin_interfaces/msg/detail/time__struct.h"

/// Struct defined in msg/TaskState in the package dexbot_interfaces_tool.
/**
  * TaskState - 任务状态消息
  * 用于评估系统的观察者模式，跟踪pick-place任务的状态转换
 */
typedef struct dexbot_interfaces_tool__msg__TaskState
{
  std_msgs__msg__Header header;
  /// 任务状态
  /// IDLE, DETECTING, PLANNING_GRASP, GRASPING, LIFTING, PLANNING_PLACE, PLACING, COMPLETED, FAILED
  rosidl_runtime_c__String state;
  /// 前一个状态
  rosidl_runtime_c__String previous_state;
  /// 状态转换时间
  /// 进入当前状态的时间
  builtin_interfaces__msg__Time state_entry_time;
  /// 当前状态持续时间 (秒)
  double state_duration;
  /// 各阶段耗时统计 (秒)
  /// 检测阶段耗时
  double detection_duration;
  /// 抓取规划耗时
  double grasp_planning_duration;
  /// 抓取执行耗时
  double grasp_execution_duration;
  /// 放置规划耗时
  double place_planning_duration;
  /// 放置执行耗时
  double place_execution_duration;
  /// 元数据
  /// 任务ID
  rosidl_runtime_c__String task_id;
  /// 物体ID
  uint32_t object_id;
} dexbot_interfaces_tool__msg__TaskState;

// Struct for a sequence of dexbot_interfaces_tool__msg__TaskState.
typedef struct dexbot_interfaces_tool__msg__TaskState__Sequence
{
  dexbot_interfaces_tool__msg__TaskState * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_tool__msg__TaskState__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__TASK_STATE__STRUCT_H_
