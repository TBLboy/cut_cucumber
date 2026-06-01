// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from dexbot_interfaces_low:srv/ComputeIK.idl
// generated code does not contain a copyright notice
#include "dexbot_interfaces_low/srv/detail/compute_ik__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"

// Include directives for member types
// Member `header`
#include "std_msgs/msg/detail/header__functions.h"
// Member `target_pose`
#include "geometry_msgs/msg/detail/pose__functions.h"
// Member `seed_state`
#include "rosidl_runtime_c/primitives_sequence_functions.h"

bool
dexbot_interfaces_low__srv__ComputeIK_Request__init(dexbot_interfaces_low__srv__ComputeIK_Request * msg)
{
  if (!msg) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__init(&msg->header)) {
    dexbot_interfaces_low__srv__ComputeIK_Request__fini(msg);
    return false;
  }
  // target_pose
  if (!geometry_msgs__msg__Pose__init(&msg->target_pose)) {
    dexbot_interfaces_low__srv__ComputeIK_Request__fini(msg);
    return false;
  }
  // seed_state
  if (!rosidl_runtime_c__double__Sequence__init(&msg->seed_state, 0)) {
    dexbot_interfaces_low__srv__ComputeIK_Request__fini(msg);
    return false;
  }
  // position_tolerance
  // orientation_tolerance
  return true;
}

void
dexbot_interfaces_low__srv__ComputeIK_Request__fini(dexbot_interfaces_low__srv__ComputeIK_Request * msg)
{
  if (!msg) {
    return;
  }
  // header
  std_msgs__msg__Header__fini(&msg->header);
  // target_pose
  geometry_msgs__msg__Pose__fini(&msg->target_pose);
  // seed_state
  rosidl_runtime_c__double__Sequence__fini(&msg->seed_state);
  // position_tolerance
  // orientation_tolerance
}

bool
dexbot_interfaces_low__srv__ComputeIK_Request__are_equal(const dexbot_interfaces_low__srv__ComputeIK_Request * lhs, const dexbot_interfaces_low__srv__ComputeIK_Request * rhs)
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
  // target_pose
  if (!geometry_msgs__msg__Pose__are_equal(
      &(lhs->target_pose), &(rhs->target_pose)))
  {
    return false;
  }
  // seed_state
  if (!rosidl_runtime_c__double__Sequence__are_equal(
      &(lhs->seed_state), &(rhs->seed_state)))
  {
    return false;
  }
  // position_tolerance
  if (lhs->position_tolerance != rhs->position_tolerance) {
    return false;
  }
  // orientation_tolerance
  if (lhs->orientation_tolerance != rhs->orientation_tolerance) {
    return false;
  }
  return true;
}

bool
dexbot_interfaces_low__srv__ComputeIK_Request__copy(
  const dexbot_interfaces_low__srv__ComputeIK_Request * input,
  dexbot_interfaces_low__srv__ComputeIK_Request * output)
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
  // target_pose
  if (!geometry_msgs__msg__Pose__copy(
      &(input->target_pose), &(output->target_pose)))
  {
    return false;
  }
  // seed_state
  if (!rosidl_runtime_c__double__Sequence__copy(
      &(input->seed_state), &(output->seed_state)))
  {
    return false;
  }
  // position_tolerance
  output->position_tolerance = input->position_tolerance;
  // orientation_tolerance
  output->orientation_tolerance = input->orientation_tolerance;
  return true;
}

