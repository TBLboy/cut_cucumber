// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from dexbot_interfaces_mid:msg/EpisodeMetrics.idl
// generated code does not contain a copyright notice
#include "dexbot_interfaces_mid/msg/detail/episode_metrics__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/detail/header__functions.h"
// Member `experiment_id`
// Member `template_id`
// Member `fruit_class`
#include "rosidl_runtime_c/string_functions.h"

bool
dexbot_interfaces_mid__msg__EpisodeMetrics__init(dexbot_interfaces_mid__msg__EpisodeMetrics * msg)
{
  if (!msg) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__init(&msg->header)) {
    dexbot_interfaces_mid__msg__EpisodeMetrics__fini(msg);
    return false;
  }
  // pick_success
  // place_success
  // failure_code
  // execution_time_ms
  // peak_force
  // peak_jerk
  // placement_error_m
  // placement_error_rad
  // experiment_id
  if (!rosidl_runtime_c__String__init(&msg->experiment_id)) {
    dexbot_interfaces_mid__msg__EpisodeMetrics__fini(msg);
    return false;
  }
  // template_id
  if (!rosidl_runtime_c__String__init(&msg->template_id)) {
    dexbot_interfaces_mid__msg__EpisodeMetrics__fini(msg);
    return false;
  }
  // fruit_class
  if (!rosidl_runtime_c__String__init(&msg->fruit_class)) {
    dexbot_interfaces_mid__msg__EpisodeMetrics__fini(msg);
    return false;
  }
  return true;
}

void
dexbot_interfaces_mid__msg__EpisodeMetrics__fini(dexbot_interfaces_mid__msg__EpisodeMetrics * msg)
{
  if (!msg) {
    return;
  }
  // header
  std_msgs__msg__Header__fini(&msg->header);
  // pick_success
  // place_success
  // failure_code
  // execution_time_ms
  // peak_force
  // peak_jerk
  // placement_error_m
  // placement_error_rad
  // experiment_id
  rosidl_runtime_c__String__fini(&msg->experiment_id);
  // template_id
  rosidl_runtime_c__String__fini(&msg->template_id);
  // fruit_class
  rosidl_runtime_c__String__fini(&msg->fruit_class);
}

bool
dexbot_interfaces_mid__msg__EpisodeMetrics__are_equal(const dexbot_interfaces_mid__msg__EpisodeMetrics * lhs, const dexbot_interfaces_mid__msg__EpisodeMetrics * rhs)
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
  // pick_success
  if (lhs->pick_success != rhs->pick_success) {
    return false;
  }
  // place_success
  if (lhs->place_success != rhs->place_success) {
    return false;
  }
  // failure_code
  if (lhs->failure_code != rhs->failure_code) {
    return false;
  }
  // execution_time_ms
  if (lhs->execution_time_ms != rhs->execution_time_ms) {
    return false;
  }
  // peak_force
  if (lhs->peak_force != rhs->peak_force) {
    return false;
  }
  // peak_jerk
  if (lhs->peak_jerk != rhs->peak_jerk) {
    return false;
  }
  // placement_error_m
  if (lhs->placement_error_m != rhs->placement_error_m) {
    return false;
  }
  // placement_error_rad
  if (lhs->placement_error_rad != rhs->placement_error_rad) {
    return false;
  }
  // experiment_id
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->experiment_id), &(rhs->experiment_id)))
  {
    return false;
  }
  // template_id
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->template_id), &(rhs->template_id)))
  {
    return false;
  }
  // fruit_class
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->fruit_class), &(rhs->fruit_class)))
  {
    return false;
  }
  return true;
}

bool
dexbot_interfaces_mid__msg__EpisodeMetrics__copy(
  const dexbot_interfaces_mid__msg__EpisodeMetrics * input,
  dexbot_interfaces_mid__msg__EpisodeMetrics * output)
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
  // pick_success
  output->pick_success = input->pick_success;
  // place_success
  output->place_success = input->place_success;
  // failure_code
  output->failure_code = input->failure_code;
  // execution_time_ms
  output->execution_time_ms = input->execution_time_ms;
  // peak_force
  output->peak_force = input->peak_force;
  // peak_jerk
  output->peak_jerk = input->peak_jerk;
  // placement_error_m
  output->placement_error_m = input->placement_error_m;
  // placement_error_rad
  output->placement_error_rad = input->placement_error_rad;
  // experiment_id
  if (!rosidl_runtime_c__String__copy(
      &(input->experiment_id), &(output->experiment_id)))
  {
    return false;
  }
  // template_id
  if (!rosidl_runtime_c__String__copy(
      &(input->template_id), &(output->template_id)))
  {
    return false;
  }
  // fruit_class
  if (!rosidl_runtime_c__String__copy(
      &(input->fruit_class), &(output->fruit_class)))
  {
    return false;
  }
  return true;
}

dexbot_interfaces_mid__msg__EpisodeMetrics *
dexbot_interfaces_mid__msg__EpisodeMetrics__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__msg__EpisodeMetrics * msg = (dexbot_interfaces_mid__msg__EpisodeMetrics *)allocator.allocate(sizeof(dexbot_interfaces_mid__msg__EpisodeMetrics), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_mid__msg__EpisodeMetrics));
  bool success = dexbot_interfaces_mid__msg__EpisodeMetrics__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_mid__msg__EpisodeMetrics__destroy(dexbot_interfaces_mid__msg__EpisodeMetrics * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_mid__msg__EpisodeMetrics__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_mid__msg__EpisodeMetrics__Sequence__init(dexbot_interfaces_mid__msg__EpisodeMetrics__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__msg__EpisodeMetrics * data = NULL;

  if (size) {
    data = (dexbot_interfaces_mid__msg__EpisodeMetrics *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_mid__msg__EpisodeMetrics), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_mid__msg__EpisodeMetrics__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_mid__msg__EpisodeMetrics__fini(&data[i - 1]);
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
dexbot_interfaces_mid__msg__EpisodeMetrics__Sequence__fini(dexbot_interfaces_mid__msg__EpisodeMetrics__Sequence * array)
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
      dexbot_interfaces_mid__msg__EpisodeMetrics__fini(&array->data[i]);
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

dexbot_interfaces_mid__msg__EpisodeMetrics__Sequence *
dexbot_interfaces_mid__msg__EpisodeMetrics__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__msg__EpisodeMetrics__Sequence * array = (dexbot_interfaces_mid__msg__EpisodeMetrics__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_mid__msg__EpisodeMetrics__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_mid__msg__EpisodeMetrics__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_mid__msg__EpisodeMetrics__Sequence__destroy(dexbot_interfaces_mid__msg__EpisodeMetrics__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_mid__msg__EpisodeMetrics__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_mid__msg__EpisodeMetrics__Sequence__are_equal(const dexbot_interfaces_mid__msg__EpisodeMetrics__Sequence * lhs, const dexbot_interfaces_mid__msg__EpisodeMetrics__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_mid__msg__EpisodeMetrics__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_mid__msg__EpisodeMetrics__Sequence__copy(
  const dexbot_interfaces_mid__msg__EpisodeMetrics__Sequence * input,
  dexbot_interfaces_mid__msg__EpisodeMetrics__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_mid__msg__EpisodeMetrics);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_mid__msg__EpisodeMetrics * data =
      (dexbot_interfaces_mid__msg__EpisodeMetrics *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_mid__msg__EpisodeMetrics__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_mid__msg__EpisodeMetrics__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_mid__msg__EpisodeMetrics__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
