// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from dexbot_interfaces_low:msg/TrajectoryCommand.idl
// generated code does not contain a copyright notice
#include "dexbot_interfaces_low/msg/detail/trajectory_command__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/detail/header__functions.h"
// Member `timestamps`
// Member `positions`
// Member `velocities`
// Member `accelerations`
#include "rosidl_runtime_c/primitives_sequence_functions.h"
// Member `trajectory_id`
#include "rosidl_runtime_c/string_functions.h"

bool
dexbot_interfaces_low__msg__TrajectoryCommand__init(dexbot_interfaces_low__msg__TrajectoryCommand * msg)
{
  if (!msg) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__init(&msg->header)) {
    dexbot_interfaces_low__msg__TrajectoryCommand__fini(msg);
    return false;
  }
  // timestamps
  if (!rosidl_runtime_c__double__Sequence__init(&msg->timestamps, 0)) {
    dexbot_interfaces_low__msg__TrajectoryCommand__fini(msg);
    return false;
  }
  // positions
  if (!rosidl_runtime_c__double__Sequence__init(&msg->positions, 0)) {
    dexbot_interfaces_low__msg__TrajectoryCommand__fini(msg);
    return false;
  }
  // velocities
  if (!rosidl_runtime_c__double__Sequence__init(&msg->velocities, 0)) {
    dexbot_interfaces_low__msg__TrajectoryCommand__fini(msg);
    return false;
  }
  // accelerations
  if (!rosidl_runtime_c__double__Sequence__init(&msg->accelerations, 0)) {
    dexbot_interfaces_low__msg__TrajectoryCommand__fini(msg);
    return false;
  }
  // speed_scaling
  // force_control_enabled
  // force_threshold
  // trajectory_id
  if (!rosidl_runtime_c__String__init(&msg->trajectory_id)) {
    dexbot_interfaces_low__msg__TrajectoryCommand__fini(msg);
    return false;
  }
  // num_joints
  // num_points
  return true;
}

void
dexbot_interfaces_low__msg__TrajectoryCommand__fini(dexbot_interfaces_low__msg__TrajectoryCommand * msg)
{
  if (!msg) {
    return;
  }
  // header
  std_msgs__msg__Header__fini(&msg->header);
  // timestamps
  rosidl_runtime_c__double__Sequence__fini(&msg->timestamps);
  // positions
  rosidl_runtime_c__double__Sequence__fini(&msg->positions);
  // velocities
  rosidl_runtime_c__double__Sequence__fini(&msg->velocities);
  // accelerations
  rosidl_runtime_c__double__Sequence__fini(&msg->accelerations);
  // speed_scaling
  // force_control_enabled
  // force_threshold
  // trajectory_id
  rosidl_runtime_c__String__fini(&msg->trajectory_id);
  // num_joints
  // num_points
}

bool
dexbot_interfaces_low__msg__TrajectoryCommand__are_equal(const dexbot_interfaces_low__msg__TrajectoryCommand * lhs, const dexbot_interfaces_low__msg__TrajectoryCommand * rhs)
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
  // timestamps
  if (!rosidl_runtime_c__double__Sequence__are_equal(
      &(lhs->timestamps), &(rhs->timestamps)))
  {
    return false;
  }
  // positions
  if (!rosidl_runtime_c__double__Sequence__are_equal(
      &(lhs->positions), &(rhs->positions)))
  {
    return false;
  }
  // velocities
  if (!rosidl_runtime_c__double__Sequence__are_equal(
      &(lhs->velocities), &(rhs->velocities)))
  {
    return false;
  }
  // accelerations
  if (!rosidl_runtime_c__double__Sequence__are_equal(
      &(lhs->accelerations), &(rhs->accelerations)))
  {
    return false;
  }
  // speed_scaling
  if (lhs->speed_scaling != rhs->speed_scaling) {
    return false;
  }
  // force_control_enabled
  if (lhs->force_control_enabled != rhs->force_control_enabled) {
    return false;
  }
  // force_threshold
  if (lhs->force_threshold != rhs->force_threshold) {
    return false;
  }
  // trajectory_id
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->trajectory_id), &(rhs->trajectory_id)))
  {
    return false;
  }
  // num_joints
  if (lhs->num_joints != rhs->num_joints) {
    return false;
  }
  // num_points
  if (lhs->num_points != rhs->num_points) {
    return false;
  }
  return true;
}

