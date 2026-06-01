// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from dexbot_interfaces_tool:msg/PerceptionOrientationError.idl
// generated code does not contain a copyright notice
#include "dexbot_interfaces_tool/msg/detail/perception_orientation_error__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/detail/header__functions.h"
// Member `object_id`
#include "rosidl_runtime_c/string_functions.h"

bool
dexbot_interfaces_tool__msg__PerceptionOrientationError__init(dexbot_interfaces_tool__msg__PerceptionOrientationError * msg)
{
  if (!msg) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__init(&msg->header)) {
    dexbot_interfaces_tool__msg__PerceptionOrientationError__fini(msg);
    return false;
  }
  // predicted_rotation
  // ground_truth_rotation
  // orientation_error_rad
  // orientation_error_deg
  // object_id
  if (!rosidl_runtime_c__String__init(&msg->object_id)) {
    dexbot_interfaces_tool__msg__PerceptionOrientationError__fini(msg);
    return false;
  }
  return true;
}

void
dexbot_interfaces_tool__msg__PerceptionOrientationError__fini(dexbot_interfaces_tool__msg__PerceptionOrientationError * msg)
{
  if (!msg) {
    return;
  }
  // header
  std_msgs__msg__Header__fini(&msg->header);
  // predicted_rotation
  // ground_truth_rotation
  // orientation_error_rad
  // orientation_error_deg
  // object_id
  rosidl_runtime_c__String__fini(&msg->object_id);
}

bool
dexbot_interfaces_tool__msg__PerceptionOrientationError__are_equal(const dexbot_interfaces_tool__msg__PerceptionOrientationError * lhs, const dexbot_interfaces_tool__msg__PerceptionOrientationError * rhs)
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
  // predicted_rotation
  for (size_t i = 0; i < 9; ++i) {
    if (lhs->predicted_rotation[i] != rhs->predicted_rotation[i]) {
      return false;
    }
  }
  // ground_truth_rotation
  for (size_t i = 0; i < 9; ++i) {
    if (lhs->ground_truth_rotation[i] != rhs->ground_truth_rotation[i]) {
      return false;
    }
  }
  // orientation_error_rad
  if (lhs->orientation_error_rad != rhs->orientation_error_rad) {
    return false;
  }
  // orientation_error_deg
  if (lhs->orientation_error_deg != rhs->orientation_error_deg) {
    return false;
  }
  // object_id
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->object_id), &(rhs->object_id)))
  {
    return false;
  }
  return true;
}

bool
dexbot_interfaces_tool__msg__PerceptionOrientationError__copy(
  const dexbot_interfaces_tool__msg__PerceptionOrientationError * input,
  dexbot_interfaces_tool__msg__PerceptionOrientationError * output)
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
  // predicted_rotation
  for (size_t i = 0; i < 9; ++i) {
    output->predicted_rotation[i] = input->predicted_rotation[i];
  }
  // ground_truth_rotation
  for (size_t i = 0; i < 9; ++i) {
    output->ground_truth_rotation[i] = input->ground_truth_rotation[i];
  }
  // orientation_error_rad
  output->orientation_error_rad = input->orientation_error_rad;
  // orientation_error_deg
  output->orientation_error_deg = input->orientation_error_deg;
  // object_id
  if (!rosidl_runtime_c__String__copy(
      &(input->object_id), &(output->object_id)))
  {
    return false;
  }
  return true;
}

dexbot_interfaces_tool__msg__PerceptionOrientationError *
dexbot_interfaces_tool__msg__PerceptionOrientationError__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_tool__msg__PerceptionOrientationError * msg = (dexbot_interfaces_tool__msg__PerceptionOrientationError *)allocator.allocate(sizeof(dexbot_interfaces_tool__msg__PerceptionOrientationError), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_tool__msg__PerceptionOrientationError));
  bool success = dexbot_interfaces_tool__msg__PerceptionOrientationError__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_tool__msg__PerceptionOrientationError__destroy(dexbot_interfaces_tool__msg__PerceptionOrientationError * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_tool__msg__PerceptionOrientationError__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence__init(dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_tool__msg__PerceptionOrientationError * data = NULL;

  if (size) {
    data = (dexbot_interfaces_tool__msg__PerceptionOrientationError *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_tool__msg__PerceptionOrientationError), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_tool__msg__PerceptionOrientationError__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_tool__msg__PerceptionOrientationError__fini(&data[i - 1]);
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
dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence__fini(dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence * array)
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
      dexbot_interfaces_tool__msg__PerceptionOrientationError__fini(&array->data[i]);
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

dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence *
dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence * array = (dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence__destroy(dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence__are_equal(const dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence * lhs, const dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_tool__msg__PerceptionOrientationError__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence__copy(
  const dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence * input,
  dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_tool__msg__PerceptionOrientationError);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_tool__msg__PerceptionOrientationError * data =
      (dexbot_interfaces_tool__msg__PerceptionOrientationError *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_tool__msg__PerceptionOrientationError__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_tool__msg__PerceptionOrientationError__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_tool__msg__PerceptionOrientationError__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
