// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from dexbot_interfaces_tool:msg/ClassificationF1Score.idl
// generated code does not contain a copyright notice
#include "dexbot_interfaces_tool/msg/detail/classification_f1_score__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/detail/header__functions.h"
// Member `fruit_class`
// Member `batch_id`
#include "rosidl_runtime_c/string_functions.h"

bool
dexbot_interfaces_tool__msg__ClassificationF1Score__init(dexbot_interfaces_tool__msg__ClassificationF1Score * msg)
{
  if (!msg) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__init(&msg->header)) {
    dexbot_interfaces_tool__msg__ClassificationF1Score__fini(msg);
    return false;
  }
  // true_positives
  // false_positives
  // false_negatives
  // precision
  // recall
  // f1_score
  // fruit_class
  if (!rosidl_runtime_c__String__init(&msg->fruit_class)) {
    dexbot_interfaces_tool__msg__ClassificationF1Score__fini(msg);
    return false;
  }
  // batch_id
  if (!rosidl_runtime_c__String__init(&msg->batch_id)) {
    dexbot_interfaces_tool__msg__ClassificationF1Score__fini(msg);
    return false;
  }
  return true;
}

void
dexbot_interfaces_tool__msg__ClassificationF1Score__fini(dexbot_interfaces_tool__msg__ClassificationF1Score * msg)
{
  if (!msg) {
    return;
  }
  // header
  std_msgs__msg__Header__fini(&msg->header);
  // true_positives
  // false_positives
  // false_negatives
  // precision
  // recall
  // f1_score
  // fruit_class
  rosidl_runtime_c__String__fini(&msg->fruit_class);
  // batch_id
  rosidl_runtime_c__String__fini(&msg->batch_id);
}

bool
dexbot_interfaces_tool__msg__ClassificationF1Score__are_equal(const dexbot_interfaces_tool__msg__ClassificationF1Score * lhs, const dexbot_interfaces_tool__msg__ClassificationF1Score * rhs)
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
  // true_positives
  if (lhs->true_positives != rhs->true_positives) {
    return false;
  }
  // false_positives
  if (lhs->false_positives != rhs->false_positives) {
    return false;
  }
  // false_negatives
  if (lhs->false_negatives != rhs->false_negatives) {
    return false;
  }
  // precision
  if (lhs->precision != rhs->precision) {
    return false;
  }
  // recall
  if (lhs->recall != rhs->recall) {
    return false;
  }
  // f1_score
  if (lhs->f1_score != rhs->f1_score) {
    return false;
  }
  // fruit_class
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->fruit_class), &(rhs->fruit_class)))
  {
    return false;
  }
  // batch_id
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->batch_id), &(rhs->batch_id)))
  {
    return false;
  }
  return true;
}

bool
dexbot_interfaces_tool__msg__ClassificationF1Score__copy(
  const dexbot_interfaces_tool__msg__ClassificationF1Score * input,
  dexbot_interfaces_tool__msg__ClassificationF1Score * output)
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
  // true_positives
  output->true_positives = input->true_positives;
  // false_positives
  output->false_positives = input->false_positives;
  // false_negatives
  output->false_negatives = input->false_negatives;
  // precision
  output->precision = input->precision;
  // recall
  output->recall = input->recall;
  // f1_score
  output->f1_score = input->f1_score;
  // fruit_class
  if (!rosidl_runtime_c__String__copy(
      &(input->fruit_class), &(output->fruit_class)))
  {
    return false;
  }
  // batch_id
  if (!rosidl_runtime_c__String__copy(
      &(input->batch_id), &(output->batch_id)))
  {
    return false;
  }
  return true;
}

dexbot_interfaces_tool__msg__ClassificationF1Score *
dexbot_interfaces_tool__msg__ClassificationF1Score__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_tool__msg__ClassificationF1Score * msg = (dexbot_interfaces_tool__msg__ClassificationF1Score *)allocator.allocate(sizeof(dexbot_interfaces_tool__msg__ClassificationF1Score), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_tool__msg__ClassificationF1Score));
  bool success = dexbot_interfaces_tool__msg__ClassificationF1Score__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_tool__msg__ClassificationF1Score__destroy(dexbot_interfaces_tool__msg__ClassificationF1Score * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_tool__msg__ClassificationF1Score__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_tool__msg__ClassificationF1Score__Sequence__init(dexbot_interfaces_tool__msg__ClassificationF1Score__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_tool__msg__ClassificationF1Score * data = NULL;

  if (size) {
    data = (dexbot_interfaces_tool__msg__ClassificationF1Score *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_tool__msg__ClassificationF1Score), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_tool__msg__ClassificationF1Score__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_tool__msg__ClassificationF1Score__fini(&data[i - 1]);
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
dexbot_interfaces_tool__msg__ClassificationF1Score__Sequence__fini(dexbot_interfaces_tool__msg__ClassificationF1Score__Sequence * array)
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
      dexbot_interfaces_tool__msg__ClassificationF1Score__fini(&array->data[i]);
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

dexbot_interfaces_tool__msg__ClassificationF1Score__Sequence *
dexbot_interfaces_tool__msg__ClassificationF1Score__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_tool__msg__ClassificationF1Score__Sequence * array = (dexbot_interfaces_tool__msg__ClassificationF1Score__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_tool__msg__ClassificationF1Score__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_tool__msg__ClassificationF1Score__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_tool__msg__ClassificationF1Score__Sequence__destroy(dexbot_interfaces_tool__msg__ClassificationF1Score__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_tool__msg__ClassificationF1Score__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_tool__msg__ClassificationF1Score__Sequence__are_equal(const dexbot_interfaces_tool__msg__ClassificationF1Score__Sequence * lhs, const dexbot_interfaces_tool__msg__ClassificationF1Score__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_tool__msg__ClassificationF1Score__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_tool__msg__ClassificationF1Score__Sequence__copy(
  const dexbot_interfaces_tool__msg__ClassificationF1Score__Sequence * input,
  dexbot_interfaces_tool__msg__ClassificationF1Score__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_tool__msg__ClassificationF1Score);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_tool__msg__ClassificationF1Score * data =
      (dexbot_interfaces_tool__msg__ClassificationF1Score *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_tool__msg__ClassificationF1Score__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_tool__msg__ClassificationF1Score__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_tool__msg__ClassificationF1Score__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
