// NOLINT: This file starts with a BOM since it contain non-ASCII characters
// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_low:msg/TrajectoryCommand.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__MSG__DETAIL__TRAJECTORY_COMMAND__STRUCT_H_
#define DEXBOT_INTERFACES_LOW__MSG__DETAIL__TRAJECTORY_COMMAND__STRUCT_H_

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
// Member 'timestamps'
// Member 'positions'
// Member 'velocities'
// Member 'accelerations'
#include "rosidl_runtime_c/primitives_sequence.h"
// Member 'trajectory_id'
#include "rosidl_runtime_c/string.h"

/// Struct defined in msg/TrajectoryCommand in the package dexbot_interfaces_low.
/**
  * TrajectoryCommand - 轨迹指令 (控制平面 → 数据平面)
 */
typedef struct dexbot_interfaces_low__msg__TrajectoryCommand
{
  std_msgs__msg__Header header;
  /// 轨迹点序列
  /// 时间戳序列 (s)
  rosidl_runtime_c__double__Sequence timestamps;
  /// 关节位置序列 (rad) [t0_j0, t0_j1, ..., t1_j0, ...]
  rosidl_runtime_c__double__Sequence positions;
  /// 关节速度序列 (rad/s)
  rosidl_runtime_c__double__Sequence velocities;
  /// 关节加速度序列 (rad/s²)
  rosidl_runtime_c__double__Sequence accelerations;
  /// 执行参数
  /// 速度缩放 (0.0-1.0)
  float speed_scaling;
  /// 是否启用力控
  bool force_control_enabled;
  /// 力控阈值 (N)
  float force_threshold;
  /// 元数据
  /// 轨迹ID
  rosidl_runtime_c__String trajectory_id;
  /// 关节数量
  uint32_t num_joints;
  /// 轨迹点数量
  uint32_t num_points;
} dexbot_interfaces_low__msg__TrajectoryCommand;

// Struct for a sequence of dexbot_interfaces_low__msg__TrajectoryCommand.
typedef struct dexbot_interfaces_low__msg__TrajectoryCommand__Sequence
{
  dexbot_interfaces_low__msg__TrajectoryCommand * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_low__msg__TrajectoryCommand__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_LOW__MSG__DETAIL__TRAJECTORY_COMMAND__STRUCT_H_
