// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from dexbot_interfaces_low:srv/HandGetSnapshot.idl
// generated code does not contain a copyright notice
#include "dexbot_interfaces_low/srv/detail/hand_get_snapshot__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"

bool
dexbot_interfaces_low__srv__HandGetSnapshot_Request__init(dexbot_interfaces_low__srv__HandGetSnapshot_Request * msg)
{
  if (!msg) {
    return false;
  }
  // structure_needs_at_least_one_member
  return true;
}

void
dexbot_interfaces_low__srv__HandGetSnapshot_Request__fini(dexbot_interfaces_low__srv__HandGetSnapshot_Request * msg)
{
  if (!msg) {
    return;
  }
  // structure_needs_at_least_one_member
}

bool
dexbot_interfaces_low__srv__HandGetSnapshot_Request__are_equal(const dexbot_interfaces_low__srv__HandGetSnapshot_Request * lhs, const dexbot_interfaces_low__srv__HandGetSnapshot_Request * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // structure_needs_at_least_one_member
  if (lhs->structure_needs_at_least_one_member != rhs->structure_needs_at_least_one_member) {
    return false;
  }
  return true;
}

bool
dexbot_interfaces_low__srv__HandGetSnapshot_Request__copy(
  const dexbot_interfaces_low__srv__HandGetSnapshot_Request * input,
  dexbot_interfaces_low__srv__HandGetSnapshot_Request * output)
{
  if (!input || !output) {
    return false;
  }
  // structure_needs_at_least_one_member
  output->structure_needs_at_least_one_member = input->structure_needs_at_least_one_member;
  return true;
}

