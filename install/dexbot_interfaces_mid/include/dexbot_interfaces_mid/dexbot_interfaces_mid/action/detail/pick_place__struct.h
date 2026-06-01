// NOLINT: This file starts with a BOM since it contain non-ASCII characters
// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_mid:action/PickPlace.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_MID__ACTION__DETAIL__PICK_PLACE__STRUCT_H_
#define DEXBOT_INTERFACES_MID__ACTION__DETAIL__PICK_PLACE__STRUCT_H_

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
// Member 'grasp_candidate'
#include "dexbot_interfaces_mid/msg/detail/grasp_candidate__struct.h"
// Member 'place_pose'
#include "geometry_msgs/msg/detail/pose__struct.h"
// Member 'experiment_id'
#include "rosidl_runtime_c/string.h"

/// Struct defined in action/PickPlace in the package dexbot_interfaces_mid.
typedef struct dexbot_interfaces_mid__action__PickPlace_Goal
{
  /// Goal
  std_msgs__msg__Header header;
  /// 抓取策略
  dexbot_interfaces_mid__msg__GraspCandidate grasp_candidate;
  /// 放置点位
  geometry_msgs__msg__Pose place_pose;
  /// 实验ID
  rosidl_runtime_c__String experiment_id;
  /// 速度缩放 (0.0-1.0)
  float speed_scaling;
} dexbot_interfaces_mid__action__PickPlace_Goal;

// Struct for a sequence of dexbot_interfaces_mid__action__PickPlace_Goal.
typedef struct dexbot_interfaces_mid__action__PickPlace_Goal__Sequence
{
  dexbot_interfaces_mid__action__PickPlace_Goal * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_mid__action__PickPlace_Goal__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'metrics'
#include "dexbot_interfaces_mid/msg/detail/episode_metrics__struct.h"
// Member 'message'
// already included above
// #include "rosidl_runtime_c/string.h"

/// Struct defined in action/PickPlace in the package dexbot_interfaces_mid.
typedef struct dexbot_interfaces_mid__action__PickPlace_Result
{
  /// Result
  /// 整体是否成功
  bool success;
  /// 评估指标
  dexbot_interfaces_mid__msg__EpisodeMetrics metrics;
  /// 状态消息
  rosidl_runtime_c__String message;
} dexbot_interfaces_mid__action__PickPlace_Result;

// Struct for a sequence of dexbot_interfaces_mid__action__PickPlace_Result.
typedef struct dexbot_interfaces_mid__action__PickPlace_Result__Sequence
{
  dexbot_interfaces_mid__action__PickPlace_Result * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_mid__action__PickPlace_Result__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'current_phase'
// already included above
// #include "rosidl_runtime_c/string.h"

/// Struct defined in action/PickPlace in the package dexbot_interfaces_mid.
typedef struct dexbot_interfaces_mid__action__PickPlace_Feedback
{
  /// Feedback
  /// 当前阶段 ("approaching"/"grasping"/"lifting"/"placing"/"retracting")
  rosidl_runtime_c__String current_phase;
  /// 进度 (0.0-1.0)
  float progress;
  /// 当前接触力 (N)
  float current_force;
} dexbot_interfaces_mid__action__PickPlace_Feedback;

// Struct for a sequence of dexbot_interfaces_mid__action__PickPlace_Feedback.
typedef struct dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence
{
  dexbot_interfaces_mid__action__PickPlace_Feedback * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'goal_id'
#include "unique_identifier_msgs/msg/detail/uuid__struct.h"
// Member 'goal'
#include "dexbot_interfaces_mid/action/detail/pick_place__struct.h"

/// Struct defined in action/PickPlace in the package dexbot_interfaces_mid.
typedef struct dexbot_interfaces_mid__action__PickPlace_SendGoal_Request
{
  unique_identifier_msgs__msg__UUID goal_id;
  dexbot_interfaces_mid__action__PickPlace_Goal goal;
} dexbot_interfaces_mid__action__PickPlace_SendGoal_Request;

// Struct for a sequence of dexbot_interfaces_mid__action__PickPlace_SendGoal_Request.
typedef struct dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence
{
  dexbot_interfaces_mid__action__PickPlace_SendGoal_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'stamp'
#include "builtin_interfaces/msg/detail/time__struct.h"

/// Struct defined in action/PickPlace in the package dexbot_interfaces_mid.
typedef struct dexbot_interfaces_mid__action__PickPlace_SendGoal_Response
{
  bool accepted;
  builtin_interfaces__msg__Time stamp;
} dexbot_interfaces_mid__action__PickPlace_SendGoal_Response;

// Struct for a sequence of dexbot_interfaces_mid__action__PickPlace_SendGoal_Response.
typedef struct dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence
{
  dexbot_interfaces_mid__action__PickPlace_SendGoal_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__struct.h"

/// Struct defined in action/PickPlace in the package dexbot_interfaces_mid.
typedef struct dexbot_interfaces_mid__action__PickPlace_GetResult_Request
{
  unique_identifier_msgs__msg__UUID goal_id;
} dexbot_interfaces_mid__action__PickPlace_GetResult_Request;

// Struct for a sequence of dexbot_interfaces_mid__action__PickPlace_GetResult_Request.
typedef struct dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence
{
  dexbot_interfaces_mid__action__PickPlace_GetResult_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'result'
// already included above
// #include "dexbot_interfaces_mid/action/detail/pick_place__struct.h"

/// Struct defined in action/PickPlace in the package dexbot_interfaces_mid.
typedef struct dexbot_interfaces_mid__action__PickPlace_GetResult_Response
{
  int8_t status;
  dexbot_interfaces_mid__action__PickPlace_Result result;
} dexbot_interfaces_mid__action__PickPlace_GetResult_Response;

// Struct for a sequence of dexbot_interfaces_mid__action__PickPlace_GetResult_Response.
typedef struct dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence
{
  dexbot_interfaces_mid__action__PickPlace_GetResult_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__struct.h"
// Member 'feedback'
// already included above
// #include "dexbot_interfaces_mid/action/detail/pick_place__struct.h"

/// Struct defined in action/PickPlace in the package dexbot_interfaces_mid.
typedef struct dexbot_interfaces_mid__action__PickPlace_FeedbackMessage
{
  unique_identifier_msgs__msg__UUID goal_id;
  dexbot_interfaces_mid__action__PickPlace_Feedback feedback;
} dexbot_interfaces_mid__action__PickPlace_FeedbackMessage;

// Struct for a sequence of dexbot_interfaces_mid__action__PickPlace_FeedbackMessage.
typedef struct dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence
{
  dexbot_interfaces_mid__action__PickPlace_FeedbackMessage * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_MID__ACTION__DETAIL__PICK_PLACE__STRUCT_H_
