// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from dexbot_interfaces_tool:msg/GraspSuccessRate.idl
// generated code does not contain a copyright notice
#include "dexbot_interfaces_tool/msg/detail/grasp_success_rate__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/detail/header__functions.h"
// Member `start_time`
// Member `end_time`
#include "builtin_interfaces/msg/detail/time__functions.h"

bool
dexbot_interfaces_tool__msg__GraspSuccessRate__init(dexbot_interfaces_tool__msg__GraspSuccessRate * msg)
{
  if (!msg) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__init(&msg->header)) {
    dexbot_interfaces_tool__msg__GraspSuccessRate__fini(msg);
    return false;
  }
  // total_attempts
  // successful_grasps
  // failed_grasps
  // missed_grasps
  // drops
  // damages
  // placement_errors
  // success_rate
  // start_time
  if (!builtin_interfaces__msg__Time__init(&msg->start_time)) {
    dexbot_interfaces_tool__msg__GraspSuccessRate__fini(msg);
    return false;
  }
  // end_time
  if (!builtin_interfaces__msg__Time__init(&msg->end_time)) {
    dexbot_interfaces_tool__msg__GraspSuccessRate__fini(msg);
    return false;
  }
  return true;
}

void
dexbot_interfaces_tool__msg__GraspSuccessRate__fini(dexbot_interfaces_tool__msg__GraspSuccessRate * msg)
{
  if (!msg) {
    return;
  }
  // header
  std_msgs__msg__Header__fini(&msg->header);
  // total_attempts
  // successful_grasps
  // failed_grasps
  // missed_grasps
  // drops
  // damages
  // placement_errors
  // success_rate
  // start_time
  builtin_interfaces__msg__Time__fini(&msg->start_time);
  // end_time
  builtin_interfaces__msg__Time__fini(&msg->end_time);
}

bool
dexbot_interfaces_tool__msg__GraspSuccessRate__are_equal(const dexbot_interfaces_tool__msg__GraspSuccessRate * lhs, const dexbot_interfaces_tool__msg__GraspSuccessRate * rhs)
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
  // total_attempts
  if (lhs->total_attempts != rhs->total_attempts) {
    return false;
  }
  // successful_grasps
  if (lhs->successful_grasps != rhs->successful_grasps) {
    return false;
  }
  // failed_grasps
  if (lhs->failed_grasps != rhs->failed_grasps) {
    return false;
  }
  // missed_grasps
  if (lhs->missed_grasps != rhs->missed_grasps) {
    return false;
  }
  // drops
  if (lhs->drops != rhs->drops) {
    return false;
  }
  // damages
  if (lhs->damages != rhs->damages) {
    return false;
  }
  // placement_errors
  if (lhs->placement_errors != rhs->placement_errors) {
    return false;
  }
  // success_rate
  if (lhs->success_rate != rhs->success_rate) {
    return false;
  }
  // start_time
  if (!builtin_interfaces__msg__Time__are_equal(
      &(lhs->start_time), &(rhs->start_time)))
  {
    return false;
  }
  // end_time
  if (!builtin_interfaces__msg__Time__are_equal(
      &(lhs->end_time), &(rhs->end_time)))
  {
    return false;
  }
  return true;
}

bool
dexbot_interfaces_tool__msg__GraspSuccessRate__copy(
  const dexbot_interfaces_tool__msg__GraspSuccessRate * input,
  dexbot_interfaces_tool__msg__GraspSuccessRate * output)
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
  // total_attempts
  output->total_attempts = input->total_attempts;
  // successful_grasps
  output->successful_grasps = input->successful_grasps;
  // failed_grasps
  output->failed_grasps = input->failed_grasps;
  // missed_grasps
  output->missed_grasps = input->missed_grasps;
  // drops
  output->drops = input->drops;
  // damages
  output->damages = input->damages;
  // placement_errors
  output->placement_errors = input->placement_errors;
  // success_rate
  output->success_rate = input->success_rate;
  // start_time
  if (!builtin_interfaces__msg__Time__copy(
      &(input->start_time), &(output->start_time)))
  {
    return false;
  }
  // end_time
  if (!builtin_interfaces__msg__Time__copy(
      &(input->end_time), &(output->end_time)))
  {
    return false;
  }
  return true;
}

dexbot_interfaces_tool__msg__GraspSuccessRate *
dexbot_interfaces_tool__msg__GraspSuccessRate__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_tool__msg__GraspSuccessRate * msg = (dexbot_interfaces_tool__msg__GraspSuccessRate *)allocator.allocate(sizeof(dexbot_interfaces_tool__msg__GraspSuccessRate), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_tool__msg__GraspSuccessRate));
  bool success = dexbot_interfaces_tool__msg__GraspSuccessRate__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_tool__msg__GraspSuccessRate__destroy(dexbot_interfaces_tool__msg__GraspSuccessRate * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_tool__msg__GraspSuccessRate__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_tool__msg__GraspSuccessRate__Sequence__init(dexbot_interfaces_tool__msg__GraspSuccessRate__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_tool__msg__GraspSuccessRate * data = NULL;

  if (size) {
    data = (dexbot_interfaces_tool__msg__GraspSuccessRate *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_tool__msg__GraspSuccessRate), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_tool__msg__GraspSuccessRate__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_tool__msg__GraspSuccessRate__fini(&data[i - 1]);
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
dexbot_interfaces_tool__msg__GraspSuccessRate__Sequence__fini(dexbot_interfaces_tool__msg__GraspSuccessRate__Sequence * array)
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
      dexbot_interfaces_tool__msg__GraspSuccessRate__fini(&array->data[i]);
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

dexbot_interfaces_tool__msg__GraspSuccessRate__Sequence *
dexbot_interfaces_tool__msg__GraspSuccessRate__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_tool__msg__GraspSuccessRate__Sequence * array = (dexbot_interfaces_tool__msg__GraspSuccessRate__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_tool__msg__GraspSuccessRate__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_tool__msg__GraspSuccessRate__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_tool__msg__GraspSuccessRate__Sequence__destroy(dexbot_interfaces_tool__msg__GraspSuccessRate__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_tool__msg__GraspSuccessRate__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_tool__msg__GraspSuccessRate__Sequence__are_equal(const dexbot_interfaces_tool__msg__GraspSuccessRate__Sequence * lhs, const dexbot_interfaces_tool__msg__GraspSuccessRate__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_tool__msg__GraspSuccessRate__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_tool__msg__GraspSuccessRate__Sequence__copy(
  const dexbot_interfaces_tool__msg__GraspSuccessRate__Sequence * input,
  dexbot_interfaces_tool__msg__GraspSuccessRate__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_tool__msg__GraspSuccessRate);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_tool__msg__GraspSuccessRate * data =
      (dexbot_interfaces_tool__msg__GraspSuccessRate *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_tool__msg__GraspSuccessRate__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_tool__msg__GraspSuccessRate__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_tool__msg__GraspSuccessRate__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