dexbot_interfaces_low__srv__HandGetSnapshot_Request *
dexbot_interfaces_low__srv__HandGetSnapshot_Request__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_low__srv__HandGetSnapshot_Request * msg = (dexbot_interfaces_low__srv__HandGetSnapshot_Request *)allocator.allocate(sizeof(dexbot_interfaces_low__srv__HandGetSnapshot_Request), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_low__srv__HandGetSnapshot_Request));
  bool success = dexbot_interfaces_low__srv__HandGetSnapshot_Request__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_low__srv__HandGetSnapshot_Request__destroy(dexbot_interfaces_low__srv__HandGetSnapshot_Request * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_low__srv__HandGetSnapshot_Request__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_low__srv__HandGetSnapshot_Request__Sequence__init(dexbot_interfaces_low__srv__HandGetSnapshot_Request__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_low__srv__HandGetSnapshot_Request * data = NULL;

  if (size) {
    data = (dexbot_interfaces_low__srv__HandGetSnapshot_Request *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_low__srv__HandGetSnapshot_Request), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_low__srv__HandGetSnapshot_Request__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_low__srv__HandGetSnapshot_Request__fini(&data[i - 1]);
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
dexbot_interfaces_low__srv__HandGetSnapshot_Request__Sequence__fini(dexbot_interfaces_low__srv__HandGetSnapshot_Request__Sequence * array)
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
      dexbot_interfaces_low__srv__HandGetSnapshot_Request__fini(&array->data[i]);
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

dexbot_interfaces_low__srv__HandGetSnapshot_Request__Sequence *
dexbot_interfaces_low__srv__HandGetSnapshot_Request__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_low__srv__HandGetSnapshot_Request__Sequence * array = (dexbot_interfaces_low__srv__HandGetSnapshot_Request__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_low__srv__HandGetSnapshot_Request__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_low__srv__HandGetSnapshot_Request__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_low__srv__HandGetSnapshot_Request__Sequence__destroy(dexbot_interfaces_low__srv__HandGetSnapshot_Request__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_low__srv__HandGetSnapshot_Request__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_low__srv__HandGetSnapshot_Request__Sequence__are_equal(const dexbot_interfaces_low__srv__HandGetSnapshot_Request__Sequence * lhs, const dexbot_interfaces_low__srv__HandGetSnapshot_Request__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_low__srv__HandGetSnapshot_Request__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_low__srv__HandGetSnapshot_Request__Sequence__copy(
  const dexbot_interfaces_low__srv__HandGetSnapshot_Request__Sequence * input,
  dexbot_interfaces_low__srv__HandGetSnapshot_Request__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_low__srv__HandGetSnapshot_Request);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_low__srv__HandGetSnapshot_Request * data =
      (dexbot_interfaces_low__srv__HandGetSnapshot_Request *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_low__srv__HandGetSnapshot_Request__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_low__srv__HandGetSnapshot_Request__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_low__srv__HandGetSnapshot_Request__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}


// Include directives for member types
// Member `message`
// Member `model`
// Member `side`
#include "rosidl_runtime_c/string_functions.h"
// Member `angle_pct`
// Member `angle_u8`
// Member `speed_pct`
// Member `speed_u8`
// Member `torque_pct`
// Member `torque_u8`
// Member `force_thumb_u8`
// Member `force_index_u8`
// Member `force_middle_u8`
// Member `force_ring_u8`
// Member `force_pinky_u8`
#include "rosidl_runtime_c/primitives_sequence_functions.h"

bool
dexbot_interfaces_low__srv__HandGetSnapshot_Response__init(dexbot_interfaces_low__srv__HandGetSnapshot_Response * msg)
{
  if (!msg) {
    return false;
  }
  // success
  // message
  if (!rosidl_runtime_c__String__init(&msg->message)) {
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__fini(msg);
    return false;
  }
  // timestamp
  // model
  if (!rosidl_runtime_c__String__init(&msg->model)) {
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__fini(msg);
    return false;
  }
  // side
  if (!rosidl_runtime_c__String__init(&msg->side)) {
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__fini(msg);
    return false;
  }
  // angle_pct
  if (!rosidl_runtime_c__double__Sequence__init(&msg->angle_pct, 0)) {
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__fini(msg);
    return false;
  }
  // angle_u8
  if (!rosidl_runtime_c__uint8__Sequence__init(&msg->angle_u8, 0)) {
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__fini(msg);
    return false;
  }
  // speed_pct
  if (!rosidl_runtime_c__double__Sequence__init(&msg->speed_pct, 0)) {
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__fini(msg);
    return false;
  }
  // speed_u8
  if (!rosidl_runtime_c__uint8__Sequence__init(&msg->speed_u8, 0)) {
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__fini(msg);
    return false;
  }
  // torque_pct
  if (!rosidl_runtime_c__double__Sequence__init(&msg->torque_pct, 0)) {
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__fini(msg);
    return false;
  }
  // torque_u8
  if (!rosidl_runtime_c__uint8__Sequence__init(&msg->torque_u8, 0)) {
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__fini(msg);
    return false;
  }
  // force_rows
  // force_cols
  // force_thumb_u8
  if (!rosidl_runtime_c__uint8__Sequence__init(&msg->force_thumb_u8, 0)) {
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__fini(msg);
    return false;
  }
  // force_index_u8
  if (!rosidl_runtime_c__uint8__Sequence__init(&msg->force_index_u8, 0)) {
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__fini(msg);
    return false;
  }
  // force_middle_u8
  if (!rosidl_runtime_c__uint8__Sequence__init(&msg->force_middle_u8, 0)) {
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__fini(msg);
    return false;
  }
  // force_ring_u8
  if (!rosidl_runtime_c__uint8__Sequence__init(&msg->force_ring_u8, 0)) {
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__fini(msg);
    return false;
  }
  // force_pinky_u8
  if (!rosidl_runtime_c__uint8__Sequence__init(&msg->force_pinky_u8, 0)) {
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__fini(msg);
    return false;
  }
  return true;
}

void
dexbot_interfaces_low__srv__HandGetSnapshot_Response__fini(dexbot_interfaces_low__srv__HandGetSnapshot_Response * msg)
{
  if (!msg) {
    return;
  }
  // success
  // message
  rosidl_runtime_c__String__fini(&msg->message);
  // timestamp
  // model
  rosidl_runtime_c__String__fini(&msg->model);
  // side
  rosidl_runtime_c__String__fini(&msg->side);
  // angle_pct
  rosidl_runtime_c__double__Sequence__fini(&msg->angle_pct);
  // angle_u8
  rosidl_runtime_c__uint8__Sequence__fini(&msg->angle_u8);
  // speed_pct
  rosidl_runtime_c__double__Sequence__fini(&msg->speed_pct);
  // speed_u8
  rosidl_runtime_c__uint8__Sequence__fini(&msg->speed_u8);
  // torque_pct
  rosidl_runtime_c__double__Sequence__fini(&msg->torque_pct);
  // torque_u8
  rosidl_runtime_c__uint8__Sequence__fini(&msg->torque_u8);
  // force_rows
  // force_cols
  // force_thumb_u8
  rosidl_runtime_c__uint8__Sequence__fini(&msg->force_thumb_u8);
  // force_index_u8
  rosidl_runtime_c__uint8__Sequence__fini(&msg->force_index_u8);
  // force_middle_u8
  rosidl_runtime_c__uint8__Sequence__fini(&msg->force_middle_u8);
  // force_ring_u8
  rosidl_runtime_c__uint8__Sequence__fini(&msg->force_ring_u8);
  // force_pinky_u8
  rosidl_runtime_c__uint8__Sequence__fini(&msg->force_pinky_u8);
}

bool
dexbot_interfaces_low__srv__HandGetSnapshot_Response__are_equal(const dexbot_interfaces_low__srv__HandGetSnapshot_Response * lhs, const dexbot_interfaces_low__srv__HandGetSnapshot_Response * rhs)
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
  // timestamp
  if (lhs->timestamp != rhs->timestamp) {
    return false;
  }
  // model
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->model), &(rhs->model)))
  {
    return false;
  }
  // side
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->side), &(rhs->side)))
  {
    return false;
  }
  // angle_pct
  if (!rosidl_runtime_c__double__Sequence__are_equal(
      &(lhs->angle_pct), &(rhs->angle_pct)))
  {
    return false;
  }
  // angle_u8
  if (!rosidl_runtime_c__uint8__Sequence__are_equal(
      &(lhs->angle_u8), &(rhs->angle_u8)))
  {
    return false;
  }
  // speed_pct
  if (!rosidl_runtime_c__double__Sequence__are_equal(
      &(lhs->speed_pct), &(rhs->speed_pct)))
  {
    return false;
  }
  // speed_u8
  if (!rosidl_runtime_c__uint8__Sequence__are_equal(
      &(lhs->speed_u8), &(rhs->speed_u8)))
  {
    return false;
  }
  // torque_pct
  if (!rosidl_runtime_c__double__Sequence__are_equal(
      &(lhs->torque_pct), &(rhs->torque_pct)))
  {
    return false;
  }
  // torque_u8
  if (!rosidl_runtime_c__uint8__Sequence__are_equal(
      &(lhs->torque_u8), &(rhs->torque_u8)))
  {
    return false;
  }
  // force_rows
  if (lhs->force_rows != rhs->force_rows) {
    return false;
  }
  // force_cols
  if (lhs->force_cols != rhs->force_cols) {
    return false;
  }
  // force_thumb_u8
  if (!rosidl_runtime_c__uint8__Sequence__are_equal(
      &(lhs->force_thumb_u8), &(rhs->force_thumb_u8)))
  {
    return false;
  }
  // force_index_u8
  if (!rosidl_runtime_c__uint8__Sequence__are_equal(
      &(lhs->force_index_u8), &(rhs->force_index_u8)))
  {
    return false;
  }
  // force_middle_u8
  if (!rosidl_runtime_c__uint8__Sequence__are_equal(
      &(lhs->force_middle_u8), &(rhs->force_middle_u8)))
  {
    return false;
  }
  // force_ring_u8
  if (!rosidl_runtime_c__uint8__Sequence__are_equal(
      &(lhs->force_ring_u8), &(rhs->force_ring_u8)))
  {
    return false;
  }
  // force_pinky_u8
  if (!rosidl_runtime_c__uint8__Sequence__are_equal(
      &(lhs->force_pinky_u8), &(rhs->force_pinky_u8)))
  {
    return false;
  }
  return true;
}

