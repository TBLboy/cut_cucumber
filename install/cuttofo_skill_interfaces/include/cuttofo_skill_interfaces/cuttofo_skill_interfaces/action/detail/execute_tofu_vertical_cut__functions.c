// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from cuttofo_skill_interfaces:action/ExecuteTofuVerticalCut.idl
// generated code does not contain a copyright notice
#include "cuttofo_skill_interfaces/action/detail/execute_tofu_vertical_cut__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


// Include directives for member types
// Member `profile`
#include "rosidl_runtime_c/string_functions.h"

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__init(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal * msg)
{
  if (!msg) {
    return false;
  }
  // profile
  if (!rosidl_runtime_c__String__init(&msg->profile)) {
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__fini(msg);
    return false;
  }
  return true;
}

void
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__fini(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal * msg)
{
  if (!msg) {
    return;
  }
  // profile
  rosidl_runtime_c__String__fini(&msg->profile);
}

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__are_equal(const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal * lhs, const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // profile
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->profile), &(rhs->profile)))
  {
    return false;
  }
  return true;
}

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__copy(
  const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal * input,
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal * output)
{
  if (!input || !output) {
    return false;
  }
  // profile
  if (!rosidl_runtime_c__String__copy(
      &(input->profile), &(output->profile)))
  {
    return false;
  }
  return true;
}

cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal *
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal * msg = (cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal *)allocator.allocate(sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal));
  bool success = cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__destroy(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__Sequence__init(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal * data = NULL;

  if (size) {
    data = (cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal *)allocator.zero_allocate(size, sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__fini(&data[i - 1]);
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
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__Sequence__fini(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__Sequence * array)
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
      cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__fini(&array->data[i]);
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

cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__Sequence *
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__Sequence * array = (cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__Sequence *)allocator.allocate(sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__Sequence__destroy(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__Sequence__are_equal(const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__Sequence * lhs, const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__Sequence__copy(
  const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__Sequence * input,
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal * data =
      (cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}


// Include directives for member types
// Member `message`
// Member `error_tag`
// Member `stage_path`
// already included above
// #include "rosidl_runtime_c/string_functions.h"

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__init(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result * msg)
{
  if (!msg) {
    return false;
  }
  // success
  // message
  if (!rosidl_runtime_c__String__init(&msg->message)) {
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__fini(msg);
    return false;
  }
  // error_code
  // error_tag
  if (!rosidl_runtime_c__String__init(&msg->error_tag)) {
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__fini(msg);
    return false;
  }
  // stage_path
  if (!rosidl_runtime_c__String__init(&msg->stage_path)) {
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__fini(msg);
    return false;
  }
  // executed_waypoints
  // elapsed_s
  return true;
}

void
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__fini(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result * msg)
{
  if (!msg) {
    return;
  }
  // success
  // message
  rosidl_runtime_c__String__fini(&msg->message);
  // error_code
  // error_tag
  rosidl_runtime_c__String__fini(&msg->error_tag);
  // stage_path
  rosidl_runtime_c__String__fini(&msg->stage_path);
  // executed_waypoints
  // elapsed_s
}

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__are_equal(const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result * lhs, const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result * rhs)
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
  // error_code
  if (lhs->error_code != rhs->error_code) {
    return false;
  }
  // error_tag
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->error_tag), &(rhs->error_tag)))
  {
    return false;
  }
  // stage_path
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->stage_path), &(rhs->stage_path)))
  {
    return false;
  }
  // executed_waypoints
  if (lhs->executed_waypoints != rhs->executed_waypoints) {
    return false;
  }
  // elapsed_s
  if (lhs->elapsed_s != rhs->elapsed_s) {
    return false;
  }
  return true;
}

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__copy(
  const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result * input,
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result * output)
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
  // error_code
  output->error_code = input->error_code;
  // error_tag
  if (!rosidl_runtime_c__String__copy(
      &(input->error_tag), &(output->error_tag)))
  {
    return false;
  }
  // stage_path
  if (!rosidl_runtime_c__String__copy(
      &(input->stage_path), &(output->stage_path)))
  {
    return false;
  }
  // executed_waypoints
  output->executed_waypoints = input->executed_waypoints;
  // elapsed_s
  output->elapsed_s = input->elapsed_s;
  return true;
}

cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result *
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result * msg = (cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result *)allocator.allocate(sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result));
  bool success = cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__destroy(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__Sequence__init(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result * data = NULL;

  if (size) {
    data = (cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result *)allocator.zero_allocate(size, sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__fini(&data[i - 1]);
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
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__Sequence__fini(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__Sequence * array)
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
      cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__fini(&array->data[i]);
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

cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__Sequence *
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__Sequence * array = (cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__Sequence *)allocator.allocate(sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__Sequence__destroy(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__Sequence__are_equal(const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__Sequence * lhs, const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__Sequence__copy(
  const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__Sequence * input,
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result * data =
      (cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}


// Include directives for member types
// Member `current_stage`
// already included above
// #include "rosidl_runtime_c/string_functions.h"

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__init(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback * msg)
{
  if (!msg) {
    return false;
  }
  // current_stage
  if (!rosidl_runtime_c__String__init(&msg->current_stage)) {
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__fini(msg);
    return false;
  }
  // progress
  // waypoint_index
  // waypoint_count
  return true;
}

void
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__fini(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback * msg)
{
  if (!msg) {
    return;
  }
  // current_stage
  rosidl_runtime_c__String__fini(&msg->current_stage);
  // progress
  // waypoint_index
  // waypoint_count
}

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__are_equal(const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback * lhs, const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // current_stage
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->current_stage), &(rhs->current_stage)))
  {
    return false;
  }
  // progress
  if (lhs->progress != rhs->progress) {
    return false;
  }
  // waypoint_index
  if (lhs->waypoint_index != rhs->waypoint_index) {
    return false;
  }
  // waypoint_count
  if (lhs->waypoint_count != rhs->waypoint_count) {
    return false;
  }
  return true;
}

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__copy(
  const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback * input,
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback * output)
{
  if (!input || !output) {
    return false;
  }
  // current_stage
  if (!rosidl_runtime_c__String__copy(
      &(input->current_stage), &(output->current_stage)))
  {
    return false;
  }
  // progress
  output->progress = input->progress;
  // waypoint_index
  output->waypoint_index = input->waypoint_index;
  // waypoint_count
  output->waypoint_count = input->waypoint_count;
  return true;
}

cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback *
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback * msg = (cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback *)allocator.allocate(sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback));
  bool success = cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__destroy(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__Sequence__init(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback * data = NULL;

  if (size) {
    data = (cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback *)allocator.zero_allocate(size, sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__fini(&data[i - 1]);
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
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__Sequence__fini(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__Sequence * array)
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
      cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__fini(&array->data[i]);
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

cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__Sequence *
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__Sequence * array = (cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__Sequence *)allocator.allocate(sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__Sequence__destroy(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__Sequence__are_equal(const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__Sequence * lhs, const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__Sequence__copy(
  const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__Sequence * input,
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback * data =
      (cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}


// Include directives for member types
// Member `goal_id`
#include "unique_identifier_msgs/msg/detail/uuid__functions.h"
// Member `goal`
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_vertical_cut__functions.h"

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__init(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request * msg)
{
  if (!msg) {
    return false;
  }
  // goal_id
  if (!unique_identifier_msgs__msg__UUID__init(&msg->goal_id)) {
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__fini(msg);
    return false;
  }
  // goal
  if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__init(&msg->goal)) {
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__fini(msg);
    return false;
  }
  return true;
}

void
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__fini(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request * msg)
{
  if (!msg) {
    return;
  }
  // goal_id
  unique_identifier_msgs__msg__UUID__fini(&msg->goal_id);
  // goal
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__fini(&msg->goal);
}

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__are_equal(const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request * lhs, const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // goal_id
  if (!unique_identifier_msgs__msg__UUID__are_equal(
      &(lhs->goal_id), &(rhs->goal_id)))
  {
    return false;
  }
  // goal
  if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__are_equal(
      &(lhs->goal), &(rhs->goal)))
  {
    return false;
  }
  return true;
}

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__copy(
  const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request * input,
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request * output)
{
  if (!input || !output) {
    return false;
  }
  // goal_id
  if (!unique_identifier_msgs__msg__UUID__copy(
      &(input->goal_id), &(output->goal_id)))
  {
    return false;
  }
  // goal
  if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__copy(
      &(input->goal), &(output->goal)))
  {
    return false;
  }
  return true;
}

cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request *
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request * msg = (cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request *)allocator.allocate(sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request));
  bool success = cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__destroy(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__Sequence__init(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request * data = NULL;

  if (size) {
    data = (cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request *)allocator.zero_allocate(size, sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__fini(&data[i - 1]);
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
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__Sequence__fini(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__Sequence * array)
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
      cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__fini(&array->data[i]);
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

cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__Sequence *
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__Sequence * array = (cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__Sequence *)allocator.allocate(sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__Sequence__destroy(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__Sequence__are_equal(const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__Sequence * lhs, const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__Sequence__copy(
  const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__Sequence * input,
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request * data =
      (cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}


// Include directives for member types
// Member `stamp`
#include "builtin_interfaces/msg/detail/time__functions.h"

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__init(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response * msg)
{
  if (!msg) {
    return false;
  }
  // accepted
  // stamp
  if (!builtin_interfaces__msg__Time__init(&msg->stamp)) {
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__fini(msg);
    return false;
  }
  return true;
}

void
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__fini(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response * msg)
{
  if (!msg) {
    return;
  }
  // accepted
  // stamp
  builtin_interfaces__msg__Time__fini(&msg->stamp);
}

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__are_equal(const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response * lhs, const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // accepted
  if (lhs->accepted != rhs->accepted) {
    return false;
  }
  // stamp
  if (!builtin_interfaces__msg__Time__are_equal(
      &(lhs->stamp), &(rhs->stamp)))
  {
    return false;
  }
  return true;
}

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__copy(
  const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response * input,
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response * output)
{
  if (!input || !output) {
    return false;
  }
  // accepted
  output->accepted = input->accepted;
  // stamp
  if (!builtin_interfaces__msg__Time__copy(
      &(input->stamp), &(output->stamp)))
  {
    return false;
  }
  return true;
}

cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response *
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response * msg = (cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response *)allocator.allocate(sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response));
  bool success = cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__destroy(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__Sequence__init(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response * data = NULL;

  if (size) {
    data = (cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response *)allocator.zero_allocate(size, sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__fini(&data[i - 1]);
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
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__Sequence__fini(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__Sequence * array)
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
      cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__fini(&array->data[i]);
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

cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__Sequence *
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__Sequence * array = (cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__Sequence *)allocator.allocate(sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__Sequence__destroy(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__Sequence__are_equal(const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__Sequence * lhs, const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__Sequence__copy(
  const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__Sequence * input,
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response * data =
      (cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}


// Include directives for member types
// Member `goal_id`
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__functions.h"

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__init(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request * msg)
{
  if (!msg) {
    return false;
  }
  // goal_id
  if (!unique_identifier_msgs__msg__UUID__init(&msg->goal_id)) {
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__fini(msg);
    return false;
  }
  return true;
}

void
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__fini(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request * msg)
{
  if (!msg) {
    return;
  }
  // goal_id
  unique_identifier_msgs__msg__UUID__fini(&msg->goal_id);
}

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__are_equal(const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request * lhs, const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // goal_id
  if (!unique_identifier_msgs__msg__UUID__are_equal(
      &(lhs->goal_id), &(rhs->goal_id)))
  {
    return false;
  }
  return true;
}

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__copy(
  const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request * input,
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request * output)
{
  if (!input || !output) {
    return false;
  }
  // goal_id
  if (!unique_identifier_msgs__msg__UUID__copy(
      &(input->goal_id), &(output->goal_id)))
  {
    return false;
  }
  return true;
}

cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request *
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request * msg = (cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request *)allocator.allocate(sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request));
  bool success = cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__destroy(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__Sequence__init(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request * data = NULL;

  if (size) {
    data = (cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request *)allocator.zero_allocate(size, sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__fini(&data[i - 1]);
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
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__Sequence__fini(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__Sequence * array)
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
      cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__fini(&array->data[i]);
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

cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__Sequence *
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__Sequence * array = (cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__Sequence *)allocator.allocate(sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__Sequence__destroy(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__Sequence__are_equal(const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__Sequence * lhs, const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__Sequence__copy(
  const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__Sequence * input,
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request * data =
      (cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}


// Include directives for member types
// Member `result`
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_vertical_cut__functions.h"

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__init(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response * msg)
{
  if (!msg) {
    return false;
  }
  // status
  // result
  if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__init(&msg->result)) {
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__fini(msg);
    return false;
  }
  return true;
}

void
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__fini(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response * msg)
{
  if (!msg) {
    return;
  }
  // status
  // result
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__fini(&msg->result);
}

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__are_equal(const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response * lhs, const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // status
  if (lhs->status != rhs->status) {
    return false;
  }
  // result
  if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__are_equal(
      &(lhs->result), &(rhs->result)))
  {
    return false;
  }
  return true;
}

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__copy(
  const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response * input,
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response * output)
{
  if (!input || !output) {
    return false;
  }
  // status
  output->status = input->status;
  // result
  if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__copy(
      &(input->result), &(output->result)))
  {
    return false;
  }
  return true;
}

cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response *
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response * msg = (cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response *)allocator.allocate(sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response));
  bool success = cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__destroy(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__Sequence__init(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response * data = NULL;

  if (size) {
    data = (cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response *)allocator.zero_allocate(size, sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__fini(&data[i - 1]);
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
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__Sequence__fini(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__Sequence * array)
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
      cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__fini(&array->data[i]);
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

cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__Sequence *
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__Sequence * array = (cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__Sequence *)allocator.allocate(sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__Sequence__destroy(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__Sequence__are_equal(const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__Sequence * lhs, const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__Sequence__copy(
  const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__Sequence * input,
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response * data =
      (cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}


// Include directives for member types
// Member `goal_id`
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__functions.h"
// Member `feedback`
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_vertical_cut__functions.h"

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__init(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage * msg)
{
  if (!msg) {
    return false;
  }
  // goal_id
  if (!unique_identifier_msgs__msg__UUID__init(&msg->goal_id)) {
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__fini(msg);
    return false;
  }
  // feedback
  if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__init(&msg->feedback)) {
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__fini(msg);
    return false;
  }
  return true;
}

void
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__fini(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage * msg)
{
  if (!msg) {
    return;
  }
  // goal_id
  unique_identifier_msgs__msg__UUID__fini(&msg->goal_id);
  // feedback
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__fini(&msg->feedback);
}

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__are_equal(const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage * lhs, const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // goal_id
  if (!unique_identifier_msgs__msg__UUID__are_equal(
      &(lhs->goal_id), &(rhs->goal_id)))
  {
    return false;
  }
  // feedback
  if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__are_equal(
      &(lhs->feedback), &(rhs->feedback)))
  {
    return false;
  }
  return true;
}

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__copy(
  const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage * input,
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage * output)
{
  if (!input || !output) {
    return false;
  }
  // goal_id
  if (!unique_identifier_msgs__msg__UUID__copy(
      &(input->goal_id), &(output->goal_id)))
  {
    return false;
  }
  // feedback
  if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__copy(
      &(input->feedback), &(output->feedback)))
  {
    return false;
  }
  return true;
}

cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage *
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage * msg = (cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage *)allocator.allocate(sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage));
  bool success = cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__destroy(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__Sequence__init(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage * data = NULL;

  if (size) {
    data = (cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage *)allocator.zero_allocate(size, sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__fini(&data[i - 1]);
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
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__Sequence__fini(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__Sequence * array)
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
      cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__fini(&array->data[i]);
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

cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__Sequence *
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__Sequence * array = (cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__Sequence *)allocator.allocate(sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__Sequence__destroy(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__Sequence__are_equal(const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__Sequence * lhs, const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__Sequence__copy(
  const cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__Sequence * input,
  cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage * data =
      (cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
