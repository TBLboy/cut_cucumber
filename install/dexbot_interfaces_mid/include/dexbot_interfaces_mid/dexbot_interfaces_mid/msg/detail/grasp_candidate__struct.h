// NOLINT: This file starts with a BOM since it contain non-ASCII characters
// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_mid:msg/GraspCandidate.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_MID__MSG__DETAIL__GRASP_CANDIDATE__STRUCT_H_
#define DEXBOT_INTERFACES_MID__MSG__DETAIL__GRASP_CANDIDATE__STRUCT_H_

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
// Member 'grasp_pose'
#include "geometry_msgs/msg/detail/pose__struct.h"
// Member 'approach_vector'
// Member 'retreat_vector'
#include "geometry_msgs/msg/detail/vector3__struct.h"
// Member 'contact_points'
#include "geometry_msgs/msg/detail/point__struct.h"
// Member 'template_id'
#include "rosidl_runtime_c/string.h"

/// Struct defined in msg/GraspCandidate in the package dexbot_interfaces_mid.
/**
  * GraspCandidate - 抓取候选方案
 */
typedef struct dexbot_interfaces_mid__msg__GraspCandidate
{
  std_msgs__msg__Header header;
  /// 抓取位姿 (MUST)
  /// 抓取位姿
  geometry_msgs__msg__Pose grasp_pose;
  /// 接近方向 (法向量)
  geometry_msgs__msg__Vector3 approach_vector;
  /// 撤离方向
  geometry_msgs__msg__Vector3 retreat_vector;
  /// 力控参数 (OPTIONAL)
  /// 力控阈值 (N)
  float force_threshold;
  /// 夹爪张开宽度 (m)
  float gripper_width;
  /// 刚度系数
  float stiffness;
  /// 阻尼系数
  float damping;
  /// 接触预测 (OPTIONAL)
  /// 接触点预测
  geometry_msgs__msg__Point__Sequence contact_points;
  /// 元数据
  /// 使用的模板ID
  rosidl_runtime_c__String template_id;
  /// 抓取质量评分 (0.0-1.0)
  float quality_score;
} dexbot_interfaces_mid__msg__GraspCandidate;

// Struct for a sequence of dexbot_interfaces_mid__msg__GraspCandidate.
typedef struct dexbot_interfaces_mid__msg__GraspCandidate__Sequence
{
  dexbot_interfaces_mid__msg__GraspCandidate * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_mid__msg__GraspCandidate__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_MID__MSG__DETAIL__GRASP_CANDIDATE__STRUCT_H_