bool
dexbot_interfaces_low__srv__HandGetSnapshot_Response__copy(
  const dexbot_interfaces_low__srv__HandGetSnapshot_Response * input,
  dexbot_interfaces_low__srv__HandGetSnapshot_Response * output)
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
  // timestamp
  output->timestamp = input->timestamp;
  // model
  if (!rosidl_runtime_c__String__copy(
      &(input->model), &(output->model)))
  {
    return false;
  }
  // side
  if (!rosidl_runtime_c__String__copy(
      &(input->side), &(output->side)))
  {
    return false;
  }
  // angle_pct
  if (!rosidl_runtime_c__double__Sequence__copy(
      &(input->angle_pct), &(output->angle_pct)))
  {
    return false;
  }
  // angle_u8
  if (!rosidl_runtime_c__uint8__Sequence__copy(
      &(input->angle_u8), &(output->angle_u8)))
  {
    return false;
  }
  // speed_pct
  if (!rosidl_runtime_c__double__Sequence__copy(
      &(input->speed_pct), &(output->speed_pct)))
  {
    return false;
  }
  // speed_u8
  if (!rosidl_runtime_c__uint8__Sequence__copy(
      &(input->speed_u8), &(output->speed_u8)))
  {
    return false;
  }
  // torque_pct
  if (!rosidl_runtime_c__double__Sequence__copy(
      &(input->torque_pct), &(output->torque_pct)))
  {
    return false;
  }
  // torque_u8
  if (!rosidl_runtime_c__uint8__Sequence__copy(
      &(input->torque_u8), &(output->torque_u8)))
  {
    return false;
  }
  // force_rows
  output->force_rows = input->force_rows;
  // force_cols
  output->force_cols = input->force_cols;
  // force_thumb_u8
  if (!rosidl_runtime_c__uint8__Sequence__copy(
      &(input->force_thumb_u8), &(output->force_thumb_u8)))
  {
    return false;
  }
  // force_index_u8
  if (!rosidl_runtime_c__uint8__Sequence__copy(
      &(input->force_index_u8), &(output->force_index_u8)))
  {
    return false;
  }
  // force_middle_u8
  if (!rosidl_runtime_c__uint8__Sequence__copy(
      &(input->force_middle_u8), &(output->force_middle_u8)))
  {
    return false;
  }
  // force_ring_u8
  if (!rosidl_runtime_c__uint8__Sequence__copy(
      &(input->force_ring_u8), &(output->force_ring_u8)))
  {
    return false;
  }
  // force_pinky_u8
  if (!rosidl_runtime_c__uint8__Sequence__copy(
      &(input->force_pinky_u8), &(output->force_pinky_u8)))
  {
    return false;
  }
  return true;
}

