// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from cuttofo_lbot_interfaces:msg/TofuState.idl
// generated code does not contain a copyright notice
#include "cuttofo_lbot_interfaces/msg/detail/tofu_state__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/detail/header__functions.h"
// Member `pose`
#include "geometry_msgs/msg/detail/pose__functions.h"
// Member `top_corners`
// Member `tcp_target`
#include "geometry_msgs/msg/detail/point__functions.h"
// Member `edge_dir`
#include "geometry_msgs/msg/detail/vector3__functions.h"
// Member `source_status`
// Member `lost_reason`
#include "rosidl_runtime_c/string_functions.h"

bool
cuttofo_lbot_interfaces__msg__TofuState__init(cuttofo_lbot_interfaces__msg__TofuState * msg)
{
  if (!msg) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__init(&msg->header)) {
    cuttofo_lbot_interfaces__msg__TofuState__fini(msg);
    return false;
  }
  // pose
  if (!geometry_msgs__msg__Pose__init(&msg->pose)) {
    cuttofo_lbot_interfaces__msg__TofuState__fini(msg);
    return false;
  }
  // extents
  // confidence
  // top_corners
  if (!geometry_msgs__msg__Point__Sequence__init(&msg->top_corners, 0)) {
    cuttofo_lbot_interfaces__msg__TofuState__fini(msg);
    return false;
  }
  // edge_dir
  if (!geometry_msgs__msg__Vector3__init(&msg->edge_dir)) {
    cuttofo_lbot_interfaces__msg__TofuState__fini(msg);
    return false;
  }
  // tcp_target
  if (!geometry_msgs__msg__Point__init(&msg->tcp_target)) {
    cuttofo_lbot_interfaces__msg__TofuState__fini(msg);
    return false;
  }
  // top_y
  // health_state
  // last_update_age
  // stable_frames
  // source_status
  if (!rosidl_runtime_c__String__init(&msg->source_status)) {
    cuttofo_lbot_interfaces__msg__TofuState__fini(msg);
    return false;
  }
  // lost_reason
  if (!rosidl_runtime_c__String__init(&msg->lost_reason)) {
    cuttofo_lbot_interfaces__msg__TofuState__fini(msg);
    return false;
  }
  // is_valid
  // object_id
  return true;
}

void
cuttofo_lbot_interfaces__msg__TofuState__fini(cuttofo_lbot_interfaces__msg__TofuState * msg)
{
  if (!msg) {
    return;
  }
  // header
  std_msgs__msg__Header__fini(&msg->header);
  // pose
  geometry_msgs__msg__Pose__fini(&msg->pose);
  // extents
  // confidence
  // top_corners
  geometry_msgs__msg__Point__Sequence__fini(&msg->top_corners);
  // edge_dir
  geometry_msgs__msg__Vector3__fini(&msg->edge_dir);
  // tcp_target
  geometry_msgs__msg__Point__fini(&msg->tcp_target);
  // top_y
  // health_state
  // last_update_age
  // stable_frames
  // source_status
  rosidl_runtime_c__String__fini(&msg->source_status);
  // lost_reason
  rosidl_runtime_c__String__fini(&msg->lost_reason);
  // is_valid
  // object_id
}

bool
cuttofo_lbot_interfaces__msg__TofuState__are_equal(const cuttofo_lbot_interfaces__msg__TofuState * lhs, const cuttofo_lbot_interfaces__msg__TofuState * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__are_equal(
      &(lhs->header), &(rhs->header)))
  {
    return false;
  }
  // pose
  if (!geometry_msgs__msg__Pose__are_equal(
      &(lhs->pose), &(rhs->pose)))
  {
    return false;
  }
  // extents
  for (size_t i = 0; i < 3; ++i) {
    if (lhs->extents[i] != rhs->extents[i]) {
      return false;
    }
  }
  // confidence
  if (lhs->confidence != rhs->confidence) {
    return false;
  }
  // top_corners
  if (!geometry_msgs__msg__Point__Sequence__are_equal(
      &(lhs->top_corners), &(rhs->top_corners)))
  {
    return false;
  }
  // edge_dir
  if (!geometry_msgs__msg__Vector3__are_equal(
      &(lhs->edge_dir), &(rhs->edge_dir)))
  {
    return false;
  }
  // tcp_target
  if (!geometry_msgs__msg__Point__are_equal(
      &(lhs->tcp_target), &(rhs->tcp_target)))
  {
    return false;
  }
  // top_y
  if (lhs->top_y != rhs->top_y) {
    return false;
  }
  // health_state
  if (lhs->health_state != rhs->health_state) {
    return false;
  }
  // last_update_age
  if (lhs->last_update_age != rhs->last_update_age) {
    return false;
  }
  // stable_frames
  if (lhs->stable_frames != rhs->stable_frames) {
    return false;
  }
  // source_status
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->source_status), &(rhs->source_status)))
  {
    return false;
  }
  // lost_reason
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->lost_reason), &(rhs->lost_reason)))
  {
    return false;
  }
  // is_valid
  if (lhs->is_valid != rhs->is_valid) {
    return false;
  }
  // object_id
  if (lhs->object_id != rhs->object_id) {
    return false;
  }
  return true;
}

