// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from cuttofo_skill_interfaces:action/ExecuteTofuPrepare.idl
// generated code does not contain a copyright notice

#ifndef CUTTOFO_SKILL_INTERFACES__ACTION__DETAIL__EXECUTE_TOFU_PREPARE__STRUCT_H_
#define CUTTOFO_SKILL_INTERFACES__ACTION__DETAIL__EXECUTE_TOFU_PREPARE__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

// Include directives for member types
// Member 'profile'
#include "rosidl_runtime_c/string.h"
// Member 'manual_target_pose'
#include "geometry_msgs/msg/detail/pose__struct.h"

/// Struct defined in action/ExecuteTofuPrepare in the package cuttofo_skill_interfaces.
typedef struct cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal
{
  rosidl_runtime_c__String profile;
  bool use_vision;
  geometry_msgs__msg__Pose manual_target_pose;
  double plane_angle_deg;
  double offset_a;
  double vertical_offset;
  bool edge_align;
  double timeout_s;
  int32_t candidate_count;
  int32_t preview_steps;
  double cut_depth;
  double safety_margin_deg;
  double joint_speed;
  double arrival_tolerance_deg;
  double arrival_timeout_s;
  bool fk_verify;
} cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal;

// Struct for a sequence of cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal.
typedef struct cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal__Sequence
{
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'message'
// Member 'error_tag'
// Member 'stage_path'
// already included above
// #include "rosidl_runtime_c/string.h"
// Member 'reached_tcp_pose'
// already included above
// #include "geometry_msgs/msg/detail/pose__struct.h"
// Member 'reached_joints'
#include "rosidl_runtime_c/primitives_sequence.h"

/// Struct defined in action/ExecuteTofuPrepare in the package cuttofo_skill_interfaces.
typedef struct cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result
{
  bool success;
  rosidl_runtime_c__String message;
  int32_t error_code;
  rosidl_runtime_c__String error_tag;
  rosidl_runtime_c__String stage_path;
  geometry_msgs__msg__Pose reached_tcp_pose;
  rosidl_runtime_c__double__Sequence reached_joints;
  double position_error_mm;
} cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result;

// Struct for a sequence of cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result.
typedef struct cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__Sequence
{
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'current_stage'
// already included above
// #include "rosidl_runtime_c/string.h"
// Member 'current_joints'
// already included above
// #include "rosidl_runtime_c/primitives_sequence.h"

/// Struct defined in action/ExecuteTofuPrepare in the package cuttofo_skill_interfaces.
typedef struct cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback
{
  rosidl_runtime_c__String current_stage;
  float progress;
  rosidl_runtime_c__double__Sequence current_joints;
} cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback;

// Struct for a sequence of cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback.
typedef struct cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__Sequence
{
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'goal_id'
#include "unique_identifier_msgs/msg/detail/uuid__struct.h"
// Member 'goal'
#include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__struct.h"

/// Struct defined in action/ExecuteTofuPrepare in the package cuttofo_skill_interfaces.
typedef struct cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request
{
  unique_identifier_msgs__msg__UUID goal_id;
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal goal;
} cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request;

// Struct for a sequence of cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request.
typedef struct cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request__Sequence
{
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'stamp'
#include "builtin_interfaces/msg/detail/time__struct.h"

/// Struct defined in action/ExecuteTofuPrepare in the package cuttofo_skill_interfaces.
typedef struct cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response
{
  bool accepted;
  builtin_interfaces__msg__Time stamp;
} cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response;

// Struct for a sequence of cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response.
typedef struct cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response__Sequence
{
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__struct.h"

/// Struct defined in action/ExecuteTofuPrepare in the package cuttofo_skill_interfaces.
typedef struct cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request
{
  unique_identifier_msgs__msg__UUID goal_id;
} cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request;

// Struct for a sequence of cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request.
typedef struct cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request__Sequence
{
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'result'
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__struct.h"

/// Struct defined in action/ExecuteTofuPrepare in the package cuttofo_skill_interfaces.
typedef struct cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response
{
  int8_t status;
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result result;
} cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response;

// Struct for a sequence of cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response.
typedef struct cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response__Sequence
{
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__struct.h"
// Member 'feedback'
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__struct.h"

/// Struct defined in action/ExecuteTofuPrepare in the package cuttofo_skill_interfaces.
typedef struct cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage
{
  unique_identifier_msgs__msg__UUID goal_id;
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback feedback;
} cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage;

// Struct for a sequence of cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage.
typedef struct cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage__Sequence
{
  cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // CUTTOFO_SKILL_INTERFACES__ACTION__DETAIL__EXECUTE_TOFU_PREPARE__STRUCT_H_
