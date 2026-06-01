// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from cuttofo_lbot_interfaces:action/ExecuteKnifeCut.idl
// generated code does not contain a copyright notice

#ifndef CUTTOFO_LBOT_INTERFACES__ACTION__DETAIL__EXECUTE_KNIFE_CUT__STRUCT_H_
#define CUTTOFO_LBOT_INTERFACES__ACTION__DETAIL__EXECUTE_KNIFE_CUT__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

// Include directives for member types
// Member 'phase_name'
#include "rosidl_runtime_c/string.h"

/// Struct defined in action/ExecuteKnifeCut in the package cuttofo_lbot_interfaces.
typedef struct cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Goal
{
  rosidl_runtime_c__String phase_name;
} cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Goal;

// Struct for a sequence of cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Goal.
typedef struct cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Goal__Sequence
{
  cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Goal * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Goal__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'message'
// already included above
// #include "rosidl_runtime_c/string.h"

/// Struct defined in action/ExecuteKnifeCut in the package cuttofo_lbot_interfaces.
typedef struct cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Result
{
  bool success;
  rosidl_runtime_c__String message;
  int32_t executed_waypoints;
  double elapsed_s;
} cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Result;

// Struct for a sequence of cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Result.
typedef struct cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Result__Sequence
{
  cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Result * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Result__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'current_phase'
// already included above
// #include "rosidl_runtime_c/string.h"

/// Struct defined in action/ExecuteKnifeCut in the package cuttofo_lbot_interfaces.
typedef struct cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Feedback
{
  rosidl_runtime_c__String current_phase;
  float progress;
  int32_t waypoint_index;
  int32_t waypoint_count;
} cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Feedback;

// Struct for a sequence of cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Feedback.
typedef struct cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Feedback__Sequence
{
  cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Feedback * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Feedback__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'goal_id'
#include "unique_identifier_msgs/msg/detail/uuid__struct.h"
// Member 'goal'
#include "cuttofo_lbot_interfaces/action/detail/execute_knife_cut__struct.h"

/// Struct defined in action/ExecuteKnifeCut in the package cuttofo_lbot_interfaces.
typedef struct cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Request
{
  unique_identifier_msgs__msg__UUID goal_id;
  cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Goal goal;
} cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Request;

// Struct for a sequence of cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Request.
typedef struct cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Request__Sequence
{
  cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'stamp'
#include "builtin_interfaces/msg/detail/time__struct.h"

/// Struct defined in action/ExecuteKnifeCut in the package cuttofo_lbot_interfaces.
typedef struct cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Response
{
  bool accepted;
  builtin_interfaces__msg__Time stamp;
} cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Response;

// Struct for a sequence of cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Response.
typedef struct cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Response__Sequence
{
  cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Response__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__struct.h"

/// Struct defined in action/ExecuteKnifeCut in the package cuttofo_lbot_interfaces.
typedef struct cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Request
{
  unique_identifier_msgs__msg__UUID goal_id;
} cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Request;

// Struct for a sequence of cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Request.
typedef struct cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Request__Sequence
{
  cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'result'
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/execute_knife_cut__struct.h"

/// Struct defined in action/ExecuteKnifeCut in the package cuttofo_lbot_interfaces.
typedef struct cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Response
{
  int8_t status;
  cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Result result;
} cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Response;

// Struct for a sequence of cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Response.
typedef struct cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Response__Sequence
{
  cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Response__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__struct.h"
// Member 'feedback'
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/execute_knife_cut__struct.h"

/// Struct defined in action/ExecuteKnifeCut in the package cuttofo_lbot_interfaces.
typedef struct cuttofo_lbot_interfaces__action__ExecuteKnifeCut_FeedbackMessage
{
  unique_identifier_msgs__msg__UUID goal_id;
  cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Feedback feedback;
} cuttofo_lbot_interfaces__action__ExecuteKnifeCut_FeedbackMessage;

// Struct for a sequence of cuttofo_lbot_interfaces__action__ExecuteKnifeCut_FeedbackMessage.
typedef struct cuttofo_lbot_interfaces__action__ExecuteKnifeCut_FeedbackMessage__Sequence
{
  cuttofo_lbot_interfaces__action__ExecuteKnifeCut_FeedbackMessage * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_lbot_interfaces__action__ExecuteKnifeCut_FeedbackMessage__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // CUTTOFO_LBOT_INTERFACES__ACTION__DETAIL__EXECUTE_KNIFE_CUT__STRUCT_H_
