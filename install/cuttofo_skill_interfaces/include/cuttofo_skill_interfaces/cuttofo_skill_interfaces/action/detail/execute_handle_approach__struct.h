// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from cuttofo_skill_interfaces:action/ExecuteHandleApproach.idl
// generated code does not contain a copyright notice

#ifndef CUTTOFO_SKILL_INTERFACES__ACTION__DETAIL__EXECUTE_HANDLE_APPROACH__STRUCT_H_
#define CUTTOFO_SKILL_INTERFACES__ACTION__DETAIL__EXECUTE_HANDLE_APPROACH__STRUCT_H_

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
// Member 'handle_pose'
#include "geometry_msgs/msg/detail/pose__struct.h"

/// Struct defined in action/ExecuteHandleApproach in the package cuttofo_skill_interfaces.
typedef struct cuttofo_skill_interfaces__action__ExecuteHandleApproach_Goal
{
  rosidl_runtime_c__String profile;
  bool use_perception;
  geometry_msgs__msg__Pose handle_pose;
  double lock_timeout_s;
} cuttofo_skill_interfaces__action__ExecuteHandleApproach_Goal;

// Struct for a sequence of cuttofo_skill_interfaces__action__ExecuteHandleApproach_Goal.
typedef struct cuttofo_skill_interfaces__action__ExecuteHandleApproach_Goal__Sequence
{
  cuttofo_skill_interfaces__action__ExecuteHandleApproach_Goal * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_skill_interfaces__action__ExecuteHandleApproach_Goal__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'message'
// Member 'error_tag'
// Member 'stage_path'
// already included above
// #include "rosidl_runtime_c/string.h"
// Member 'final_tcp_pose'
// already included above
// #include "geometry_msgs/msg/detail/pose__struct.h"

/// Struct defined in action/ExecuteHandleApproach in the package cuttofo_skill_interfaces.
typedef struct cuttofo_skill_interfaces__action__ExecuteHandleApproach_Result
{
  bool success;
  rosidl_runtime_c__String message;
  int32_t error_code;
  rosidl_runtime_c__String error_tag;
  rosidl_runtime_c__String stage_path;
  geometry_msgs__msg__Pose final_tcp_pose;
} cuttofo_skill_interfaces__action__ExecuteHandleApproach_Result;

// Struct for a sequence of cuttofo_skill_interfaces__action__ExecuteHandleApproach_Result.
typedef struct cuttofo_skill_interfaces__action__ExecuteHandleApproach_Result__Sequence
{
  cuttofo_skill_interfaces__action__ExecuteHandleApproach_Result * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_skill_interfaces__action__ExecuteHandleApproach_Result__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'current_stage'
// already included above
// #include "rosidl_runtime_c/string.h"

/// Struct defined in action/ExecuteHandleApproach in the package cuttofo_skill_interfaces.
typedef struct cuttofo_skill_interfaces__action__ExecuteHandleApproach_Feedback
{
  rosidl_runtime_c__String current_stage;
  float progress;
} cuttofo_skill_interfaces__action__ExecuteHandleApproach_Feedback;

// Struct for a sequence of cuttofo_skill_interfaces__action__ExecuteHandleApproach_Feedback.
typedef struct cuttofo_skill_interfaces__action__ExecuteHandleApproach_Feedback__Sequence
{
  cuttofo_skill_interfaces__action__ExecuteHandleApproach_Feedback * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_skill_interfaces__action__ExecuteHandleApproach_Feedback__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'goal_id'
#include "unique_identifier_msgs/msg/detail/uuid__struct.h"
// Member 'goal'
#include "cuttofo_skill_interfaces/action/detail/execute_handle_approach__struct.h"

/// Struct defined in action/ExecuteHandleApproach in the package cuttofo_skill_interfaces.
typedef struct cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Request
{
  unique_identifier_msgs__msg__UUID goal_id;
  cuttofo_skill_interfaces__action__ExecuteHandleApproach_Goal goal;
} cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Request;

// Struct for a sequence of cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Request.
typedef struct cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Request__Sequence
{
  cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'stamp'
#include "builtin_interfaces/msg/detail/time__struct.h"

/// Struct defined in action/ExecuteHandleApproach in the package cuttofo_skill_interfaces.
typedef struct cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Response
{
  bool accepted;
  builtin_interfaces__msg__Time stamp;
} cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Response;

// Struct for a sequence of cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Response.
typedef struct cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Response__Sequence
{
  cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Response__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__struct.h"

/// Struct defined in action/ExecuteHandleApproach in the package cuttofo_skill_interfaces.
typedef struct cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Request
{
  unique_identifier_msgs__msg__UUID goal_id;
} cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Request;

// Struct for a sequence of cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Request.
typedef struct cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Request__Sequence
{
  cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'result'
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_handle_approach__struct.h"

/// Struct defined in action/ExecuteHandleApproach in the package cuttofo_skill_interfaces.
typedef struct cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Response
{
  int8_t status;
  cuttofo_skill_interfaces__action__ExecuteHandleApproach_Result result;
} cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Response;

// Struct for a sequence of cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Response.
typedef struct cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Response__Sequence
{
  cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Response__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__struct.h"
// Member 'feedback'
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_handle_approach__struct.h"

/// Struct defined in action/ExecuteHandleApproach in the package cuttofo_skill_interfaces.
typedef struct cuttofo_skill_interfaces__action__ExecuteHandleApproach_FeedbackMessage
{
  unique_identifier_msgs__msg__UUID goal_id;
  cuttofo_skill_interfaces__action__ExecuteHandleApproach_Feedback feedback;
} cuttofo_skill_interfaces__action__ExecuteHandleApproach_FeedbackMessage;

// Struct for a sequence of cuttofo_skill_interfaces__action__ExecuteHandleApproach_FeedbackMessage.
typedef struct cuttofo_skill_interfaces__action__ExecuteHandleApproach_FeedbackMessage__Sequence
{
  cuttofo_skill_interfaces__action__ExecuteHandleApproach_FeedbackMessage * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_skill_interfaces__action__ExecuteHandleApproach_FeedbackMessage__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // CUTTOFO_SKILL_INTERFACES__ACTION__DETAIL__EXECUTE_HANDLE_APPROACH__STRUCT_H_
