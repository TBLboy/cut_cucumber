// NOLINT: This file starts with a BOM since it contain non-ASCII characters
// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_mid:msg/ObstacleBox.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_MID__MSG__DETAIL__OBSTACLE_BOX__STRUCT_H_
#define DEXBOT_INTERFACES_MID__MSG__DETAIL__OBSTACLE_BOX__STRUCT_H_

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

/// Struct defined in msg/ObstacleBox in the package dexbot_interfaces_mid.
/**
  * 基座 Body_Base_link 下与坐标轴对齐的长方体避障区域（AABB）
 */
typedef struct dexbot_interfaces_mid__msg__ObstacleBox
{
  std_msgs__msg__Header header;
  bool valid;
  double min_x_m;
  double max_x_m;
  double min_y_m;
  double max_y_m;
  double min_z_m;
  double max_z_m;
} dexbot_interfaces_mid__msg__ObstacleBox;

// Struct for a sequence of dexbot_interfaces_mid__msg__ObstacleBox.
typedef struct dexbot_interfaces_mid__msg__ObstacleBox__Sequence
{
  dexbot_interfaces_mid__msg__ObstacleBox * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_mid__msg__ObstacleBox__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_MID__MSG__DETAIL__OBSTACLE_BOX__STRUCT_H_
