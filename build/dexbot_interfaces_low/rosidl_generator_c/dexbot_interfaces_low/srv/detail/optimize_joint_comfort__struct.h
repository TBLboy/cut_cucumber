// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from dexbot_interfaces_low:srv/OptimizeJointComfort.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__OPTIMIZE_JOINT_COMFORT__STRUCT_H_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__OPTIMIZE_JOINT_COMFORT__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

// Include directives for member types
// Member 'margins_deg'
#include "rosidl_runtime_c/primitives_sequence.h"

/// Struct defined in srv/OptimizeJointComfort in the package dexbot_interfaces_low.
typedef struct dexbot_interfaces_low__srv__OptimizeJointComfort_Request
{
  /// len=7
  rosidl_runtime_c__float__Sequence margins_deg;
  int32_t max_iterations;
  float learning_rate;
  float weight_limit;
  float weight_mid;
  float weight_smooth;
  float pose_tolerance_m;
  float pose_tolerance_rad;
  /// 0.0-1.0, 0 uses default
  float speed;
  /// 0 means default
  float zone_mm;
  /// apply motion if true
  bool move;
} dexbot_interfaces_low__srv__OptimizeJointComfort_Request;

// Struct for a sequence of dexbot_interfaces_low__srv__OptimizeJointComfort_Request.
typedef struct dexbot_interfaces_low__srv__OptimizeJointComfort_Request__Sequence
{
  dexbot_interfaces_low__srv__OptimizeJointComfort_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_low__srv__OptimizeJointComfort_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'message'
#include "rosidl_runtime_c/string.h"

/// Struct defined in srv/OptimizeJointComfort in the package dexbot_interfaces_low.
typedef struct dexbot_interfaces_low__srv__OptimizeJointComfort_Response
{
  bool success;
  rosidl_runtime_c__String message;
  float min_distance_before_deg;
  float min_distance_after_deg;
  bool all_satisfied;
  int32_t iterations;
} dexbot_interfaces_low__srv__OptimizeJointComfort_Response;

// Struct for a sequence of dexbot_interfaces_low__srv__OptimizeJointComfort_Response.
typedef struct dexbot_interfaces_low__srv__OptimizeJointComfort_Response__Sequence
{
  dexbot_interfaces_low__srv__OptimizeJointComfort_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} dexbot_interfaces_low__srv__OptimizeJointComfort_Response__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__OPTIMIZE_JOINT_COMFORT__STRUCT_H_
