// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from dexbot_interfaces_mid:msg/GraspResult.idl
// generated code does not contain a copyright notice
#include "dexbot_interfaces_mid/msg/detail/grasp_result__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/detail/header__functions.h"
// Member `failure_type`
// Member `task_id`
#include "rosidl_runtime_c/string_functions.h"
// Member `start_time`
// Member `end_time`
#include "builtin_interfaces/msg/detail/time__functions.h"
// Member `target_pose`
// Member `actual_pose`
#include "geometry_msgs/msg/detail/pose__functions.h"

bool
dexbot_interfaces_mid__msg__GraspResult__init(dexbot_interfaces_mid__msg__GraspResult * msg)
{
  if (!msg) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__init(&msg->header)) {
    dexbot_interfaces_mid__msg__GraspResult__fini(msg);
    return false;
  }
  // success
  // failure_type
  if (!rosidl_runtime_c__String__init(&msg->failure_type)) {
    dexbot_interfaces_mid__msg__GraspResult__fini(msg);
    return false;
  }
  // start_time
  if (!builtin_interfaces__msg__Time__init(&msg->start_time)) {
    dexbot_interfaces_mid__msg__GraspResult__fini(msg);
    return false;
  }
  // end_time
  if (!builtin_interfaces__msg__Time__init(&msg->end_time)) {
    dexbot_interfaces_mid__msg__GraspResult__fini(msg);
    return false;
  }
  // target_pose
  if (!geometry_msgs__msg__Pose__init(&msg->target_pose)) {
    dexbot_interfaces_mid__msg__GraspResult__fini(msg);
    return false;
  }
  // actual_pose
  if (!geometry_msgs__msg__Pose__init(&msg->actual_pose)) {
    dexbot_interfaces_mid__msg__GraspResult__fini(msg);
    return false;
  }
  // task_id
  if (!rosidl_runtime_c__String__init(&msg->task_id)) {
    dexbot_interfaces_mid__msg__GraspResult__fini(msg);
    return false;
  }
  // object_id
  return true;
}

void
dexbot_interfaces_mid__msg__GraspResult__fini(dexbot_interfaces_mid__msg__GraspResult * msg)
{
  if (!msg) {
    return;
  }
  // header
  std_msgs__msg__Header__fini(&msg->header);
  // success
  // failure_type
  rosidl_runtime_c__String__fini(&msg->failure_type);
  // start_time
  builtin_interfaces__msg__Time__fini(&msg->start_time);
  // end_time
  builtin_interfaces__msg__Time__fini(&msg->end_time);
  // target_pose
  geometry_msgs__msg__Pose__fini(&msg->target_pose);
  // actual_pose
  geometry_msgs__msg__Pose__fini(&msg->actual_pose);
  // task_id
  rosidl_runtime_c__String__fini(&msg->task_id);
  // object_id
}

bool
dexbot_interfaces_mid__msg__GraspResult__are_equal(const dexbot_interfaces_mid__msg__GraspResult * lhs, const dexbot_interfaces_mid__msg__GraspResult * rhs)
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
  // success
  if (lhs->success != rhs->success) {
    return false;
  }
  // failure_type
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->failure_type), &(rhs->failure_type)))
  {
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
  // target_pose
  if (!geometry_msgs__msg__Pose__are_equal(
      &(lhs->target_pose), &(rhs->target_pose)))
  {
    return false;
  }
  // actual_pose
  if (!geometry_msgs__msg__Pose__are_equal(
      &(lhs->actual_pose), &(rhs->actual_pose)))
  {
    return false;
  }
  // task_id
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->task_id), &(rhs->task_id)))
  {
    return false;
  }
  // object_id
  if (lhs->object_id != rhs->object_id) {
    return false;
  }
  return true;
}

bool
dexbot_interfaces_mid__msg__GraspResult__copy(
  const dexbot_interfaces_mid__msg__GraspResult * input,
  dexbot_interfaces_mid__msg__GraspResult * output)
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
  // success
  output->success = input->success;
  // failure_type
  if (!rosidl_runtime_c__String__copy(
      &(input->failure_type), &(output->failure_type)))
  {
    return false;
  }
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
  // target_pose
  if (!geometry_msgs__msg__Pose__copy(
      &(input->target_pose), &(output->target_pose)))
  {
    return false;
  }
  // actual_pose
  if (!geometry_msgs__msg__Pose__copy(
      &(input->actual_pose), &(output->actual_pose)))
  {
    return false;
  }
  // task_id
  if (!rosidl_runtime_c__String__copy(
      &(input->task_id), &(output->task_id)))
  {
    return false;
  }
  // object_id
  output->object_id = input->object_id;
  return true;
}

dexbot_interfaces_mid__msg__GraspResult *
dexbot_interfaces_mid__msg__GraspResult__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__msg__GraspResult * msg = (dexbot_interfaces_mid__msg__GraspResult *)allocator.allocate(sizeof(dexbot_interfaces_mid__msg__GraspResult), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_mid__msg__GraspResult));
  bool success = dexbot_interfaces_mid__msg__GraspResult__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_mid__msg__GraspResult__destroy(dexbot_interfaces_mid__msg__GraspResult * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_mid__msg__GraspResult__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_mid__msg__GraspResult__Sequence__init(dexbot_interfaces_mid__msg__GraspResult__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__msg__GraspResult * data = NULL;

  if (size) {
    data = (dexbot_interfaces_mid__msg__GraspResult *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_mid__msg__GraspResult), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_mid__msg__GraspResult__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_mid__msg__GraspResult__fini(&data[i - 1]);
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
dexbot_interfaces_mid__msg__GraspResult__Sequence__fini(dexbot_interfaces_mid__msg__GraspResult__Sequence * array)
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
      dexbot_interfaces_mid__msg__GraspResult__fini(&array->data[i]);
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

dexbot_interfaces_mid__msg__GraspResult__Sequence *
dexbot_interfaces_mid__msg__GraspResult__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__msg__GraspResult__Sequence * array = (dexbot_interfaces_mid__msg__GraspResult__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_mid__msg__GraspResult__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_mid__msg__GraspResult__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_mid__msg__GraspResult__Sequence__destroy(dexbot_interfaces_mid__msg__GraspResult__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_mid__msg__GraspResult__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_mid__msg__GraspResult__Sequence__are_equal(const dexbot_interfaces_mid__msg__GraspResult__Sequence * lhs, const dexbot_interfaces_mid__msg__GraspResult__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_mid__msg__GraspResult__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_mid__msg__GraspResult__Sequence__copy(
  const dexbot_interfaces_mid__msg__GraspResult__Sequence * input,
  dexbot_interfaces_mid__msg__GraspResult__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_mid__msg__GraspResult);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_mid__msg__GraspResult * data =
      (dexbot_interfaces_mid__msg__GraspResult *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_mid__msg__GraspResult__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_mid__msg__GraspResult__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_mid__msg__GraspResult__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
