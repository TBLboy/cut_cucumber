// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from cuttofo_skill_interfaces:srv/ResumeTofuCutRound.idl
// generated code does not contain a copyright notice

#ifndef CUTTOFO_SKILL_INTERFACES__SRV__DETAIL__RESUME_TOFU_CUT_ROUND__STRUCT_H_
#define CUTTOFO_SKILL_INTERFACES__SRV__DETAIL__RESUME_TOFU_CUT_ROUND__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

/// Struct defined in srv/ResumeTofuCutRound in the package cuttofo_skill_interfaces.
typedef struct cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request
{
  int32_t round_index;
} cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request;

// Struct for a sequence of cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request.
typedef struct cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence
{
  cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'message'
#include "rosidl_runtime_c/string.h"

/// Struct defined in srv/ResumeTofuCutRound in the package cuttofo_skill_interfaces.
typedef struct cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response
{
  bool accepted;
  rosidl_runtime_c__String message;
} cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response;

// Struct for a sequence of cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response.
typedef struct cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence
{
  cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // CUTTOFO_SKILL_INTERFACES__SRV__DETAIL__RESUME_TOFU_CUT_ROUND__STRUCT_H_
