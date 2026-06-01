// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from cuttofo_lbot_interfaces:action/MoveToPreparePose.idl
// generated code does not contain a copyright notice

#ifndef CUTTOFO_LBOT_INTERFACES__ACTION__DETAIL__MOVE_TO_PREPARE_POSE__STRUCT_H_
#define CUTTOFO_LBOT_INTERFACES__ACTION__DETAIL__MOVE_TO_PREPARE_POSE__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

// Include directives for member types
// Member 'manual_target_pose'
#include "geometry_msgs/msg/detail/pose__struct.h"

/// Struct defined in action/MoveToPreparePose in the package cuttofo_lbot_interfaces.
typedef struct cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal
{
  double plane_angle_deg;
  bool use_vision;
  geometry_msgs__msg__Pose manual_target_pose;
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
  bool staged_motion_enable;
  double staged_via_progress;
  double staged_orientation_slerp;
  int32_t staged_zone_mm;
} cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal;

// Struct for a sequence of cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal.
typedef struct cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence
{
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'reached_tcp_pose'
// already included above
// #include "geometry_msgs/msg/detail/pose__struct.h"
// Member 'reached_joints'
#include "rosidl_runtime_c/primitives_sequence.h"
// Member 'message'
#include "rosidl_runtime_c/string.h"

/// Struct defined in action/MoveToPreparePose in the package cuttofo_lbot_interfaces.
typedef struct cuttofo_lbot_interfaces__action__MoveToPreparePose_Result
{
  bool success;
  geometry_msgs__msg__Pose reached_tcp_pose;
  rosidl_runtime_c__double__Sequence reached_joints;
  double position_error_mm;
  rosidl_runtime_c__String message;
} cuttofo_lbot_interfaces__action__MoveToPreparePose_Result;

// Struct for a sequence of cuttofo_lbot_interfaces__action__MoveToPreparePose_Result.
typedef struct cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence
{
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Result * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'current_phase'
// already included above
// #include "rosidl_runtime_c/string.h"
// Member 'current_joints'
// already included above
// #include "rosidl_runtime_c/primitives_sequence.h"

/// Struct defined in action/MoveToPreparePose in the package cuttofo_lbot_interfaces.
typedef struct cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback
{
  rosidl_runtime_c__String current_phase;
  float progress;
  double position_error_mm;
  rosidl_runtime_c__double__Sequence current_joints;
} cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback;

// Struct for a sequence of cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback.
typedef struct cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence
{
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'goal_id'
#include "unique_identifier_msgs/msg/detail/uuid__struct.h"
// Member 'goal'
#include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__struct.h"

/// Struct defined in action/MoveToPreparePose in the package cuttofo_lbot_interfaces.
typedef struct cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request
{
  unique_identifier_msgs__msg__UUID goal_id;
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal goal;
} cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request;

// Struct for a sequence of cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request.
typedef struct cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence
{
  cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'stamp'
#include "builtin_interfaces/msg/detail/time__struct.h"

/// Struct defined in action/MoveToPreparePose in the package cuttofo_lbot_interfaces.
typedef struct cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response
{
  bool accepted;
  builtin_interfaces__msg__Time stamp;
} cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response;

// Struct for a sequence of cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response.
typedef struct cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence
{
  cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__struct.h"

/// Struct defined in action/MoveToPreparePose in the package cuttofo_lbot_interfaces.
typedef struct cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request
{
  unique_identifier_msgs__msg__UUID goal_id;
} cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request;

// Struct for a sequence of cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request.
typedef struct cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence
{
  cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'result'
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__struct.h"

/// Struct defined in action/MoveToPreparePose in the package cuttofo_lbot_interfaces.
typedef struct cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response
{
  int8_t status;
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Result result;
} cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response;

// Struct for a sequence of cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response.
typedef struct cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence
{
  cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__struct.h"
// Member 'feedback'
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__struct.h"

/// Struct defined in action/MoveToPreparePose in the package cuttofo_lbot_interfaces.
typedef struct cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage
{
  unique_identifier_msgs__msg__UUID goal_id;
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback feedback;
} cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage;

// Struct for a sequence of cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage.
typedef struct cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence
{
  cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // CUTTOFO_LBOT_INTERFACES__ACTION__DETAIL__MOVE_TO_PREPARE_POSE__STRUCT_H_
