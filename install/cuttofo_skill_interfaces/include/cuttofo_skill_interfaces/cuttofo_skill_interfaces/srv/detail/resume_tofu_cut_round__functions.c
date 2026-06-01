// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from cuttofo_skill_interfaces:srv/ResumeTofuCutRound.idl
// generated code does not contain a copyright notice
#include "cuttofo_skill_interfaces/srv/detail/resume_tofu_cut_round__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"

bool
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__init(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request * msg)
{
  if (!msg) {
    return false;
  }
  // round_index
  return true;
}

void
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__fini(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request * msg)
{
  if (!msg) {
    return;
  }
  // round_index
}

bool
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__are_equal(const cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request * lhs, const cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // round_index
  if (lhs->round_index != rhs->round_index) {
    return false;
  }
  return true;
}

bool
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__copy(
  const cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request * input,
  cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request * output)
{
  if (!input || !output) {
    return false;
  }
  // round_index
  output->round_index = input->round_index;
  return true;
}

cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request *
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request * msg = (cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request *)allocator.allocate(sizeof(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request));
  bool success = cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__destroy(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence__init(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request * data = NULL;

  if (size) {
    data = (cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request *)allocator.zero_allocate(size, sizeof(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__fini(&data[i - 1]);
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
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence__fini(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence * array)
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
      cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__fini(&array->data[i]);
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

cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence *
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence * array = (cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence *)allocator.allocate(sizeof(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence__destroy(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence__are_equal(const cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence * lhs, const cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence__copy(
  const cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence * input,
  cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request * data =
      (cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__copy(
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
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__init(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response * msg)
{
  if (!msg) {
    return false;
  }
  // accepted
  // message
  if (!rosidl_runtime_c__String__init(&msg->message)) {
    cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__fini(msg);
    return false;
  }
  return true;
}

void
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__fini(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response * msg)
{
  if (!msg) {
    return;
  }
  // accepted
  // message
  rosidl_runtime_c__String__fini(&msg->message);
}

bool
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__are_equal(const cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response * lhs, const cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // accepted
  if (lhs->accepted != rhs->accepted) {
    return false;
  }
  // message
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->message), &(rhs->message)))
  {
    return false;
  }
  return true;
}

bool
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__copy(
  const cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response * input,
  cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response * output)
{
  if (!input || !output) {
    return false;
  }
  // accepted
  output->accepted = input->accepted;
  // message
  if (!rosidl_runtime_c__String__copy(
      &(input->message), &(output->message)))
  {
    return false;
  }
  return true;
}

cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response *
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response * msg = (cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response *)allocator.allocate(sizeof(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response));
  bool success = cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__destroy(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence__init(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response * data = NULL;

  if (size) {
    data = (cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response *)allocator.zero_allocate(size, sizeof(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__fini(&data[i - 1]);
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
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence__fini(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence * array)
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
      cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__fini(&array->data[i]);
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

cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence *
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence * array = (cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence *)allocator.allocate(sizeof(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence__destroy(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence__are_equal(const cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence * lhs, const cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence__copy(
  const cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence * input,
  cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response * data =
      (cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