dexbot_interfaces_low__srv__ComputeIK_Request *
dexbot_interfaces_low__srv__ComputeIK_Request__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_low__srv__ComputeIK_Request * msg = (dexbot_interfaces_low__srv__ComputeIK_Request *)allocator.allocate(sizeof(dexbot_interfaces_low__srv__ComputeIK_Request), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_low__srv__ComputeIK_Request));
  bool success = dexbot_interfaces_low__srv__ComputeIK_Request__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_low__srv__ComputeIK_Request__destroy(dexbot_interfaces_low__srv__ComputeIK_Request * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_low__srv__ComputeIK_Request__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_low__srv__ComputeIK_Request__Sequence__init(dexbot_interfaces_low__srv__ComputeIK_Request__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_low__srv__ComputeIK_Request * data = NULL;

  if (size) {
    data = (dexbot_interfaces_low__srv__ComputeIK_Request *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_low__srv__ComputeIK_Request), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_low__srv__ComputeIK_Request__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_low__srv__ComputeIK_Request__fini(&data[i - 1]);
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
dexbot_interfaces_low__srv__ComputeIK_Request__Sequence__fini(dexbot_interfaces_low__srv__ComputeIK_Request__Sequence * array)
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
      dexbot_interfaces_low__srv__ComputeIK_Request__fini(&array->data[i]);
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

dexbot_interfaces_low__srv__ComputeIK_Request__Sequence *
dexbot_interfaces_low__srv__ComputeIK_Request__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_low__srv__ComputeIK_Request__Sequence * array = (dexbot_interfaces_low__srv__ComputeIK_Request__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_low__srv__ComputeIK_Request__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_low__srv__ComputeIK_Request__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_low__srv__ComputeIK_Request__Sequence__destroy(dexbot_interfaces_low__srv__ComputeIK_Request__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_low__srv__ComputeIK_Request__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_low__srv__ComputeIK_Request__Sequence__are_equal(const dexbot_interfaces_low__srv__ComputeIK_Request__Sequence * lhs, const dexbot_interfaces_low__srv__ComputeIK_Request__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_low__srv__ComputeIK_Request__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_low__srv__ComputeIK_Request__Sequence__copy(
  const dexbot_interfaces_low__srv__ComputeIK_Request__Sequence * input,
  dexbot_interfaces_low__srv__ComputeIK_Request__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_low__srv__ComputeIK_Request);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_low__srv__ComputeIK_Request * data =
      (dexbot_interfaces_low__srv__ComputeIK_Request *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_low__srv__ComputeIK_Request__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_low__srv__ComputeIK_Request__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_low__srv__ComputeIK_Request__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}


// Include directives for member types
// Member `message`
#include "rosidl_runtime_c/string_functions.h"
// Member `joint_positions`
// already included above
// #include "rosidl_runtime_c/primitives_sequence_functions.h"

bool
dexbot_interfaces_low__srv__ComputeIK_Response__init(dexbot_interfaces_low__srv__ComputeIK_Response * msg)
{
  if (!msg) {
    return false;
  }
  // success
  // message
  if (!rosidl_runtime_c__String__init(&msg->message)) {
    dexbot_interfaces_low__srv__ComputeIK_Response__fini(msg);
    return false;
  }
  // joint_positions
  if (!rosidl_runtime_c__double__Sequence__init(&msg->joint_positions, 0)) {
    dexbot_interfaces_low__srv__ComputeIK_Response__fini(msg);
    return false;
  }
  // solving_time_ms
  return true;
}

void
dexbot_interfaces_low__srv__ComputeIK_Response__fini(dexbot_interfaces_low__srv__ComputeIK_Response * msg)
{
  if (!msg) {
    return;
  }
  // success
  // message
  rosidl_runtime_c__String__fini(&msg->message);
  // joint_positions
  rosidl_runtime_c__double__Sequence__fini(&msg->joint_positions);
  // solving_time_ms
}

bool
dexbot_interfaces_low__srv__ComputeIK_Response__are_equal(const dexbot_interfaces_low__srv__ComputeIK_Response * lhs, const dexbot_interfaces_low__srv__ComputeIK_Response * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // success
  if (lhs->success != rhs->success) {
    return false;
  }
  // message
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->message), &(rhs->message)))
  {
    return false;
  }
  // joint_positions
  if (!rosidl_runtime_c__double__Sequence__are_equal(
      &(lhs->joint_positions), &(rhs->joint_positions)))
  {
    return false;
  }
  // solving_time_ms
  if (lhs->solving_time_ms != rhs->solving_time_ms) {
    return false;
  }
  return true;
}

bool
dexbot_interfaces_low__srv__ComputeIK_Response__copy(
  const dexbot_interfaces_low__srv__ComputeIK_Response * input,
  dexbot_interfaces_low__srv__ComputeIK_Response * output)
{
  if (!input || !output) {
    return false;
  }
  // success
  output->success = input->success;
  // message
  if (!rosidl_runtime_c__String__copy(
      &(input->message), &(output->message)))
  {
    return false;
  }
  // joint_positions
  if (!rosidl_runtime_c__double__Sequence__copy(
      &(input->joint_positions), &(output->joint_positions)))
  {
    return false;
  }
  // solving_time_ms
  output->solving_time_ms = input->solving_time_ms;
  return true;
}

dexbot_interfaces_low__srv__ComputeIK_Response *
dexbot_interfaces_low__srv__ComputeIK_Response__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_low__srv__ComputeIK_Response * msg = (dexbot_interfaces_low__srv__ComputeIK_Response *)allocator.allocate(sizeof(dexbot_interfaces_low__srv__ComputeIK_Response), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_low__srv__ComputeIK_Response));
  bool success = dexbot_interfaces_low__srv__ComputeIK_Response__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_low__srv__ComputeIK_Response__destroy(dexbot_interfaces_low__srv__ComputeIK_Response * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_low__srv__ComputeIK_Response__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_low__srv__ComputeIK_Response__Sequence__init(dexbot_interfaces_low__srv__ComputeIK_Response__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_low__srv__ComputeIK_Response * data = NULL;

  if (size) {
    data = (dexbot_interfaces_low__srv__ComputeIK_Response *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_low__srv__ComputeIK_Response), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_low__srv__ComputeIK_Response__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_low__srv__ComputeIK_Response__fini(&data[i - 1]);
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
dexbot_interfaces_low__srv__ComputeIK_Response__Sequence__fini(dexbot_interfaces_low__srv__ComputeIK_Response__Sequence * array)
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
      dexbot_interfaces_low__srv__ComputeIK_Response__fini(&array->data[i]);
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

dexbot_interfaces_low__srv__ComputeIK_Response__Sequence *
dexbot_interfaces_low__srv__ComputeIK_Response__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_low__srv__ComputeIK_Response__Sequence * array = (dexbot_interfaces_low__srv__ComputeIK_Response__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_low__srv__ComputeIK_Response__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_low__srv__ComputeIK_Response__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_low__srv__ComputeIK_Response__Sequence__destroy(dexbot_interfaces_low__srv__ComputeIK_Response__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_low__srv__ComputeIK_Response__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_low__srv__ComputeIK_Response__Sequence__are_equal(const dexbot_interfaces_low__srv__ComputeIK_Response__Sequence * lhs, const dexbot_interfaces_low__srv__ComputeIK_Response__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_low__srv__ComputeIK_Response__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_low__srv__ComputeIK_Response__Sequence__copy(
  const dexbot_interfaces_low__srv__ComputeIK_Response__Sequence * input,
  dexbot_interfaces_low__srv__ComputeIK_Response__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_low__srv__ComputeIK_Response);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_low__srv__ComputeIK_Response * data =
      (dexbot_interfaces_low__srv__ComputeIK_Response *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_low__srv__ComputeIK_Response__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_low__srv__ComputeIK_Response__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_low__srv__ComputeIK_Response__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