dexbot_interfaces_low__srv__HandGetSnapshot_Response *
dexbot_interfaces_low__srv__HandGetSnapshot_Response__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_low__srv__HandGetSnapshot_Response * msg = (dexbot_interfaces_low__srv__HandGetSnapshot_Response *)allocator.allocate(sizeof(dexbot_interfaces_low__srv__HandGetSnapshot_Response), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_low__srv__HandGetSnapshot_Response));
  bool success = dexbot_interfaces_low__srv__HandGetSnapshot_Response__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_low__srv__HandGetSnapshot_Response__destroy(dexbot_interfaces_low__srv__HandGetSnapshot_Response * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_low__srv__HandGetSnapshot_Response__Sequence__init(dexbot_interfaces_low__srv__HandGetSnapshot_Response__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_low__srv__HandGetSnapshot_Response * data = NULL;

  if (size) {
    data = (dexbot_interfaces_low__srv__HandGetSnapshot_Response *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_low__srv__HandGetSnapshot_Response), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_low__srv__HandGetSnapshot_Response__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_low__srv__HandGetSnapshot_Response__fini(&data[i - 1]);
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
dexbot_interfaces_low__srv__HandGetSnapshot_Response__Sequence__fini(dexbot_interfaces_low__srv__HandGetSnapshot_Response__Sequence * array)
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
      dexbot_interfaces_low__srv__HandGetSnapshot_Response__fini(&array->data[i]);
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

dexbot_interfaces_low__srv__HandGetSnapshot_Response__Sequence *
dexbot_interfaces_low__srv__HandGetSnapshot_Response__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_low__srv__HandGetSnapshot_Response__Sequence * array = (dexbot_interfaces_low__srv__HandGetSnapshot_Response__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_low__srv__HandGetSnapshot_Response__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_low__srv__HandGetSnapshot_Response__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_low__srv__HandGetSnapshot_Response__Sequence__destroy(dexbot_interfaces_low__srv__HandGetSnapshot_Response__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_low__srv__HandGetSnapshot_Response__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_low__srv__HandGetSnapshot_Response__Sequence__are_equal(const dexbot_interfaces_low__srv__HandGetSnapshot_Response__Sequence * lhs, const dexbot_interfaces_low__srv__HandGetSnapshot_Response__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_low__srv__HandGetSnapshot_Response__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_low__srv__HandGetSnapshot_Response__Sequence__copy(
  const dexbot_interfaces_low__srv__HandGetSnapshot_Response__Sequence * input,
  dexbot_interfaces_low__srv__HandGetSnapshot_Response__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_low__srv__HandGetSnapshot_Response);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_low__srv__HandGetSnapshot_Response * data =
      (dexbot_interfaces_low__srv__HandGetSnapshot_Response *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_low__srv__HandGetSnapshot_Response__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_low__srv__HandGetSnapshot_Response__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_low__srv__HandGetSnapshot_Response__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