bool
cuttofo_lbot_interfaces__msg__TofuState__copy(
  const cuttofo_lbot_interfaces__msg__TofuState * input,
  cuttofo_lbot_interfaces__msg__TofuState * output)
{
  if (!input || !output) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__copy(
      &(input->header), &(output->header)))
  {
    return false;
  }
  // pose
  if (!geometry_msgs__msg__Pose__copy(
      &(input->pose), &(output->pose)))
  {
    return false;
  }
  // extents
  for (size_t i = 0; i < 3; ++i) {
    output->extents[i] = input->extents[i];
  }
  // confidence
  output->confidence = input->confidence;
  // top_corners
  if (!geometry_msgs__msg__Point__Sequence__copy(
      &(input->top_corners), &(output->top_corners)))
  {
    return false;
  }
  // edge_dir
  if (!geometry_msgs__msg__Vector3__copy(
      &(input->edge_dir), &(output->edge_dir)))
  {
    return false;
  }
  // tcp_target
  if (!geometry_msgs__msg__Point__copy(
      &(input->tcp_target), &(output->tcp_target)))
  {
    return false;
  }
  // top_y
  output->top_y = input->top_y;
  // health_state
  output->health_state = input->health_state;
  // last_update_age
  output->last_update_age = input->last_update_age;
  // stable_frames
  output->stable_frames = input->stable_frames;
  // source_status
  if (!rosidl_runtime_c__String__copy(
      &(input->source_status), &(output->source_status)))
  {
    return false;
  }
  // lost_reason
  if (!rosidl_runtime_c__String__copy(
      &(input->lost_reason), &(output->lost_reason)))
  {
    return false;
  }
  // is_valid
  output->is_valid = input->is_valid;
  // object_id
  output->object_id = input->object_id;
  return true;
}

cuttofo_lbot_interfaces__msg__TofuState *
cuttofo_lbot_interfaces__msg__TofuState__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_lbot_interfaces__msg__TofuState * msg = (cuttofo_lbot_interfaces__msg__TofuState *)allocator.allocate(sizeof(cuttofo_lbot_interfaces__msg__TofuState), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(cuttofo_lbot_interfaces__msg__TofuState));
  bool success = cuttofo_lbot_interfaces__msg__TofuState__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
cuttofo_lbot_interfaces__msg__TofuState__destroy(cuttofo_lbot_interfaces__msg__TofuState * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    cuttofo_lbot_interfaces__msg__TofuState__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
cuttofo_lbot_interfaces__msg__TofuState__Sequence__init(cuttofo_lbot_interfaces__msg__TofuState__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_lbot_interfaces__msg__TofuState * data = NULL;

  if (size) {
    data = (cuttofo_lbot_interfaces__msg__TofuState *)allocator.zero_allocate(size, sizeof(cuttofo_lbot_interfaces__msg__TofuState), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = cuttofo_lbot_interfaces__msg__TofuState__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        cuttofo_lbot_interfaces__msg__TofuState__fini(&data[i - 1]);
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
cuttofo_lbot_interfaces__msg__TofuState__Sequence__fini(cuttofo_lbot_interfaces__msg__TofuState__Sequence * array)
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
      cuttofo_lbot_interfaces__msg__TofuState__fini(&array->data[i]);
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

cuttofo_lbot_interfaces__msg__TofuState__Sequence *
cuttofo_lbot_interfaces__msg__TofuState__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_lbot_interfaces__msg__TofuState__Sequence * array = (cuttofo_lbot_interfaces__msg__TofuState__Sequence *)allocator.allocate(sizeof(cuttofo_lbot_interfaces__msg__TofuState__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = cuttofo_lbot_interfaces__msg__TofuState__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
cuttofo_lbot_interfaces__msg__TofuState__Sequence__destroy(cuttofo_lbot_interfaces__msg__TofuState__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    cuttofo_lbot_interfaces__msg__TofuState__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
cuttofo_lbot_interfaces__msg__TofuState__Sequence__are_equal(const cuttofo_lbot_interfaces__msg__TofuState__Sequence * lhs, const cuttofo_lbot_interfaces__msg__TofuState__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!cuttofo_lbot_interfaces__msg__TofuState__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
cuttofo_lbot_interfaces__msg__TofuState__Sequence__copy(
  const cuttofo_lbot_interfaces__msg__TofuState__Sequence * input,
  cuttofo_lbot_interfaces__msg__TofuState__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(cuttofo_lbot_interfaces__msg__TofuState);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    cuttofo_lbot_interfaces__msg__TofuState * data =
      (cuttofo_lbot_interfaces__msg__TofuState *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!cuttofo_lbot_interfaces__msg__TofuState__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          cuttofo_lbot_interfaces__msg__TofuState__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!cuttofo_lbot_interfaces__msg__TofuState__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
