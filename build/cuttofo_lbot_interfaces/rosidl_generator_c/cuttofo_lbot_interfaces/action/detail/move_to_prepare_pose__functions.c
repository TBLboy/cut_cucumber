// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from cuttofo_lbot_interfaces:action/MoveToPreparePose.idl
// generated code does not contain a copyright notice
#include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


// Include directives for member types
// Member `manual_target_pose`
#include "geometry_msgs/msg/detail/pose__functions.h"

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__init(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal * msg)
{
  if (!msg) {
    return false;
  }
  // plane_angle_deg
  // use_vision
  // manual_target_pose
  if (!geometry_msgs__msg__Pose__init(&msg->manual_target_pose)) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__fini(msg);
    return false;
  }
  // offset_a
  // vertical_offset
  // edge_align
  // timeout_s
  // candidate_count
  // preview_steps
  // cut_depth
  // safety_margin_deg
  // joint_speed
  // arrival_tolerance_deg
  // arrival_timeout_s
  // staged_motion_enable
  // staged_via_progress
  // staged_orientation_slerp
  // staged_zone_mm
  return true;
}

void
cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__fini(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal * msg)
{
  if (!msg) {
    return;
  }
  // plane_angle_deg
  // use_vision
  // manual_target_pose
  geometry_msgs__msg__Pose__fini(&msg->manual_target_pose);
  // offset_a
  // vertical_offset
  // edge_align
  // timeout_s
  // candidate_count
  // preview_steps
  // cut_depth
  // safety_margin_deg
  // joint_speed
  // arrival_tolerance_deg
  // arrival_timeout_s
  // staged_motion_enable
  // staged_via_progress
  // staged_orientation_slerp
  // staged_zone_mm
}

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__are_equal(const cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal * lhs, const cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // plane_angle_deg
  if (lhs->plane_angle_deg != rhs->plane_angle_deg) {
    return false;
  }
  // use_vision
  if (lhs->use_vision != rhs->use_vision) {
    return false;
  }
  // manual_target_pose
  if (!geometry_msgs__msg__Pose__are_equal(
      &(lhs->manual_target_pose), &(rhs->manual_target_pose)))
  {
    return false;
  }
  // offset_a
  if (lhs->offset_a != rhs->offset_a) {
    return false;
  }
  // vertical_offset
  if (lhs->vertical_offset != rhs->vertical_offset) {
    return false;
  }
  // edge_align
  if (lhs->edge_align != rhs->edge_align) {
    return false;
  }
  // timeout_s
  if (lhs->timeout_s != rhs->timeout_s) {
    return false;
  }
  // candidate_count
  if (lhs->candidate_count != rhs->candidate_count) {
    return false;
  }
  // preview_steps
  if (lhs->preview_steps != rhs->preview_steps) {
    return false;
  }
  // cut_depth
  if (lhs->cut_depth != rhs->cut_depth) {
    return false;
  }
  // safety_margin_deg
  if (lhs->safety_margin_deg != rhs->safety_margin_deg) {
    return false;
  }
  // joint_speed
  if (lhs->joint_speed != rhs->joint_speed) {
    return false;
  }
  // arrival_tolerance_deg
  if (lhs->arrival_tolerance_deg != rhs->arrival_tolerance_deg) {
    return false;
  }
  // arrival_timeout_s
  if (lhs->arrival_timeout_s != rhs->arrival_timeout_s) {
    return false;
  }
  // staged_motion_enable
  if (lhs->staged_motion_enable != rhs->staged_motion_enable) {
    return false;
  }
  // staged_via_progress
  if (lhs->staged_via_progress != rhs->staged_via_progress) {
    return false;
  }
  // staged_orientation_slerp
  if (lhs->staged_orientation_slerp != rhs->staged_orientation_slerp) {
    return false;
  }
  // staged_zone_mm
  if (lhs->staged_zone_mm != rhs->staged_zone_mm) {
    return false;
  }
  return true;
}

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__copy(
  const cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal * input,
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal * output)
{
  if (!input || !output) {
    return false;
  }
  // plane_angle_deg
  output->plane_angle_deg = input->plane_angle_deg;
  // use_vision
  output->use_vision = input->use_vision;
  // manual_target_pose
  if (!geometry_msgs__msg__Pose__copy(
      &(input->manual_target_pose), &(output->manual_target_pose)))
  {
    return false;
  }
  // offset_a
  output->offset_a = input->offset_a;
  // vertical_offset
  output->vertical_offset = input->vertical_offset;
  // edge_align
  output->edge_align = input->edge_align;
  // timeout_s
  output->timeout_s = input->timeout_s;
  // candidate_count
  output->candidate_count = input->candidate_count;
  // preview_steps
  output->preview_steps = input->preview_steps;
  // cut_depth
  output->cut_depth = input->cut_depth;
  // safety_margin_deg
  output->safety_margin_deg = input->safety_margin_deg;
  // joint_speed
  output->joint_speed = input->joint_speed;
  // arrival_tolerance_deg
  output->arrival_tolerance_deg = input->arrival_tolerance_deg;
  // arrival_timeout_s
  output->arrival_timeout_s = input->arrival_timeout_s;
  // staged_motion_enable
  output->staged_motion_enable = input->staged_motion_enable;
  // staged_via_progress
  output->staged_via_progress = input->staged_via_progress;
  // staged_orientation_slerp
  output->staged_orientation_slerp = input->staged_orientation_slerp;
  // staged_zone_mm
  output->staged_zone_mm = input->staged_zone_mm;
  return true;
}

cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal *
cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal * msg = (cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal *)allocator.allocate(sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal));
  bool success = cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__destroy(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence__init(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal * data = NULL;

  if (size) {
    data = (cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal *)allocator.zero_allocate(size, sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__fini(&data[i - 1]);
      }
      allocator.deallocate(data, allocator.state);
      return false;
    }
  }
  array->data = data;
  array->size = size;
  array->capacity = size;
  return true;
}

void
cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence__fini(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence * array)
{
  if (!array) {
    return;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();

  if (array->data) {
    // ensure that data and capacity values are consistent
    assert(array->capacity > 0);
    // finalize all array elements
    for (size_t i = 0; i < array->capacity; ++i) {
      cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__fini(&array->data[i]);
    }
    allocator.deallocate(array->data, allocator.state);
    array->data = NULL;
    array->size = 0;
    array->capacity = 0;
  } else {
    // ensure that data, size, and capacity values are consistent
    assert(0 == array->size);
    assert(0 == array->capacity);
  }
}

cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence *
cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence * array = (cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence *)allocator.allocate(sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence__destroy(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence__are_equal(const cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence * lhs, const cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence__copy(
  const cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence * input,
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal * data =
      (cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}


// Include directives for member types
// Member `reached_tcp_pose`
// already included above
// #include "geometry_msgs/msg/detail/pose__functions.h"
// Member `reached_joints`
#include "rosidl_runtime_c/primitives_sequence_functions.h"
// Member `message`
#include "rosidl_runtime_c/string_functions.h"

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__init(cuttofo_lbot_interfaces__action__MoveToPreparePose_Result * msg)
{
  if (!msg) {
    return false;
  }
  // success
  // reached_tcp_pose
  if (!geometry_msgs__msg__Pose__init(&msg->reached_tcp_pose)) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__fini(msg);
    return false;
  }
  // reached_joints
  if (!rosidl_runtime_c__double__Sequence__init(&msg->reached_joints, 0)) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__fini(msg);
    return false;
  }
  // position_error_mm
  // message
  if (!rosidl_runtime_c__String__init(&msg->message)) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__fini(msg);
    return false;
  }
  return true;
}

void
cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__fini(cuttofo_lbot_interfaces__action__MoveToPreparePose_Result * msg)
{
  if (!msg) {
    return;
  }
  // success
  // reached_tcp_pose
  geometry_msgs__msg__Pose__fini(&msg->reached_tcp_pose);
  // reached_joints
  rosidl_runtime_c__double__Sequence__fini(&msg->reached_joints);
  // position_error_mm
  // message
  rosidl_runtime_c__String__fini(&msg->message);
}

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__are_equal(const cuttofo_lbot_interfaces__action__MoveToPreparePose_Result * lhs, const cuttofo_lbot_interfaces__action__MoveToPreparePose_Result * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // success
  if (lhs->success != rhs->success) {
    return false;
  }
  // reached_tcp_pose
  if (!geometry_msgs__msg__Pose__are_equal(
      &(lhs->reached_tcp_pose), &(rhs->reached_tcp_pose)))
  {
    return false;
  }
  // reached_joints
  if (!rosidl_runtime_c__double__Sequence__are_equal(
      &(lhs->reached_joints), &(rhs->reached_joints)))
  {
    return false;
  }
  // position_error_mm
  if (lhs->position_error_mm != rhs->position_error_mm) {
    return false;
  }
  // message
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->message), &(rhs->message)))
  {
    return false;
  }
  return true;
}

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__copy(
  const cuttofo_lbot_interfaces__action__MoveToPreparePose_Result * input,
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Result * output)
{
  if (!input || !output) {
    return false;
  }
  // success
  output->success = input->success;
  // reached_tcp_pose
  if (!geometry_msgs__msg__Pose__copy(
      &(input->reached_tcp_pose), &(output->reached_tcp_pose)))
  {
    return false;
  }
  // reached_joints
  if (!rosidl_runtime_c__double__Sequence__copy(
      &(input->reached_joints), &(output->reached_joints)))
  {
    return false;
  }
  // position_error_mm
  output->position_error_mm = input->position_error_mm;
  // message
  if (!rosidl_runtime_c__String__copy(
      &(input->message), &(output->message)))
  {
    return false;
  }
  return true;
}

