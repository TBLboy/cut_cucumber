// NOLINT: This file starts with a BOM since it contain non-ASCII characters
// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_tool:msg/PerceptionLatency.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_LATENCY__STRUCT_H_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_LATENCY__STRUCT_H_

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
// Member 'frame_id'
#include "rosidl_runtime_c/string.h"

/// Struct defined in msg/PerceptionLatency in the package dexbot_interfaces_tool.
/**
  * 感知层指标消息
  * 感知耗时
 */
typedef struct dexbot_interfaces_tool__msg__PerceptionLatency
{
  std_msgs__msg__Header header;
  /// 图像捕获时刻 (纳秒时间戳)
  int64_t image_capture_time_ns;
  /// 感知输出时刻 (纳秒时间戳)
  int64_t perception_output_time_ns;
  /// 感知耗时 (单位: ms)
  double latency_ms;
  /// 处理的物体数量
  int32_t num_objects;
  /// 帧ID
  rosidl_runtime_c__String frame_id;
} dexbot_interfaces_tool__msg__PerceptionLatency;

// Struct for a sequence of dexbot_interfaces_tool__msg__PerceptionLatency.
typedef struct dexbot_interfaces_tool__msg__PerceptionLatency__Sequence
{
  dexbot_interfaces_tool__msg__PerceptionLatency * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_tool__msg__PerceptionLatency__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_LATENCY__STRUCT_H_
