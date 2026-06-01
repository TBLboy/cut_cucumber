// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from dexbot_interfaces_low:srv/OptimizeJointComfort.idl
// generated code does not contain a copyright notice
#include "dexbot_interfaces_low/srv/detail/optimize_joint_comfort__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"

// Include directives for member types
// Member `margins_deg`
#include "rosidl_runtime_c/primitives_sequence_functions.h"

bool
dexbot_interfaces_low__srv__OptimizeJointComfort_Request__init(dexbot_interfaces_low__srv__OptimizeJointComfort_Request * msg)
{
  if (!msg) {
    return false;
  }
  // margins_deg
  if (!rosidl_runtime_c__float__Sequence__init(&msg->margins_deg, 0)) {
    dexbot_interfaces_low__srv__OptimizeJointComfort_Request__fini(msg);
    return false;
  }
  // max_iterations
  // learning_rate
  // weight_limit
  // weight_mid
  // weight_smooth
  // pose_tolerance_m
  // pose_tolerance_rad
  // speed
  // zone_mm
  // move
  return true;
}

void
dexbot_interfaces_low__srv__OptimizeJointComfort_Request__fini(dexbot_interfaces_low__srv__OptimizeJointComfort_Request * msg)
{
  if (!msg) {
    return;
  }
  // margins_deg
  rosidl_runtime_c__float__Sequence__fini(&msg->margins_deg);
  // max_iterations
  // learning_rate
  // weight_limit
  // weight_mid
  // weight_smooth
  // pose_tolerance_m
  // pose_tolerance_rad
  // speed
  // zone_mm
  // move
}

bool
dexbot_interfaces_low__srv__OptimizeJointComfort_Request__are_equal(const dexbot_interfaces_low__srv__OptimizeJointComfort_Request * lhs, const dexbot_interfaces_low__srv__OptimizeJointComfort_Request * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // margins_deg
  if (!rosidl_runtime_c__float__Sequence__are_equal(
      &(lhs->margins_deg), &(rhs->margins_deg)))
  {
    return false;
  }
  // max_iterations
  if (lhs->max_iterations != rhs->max_iterations) {
    return false;
  }
  // learning_rate
  if (lhs->learning_rate != rhs->learning_rate) {
    return false;
  }
  // weight_limit
  if (lhs->weight_limit != rhs->weight_limit) {
    return false;
  }
  // weight_mid
  if (lhs->weight_mid != rhs->weight_mid) {
    return false;
  }
  // weight_smooth
  if (lhs->weight_smooth != rhs->weight_smooth) {
    return false;
  }
  // pose_tolerance_m
  if (lhs->pose_tolerance_m != rhs->pose_tolerance_m) {
    return false;
  }
  // pose_tolerance_rad
  if (lhs->pose_tolerance_rad != rhs->pose_tolerance_rad) {
    return false;
  }
  // speed
  if (lhs->speed != rhs->speed) {
    return false;
  }
  // zone_mm
  if (lhs->zone_mm != rhs->zone_mm) {
    return false;
  }
  // move
  if (lhs->move != rhs->move) {
    return false;
  }
  return true;
}

bool
dexbot_interfaces_low__srv__OptimizeJointComfort_Request__copy(
  const dexbot_interfaces_low__srv__OptimizeJointComfort_Request * input,
  dexbot_interfaces_low__srv__OptimizeJointComfort_Request * output)
{
  if (!input || !output) {
    return false;
  }
  // margins_deg
  if (!rosidl_runtime_c__float__Sequence__copy(
      &(input->margins_deg), &(output->margins_deg)))
  {
    return false;
  }
  // max_iterations
  output->max_iterations = input->max_iterations;
  // learning_rate
  output->learning_rate = input->learning_rate;
  // weight_limit
  output->weight_limit = input->weight_limit;
  // weight_mid
  output->weight_mid = input->weight_mid;
  // weight_smooth
  output->weight_smooth = input->weight_smooth;
  // pose_tolerance_m
  output->pose_tolerance_m = input->pose_tolerance_m;
  // pose_tolerance_rad
  output->pose_tolerance_rad = input->pose_tolerance_rad;
  // speed
  output->speed = input->speed;
  // zone_mm
  output->zone_mm = input->zone_mm;
  // move
  output->move = input->move;
  return true;
}

