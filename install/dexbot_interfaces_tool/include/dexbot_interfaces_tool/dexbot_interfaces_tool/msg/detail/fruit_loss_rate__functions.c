// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from dexbot_interfaces_tool:msg/FruitLossRate.idl
// generated code does not contain a copyright notice
#include "dexbot_interfaces_tool/msg/detail/fruit_loss_rate__functions.h"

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
dexbot_interfaces_tool__msg__FruitLossRate__init(dexbot_interfaces_tool__msg__FruitLossRate * msg)
{
  if (!msg) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__init(&msg->header)) {
    dexbot_interfaces_tool__msg__FruitLossRate__fini(msg);
    return false;
  }
  // total_fruits
  // damaged_fruits
  // crushed_fruits
  // dropped_fruits
  // loss_rate
  // start_time
  if (!builtin_interfaces__msg__Time__init(&msg->start_time)) {
    dexbot_interfaces_tool__msg__FruitLossRate__fini(msg);
    return false;
  }
  // end_time
  if (!builtin_interfaces__msg__Time__init(&msg->end_time)) {
    dexbot_interfaces_tool__msg__FruitLossRate__fini(msg);
    return false;
  }
  return true;
}

void
dexbot_interfaces_tool__msg__FruitLossRate__fini(dexbot_interfaces_tool__msg__FruitLossRate * msg)
{
  if (!msg) {
    return;
  }
  // header
  std_msgs__msg__Header__fini(&msg->header);
  // total_fruits
  // damaged_fruits
  // crushed_fruits
  // dropped_fruits
  // loss_rate
  // start_time
  builtin_interfaces__msg__Time__fini(&msg->start_time);
  // end_time
  builtin_interfaces__msg__Time__fini(&msg->end_time);
}

bool
dexbot_interfaces_tool__msg__FruitLossRate__are_equal(const dexbot_interfaces_tool__msg__FruitLossRate * lhs, const dexbot_interfaces_tool__msg__FruitLossRate * rhs)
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
  // total_fruits
  if (lhs->total_fruits != rhs->total_fruits) {
    return false;
  }
  // damaged_fruits
  if (lhs->damaged_fruits != rhs->damaged_fruits) {
    return false;
  }
  // crushed_fruits
  if (lhs->crushed_fruits != rhs->crushed_fruits) {
    return false;
  }
  // dropped_fruits
  if (lhs->dropped_fruits != rhs->dropped_fruits) {
    return false;
  }
  // loss_rate
  if (lhs->loss_rate != rhs->loss_rate) {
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
dexbot_interfaces_tool__msg__FruitLossRate__copy(
  const dexbot_interfaces_tool__msg__FruitLossRate * input,
  dexbot_interfaces_tool__msg__FruitLossRate * output)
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
  // total_fruits
  output->total_fruits = input->total_fruits;
  // damaged_fruits
  output->damaged_fruits = input->damaged_fruits;
  // crushed_fruits
  output->crushed_fruits = input->crushed_fruits;
  // dropped_fruits
  output->dropped_fruits = input->dropped_fruits;
  // loss_rate
  output->loss_rate = input->loss_rate;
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

dexbot_interfaces_tool__msg__FruitLossRate *
dexbot_interfaces_tool__msg__FruitLossRate__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_tool__msg__FruitLossRate * msg = (dexbot_interfaces_tool__msg__FruitLossRate *)allocator.allocate(sizeof(dexbot_interfaces_tool__msg__FruitLossRate), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_tool__msg__FruitLossRate));
  bool success = dexbot_interfaces_tool__msg__FruitLossRate__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_tool__msg__FruitLossRate__destroy(dexbot_interfaces_tool__msg__FruitLossRate * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_tool__msg__FruitLossRate__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_tool__msg__FruitLossRate__Sequence__init(dexbot_interfaces_tool__msg__FruitLossRate__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_tool__msg__FruitLossRate * data = NULL;

  if (size) {
    data = (dexbot_interfaces_tool__msg__FruitLossRate *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_tool__msg__FruitLossRate), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_tool__msg__FruitLossRate__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_tool__msg__FruitLossRate__fini(&data[i - 1]);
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
dexbot_interfaces_tool__msg__FruitLossRate__Sequence__fini(dexbot_interfaces_tool__msg__FruitLossRate__Sequence * array)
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
      dexbot_interfaces_tool__msg__FruitLossRate__fini(&array->data[i]);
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

dexbot_interfaces_tool__msg__FruitLossRate__Sequence *
dexbot_interfaces_tool__msg__FruitLossRate__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_tool__msg__FruitLossRate__Sequence * array = (dexbot_interfaces_tool__msg__FruitLossRate__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_tool__msg__FruitLossRate__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_tool__msg__FruitLossRate__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_tool__msg__FruitLossRate__Sequence__destroy(dexbot_interfaces_tool__msg__FruitLossRate__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_tool__msg__FruitLossRate__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_tool__msg__FruitLossRate__Sequence__are_equal(const dexbot_interfaces_tool__msg__FruitLossRate__Sequence * lhs, const dexbot_interfaces_tool__msg__FruitLossRate__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_tool__msg__FruitLossRate__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_tool__msg__FruitLossRate__Sequence__copy(
  const dexbot_interfaces_tool__msg__FruitLossRate__Sequence * input,
  dexbot_interfaces_tool__msg__FruitLossRate__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_tool__msg__FruitLossRate);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_tool__msg__FruitLossRate * data =
      (dexbot_interfaces_tool__msg__FruitLossRate *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_tool__msg__FruitLossRate__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_tool__msg__FruitLossRate__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_tool__msg__FruitLossRate__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
