// NOLINT: This file starts with a BOM since it contain non-ASCII characters
// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_mid:msg/TableWorkspace.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_MID__MSG__DETAIL__TABLE_WORKSPACE__STRUCT_H_
#define DEXBOT_INTERFACES_MID__MSG__DETAIL__TABLE_WORKSPACE__STRUCT_H_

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

/// Struct defined in msg/TableWorkspace in the package dexbot_interfaces_mid.
/**
  * 基座系下桌面工作区（监控节点由 table 分割 + 深度估计后下发）
 */
typedef struct dexbot_interfaces_mid__msg__TableWorkspace
{
  std_msgs__msg__Header header;
  bool valid;
  double table_surface_z_m;
  double x_min_m;
  double x_max_m;
  double y_min_m;
  double y_max_m;
} dexbot_interfaces_mid__msg__TableWorkspace;

// Struct for a sequence of dexbot_interfaces_mid__msg__TableWorkspace.
typedef struct dexbot_interfaces_mid__msg__TableWorkspace__Sequence
{
  dexbot_interfaces_mid__msg__TableWorkspace * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_mid__msg__TableWorkspace__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_MID__MSG__DETAIL__TABLE_WORKSPACE__STRUCT_H_
