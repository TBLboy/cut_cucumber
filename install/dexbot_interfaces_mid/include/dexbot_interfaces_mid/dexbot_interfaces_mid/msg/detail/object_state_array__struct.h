// NOLINT: This file starts with a BOM since it contain non-ASCII characters
// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_mid:msg/ObjectStateArray.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_MID__MSG__DETAIL__OBJECT_STATE_ARRAY__STRUCT_H_
#define DEXBOT_INTERFACES_MID__MSG__DETAIL__OBJECT_STATE_ARRAY__STRUCT_H_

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
// Member 'objects'
#include "dexbot_interfaces_mid/msg/detail/object_state__struct.h"

/// Struct defined in msg/ObjectStateArray in the package dexbot_interfaces_mid.
/**
  * ObjectStateArray - 多物体状态数组
 */
typedef struct dexbot_interfaces_mid__msg__ObjectStateArray
{
  std_msgs__msg__Header header;
  dexbot_interfaces_mid__msg__ObjectState__Sequence objects;
} dexbot_interfaces_mid__msg__ObjectStateArray;

// Struct for a sequence of dexbot_interfaces_mid__msg__ObjectStateArray.
typedef struct dexbot_interfaces_mid__msg__ObjectStateArray__Sequence
{
  dexbot_interfaces_mid__msg__ObjectStateArray * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_mid__msg__ObjectStateArray__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_MID__MSG__DETAIL__OBJECT_STATE_ARRAY__STRUCT_H_
