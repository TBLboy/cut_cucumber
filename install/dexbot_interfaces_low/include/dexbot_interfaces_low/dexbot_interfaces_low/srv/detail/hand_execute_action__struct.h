// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_low:srv/HandExecuteAction.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__HAND_EXECUTE_ACTION__STRUCT_H_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__HAND_EXECUTE_ACTION__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

// Include directives for member types
// Member 'action_name'
#include "rosidl_runtime_c/string.h"

/// Struct defined in srv/HandExecuteAction in the package dexbot_interfaces_low.
typedef struct dexbot_interfaces_low__srv__HandExecuteAction_Request
{
  rosidl_runtime_c__String action_name;
} dexbot_interfaces_low__srv__HandExecuteAction_Request;

// Struct for a sequence of dexbot_interfaces_low__srv__HandExecuteAction_Request.
typedef struct dexbot_interfaces_low__srv__HandExecuteAction_Request__Sequence
{
  dexbot_interfaces_low__srv__HandExecuteAction_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_low__srv__HandExecuteAction_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'message'
// already included above
// #include "rosidl_runtime_c/string.h"

/// Struct defined in srv/HandExecuteAction in the package dexbot_interfaces_low.
typedef struct dexbot_interfaces_low__srv__HandExecuteAction_Response
{
  bool success;
  rosidl_runtime_c__String message;
} dexbot_interfaces_low__srv__HandExecuteAction_Response;

// Struct for a sequence of dexbot_interfaces_low__srv__HandExecuteAction_Response.
typedef struct dexbot_interfaces_low__srv__HandExecuteAction_Response__Sequence
{
  dexbot_interfaces_low__srv__HandExecuteAction_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_low__srv__HandExecuteAction_Response__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__HAND_EXECUTE_ACTION__STRUCT_H_
