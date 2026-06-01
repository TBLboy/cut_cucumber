// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from dexbot_interfaces_tool:msg/PlacementAccuracy.idl
// generated code does not contain a copyright notice
#include "dexbot_interfaces_tool/msg/detail/placement_accuracy__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/detail/header__functions.h"
// Member `target_position`
// Member `actual_position`
#include "geometry_msgs/msg/detail/point__functions.h"
// Member `task_id`
#include "rosidl_runtime_c/string_functions.h"

bool
dexbot_interfaces_tool__msg__PlacementAccuracy__init(dexbot_interfaces_tool__msg__PlacementAccuracy * msg)
{
  if (!msg) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__init(&msg->header)) {
    dexbot_interfaces_tool__msg__PlacementAccuracy__fini(msg);
    return false;
  }
  // target_position
  if (!geometry_msgs__msg__Point__init(&msg->target_position)) {
    dexbot_interfaces_tool__msg__PlacementAccuracy__fini(msg);
    return false;
  }
  // actual_position
  if (!geometry_msgs__msg__Point__init(&msg->actual_position)) {
    dexbot_interfaces_tool__msg__PlacementAccuracy__fini(msg);
    return false;
  }
  // position_error_m
  // target_angle_rad
  // actual_angle_rad
  // angle_error_rad
  // angle_error_deg
  // meets_threshold
  // task_id
  if (!rosidl_runtime_c__String__init(&msg->task_id)) {
    dexbot_interfaces_tool__msg__PlacementAccuracy__fini(msg);
    return false;
  }
  return true;
}

void
dexbot_interfaces_tool__msg__PlacementAccuracy__fini(dexbot_interfaces_tool__msg__PlacementAccuracy * msg)
{
  if (!msg) {
    return;
  }
  // header
  std_msgs__msg__Header__fini(&msg->header);
  // target_position
  geometry_msgs__msg__Point__fini(&msg->target_position);
  // actual_position
  geometry_msgs__msg__Point__fini(&msg->actual_position);
  // position_error_m
  // target_angle_rad
  // actual_angle_rad
  // angle_error_rad
  // angle_error_deg
  // meets_threshold
  // task_id
  rosidl_runtime_c__String__fini(&msg->task_id);
}

bool
dexbot_interfaces_tool__msg__PlacementAccuracy__are_equal(const dexbot_interfaces_tool__msg__PlacementAccuracy * lhs, const dexbot_interfaces_tool__msg__PlacementAccuracy * rhs)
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
  // target_position
  if (!geometry_msgs__msg__Point__are_equal(
      &(lhs->target_position), &(rhs->target_position)))
  {
    return false;
  }
  // actual_position
  if (!geometry_msgs__msg__Point__are_equal(
      &(lhs->actual_position), &(rhs->actual_position)))
  {
    return false;
  }
  // position_error_m
  if (lhs->position_error_m != rhs->position_error_m) {
    return false;
  }
  // target_angle_rad
  if (lhs->target_angle_rad != rhs->target_angle_rad) {
    return false;
  }
  // actual_angle_rad
  if (lhs->actual_angle_rad != rhs->actual_angle_rad) {
    return false;
  }
  // angle_error_rad
  if (lhs->angle_error_rad != rhs->angle_error_rad) {
    return false;
  }
  // angle_error_deg
  if (lhs->angle_error_deg != rhs->angle_error_deg) {
    return false;
  }
  // meets_threshold
  if (lhs->meets_threshold != rhs->meets_threshold) {
    return false;
  }
  // task_id
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->task_id), &(rhs->task_id)))
  {
    return false;
  }
  return true;
}

bool
dexbot_interfaces_tool__msg__PlacementAccuracy__copy(
  const dexbot_interfaces_tool__msg__PlacementAccuracy * input,
  dexbot_interfaces_tool__msg__PlacementAccuracy * output)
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
  // target_position
  if (!geometry_msgs__msg__Point__copy(
      &(input->target_position), &(output->target_position)))
  {
    return false;
  }
  // actual_position
  if (!geometry_msgs__msg__Point__copy(
      &(input->actual_position), &(output->actual_position)))
  {
    return false;
  }
  // position_error_m
  output->position_error_m = input->position_error_m;
  // target_angle_rad
  output->target_angle_rad = input->target_angle_rad;
  // actual_angle_rad
  output->actual_angle_rad = input->actual_angle_rad;
  // angle_error_rad
  output->angle_error_rad = input->angle_error_rad;
  // angle_error_deg
  output->angle_error_deg = input->angle_error_deg;
  // meets_threshold
  output->meets_threshold = input->meets_threshold;
  // task_id
  if (!rosidl_runtime_c__String__copy(
      &(input->task_id), &(output->task_id)))
  {
    return false;
  }
  return true;
}

dexbot_interfaces_tool__msg__PlacementAccuracy *
dexbot_interfaces_tool__msg__PlacementAccuracy__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_tool__msg__PlacementAccuracy * msg = (dexbot_interfaces_tool__msg__PlacementAccuracy *)allocator.allocate(sizeof(dexbot_interfaces_tool__msg__PlacementAccuracy), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_tool__msg__PlacementAccuracy));
  bool success = dexbot_interfaces_tool__msg__PlacementAccuracy__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_tool__msg__PlacementAccuracy__destroy(dexbot_interfaces_tool__msg__PlacementAccuracy * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_tool__msg__PlacementAccuracy__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_tool__msg__PlacementAccuracy__Sequence__init(dexbot_interfaces_tool__msg__PlacementAccuracy__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_tool__msg__PlacementAccuracy * data = NULL;

  if (size) {
    data = (dexbot_interfaces_tool__msg__PlacementAccuracy *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_tool__msg__PlacementAccuracy), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_tool__msg__PlacementAccuracy__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_tool__msg__PlacementAccuracy__fini(&data[i - 1]);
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
dexbot_interfaces_tool__msg__PlacementAccuracy__Sequence__fini(dexbot_interfaces_tool__msg__PlacementAccuracy__Sequence * array)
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
      dexbot_interfaces_tool__msg__PlacementAccuracy__fini(&array->data[i]);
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

dexbot_interfaces_tool__msg__PlacementAccuracy__Sequence *
dexbot_interfaces_tool__msg__PlacementAccuracy__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_tool__msg__PlacementAccuracy__Sequence * array = (dexbot_interfaces_tool__msg__PlacementAccuracy__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_tool__msg__PlacementAccuracy__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_tool__msg__PlacementAccuracy__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_tool__msg__PlacementAccuracy__Sequence__destroy(dexbot_interfaces_tool__msg__PlacementAccuracy__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_tool__msg__PlacementAccuracy__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_tool__msg__PlacementAccuracy__Sequence__are_equal(const dexbot_interfaces_tool__msg__PlacementAccuracy__Sequence * lhs, const dexbot_interfaces_tool__msg__PlacementAccuracy__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_tool__msg__PlacementAccuracy__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_tool__msg__PlacementAccuracy__Sequence__copy(
  const dexbot_interfaces_tool__msg__PlacementAccuracy__Sequence * input,
  dexbot_interfaces_tool__msg__PlacementAccuracy__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_tool__msg__PlacementAccuracy);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_tool__msg__PlacementAccuracy * data =
      (dexbot_interfaces_tool__msg__PlacementAccuracy *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_tool__msg__PlacementAccuracy__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_tool__msg__PlacementAccuracy__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_tool__msg__PlacementAccuracy__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
