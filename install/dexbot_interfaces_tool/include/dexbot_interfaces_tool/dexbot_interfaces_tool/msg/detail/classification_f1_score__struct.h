// NOLINT: This file starts with a BOM since it contain non-ASCII characters
// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_tool:msg/ClassificationF1Score.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__CLASSIFICATION_F1_SCORE__STRUCT_H_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__CLASSIFICATION_F1_SCORE__STRUCT_H_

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
// Member 'fruit_class'
// Member 'batch_id'
#include "rosidl_runtime_c/string.h"

/// Struct defined in msg/ClassificationF1Score in the package dexbot_interfaces_tool.
/**
  * 感知层指标消息
  * 水果分类F1分数
 */
typedef struct dexbot_interfaces_tool__msg__ClassificationF1Score
{
  std_msgs__msg__Header header;
  /// 真阳性数量
  int32_t true_positives;
  /// 假阳性数量 (误报)
  int32_t false_positives;
  /// 假阴性数量 (漏报)
  int32_t false_negatives;
  /// 精确率 Precision = TP / (TP + FP)
  double precision;
  /// 召回率 Recall = TP / (TP + FN)
  double recall;
  /// F1分数 = 2 * (Precision * Recall) / (Precision + Recall)
  double f1_score;
  /// 水果类别
  rosidl_runtime_c__String fruit_class;
  /// 评估批次ID
  rosidl_runtime_c__String batch_id;
} dexbot_interfaces_tool__msg__ClassificationF1Score;

// Struct for a sequence of dexbot_interfaces_tool__msg__ClassificationF1Score.
typedef struct dexbot_interfaces_tool__msg__ClassificationF1Score__Sequence
{
  dexbot_interfaces_tool__msg__ClassificationF1Score * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_tool__msg__ClassificationF1Score__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__CLASSIFICATION_F1_SCORE__STRUCT_H_
