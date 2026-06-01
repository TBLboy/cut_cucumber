// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from dexbot_interfaces_tool:msg/SystemStability.idl
// generated code does not contain a copyright notice
#include "dexbot_interfaces_tool/msg/detail/system_stability__functions.h"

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
dexbot_interfaces_tool__msg__SystemStability__init(dexbot_interfaces_tool__msg__SystemStability * msg)
{
  if (!msg) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__init(&msg->header)) {
    dexbot_interfaces_tool__msg__SystemStability__fini(msg);
    return false;
  }
  // total_runtime_hours
  // num_failures
  // mtbf_hours
  // intervention_frequency
  // software_crashes
  // hardware_failures
  // emergency_stops
  // manual_resets
  // start_time
  if (!builtin_interfaces__msg__Time__init(&msg->start_time)) {
    dexbot_interfaces_tool__msg__SystemStability__fini(msg);
    return false;
  }
  // end_time
  if (!builtin_interfaces__msg__Time__init(&msg->end_time)) {
    dexbot_interfaces_tool__msg__SystemStability__fini(msg);
    return false;
  }
  return true;
}

void
dexbot_interfaces_tool__msg__SystemStability__fini(dexbot_interfaces_tool__msg__SystemStability * msg)
{
  if (!msg) {
    return;
  }
  // header
  std_msgs__msg__Header__fini(&msg->header);
  // total_runtime_hours
  // num_failures
  // mtbf_hours
  // intervention_frequency
  // software_crashes
  // hardware_failures
  // emergency_stops
  // manual_resets
  // start_time
  builtin_interfaces__msg__Time__fini(&msg->start_time);
  // end_time
  builtin_interfaces__msg__Time__fini(&msg->end_time);
}

bool
dexbot_interfaces_tool__msg__SystemStability__are_equal(const dexbot_interfaces_tool__msg__SystemStability * lhs, const dexbot_interfaces_tool__msg__SystemStability * rhs)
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
  // total_runtime_hours
  if (lhs->total_runtime_hours != rhs->total_runtime_hours) {
    return false;
  }
  // num_failures
  if (lhs->num_failures != rhs->num_failures) {
    return false;
  }
  // mtbf_hours
  if (lhs->mtbf_hours != rhs->mtbf_hours) {
    return false;
  }
  // intervention_frequency
  if (lhs->intervention_frequency != rhs->intervention_frequency) {
    return false;
  }
  // software_crashes
  if (lhs->software_crashes != rhs->software_crashes) {
    return false;
  }
  // hardware_failures
  if (lhs->hardware_failures != rhs->hardware_failures) {
    return false;
  }
  // emergency_stops
  if (lhs->emergency_stops != rhs->emergency_stops) {
    return false;
  }
  // manual_resets
  if (lhs->manual_resets != rhs->manual_resets) {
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
dexbot_interfaces_tool__msg__SystemStability__copy(
  const dexbot_interfaces_tool__msg__SystemStability * input,
  dexbot_interfaces_tool__msg__SystemStability * output)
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
  // total_runtime_hours
  output->total_runtime_hours = input->total_runtime_hours;
  // num_failures
  output->num_failures = input->num_failures;
  // mtbf_hours
  output->mtbf_hours = input->mtbf_hours;
  // intervention_frequency
  output->intervention_frequency = input->intervention_frequency;
  // software_crashes
  output->software_crashes = input->software_crashes;
  // hardware_failures
  output->hardware_failures = input->hardware_failures;
  // emergency_stops
  output->emergency_stops = input->emergency_stops;
  // manual_resets
  output->manual_resets = input->manual_resets;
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

dexbot_interfaces_tool__msg__SystemStability *
dexbot_interfaces_tool__msg__SystemStability__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_tool__msg__SystemStability * msg = (dexbot_interfaces_tool__msg__SystemStability *)allocator.allocate(sizeof(dexbot_interfaces_tool__msg__SystemStability), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_tool__msg__SystemStability));
  bool success = dexbot_interfaces_tool__msg__SystemStability__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_tool__msg__SystemStability__destroy(dexbot_interfaces_tool__msg__SystemStability * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_tool__msg__SystemStability__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_tool__msg__SystemStability__Sequence__init(dexbot_interfaces_tool__msg__SystemStability__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_tool__msg__SystemStability * data = NULL;

  if (size) {
    data = (dexbot_interfaces_tool__msg__SystemStability *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_tool__msg__SystemStability), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_tool__msg__SystemStability__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_tool__msg__SystemStability__fini(&data[i - 1]);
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
dexbot_interfaces_tool__msg__SystemStability__Sequence__fini(dexbot_interfaces_tool__msg__SystemStability__Sequence * array)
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
      dexbot_interfaces_tool__msg__SystemStability__fini(&array->data[i]);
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

dexbot_interfaces_tool__msg__SystemStability__Sequence *
dexbot_interfaces_tool__msg__SystemStability__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_tool__msg__SystemStability__Sequence * array = (dexbot_interfaces_tool__msg__SystemStability__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_tool__msg__SystemStability__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_tool__msg__SystemStability__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_tool__msg__SystemStability__Sequence__destroy(dexbot_interfaces_tool__msg__SystemStability__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_tool__msg__SystemStability__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_tool__msg__SystemStability__Sequence__are_equal(const dexbot_interfaces_tool__msg__SystemStability__Sequence * lhs, const dexbot_interfaces_tool__msg__SystemStability__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_tool__msg__SystemStability__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_tool__msg__SystemStability__Sequence__copy(
  const dexbot_interfaces_tool__msg__SystemStability__Sequence * input,
  dexbot_interfaces_tool__msg__SystemStability__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_tool__msg__SystemStability);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_tool__msg__SystemStability * data =
      (dexbot_interfaces_tool__msg__SystemStability *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_tool__msg__SystemStability__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_tool__msg__SystemStability__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_tool__msg__SystemStability__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
