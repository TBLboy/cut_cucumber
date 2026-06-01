// NOLINT: This file starts with a BOM since it contain non-ASCII characters
// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_mid:msg/ObjectState.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_MID__MSG__DETAIL__OBJECT_STATE__STRUCT_H_
#define DEXBOT_INTERFACES_MID__MSG__DETAIL__OBJECT_STATE__STRUCT_H_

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
// Member 'class_id'
// Member 'algorithm_version'
#include "rosidl_runtime_c/string.h"
// Member 'pose'
#include "geometry_msgs/msg/detail/pose__struct.h"
// Member 'principal_axis'
#include "geometry_msgs/msg/detail/vector3__struct.h"
// Member 'mask_image'
#include "sensor_msgs/msg/detail/image__struct.h"
// Member 'point_cloud_fragment'
#include "sensor_msgs/msg/detail/point_cloud2__struct.h"
// Member 'geometric_features'
#include "rosidl_runtime_c/primitives_sequence.h"
// Member 'contact_points'
#include "geometry_msgs/msg/detail/point__struct.h"

/// Struct defined in msg/ObjectState in the package dexbot_interfaces_mid.
/**
  * ObjectState - 物体状态信息
  * 设计原则：字段冗余，兼容多种算法
 */
typedef struct dexbot_interfaces_mid__msg__ObjectState
{
  std_msgs__msg__Header header;
  /// 基础信息
  /// 唯一物体ID
  uint32_t id;
  /// 类别标识 (e.g., "strawberry", "banana")
  rosidl_runtime_c__String class_id;
  /// 识别置信度 (0.0-1.0)
  float confidence;
  /// 位姿信息 (MUST)
  /// 6D位姿 (position + orientation)
  geometry_msgs__msg__Pose pose;
  /// 主轴方向 (长条物体)
  geometry_msgs__msg__Vector3 principal_axis;
  /// 视觉信息 (OPTIONAL)
  /// 2D分割掩码
  sensor_msgs__msg__Image mask_image;
  /// 局部点云
  sensor_msgs__msg__PointCloud2 point_cloud_fragment;
  /// 几何特征 (MAY)
  /// [半径, 长度, 宽度, 曲率, ...]
  rosidl_runtime_c__float__Sequence geometric_features;
  /// 推荐接触点
  geometry_msgs__msg__Point__Sequence contact_points;
  /// 元数据
  /// 感知算法版本
  rosidl_runtime_c__String algorithm_version;
  /// 处理耗时
  float processing_time_ms;
} dexbot_interfaces_mid__msg__ObjectState;

// Struct for a sequence of dexbot_interfaces_mid__msg__ObjectState.
typedef struct dexbot_interfaces_mid__msg__ObjectState__Sequence
{
  dexbot_interfaces_mid__msg__ObjectState * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_mid__msg__ObjectState__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_MID__MSG__DETAIL__OBJECT_STATE__STRUCT_H_
