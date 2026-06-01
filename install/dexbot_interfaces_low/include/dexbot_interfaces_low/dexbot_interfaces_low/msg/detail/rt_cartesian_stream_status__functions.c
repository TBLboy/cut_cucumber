// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from dexbot_interfaces_low:msg/RtCartesianStreamStatus.idl
// generated code does not contain a copyright notice
#include "dexbot_interfaces_low/msg/detail/rt_cartesian_stream_status__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/detail/header__functions.h"
// Member `state`
// Member `message`
#include "rosidl_runtime_c/string_functions.h"
// Member `target_pose`
#include "geometry_msgs/msg/detail/pose__functions.h"

bool
dexbot_interfaces_low__msg__RtCartesianStreamStatus__init(dexbot_interfaces_low__msg__RtCartesianStreamStatus * msg)
{
  if (!msg) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__init(&msg->header)) {
    dexbot_interfaces_low__msg__RtCartesianStreamStatus__fini(msg);
    return false;
  }
  // active
  // state
  if (!rosidl_runtime_c__String__init(&msg->state)) {
    dexbot_interfaces_low__msg__RtCartesianStreamStatus__fini(msg);
    return false;
  }
  // use_impedance
  // position_only
  // timed_out
  // timeout_ms
  // last_target_age_ms
  // target_pose
  if (!geometry_msgs__msg__Pose__init(&msg->target_pose)) {
    dexbot_interfaces_low__msg__RtCartesianStreamStatus__fini(msg);
    return false;
  }
  // message
  if (!rosidl_runtime_c__String__init(&msg->message)) {
    dexbot_interfaces_low__msg__RtCartesianStreamStatus__fini(msg);
    return false;
  }
  return true;
}

void
dexbot_interfaces_low__msg__RtCartesianStreamStatus__fini(dexbot_interfaces_low__msg__RtCartesianStreamStatus * msg)
{
  if (!msg) {
    return;
  }
  // header
  std_msgs__msg__Header__fini(&msg->header);
  // active
  // state
  rosidl_runtime_c__String__fini(&msg->state);
  // use_impedance
  // position_only
  // timed_out
  // timeout_ms
  // last_target_age_ms
  // target_pose
  geometry_msgs__msg__Pose__fini(&msg->target_pose);
  // message
  rosidl_runtime_c__String__fini(&msg->message);
}

bool
dexbot_interfaces_low__msg__RtCartesianStreamStatus__are_equal(const dexbot_interfaces_low__msg__RtCartesianStreamStatus * lhs, const dexbot_interfaces_low__msg__RtCartesianStreamStatus * rhs)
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
  // active
  if (lhs->active != rhs->active) {
    return false;
  }
  // state
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->state), &(rhs->state)))
  {
    return false;
  }
  // use_impedance
  if (lhs->use_impedance != rhs->use_impedance) {
    return false;
  }
  // position_only
  if (lhs->position_only != rhs->position_only) {
    return false;
  }
  // timed_out
  if (lhs->timed_out != rhs->timed_out) {
    return false;
  }
  // timeout_ms
  if (lhs->timeout_ms != rhs->timeout_ms) {
    return false;
  }
  // last_target_age_ms
  if (lhs->last_target_age_ms != rhs->last_target_age_ms) {
    return false;
  }
  // target_pose
  if (!geometry_msgs__msg__Pose__are_equal(
      &(lhs->target_pose), &(rhs->target_pose)))
  {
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
dexbot_interfaces_low__msg__RtCartesianStreamStatus__copy(
  const dexbot_interfaces_low__msg__RtCartesianStreamStatus * input,
  dexbot_interfaces_low__msg__RtCartesianStreamStatus * output)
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
  // active
  output->active = input->active;
  // state
  if (!rosidl_runtime_c__String__copy(
      &(input->state), &(output->state)))
  {
    return false;
  }
  // use_impedance
  output->use_impedance = input->use_impedance;
  // position_only
  output->position_only = input->position_only;
  // timed_out
  output->timed_out = input->timed_out;
  // timeout_ms
  output->timeout_ms = input->timeout_ms;
  // last_target_age_ms
  output->last_target_age_ms = input->last_target_age_ms;
  // target_pose
  if (!geometry_msgs__msg__Pose__copy(
      &(input->target_pose), &(output->target_pose)))
  {
    return false;
  }
  // message
  if (!rosidl_runtime_c__String__copy(
      &(input->message), &(output->message)))
  {
    return false;
  }
  return true;
}

dexbot_interfaces_low__msg__RtCartesianStreamStatus *
dexbot_interfaces_low__msg__RtCartesianStreamStatus__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_low__msg__RtCartesianStreamStatus * msg = (dexbot_interfaces_low__msg__RtCartesianStreamStatus *)allocator.allocate(sizeof(dexbot_interfaces_low__msg__RtCartesianStreamStatus), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_low__msg__RtCartesianStreamStatus));
  bool success = dexbot_interfaces_low__msg__RtCartesianStreamStatus__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_low__msg__RtCartesianStreamStatus__destroy(dexbot_interfaces_low__msg__RtCartesianStreamStatus * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_low__msg__RtCartesianStreamStatus__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_low__msg__RtCartesianStreamStatus__Sequence__init(dexbot_interfaces_low__msg__RtCartesianStreamStatus__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_low__msg__RtCartesianStreamStatus * data = NULL;

  if (size) {
    data = (dexbot_interfaces_low__msg__RtCartesianStreamStatus *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_low__msg__RtCartesianStreamStatus), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_low__msg__RtCartesianStreamStatus__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_low__msg__RtCartesianStreamStatus__fini(&data[i - 1]);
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
dexbot_interfaces_low__msg__RtCartesianStreamStatus__Sequence__fini(dexbot_interfaces_low__msg__RtCartesianStreamStatus__Sequence * array)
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
      dexbot_interfaces_low__msg__RtCartesianStreamStatus__fini(&array->data[i]);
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

dexbot_interfaces_low__msg__RtCartesianStreamStatus__Sequence *
dexbot_interfaces_low__msg__RtCartesianStreamStatus__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_low__msg__RtCartesianStreamStatus__Sequence * array = (dexbot_interfaces_low__msg__RtCartesianStreamStatus__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_low__msg__RtCartesianStreamStatus__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_low__msg__RtCartesianStreamStatus__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_low__msg__RtCartesianStreamStatus__Sequence__destroy(dexbot_interfaces_low__msg__RtCartesianStreamStatus__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_low__msg__RtCartesianStreamStatus__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_low__msg__RtCartesianStreamStatus__Sequence__are_equal(const dexbot_interfaces_low__msg__RtCartesianStreamStatus__Sequence * lhs, const dexbot_interfaces_low__msg__RtCartesianStreamStatus__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_low__msg__RtCartesianStreamStatus__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_low__msg__RtCartesianStreamStatus__Sequence__copy(
  const dexbot_interfaces_low__msg__RtCartesianStreamStatus__Sequence * input,
  dexbot_interfaces_low__msg__RtCartesianStreamStatus__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_low__msg__RtCartesianStreamStatus);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_low__msg__RtCartesianStreamStatus * data =
      (dexbot_interfaces_low__msg__RtCartesianStreamStatus *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_low__msg__RtCartesianStreamStatus__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_low__msg__RtCartesianStreamStatus__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_low__msg__RtCartesianStreamStatus__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
