// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from dexbot_interfaces_mid:msg/TableWorkspace.idl
// generated code does not contain a copyright notice
#include "dexbot_interfaces_mid/msg/detail/table_workspace__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/detail/header__functions.h"

bool
dexbot_interfaces_mid__msg__TableWorkspace__init(dexbot_interfaces_mid__msg__TableWorkspace * msg)
{
  if (!msg) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__init(&msg->header)) {
    dexbot_interfaces_mid__msg__TableWorkspace__fini(msg);
    return false;
  }
  // valid
  // table_surface_z_m
  // x_min_m
  // x_max_m
  // y_min_m
  // y_max_m
  return true;
}

void
dexbot_interfaces_mid__msg__TableWorkspace__fini(dexbot_interfaces_mid__msg__TableWorkspace * msg)
{
  if (!msg) {
    return;
  }
  // header
  std_msgs__msg__Header__fini(&msg->header);
  // valid
  // table_surface_z_m
  // x_min_m
  // x_max_m
  // y_min_m
  // y_max_m
}

bool
dexbot_interfaces_mid__msg__TableWorkspace__are_equal(const dexbot_interfaces_mid__msg__TableWorkspace * lhs, const dexbot_interfaces_mid__msg__TableWorkspace * rhs)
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
  // valid
  if (lhs->valid != rhs->valid) {
    return false;
  }
  // table_surface_z_m
  if (lhs->table_surface_z_m != rhs->table_surface_z_m) {
    return false;
  }
  // x_min_m
  if (lhs->x_min_m != rhs->x_min_m) {
    return false;
  }
  // x_max_m
  if (lhs->x_max_m != rhs->x_max_m) {
    return false;
  }
  // y_min_m
  if (lhs->y_min_m != rhs->y_min_m) {
    return false;
  }
  // y_max_m
  if (lhs->y_max_m != rhs->y_max_m) {
    return false;
  }
  return true;
}

bool
dexbot_interfaces_mid__msg__TableWorkspace__copy(
  const dexbot_interfaces_mid__msg__TableWorkspace * input,
  dexbot_interfaces_mid__msg__TableWorkspace * output)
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
  // valid
  output->valid = input->valid;
  // table_surface_z_m
  output->table_surface_z_m = input->table_surface_z_m;
  // x_min_m
  output->x_min_m = input->x_min_m;
  // x_max_m
  output->x_max_m = input->x_max_m;
  // y_min_m
  output->y_min_m = input->y_min_m;
  // y_max_m
  output->y_max_m = input->y_max_m;
  return true;
}

dexbot_interfaces_mid__msg__TableWorkspace *
dexbot_interfaces_mid__msg__TableWorkspace__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__msg__TableWorkspace * msg = (dexbot_interfaces_mid__msg__TableWorkspace *)allocator.allocate(sizeof(dexbot_interfaces_mid__msg__TableWorkspace), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_mid__msg__TableWorkspace));
  bool success = dexbot_interfaces_mid__msg__TableWorkspace__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_mid__msg__TableWorkspace__destroy(dexbot_interfaces_mid__msg__TableWorkspace * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_mid__msg__TableWorkspace__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_mid__msg__TableWorkspace__Sequence__init(dexbot_interfaces_mid__msg__TableWorkspace__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__msg__TableWorkspace * data = NULL;

  if (size) {
    data = (dexbot_interfaces_mid__msg__TableWorkspace *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_mid__msg__TableWorkspace), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_mid__msg__TableWorkspace__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_mid__msg__TableWorkspace__fini(&data[i - 1]);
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
dexbot_interfaces_mid__msg__TableWorkspace__Sequence__fini(dexbot_interfaces_mid__msg__TableWorkspace__Sequence * array)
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
      dexbot_interfaces_mid__msg__TableWorkspace__fini(&array->data[i]);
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

dexbot_interfaces_mid__msg__TableWorkspace__Sequence *
dexbot_interfaces_mid__msg__TableWorkspace__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__msg__TableWorkspace__Sequence * array = (dexbot_interfaces_mid__msg__TableWorkspace__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_mid__msg__TableWorkspace__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_mid__msg__TableWorkspace__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_mid__msg__TableWorkspace__Sequence__destroy(dexbot_interfaces_mid__msg__TableWorkspace__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_mid__msg__TableWorkspace__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_mid__msg__TableWorkspace__Sequence__are_equal(const dexbot_interfaces_mid__msg__TableWorkspace__Sequence * lhs, const dexbot_interfaces_mid__msg__TableWorkspace__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_mid__msg__TableWorkspace__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_mid__msg__TableWorkspace__Sequence__copy(
  const dexbot_interfaces_mid__msg__TableWorkspace__Sequence * input,
  dexbot_interfaces_mid__msg__TableWorkspace__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_mid__msg__TableWorkspace);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_mid__msg__TableWorkspace * data =
      (dexbot_interfaces_mid__msg__TableWorkspace *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_mid__msg__TableWorkspace__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_mid__msg__TableWorkspace__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_mid__msg__TableWorkspace__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
