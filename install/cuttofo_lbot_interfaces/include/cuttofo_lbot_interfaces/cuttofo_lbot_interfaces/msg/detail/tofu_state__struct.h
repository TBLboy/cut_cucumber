// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from cuttofo_lbot_interfaces:msg/TofuState.idl
// generated code does not contain a copyright notice

#ifndef CUTTOFO_LBOT_INTERFACES__MSG__DETAIL__TOFU_STATE__STRUCT_H_
#define CUTTOFO_LBOT_INTERFACES__MSG__DETAIL__TOFU_STATE__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

/// Constant 'HEALTH_TRACKING'.
enum
{
  cuttofo_lbot_interfaces__msg__TofuState__HEALTH_TRACKING = 0
};

/// Constant 'HEALTH_STALE'.
enum
{
  cuttofo_lbot_interfaces__msg__TofuState__HEALTH_STALE = 1
};

/// Constant 'HEALTH_LOST'.
enum
{
  cuttofo_lbot_interfaces__msg__TofuState__HEALTH_LOST = 2
};

// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__struct.h"
// Member 'pose'
#include "geometry_msgs/msg/detail/pose__struct.h"
// Member 'top_corners'
// Member 'tcp_target'
#include "geometry_msgs/msg/detail/point__struct.h"
// Member 'edge_dir'
#include "geometry_msgs/msg/detail/vector3__struct.h"
// Member 'source_status'
// Member 'lost_reason'
#include "rosidl_runtime_c/string.h"

/// Struct defined in msg/TofuState in the package cuttofo_lbot_interfaces.
typedef struct cuttofo_lbot_interfaces__msg__TofuState
{
  std_msgs__msg__Header header;
  geometry_msgs__msg__Pose pose;
  float extents[3];
  float confidence;
  geometry_msgs__msg__Point__Sequence top_corners;
  geometry_msgs__msg__Vector3 edge_dir;
  geometry_msgs__msg__Point tcp_target;
  float top_y;
  uint8_t health_state;
  float last_update_age;
  uint32_t stable_frames;
  rosidl_runtime_c__String source_status;
  rosidl_runtime_c__String lost_reason;
  bool is_valid;
  uint32_t object_id;
} cuttofo_lbot_interfaces__msg__TofuState;

// Struct for a sequence of cuttofo_lbot_interfaces__msg__TofuState.
typedef struct cuttofo_lbot_interfaces__msg__TofuState__Sequence
{
  cuttofo_lbot_interfaces__msg__TofuState * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} cuttofo_lbot_interfaces__msg__TofuState__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // CUTTOFO_LBOT_INTERFACES__MSG__DETAIL__TOFU_STATE__STRUCT_H_
