// NOLINT: This file starts with a BOM since it contain non-ASCII characters
// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_mid:msg/GraspResult.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_MID__MSG__DETAIL__GRASP_RESULT__STRUCT_H_
#define DEXBOT_INTERFACES_MID__MSG__DETAIL__GRASP_RESULT__STRUCT_H_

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
// Member 'failure_type'
// Member 'task_id'
#include "rosidl_runtime_c/string.h"
// Member 'start_time'
// Member 'end_time'
#include "builtin_interfaces/msg/detail/time__struct.h"
// Member 'target_pose'
// Member 'actual_pose'
#include "geometry_msgs/msg/detail/pose__struct.h"

/// Struct defined in msg/GraspResult in the package dexbot_interfaces_mid.
/**
  * GraspResult - 抓取结果消息
  * 用于评估系统的观察者模式，核心节点发布此消息作为"契约"
 */
typedef struct dexbot_interfaces_mid__msg__GraspResult
{
  std_msgs__msg__Header header;
  /// 抓取结果
  /// 抓取是否成功
  bool success;
  /// 失败类型 (仅当success=false时有效)
  /// NONE, MISSED, DROP, DAMAGE, PLACEMENT
  rosidl_runtime_c__String failure_type;
  /// NONE: 成功
  /// MISSED: 空抓（爪子闭合时未抓到水果）
  /// DROP: 掉落（抓取过程中或运输过程中水果掉落）
  /// DAMAGE: 损伤（抓取力度过大导致水果被抓烂）
  /// PLACEMENT: 放置偏差（放置位姿偏差极大导致堆叠倒塌或滑出）
  /// 时间信息
  /// 抓取任务开始时间
  builtin_interfaces__msg__Time start_time;
  /// 抓取任务结束时间
  builtin_interfaces__msg__Time end_time;
  /// 位姿信息 (用于放置精度评估)
  /// 目标放置位姿
  geometry_msgs__msg__Pose target_pose;
  /// 实际放置位姿
  geometry_msgs__msg__Pose actual_pose;
  /// 元数据
  /// 任务ID
  rosidl_runtime_c__String task_id;
  /// 物体ID
  uint32_t object_id;
} dexbot_interfaces_mid__msg__GraspResult;

// Struct for a sequence of dexbot_interfaces_mid__msg__GraspResult.
typedef struct dexbot_interfaces_mid__msg__GraspResult__Sequence
{
  dexbot_interfaces_mid__msg__GraspResult * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_mid__msg__GraspResult__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_MID__MSG__DETAIL__GRASP_RESULT__STRUCT_H_
