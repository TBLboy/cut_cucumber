// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from dexbot_interfaces_mid:msg/ObjectStateArray.idl
// generated code does not contain a copyright notice
#include "dexbot_interfaces_mid/msg/detail/object_state_array__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/detail/header__functions.h"
// Member `objects`
#include "dexbot_interfaces_mid/msg/detail/object_state__functions.h"

bool
dexbot_interfaces_mid__msg__ObjectStateArray__init(dexbot_interfaces_mid__msg__ObjectStateArray * msg)
{
  if (!msg) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__init(&msg->header)) {
    dexbot_interfaces_mid__msg__ObjectStateArray__fini(msg);
    return false;
  }
  // objects
  if (!dexbot_interfaces_mid__msg__ObjectState__Sequence__init(&msg->objects, 0)) {
    dexbot_interfaces_mid__msg__ObjectStateArray__fini(msg);
    return false;
  }
  return true;
}

void
dexbot_interfaces_mid__msg__ObjectStateArray__fini(dexbot_interfaces_mid__msg__ObjectStateArray * msg)
{
  if (!msg) {
    return;
  }
  // header
  std_msgs__msg__Header__fini(&msg->header);
  // objects
  dexbot_interfaces_mid__msg__ObjectState__Sequence__fini(&msg->objects);
}

bool
dexbot_interfaces_mid__msg__ObjectStateArray__are_equal(const dexbot_interfaces_mid__msg__ObjectStateArray * lhs, const dexbot_interfaces_mid__msg__ObjectStateArray * rhs)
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
  // objects
  if (!dexbot_interfaces_mid__msg__ObjectState__Sequence__are_equal(
      &(lhs->objects), &(rhs->objects)))
  {
    return false;
  }
  return true;
}

bool
dexbot_interfaces_mid__msg__ObjectStateArray__copy(
  const dexbot_interfaces_mid__msg__ObjectStateArray * input,
  dexbot_interfaces_mid__msg__ObjectStateArray * output)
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
  // objects
  if (!dexbot_interfaces_mid__msg__ObjectState__Sequence__copy(
      &(input->objects), &(output->objects)))
  {
    return false;
  }
  return true;
}

dexbot_interfaces_mid__msg__ObjectStateArray *
dexbot_interfaces_mid__msg__ObjectStateArray__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__msg__ObjectStateArray * msg = (dexbot_interfaces_mid__msg__ObjectStateArray *)allocator.allocate(sizeof(dexbot_interfaces_mid__msg__ObjectStateArray), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_mid__msg__ObjectStateArray));
  bool success = dexbot_interfaces_mid__msg__ObjectStateArray__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_mid__msg__ObjectStateArray__destroy(dexbot_interfaces_mid__msg__ObjectStateArray * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_mid__msg__ObjectStateArray__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_mid__msg__ObjectStateArray__Sequence__init(dexbot_interfaces_mid__msg__ObjectStateArray__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__msg__ObjectStateArray * data = NULL;

  if (size) {
    data = (dexbot_interfaces_mid__msg__ObjectStateArray *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_mid__msg__ObjectStateArray), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_mid__msg__ObjectStateArray__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_mid__msg__ObjectStateArray__fini(&data[i - 1]);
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
dexbot_interfaces_mid__msg__ObjectStateArray__Sequence__fini(dexbot_interfaces_mid__msg__ObjectStateArray__Sequence * array)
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
      dexbot_interfaces_mid__msg__ObjectStateArray__fini(&array->data[i]);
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

dexbot_interfaces_mid__msg__ObjectStateArray__Sequence *
dexbot_interfaces_mid__msg__ObjectStateArray__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__msg__ObjectStateArray__Sequence * array = (dexbot_interfaces_mid__msg__ObjectStateArray__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_mid__msg__ObjectStateArray__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_mid__msg__ObjectStateArray__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_mid__msg__ObjectStateArray__Sequence__destroy(dexbot_interfaces_mid__msg__ObjectStateArray__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_mid__msg__ObjectStateArray__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_mid__msg__ObjectStateArray__Sequence__are_equal(const dexbot_interfaces_mid__msg__ObjectStateArray__Sequence * lhs, const dexbot_interfaces_mid__msg__ObjectStateArray__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_mid__msg__ObjectStateArray__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_mid__msg__ObjectStateArray__Sequence__copy(
  const dexbot_interfaces_mid__msg__ObjectStateArray__Sequence * input,
  dexbot_interfaces_mid__msg__ObjectStateArray__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_mid__msg__ObjectStateArray);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_mid__msg__ObjectStateArray * data =
      (dexbot_interfaces_mid__msg__ObjectStateArray *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_mid__msg__ObjectStateArray__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_mid__msg__ObjectStateArray__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_mid__msg__ObjectStateArray__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
