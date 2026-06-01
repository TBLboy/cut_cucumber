// NOLINT: This file starts with a BOM since it contain non-ASCII characters
// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_mid:msg/EpisodeMetrics.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_MID__MSG__DETAIL__EPISODE_METRICS__STRUCT_H_
#define DEXBOT_INTERFACES_MID__MSG__DETAIL__EPISODE_METRICS__STRUCT_H_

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
// Member 'experiment_id'
// Member 'template_id'
// Member 'fruit_class'
#include "rosidl_runtime_c/string.h"

/// Struct defined in msg/EpisodeMetrics in the package dexbot_interfaces_mid.
/**
  * EpisodeMetrics - 单次抓取-放置的评估指标
 */
typedef struct dexbot_interfaces_mid__msg__EpisodeMetrics
{
  std_msgs__msg__Header header;
  /// 成功标志 (MUST)
  /// 抓取成功
  bool pick_success;
  /// 放置成功
  bool place_success;
  /// 失败码 (0=OK, 详见文档)
  uint16_t failure_code;
  /// 性能指标 (MUST)
  /// 执行耗时 (ms)
  float execution_time_ms;
  /// 峰值接触力 (N)
  float peak_force;
  /// 峰值加加速度 (m/s³)
  float peak_jerk;
  /// 精度指标 (OPTIONAL)
  /// 放置位置误差 (m)
  float placement_error_m;
  /// 放置角度误差 (rad)
  float placement_error_rad;
  /// 实验元数据
  /// 实验ID
  rosidl_runtime_c__String experiment_id;
  /// 使用的模板ID
  rosidl_runtime_c__String template_id;
  /// 水果类别
  rosidl_runtime_c__String fruit_class;
} dexbot_interfaces_mid__msg__EpisodeMetrics;

// Struct for a sequence of dexbot_interfaces_mid__msg__EpisodeMetrics.
typedef struct dexbot_interfaces_mid__msg__EpisodeMetrics__Sequence
{
  dexbot_interfaces_mid__msg__EpisodeMetrics * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_mid__msg__EpisodeMetrics__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_MID__MSG__DETAIL__EPISODE_METRICS__STRUCT_H_