bool
dexbot_interfaces_low__msg__TrajectoryCommand__copy(
  const dexbot_interfaces_low__msg__TrajectoryCommand * input,
  dexbot_interfaces_low__msg__TrajectoryCommand * output)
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
  // timestamps
  if (!rosidl_runtime_c__double__Sequence__copy(
      &(input->timestamps), &(output->timestamps)))
  {
    return false;
  }
  // positions
  if (!rosidl_runtime_c__double__Sequence__copy(
      &(input->positions), &(output->positions)))
  {
    return false;
  }
  // velocities
  if (!rosidl_runtime_c__double__Sequence__copy(
      &(input->velocities), &(output->velocities)))
  {
    return false;
  }
  // accelerations
  if (!rosidl_runtime_c__double__Sequence__copy(
      &(input->accelerations), &(output->accelerations)))
  {
    return false;
  }
  // speed_scaling
  output->speed_scaling = input->speed_scaling;
  // force_control_enabled
  output->force_control_enabled = input->force_control_enabled;
  // force_threshold
  output->force_threshold = input->force_threshold;
  // trajectory_id
  if (!rosidl_runtime_c__String__copy(
      &(input->trajectory_id), &(output->trajectory_id)))
  {
    return false;
  }
  // num_joints
  output->num_joints = input->num_joints;
  // num_points
  output->num_points = input->num_points;
  return true;
}

dexbot_interfaces_low__msg__TrajectoryCommand *
dexbot_interfaces_low__msg__TrajectoryCommand__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_low__msg__TrajectoryCommand * msg = (dexbot_interfaces_low__msg__TrajectoryCommand *)allocator.allocate(sizeof(dexbot_interfaces_low__msg__TrajectoryCommand), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_low__msg__TrajectoryCommand));
  bool success = dexbot_interfaces_low__msg__TrajectoryCommand__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_low__msg__TrajectoryCommand__destroy(dexbot_interfaces_low__msg__TrajectoryCommand * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_low__msg__TrajectoryCommand__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_low__msg__TrajectoryCommand__Sequence__init(dexbot_interfaces_low__msg__TrajectoryCommand__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_low__msg__TrajectoryCommand * data = NULL;

  if (size) {
    data = (dexbot_interfaces_low__msg__TrajectoryCommand *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_low__msg__TrajectoryCommand), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_low__msg__TrajectoryCommand__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_low__msg__TrajectoryCommand__fini(&data[i - 1]);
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
dexbot_interfaces_low__msg__TrajectoryCommand__Sequence__fini(dexbot_interfaces_low__msg__TrajectoryCommand__Sequence * array)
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
      dexbot_interfaces_low__msg__TrajectoryCommand__fini(&array->data[i]);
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

dexbot_interfaces_low__msg__TrajectoryCommand__Sequence *
dexbot_interfaces_low__msg__TrajectoryCommand__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_low__msg__TrajectoryCommand__Sequence * array = (dexbot_interfaces_low__msg__TrajectoryCommand__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_low__msg__TrajectoryCommand__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_low__msg__TrajectoryCommand__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_low__msg__TrajectoryCommand__Sequence__destroy(dexbot_interfaces_low__msg__TrajectoryCommand__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_low__msg__TrajectoryCommand__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_low__msg__TrajectoryCommand__Sequence__are_equal(const dexbot_interfaces_low__msg__TrajectoryCommand__Sequence * lhs, const dexbot_interfaces_low__msg__TrajectoryCommand__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_low__msg__TrajectoryCommand__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_low__msg__TrajectoryCommand__Sequence__copy(
  const dexbot_interfaces_low__msg__TrajectoryCommand__Sequence * input,
  dexbot_interfaces_low__msg__TrajectoryCommand__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_low__msg__TrajectoryCommand);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_low__msg__TrajectoryCommand * data =
      (dexbot_interfaces_low__msg__TrajectoryCommand *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_low__msg__TrajectoryCommand__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_low__msg__TrajectoryCommand__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_low__msg__TrajectoryCommand__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