dexbot_interfaces_low__srv__OptimizeJointComfort_Request *
dexbot_interfaces_low__srv__OptimizeJointComfort_Request__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_low__srv__OptimizeJointComfort_Request * msg = (dexbot_interfaces_low__srv__OptimizeJointComfort_Request *)allocator.allocate(sizeof(dexbot_interfaces_low__srv__OptimizeJointComfort_Request), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_low__srv__OptimizeJointComfort_Request));
  bool success = dexbot_interfaces_low__srv__OptimizeJointComfort_Request__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_low__srv__OptimizeJointComfort_Request__destroy(dexbot_interfaces_low__srv__OptimizeJointComfort_Request * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_low__srv__OptimizeJointComfort_Request__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_low__srv__OptimizeJointComfort_Request__Sequence__init(dexbot_interfaces_low__srv__OptimizeJointComfort_Request__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_low__srv__OptimizeJointComfort_Request * data = NULL;

  if (size) {
    data = (dexbot_interfaces_low__srv__OptimizeJointComfort_Request *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_low__srv__OptimizeJointComfort_Request), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_low__srv__OptimizeJointComfort_Request__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_low__srv__OptimizeJointComfort_Request__fini(&data[i - 1]);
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
dexbot_interfaces_low__srv__OptimizeJointComfort_Request__Sequence__fini(dexbot_interfaces_low__srv__OptimizeJointComfort_Request__Sequence * array)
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
      dexbot_interfaces_low__srv__OptimizeJointComfort_Request__fini(&array->data[i]);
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

dexbot_interfaces_low__srv__OptimizeJointComfort_Request__Sequence *
dexbot_interfaces_low__srv__OptimizeJointComfort_Request__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_low__srv__OptimizeJointComfort_Request__Sequence * array = (dexbot_interfaces_low__srv__OptimizeJointComfort_Request__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_low__srv__OptimizeJointComfort_Request__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_low__srv__OptimizeJointComfort_Request__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_low__srv__OptimizeJointComfort_Request__Sequence__destroy(dexbot_interfaces_low__srv__OptimizeJointComfort_Request__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_low__srv__OptimizeJointComfort_Request__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_low__srv__OptimizeJointComfort_Request__Sequence__are_equal(const dexbot_interfaces_low__srv__OptimizeJointComfort_Request__Sequence * lhs, const dexbot_interfaces_low__srv__OptimizeJointComfort_Request__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_low__srv__OptimizeJointComfort_Request__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_low__srv__OptimizeJointComfort_Request__Sequence__copy(
  const dexbot_interfaces_low__srv__OptimizeJointComfort_Request__Sequence * input,
  dexbot_interfaces_low__srv__OptimizeJointComfort_Request__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_low__srv__OptimizeJointComfort_Request);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_low__srv__OptimizeJointComfort_Request * data =
      (dexbot_interfaces_low__srv__OptimizeJointComfort_Request *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_low__srv__OptimizeJointComfort_Request__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_low__srv__OptimizeJointComfort_Request__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_low__srv__OptimizeJointComfort_Request__copy(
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
dexbot_interfaces_low__srv__OptimizeJointComfort_Response__init(dexbot_interfaces_low__srv__OptimizeJointComfort_Response * msg)
{
  if (!msg) {
    return false;
  }
  // success
  // message
  if (!rosidl_runtime_c__String__init(&msg->message)) {
    dexbot_interfaces_low__srv__OptimizeJointComfort_Response__fini(msg);
    return false;
  }
  // min_distance_before_deg
  // min_distance_after_deg
  // all_satisfied
  // iterations
  return true;
}

void
dexbot_interfaces_low__srv__OptimizeJointComfort_Response__fini(dexbot_interfaces_low__srv__OptimizeJointComfort_Response * msg)
{
  if (!msg) {
    return;
  }
  // success
  // message
  rosidl_runtime_c__String__fini(&msg->message);
  // min_distance_before_deg
  // min_distance_after_deg
  // all_satisfied
  // iterations
}

bool
dexbot_interfaces_low__srv__OptimizeJointComfort_Response__are_equal(const dexbot_interfaces_low__srv__OptimizeJointComfort_Response * lhs, const dexbot_interfaces_low__srv__OptimizeJointComfort_Response * rhs)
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
  // min_distance_before_deg
  if (lhs->min_distance_before_deg != rhs->min_distance_before_deg) {
    return false;
  }
  // min_distance_after_deg
  if (lhs->min_distance_after_deg != rhs->min_distance_after_deg) {
    return false;
  }
  // all_satisfied
  if (lhs->all_satisfied != rhs->all_satisfied) {
    return false;
  }
  // iterations
  if (lhs->iterations != rhs->iterations) {
    return false;
  }
  return true;
}

bool
dexbot_interfaces_low__srv__OptimizeJointComfort_Response__copy(
  const dexbot_interfaces_low__srv__OptimizeJointComfort_Response * input,
  dexbot_interfaces_low__srv__OptimizeJointComfort_Response * output)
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
  // min_distance_before_deg
  output->min_distance_before_deg = input->min_distance_before_deg;
  // min_distance_after_deg
  output->min_distance_after_deg = input->min_distance_after_deg;
  // all_satisfied
  output->all_satisfied = input->all_satisfied;
  // iterations
  output->iterations = input->iterations;
  return true;
}

dexbot_interfaces_low__srv__OptimizeJointComfort_Response *
dexbot_interfaces_low__srv__OptimizeJointComfort_Response__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_low__srv__OptimizeJointComfort_Response * msg = (dexbot_interfaces_low__srv__OptimizeJointComfort_Response *)allocator.allocate(sizeof(dexbot_interfaces_low__srv__OptimizeJointComfort_Response), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_low__srv__OptimizeJointComfort_Response));
  bool success = dexbot_interfaces_low__srv__OptimizeJointComfort_Response__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_low__srv__OptimizeJointComfort_Response__destroy(dexbot_interfaces_low__srv__OptimizeJointComfort_Response * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_low__srv__OptimizeJointComfort_Response__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_low__srv__OptimizeJointComfort_Response__Sequence__init(dexbot_interfaces_low__srv__OptimizeJointComfort_Response__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_low__srv__OptimizeJointComfort_Response * data = NULL;

  if (size) {
    data = (dexbot_interfaces_low__srv__OptimizeJointComfort_Response *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_low__srv__OptimizeJointComfort_Response), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_low__srv__OptimizeJointComfort_Response__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_low__srv__OptimizeJointComfort_Response__fini(&data[i - 1]);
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
dexbot_interfaces_low__srv__OptimizeJointComfort_Response__Sequence__fini(dexbot_interfaces_low__srv__OptimizeJointComfort_Response__Sequence * array)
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
      dexbot_interfaces_low__srv__OptimizeJointComfort_Response__fini(&array->data[i]);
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

dexbot_interfaces_low__srv__OptimizeJointComfort_Response__Sequence *
dexbot_interfaces_low__srv__OptimizeJointComfort_Response__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_low__srv__OptimizeJointComfort_Response__Sequence * array = (dexbot_interfaces_low__srv__OptimizeJointComfort_Response__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_low__srv__OptimizeJointComfort_Response__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_low__srv__OptimizeJointComfort_Response__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_low__srv__OptimizeJointComfort_Response__Sequence__destroy(dexbot_interfaces_low__srv__OptimizeJointComfort_Response__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_low__srv__OptimizeJointComfort_Response__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_low__srv__OptimizeJointComfort_Response__Sequence__are_equal(const dexbot_interfaces_low__srv__OptimizeJointComfort_Response__Sequence * lhs, const dexbot_interfaces_low__srv__OptimizeJointComfort_Response__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_low__srv__OptimizeJointComfort_Response__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_low__srv__OptimizeJointComfort_Response__Sequence__copy(
  const dexbot_interfaces_low__srv__OptimizeJointComfort_Response__Sequence * input,
  dexbot_interfaces_low__srv__OptimizeJointComfort_Response__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_low__srv__OptimizeJointComfort_Response);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_low__srv__OptimizeJointComfort_Response * data =
      (dexbot_interfaces_low__srv__OptimizeJointComfort_Response *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_low__srv__OptimizeJointComfort_Response__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_low__srv__OptimizeJointComfort_Response__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_low__srv__OptimizeJointComfort_Response__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