cuttofo_lbot_interfaces__action__MoveToPreparePose_Result *
cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Result * msg = (cuttofo_lbot_interfaces__action__MoveToPreparePose_Result *)allocator.allocate(sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Result), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Result));
  bool success = cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__destroy(cuttofo_lbot_interfaces__action__MoveToPreparePose_Result * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence__init(cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Result * data = NULL;

  if (size) {
    data = (cuttofo_lbot_interfaces__action__MoveToPreparePose_Result *)allocator.zero_allocate(size, sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Result), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__fini(&data[i - 1]);
      }
      allocator.deallocate(data, allocator.state);
      return false;
    }
  }
  array->data = data;
  array->size = size;
  array->capacity = size;
  return true;
}

void
cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence__fini(cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence * array)
{
  if (!array) {
    return;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();

  if (array->data) {
    // ensure that data and capacity values are consistent
    assert(array->capacity > 0);
    // finalize all array elements
    for (size_t i = 0; i < array->capacity; ++i) {
      cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__fini(&array->data[i]);
    }
    allocator.deallocate(array->data, allocator.state);
    array->data = NULL;
    array->size = 0;
    array->capacity = 0;
  } else {
    // ensure that data, size, and capacity values are consistent
    assert(0 == array->size);
    assert(0 == array->capacity);
  }
}

cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence *
cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence * array = (cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence *)allocator.allocate(sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence__destroy(cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence__are_equal(const cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence * lhs, const cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence__copy(
  const cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence * input,
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Result);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Result * data =
      (cuttofo_lbot_interfaces__action__MoveToPreparePose_Result *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}


// Include directives for member types
// Member `current_phase`
// already included above
// #include "rosidl_runtime_c/string_functions.h"
// Member `current_joints`
// already included above
// #include "rosidl_runtime_c/primitives_sequence_functions.h"

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__init(cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback * msg)
{
  if (!msg) {
    return false;
  }
  // current_phase
  if (!rosidl_runtime_c__String__init(&msg->current_phase)) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__fini(msg);
    return false;
  }
  // progress
  // position_error_mm
  // current_joints
  if (!rosidl_runtime_c__double__Sequence__init(&msg->current_joints, 0)) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__fini(msg);
    return false;
  }
  return true;
}

void
cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__fini(cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback * msg)
{
  if (!msg) {
    return;
  }
  // current_phase
  rosidl_runtime_c__String__fini(&msg->current_phase);
  // progress
  // position_error_mm
  // current_joints
  rosidl_runtime_c__double__Sequence__fini(&msg->current_joints);
}

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__are_equal(const cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback * lhs, const cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // current_phase
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->current_phase), &(rhs->current_phase)))
  {
    return false;
  }
  // progress
  if (lhs->progress != rhs->progress) {
    return false;
  }
  // position_error_mm
  if (lhs->position_error_mm != rhs->position_error_mm) {
    return false;
  }
  // current_joints
  if (!rosidl_runtime_c__double__Sequence__are_equal(
      &(lhs->current_joints), &(rhs->current_joints)))
  {
    return false;
  }
  return true;
}

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__copy(
  const cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback * input,
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback * output)
{
  if (!input || !output) {
    return false;
  }
  // current_phase
  if (!rosidl_runtime_c__String__copy(
      &(input->current_phase), &(output->current_phase)))
  {
    return false;
  }
  // progress
  output->progress = input->progress;
  // position_error_mm
  output->position_error_mm = input->position_error_mm;
  // current_joints
  if (!rosidl_runtime_c__double__Sequence__copy(
      &(input->current_joints), &(output->current_joints)))
  {
    return false;
  }
  return true;
}

cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback *
cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback * msg = (cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback *)allocator.allocate(sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback));
  bool success = cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__destroy(cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence__init(cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback * data = NULL;

  if (size) {
    data = (cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback *)allocator.zero_allocate(size, sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__fini(&data[i - 1]);
      }
      allocator.deallocate(data, allocator.state);
      return false;
    }
  }
  array->data = data;
  array->size = size;
  array->capacity = size;
  return true;
}

void
cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence__fini(cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence * array)
{
  if (!array) {
    return;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();

  if (array->data) {
    // ensure that data and capacity values are consistent
    assert(array->capacity > 0);
    // finalize all array elements
    for (size_t i = 0; i < array->capacity; ++i) {
      cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__fini(&array->data[i]);
    }
    allocator.deallocate(array->data, allocator.state);
    array->data = NULL;
    array->size = 0;
    array->capacity = 0;
  } else {
    // ensure that data, size, and capacity values are consistent
    assert(0 == array->size);
    assert(0 == array->capacity);
  }
}

cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence *
cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence * array = (cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence *)allocator.allocate(sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence__destroy(cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence__are_equal(const cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence * lhs, const cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence__copy(
  const cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence * input,
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback * data =
      (cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}


// Include directives for member types
// Member `goal_id`
#include "unique_identifier_msgs/msg/detail/uuid__functions.h"
// Member `goal`
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__functions.h"

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__init(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request * msg)
{
  if (!msg) {
    return false;
  }
  // goal_id
  if (!unique_identifier_msgs__msg__UUID__init(&msg->goal_id)) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__fini(msg);
    return false;
  }
  // goal
  if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__init(&msg->goal)) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__fini(msg);
    return false;
  }
  return true;
}

void
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__fini(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request * msg)
{
  if (!msg) {
    return;
  }
  // goal_id
  unique_identifier_msgs__msg__UUID__fini(&msg->goal_id);
  // goal
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__fini(&msg->goal);
}

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__are_equal(const cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request * lhs, const cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // goal_id
  if (!unique_identifier_msgs__msg__UUID__are_equal(
      &(lhs->goal_id), &(rhs->goal_id)))
  {
    return false;
  }
  // goal
  if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__are_equal(
      &(lhs->goal), &(rhs->goal)))
  {
    return false;
  }
  return true;
}

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__copy(
  const cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request * input,
  cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request * output)
{
  if (!input || !output) {
    return false;
  }
  // goal_id
  if (!unique_identifier_msgs__msg__UUID__copy(
      &(input->goal_id), &(output->goal_id)))
  {
    return false;
  }
  // goal
  if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__copy(
      &(input->goal), &(output->goal)))
  {
    return false;
  }
  return true;
}

cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request *
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request * msg = (cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request *)allocator.allocate(sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request));
  bool success = cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__destroy(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence__init(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request * data = NULL;

  if (size) {
    data = (cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request *)allocator.zero_allocate(size, sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__fini(&data[i - 1]);
      }
      allocator.deallocate(data, allocator.state);
      return false;
    }
  }
  array->data = data;
  array->size = size;
  array->capacity = size;
  return true;
}

