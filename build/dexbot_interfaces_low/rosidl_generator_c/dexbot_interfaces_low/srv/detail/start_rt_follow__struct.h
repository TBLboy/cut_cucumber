// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_low:srv/StartRtFollow.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_RT_FOLLOW__STRUCT_H_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_RT_FOLLOW__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

// Include directives for member types
// Member 'seq'
#include "rosidl_runtime_c/string.h"

/// Struct defined in srv/StartRtFollow in the package dexbot_interfaces_low.
typedef struct dexbot_interfaces_low__srv__StartRtFollow_Request
{
  /// e.g. "1-3,8"
  rosidl_runtime_c__String seq;
  float hz;
  float segment_s;
  float state_ms;
  /// 0.0-1.0, 0 uses default
  float speed;
} dexbot_interfaces_low__srv__StartRtFollow_Request;

// Struct for a sequence of dexbot_interfaces_low__srv__StartRtFollow_Request.
typedef struct dexbot_interfaces_low__srv__StartRtFollow_Request__Sequence
{
  dexbot_interfaces_low__srv__StartRtFollow_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_low__srv__StartRtFollow_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'message'
// already included above
// #include "rosidl_runtime_c/string.h"

/// Struct defined in srv/StartRtFollow in the package dexbot_interfaces_low.
typedef struct dexbot_interfaces_low__srv__StartRtFollow_Response
{
  bool success;
  rosidl_runtime_c__String message;
} dexbot_interfaces_low__srv__StartRtFollow_Response;

// Struct for a sequence of dexbot_interfaces_low__srv__StartRtFollow_Response.
typedef struct dexbot_interfaces_low__srv__StartRtFollow_Response__Sequence
{
  dexbot_interfaces_low__srv__StartRtFollow_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_low__srv__StartRtFollow_Response__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_RT_FOLLOW__STRUCT_H_
