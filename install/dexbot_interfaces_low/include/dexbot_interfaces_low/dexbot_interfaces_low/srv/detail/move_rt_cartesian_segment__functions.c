// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from dexbot_interfaces_low:srv/MoveRtCartesianSegment.idl
// generated code does not contain a copyright notice
#include "dexbot_interfaces_low/srv/detail/move_rt_cartesian_segment__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"

// Include directives for member types
// Member `target_pose`
#include "geometry_msgs/msg/detail/pose__functions.h"
// Member `stiffness`
#include "rosidl_runtime_c/primitives_sequence_functions.h"

bool
dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__init(dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request * msg)
{
  if (!msg) {
    return false;
  }
  // target_pose
  if (!geometry_msgs__msg__Pose__init(&msg->target_pose)) {
    dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__fini(msg);
    return false;
  }
  // duration_s
  // speed_scale
  // max_linear_velocity
  // max_angular_velocity
  // use_impedance
  // stiffness
  if (!rosidl_runtime_c__double__Sequence__init(&msg->stiffness, 0)) {
    dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__fini(msg);
    return false;
  }
  return true;
}

void
dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__fini(dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request * msg)
{
  if (!msg) {
    return;
  }
  // target_pose
  geometry_msgs__msg__Pose__fini(&msg->target_pose);
  // duration_s
  // speed_scale
  // max_linear_velocity
  // max_angular_velocity
  // use_impedance
  // stiffness
  rosidl_runtime_c__double__Sequence__fini(&msg->stiffness);
}

bool
dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__are_equal(const dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request * lhs, const dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // target_pose
  if (!geometry_msgs__msg__Pose__are_equal(
      &(lhs->target_pose), &(rhs->target_pose)))
  {
    return false;
  }
  // duration_s
  if (lhs->duration_s != rhs->duration_s) {
    return false;
  }
  // speed_scale
  if (lhs->speed_scale != rhs->speed_scale) {
    return false;
  }
  // max_linear_velocity
  if (lhs->max_linear_velocity != rhs->max_linear_velocity) {
    return false;
  }
  // max_angular_velocity
  if (lhs->max_angular_velocity != rhs->max_angular_velocity) {
    return false;
  }
  // use_impedance
  if (lhs->use_impedance != rhs->use_impedance) {
    return false;
  }
  // stiffness
  if (!rosidl_runtime_c__double__Sequence__are_equal(
      &(lhs->stiffness), &(rhs->stiffness)))
  {
    return false;
  }
  return true;
}

bool
dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__copy(
  const dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request * input,
  dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request * output)
{
  if (!input || !output) {
    return false;
  }
  // target_pose
  if (!geometry_msgs__msg__Pose__copy(
      &(input->target_pose), &(output->target_pose)))
  {
    return false;
  }
  // duration_s
  output->duration_s = input->duration_s;
  // speed_scale
  output->speed_scale = input->speed_scale;
  // max_linear_velocity
  output->max_linear_velocity = input->max_linear_velocity;
  // max_angular_velocity
  output->max_angular_velocity = input->max_angular_velocity;
  // use_impedance
  output->use_impedance = input->use_impedance;
  // stiffness
  if (!rosidl_runtime_c__double__Sequence__copy(
      &(input->stiffness), &(output->stiffness)))
  {
    return false;
  }
  return true;
}

dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request *
dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request * msg = (dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request *)allocator.allocate(sizeof(dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request));
  bool success = dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__destroy(dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__Sequence__init(dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request * data = NULL;

  if (size) {
    data = (dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__fini(&data[i - 1]);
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
dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__Sequence__fini(dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__Sequence * array)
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
      dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__fini(&array->data[i]);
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

dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__Sequence *
dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__Sequence * array = (dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__Sequence__destroy(dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__Sequence__are_equal(const dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__Sequence * lhs, const dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__Sequence__copy(
  const dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__Sequence * input,
  dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request * data =
      (dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__copy(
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

bool
dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__init(dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response * msg)
{
  if (!msg) {
    return false;
  }
  // success
  // message
  if (!rosidl_runtime_c__String__init(&msg->message)) {
    dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__fini(msg);
    return false;
  }
  // executed_steps
  // elapsed_s
  return true;
}

void
dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__fini(dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response * msg)
{
  if (!msg) {
    return;
  }
  // success
  // message
  rosidl_runtime_c__String__fini(&msg->message);
  // executed_steps
  // elapsed_s
}

bool
dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__are_equal(const dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response * lhs, const dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response * rhs)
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
  // executed_steps
  if (lhs->executed_steps != rhs->executed_steps) {
    return false;
  }
  // elapsed_s
  if (lhs->elapsed_s != rhs->elapsed_s) {
    return false;
  }
  return true;
}

bool
dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__copy(
  const dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response * input,
  dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response * output)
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
  // executed_steps
  output->executed_steps = input->executed_steps;
  // elapsed_s
  output->elapsed_s = input->elapsed_s;
  return true;
}

dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response *
dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response * msg = (dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response *)allocator.allocate(sizeof(dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response));
  bool success = dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__destroy(dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__Sequence__init(dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response * data = NULL;

  if (size) {
    data = (dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__fini(&data[i - 1]);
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
dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__Sequence__fini(dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__Sequence * array)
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
      dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__fini(&array->data[i]);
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

dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__Sequence *
dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__Sequence * array = (dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__Sequence__destroy(dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__Sequence__are_equal(const dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__Sequence * lhs, const dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__Sequence__copy(
  const dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__Sequence * input,
  dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response * data =
      (dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