void
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence__fini(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence * array)
{
  if (!array) {
    return;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();

  if (array->data) {
    // ensure that data and capacity values are consistent
    assert(array->capacity > 0);
    // finalize all array elements
    for (size_t i = 0; i < array->capacity; ++i) {
      cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__fini(&array->data[i]);
    }
    allocator.deallocate(array->data, allocator.state);
    array->data = NULL;
    array->size = 0;
    array->capacity = 0;
  } else {
    // ensure that data, size, and capacity values are consistent
    assert(0 == array->size);
    assert(0 == array->capacity);
  }
}

cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence *
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence * array = (cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence *)allocator.allocate(sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence__destroy(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence__are_equal(const cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence * lhs, const cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence__copy(
  const cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence * input,
  cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request * data =
      (cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}


// Include directives for member types
// Member `stamp`
#include "builtin_interfaces/msg/detail/time__functions.h"

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__init(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response * msg)
{
  if (!msg) {
    return false;
  }
  // accepted
  // stamp
  if (!builtin_interfaces__msg__Time__init(&msg->stamp)) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__fini(msg);
    return false;
  }
  return true;
}

void
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__fini(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response * msg)
{
  if (!msg) {
    return;
  }
  // accepted
  // stamp
  builtin_interfaces__msg__Time__fini(&msg->stamp);
}

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__are_equal(const cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response * lhs, const cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // accepted
  if (lhs->accepted != rhs->accepted) {
    return false;
  }
  // stamp
  if (!builtin_interfaces__msg__Time__are_equal(
      &(lhs->stamp), &(rhs->stamp)))
  {
    return false;
  }
  return true;
}

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__copy(
  const cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response * input,
  cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response * output)
{
  if (!input || !output) {
    return false;
  }
  // accepted
  output->accepted = input->accepted;
  // stamp
  if (!builtin_interfaces__msg__Time__copy(
      &(input->stamp), &(output->stamp)))
  {
    return false;
  }
  return true;
}

cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response *
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response * msg = (cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response *)allocator.allocate(sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response));
  bool success = cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__destroy(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence__init(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response * data = NULL;

  if (size) {
    data = (cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response *)allocator.zero_allocate(size, sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__fini(&data[i - 1]);
      }
      allocator.deallocate(data, allocator.state);
      return false;
    }
  }
  array->data = data;
  array->size = size;
  array->capacity = size;
  return true;
}

void
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence__fini(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence * array)
{
  if (!array) {
    return;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();

  if (array->data) {
    // ensure that data and capacity values are consistent
    assert(array->capacity > 0);
    // finalize all array elements
    for (size_t i = 0; i < array->capacity; ++i) {
      cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__fini(&array->data[i]);
    }
    allocator.deallocate(array->data, allocator.state);
    array->data = NULL;
    array->size = 0;
    array->capacity = 0;
  } else {
    // ensure that data, size, and capacity values are consistent
    assert(0 == array->size);
    assert(0 == array->capacity);
  }
}

cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence *
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence * array = (cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence *)allocator.allocate(sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence__destroy(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence__are_equal(const cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence * lhs, const cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence__copy(
  const cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence * input,
  cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response * data =
      (cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}


// Include directives for member types
// Member `goal_id`
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__functions.h"

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__init(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request * msg)
{
  if (!msg) {
    return false;
  }
  // goal_id
  if (!unique_identifier_msgs__msg__UUID__init(&msg->goal_id)) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__fini(msg);
    return false;
  }
  return true;
}

void
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__fini(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request * msg)
{
  if (!msg) {
    return;
  }
  // goal_id
  unique_identifier_msgs__msg__UUID__fini(&msg->goal_id);
}

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__are_equal(const cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request * lhs, const cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // goal_id
  if (!unique_identifier_msgs__msg__UUID__are_equal(
      &(lhs->goal_id), &(rhs->goal_id)))
  {
    return false;
  }
  return true;
}

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__copy(
  const cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request * input,
  cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request * output)
{
  if (!input || !output) {
    return false;
  }
  // goal_id
  if (!unique_identifier_msgs__msg__UUID__copy(
      &(input->goal_id), &(output->goal_id)))
  {
    return false;
  }
  return true;
}

cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request *
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request * msg = (cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request *)allocator.allocate(sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request));
  bool success = cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__destroy(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence__init(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request * data = NULL;

  if (size) {
    data = (cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request *)allocator.zero_allocate(size, sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__fini(&data[i - 1]);
      }
      allocator.deallocate(data, allocator.state);
      return false;
    }
  }
  array->data = data;
  array->size = size;
  array->capacity = size;
  return true;
}

void
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence__fini(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence * array)
{
  if (!array) {
    return;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();

  if (array->data) {
    // ensure that data and capacity values are consistent
    assert(array->capacity > 0);
    // finalize all array elements
    for (size_t i = 0; i < array->capacity; ++i) {
      cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__fini(&array->data[i]);
    }
    allocator.deallocate(array->data, allocator.state);
    array->data = NULL;
    array->size = 0;
    array->capacity = 0;
  } else {
    // ensure that data, size, and capacity values are consistent
    assert(0 == array->size);
    assert(0 == array->capacity);
  }
}

cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence *
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence * array = (cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence *)allocator.allocate(sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence__destroy(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence__are_equal(const cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence * lhs, const cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence__copy(
  const cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence * input,
  cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request * data =
      (cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}


// Include directives for member types
// Member `result`
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__functions.h"

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__init(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response * msg)
{
  if (!msg) {
    return false;
  }
  // status
  // result
  if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__init(&msg->result)) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__fini(msg);
    return false;
  }
  return true;
}

void
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__fini(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response * msg)
{
  if (!msg) {
    return;
  }
  // status
  // result
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__fini(&msg->result);
}

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__are_equal(const cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response * lhs, const cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // status
  if (lhs->status != rhs->status) {
    return false;
  }
  // result
  if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__are_equal(
      &(lhs->result), &(rhs->result)))
  {
    return false;
  }
  return true;
}

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__copy(
  const cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response * input,
  cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response * output)
{
  if (!input || !output) {
    return false;
  }
  // status
  output->status = input->status;
  // result
  if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__copy(
      &(input->result), &(output->result)))
  {
    return false;
  }
  return true;
}

cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response *
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response * msg = (cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response *)allocator.allocate(sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response));
  bool success = cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__destroy(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence__init(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response * data = NULL;

  if (size) {
    data = (cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response *)allocator.zero_allocate(size, sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__fini(&data[i - 1]);
      }
      allocator.deallocate(data, allocator.state);
      return false;
    }
  }
  array->data = data;
  array->size = size;
  array->capacity = size;
  return true;
}

void
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence__fini(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence * array)
{
  if (!array) {
    return;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();

  if (array->data) {
    // ensure that data and capacity values are consistent
    assert(array->capacity > 0);
    // finalize all array elements
    for (size_t i = 0; i < array->capacity; ++i) {
      cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__fini(&array->data[i]);
    }
    allocator.deallocate(array->data, allocator.state);
    array->data = NULL;
    array->size = 0;
    array->capacity = 0;
  } else {
    // ensure that data, size, and capacity values are consistent
    assert(0 == array->size);
    assert(0 == array->capacity);
  }
}

cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence *
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence * array = (cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence *)allocator.allocate(sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence__destroy(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence__are_equal(const cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence * lhs, const cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence__copy(
  const cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence * input,
  cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response * data =
      (cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}


// Include directives for member types
// Member `goal_id`
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__functions.h"
// Member `feedback`
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__functions.h"

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__init(cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage * msg)
{
  if (!msg) {
    return false;
  }
  // goal_id
  if (!unique_identifier_msgs__msg__UUID__init(&msg->goal_id)) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__fini(msg);
    return false;
  }
  // feedback
  if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__init(&msg->feedback)) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__fini(msg);
    return false;
  }
  return true;
}

void
cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__fini(cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage * msg)
{
  if (!msg) {
    return;
  }
  // goal_id
  unique_identifier_msgs__msg__UUID__fini(&msg->goal_id);
  // feedback
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__fini(&msg->feedback);
}

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__are_equal(const cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage * lhs, const cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // goal_id
  if (!unique_identifier_msgs__msg__UUID__are_equal(
      &(lhs->goal_id), &(rhs->goal_id)))
  {
    return false;
  }
  // feedback
  if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__are_equal(
      &(lhs->feedback), &(rhs->feedback)))
  {
    return false;
  }
  return true;
}

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__copy(
  const cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage * input,
  cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage * output)
{
  if (!input || !output) {
    return false;
  }
  // goal_id
  if (!unique_identifier_msgs__msg__UUID__copy(
      &(input->goal_id), &(output->goal_id)))
  {
    return false;
  }
  // feedback
  if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__copy(
      &(input->feedback), &(output->feedback)))
  {
    return false;
  }
  return true;
}

cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage *
cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage * msg = (cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage *)allocator.allocate(sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage));
  bool success = cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__destroy(cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence__init(cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage * data = NULL;

  if (size) {
    data = (cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage *)allocator.zero_allocate(size, sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__fini(&data[i - 1]);
      }
      allocator.deallocate(data, allocator.state);
      return false;
    }
  }
  array->data = data;
  array->size = size;
  array->capacity = size;
  return true;
}

void
cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence__fini(cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence * array)
{
  if (!array) {
    return;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();

  if (array->data) {
    // ensure that data and capacity values are consistent
    assert(array->capacity > 0);
    // finalize all array elements
    for (size_t i = 0; i < array->capacity; ++i) {
      cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__fini(&array->data[i]);
    }
    allocator.deallocate(array->data, allocator.state);
    array->data = NULL;
    array->size = 0;
    array->capacity = 0;
  } else {
    // ensure that data, size, and capacity values are consistent
    assert(0 == array->size);
    assert(0 == array->capacity);
  }
}

cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence *
cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence * array = (cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence *)allocator.allocate(sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence__destroy(cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence__are_equal(const cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence * lhs, const cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence__copy(
  const cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence * input,
  cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage * data =
      (cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
