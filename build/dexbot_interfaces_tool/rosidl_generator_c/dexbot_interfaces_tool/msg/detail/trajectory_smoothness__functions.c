// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from dexbot_interfaces_tool:msg/TrajectorySmoothness.idl
// generated code does not contain a copyright notice
#include "dexbot_interfaces_tool/msg/detail/trajectory_smoothness__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/detail/header__functions.h"
// Member `trajectory_id`
#include "rosidl_runtime_c/string_functions.h"

bool
dexbot_interfaces_tool__msg__TrajectorySmoothness__init(dexbot_interfaces_tool__msg__TrajectorySmoothness * msg)
{
  if (!msg) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__init(&msg->header)) {
    dexbot_interfaces_tool__msg__TrajectorySmoothness__fini(msg);
    return false;
  }
  // jerk_rms
  // num_samples
  // sampling_interval_s
  // trajectory_id
  if (!rosidl_runtime_c__String__init(&msg->trajectory_id)) {
    dexbot_interfaces_tool__msg__TrajectorySmoothness__fini(msg);
    return false;
  }
  // max_jerk
  // mean_jerk
  return true;
}

void
dexbot_interfaces_tool__msg__TrajectorySmoothness__fini(dexbot_interfaces_tool__msg__TrajectorySmoothness * msg)
{
  if (!msg) {
    return;
  }
  // header
  std_msgs__msg__Header__fini(&msg->header);
  // jerk_rms
  // num_samples
  // sampling_interval_s
  // trajectory_id
  rosidl_runtime_c__String__fini(&msg->trajectory_id);
  // max_jerk
  // mean_jerk
}

bool
dexbot_interfaces_tool__msg__TrajectorySmoothness__are_equal(const dexbot_interfaces_tool__msg__TrajectorySmoothness * lhs, const dexbot_interfaces_tool__msg__TrajectorySmoothness * rhs)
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
  // jerk_rms
  if (lhs->jerk_rms != rhs->jerk_rms) {
    return false;
  }
  // num_samples
  if (lhs->num_samples != rhs->num_samples) {
    return false;
  }
  // sampling_interval_s
  if (lhs->sampling_interval_s != rhs->sampling_interval_s) {
    return false;
  }
  // trajectory_id
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->trajectory_id), &(rhs->trajectory_id)))
  {
    return false;
  }
  // max_jerk
  if (lhs->max_jerk != rhs->max_jerk) {
    return false;
  }
  // mean_jerk
  if (lhs->mean_jerk != rhs->mean_jerk) {
    return false;
  }
  return true;
}

bool
dexbot_interfaces_tool__msg__TrajectorySmoothness__copy(
  const dexbot_interfaces_tool__msg__TrajectorySmoothness * input,
  dexbot_interfaces_tool__msg__TrajectorySmoothness * output)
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
  // jerk_rms
  output->jerk_rms = input->jerk_rms;
  // num_samples
  output->num_samples = input->num_samples;
  // sampling_interval_s
  output->sampling_interval_s = input->sampling_interval_s;
  // trajectory_id
  if (!rosidl_runtime_c__String__copy(
      &(input->trajectory_id), &(output->trajectory_id)))
  {
    return false;
  }
  // max_jerk
  output->max_jerk = input->max_jerk;
  // mean_jerk
  output->mean_jerk = input->mean_jerk;
  return true;
}

dexbot_interfaces_tool__msg__TrajectorySmoothness *
dexbot_interfaces_tool__msg__TrajectorySmoothness__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_tool__msg__TrajectorySmoothness * msg = (dexbot_interfaces_tool__msg__TrajectorySmoothness *)allocator.allocate(sizeof(dexbot_interfaces_tool__msg__TrajectorySmoothness), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_tool__msg__TrajectorySmoothness));
  bool success = dexbot_interfaces_tool__msg__TrajectorySmoothness__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_tool__msg__TrajectorySmoothness__destroy(dexbot_interfaces_tool__msg__TrajectorySmoothness * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_tool__msg__TrajectorySmoothness__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_tool__msg__TrajectorySmoothness__Sequence__init(dexbot_interfaces_tool__msg__TrajectorySmoothness__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_tool__msg__TrajectorySmoothness * data = NULL;

  if (size) {
    data = (dexbot_interfaces_tool__msg__TrajectorySmoothness *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_tool__msg__TrajectorySmoothness), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_tool__msg__TrajectorySmoothness__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_tool__msg__TrajectorySmoothness__fini(&data[i - 1]);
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
dexbot_interfaces_tool__msg__TrajectorySmoothness__Sequence__fini(dexbot_interfaces_tool__msg__TrajectorySmoothness__Sequence * array)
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
      dexbot_interfaces_tool__msg__TrajectorySmoothness__fini(&array->data[i]);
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

dexbot_interfaces_tool__msg__TrajectorySmoothness__Sequence *
dexbot_interfaces_tool__msg__TrajectorySmoothness__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_tool__msg__TrajectorySmoothness__Sequence * array = (dexbot_interfaces_tool__msg__TrajectorySmoothness__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_tool__msg__TrajectorySmoothness__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_tool__msg__TrajectorySmoothness__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_tool__msg__TrajectorySmoothness__Sequence__destroy(dexbot_interfaces_tool__msg__TrajectorySmoothness__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_tool__msg__TrajectorySmoothness__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_tool__msg__TrajectorySmoothness__Sequence__are_equal(const dexbot_interfaces_tool__msg__TrajectorySmoothness__Sequence * lhs, const dexbot_interfaces_tool__msg__TrajectorySmoothness__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_tool__msg__TrajectorySmoothness__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_tool__msg__TrajectorySmoothness__Sequence__copy(
  const dexbot_interfaces_tool__msg__TrajectorySmoothness__Sequence * input,
  dexbot_interfaces_tool__msg__TrajectorySmoothness__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_tool__msg__TrajectorySmoothness);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_tool__msg__TrajectorySmoothness * data =
      (dexbot_interfaces_tool__msg__TrajectorySmoothness *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_tool__msg__TrajectorySmoothness__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_tool__msg__TrajectorySmoothness__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_tool__msg__TrajectorySmoothness__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
