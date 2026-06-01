// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from dexbot_interfaces_tool:msg/TaskState.idl
// generated code does not contain a copyright notice
#include "dexbot_interfaces_tool/msg/detail/task_state__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/detail/header__functions.h"
// Member `state`
// Member `previous_state`
// Member `task_id`
#include "rosidl_runtime_c/string_functions.h"
// Member `state_entry_time`
#include "builtin_interfaces/msg/detail/time__functions.h"

bool
dexbot_interfaces_tool__msg__TaskState__init(dexbot_interfaces_tool__msg__TaskState * msg)
{
  if (!msg) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__init(&msg->header)) {
    dexbot_interfaces_tool__msg__TaskState__fini(msg);
    return false;
  }
  // state
  if (!rosidl_runtime_c__String__init(&msg->state)) {
    dexbot_interfaces_tool__msg__TaskState__fini(msg);
    return false;
  }
  // previous_state
  if (!rosidl_runtime_c__String__init(&msg->previous_state)) {
    dexbot_interfaces_tool__msg__TaskState__fini(msg);
    return false;
  }
  // state_entry_time
  if (!builtin_interfaces__msg__Time__init(&msg->state_entry_time)) {
    dexbot_interfaces_tool__msg__TaskState__fini(msg);
    return false;
  }
  // state_duration
  // detection_duration
  // grasp_planning_duration
  // grasp_execution_duration
  // place_planning_duration
  // place_execution_duration
  // task_id
  if (!rosidl_runtime_c__String__init(&msg->task_id)) {
    dexbot_interfaces_tool__msg__TaskState__fini(msg);
    return false;
  }
  // object_id
  return true;
}

void
dexbot_interfaces_tool__msg__TaskState__fini(dexbot_interfaces_tool__msg__TaskState * msg)
{
  if (!msg) {
    return;
  }
  // header
  std_msgs__msg__Header__fini(&msg->header);
  // state
  rosidl_runtime_c__String__fini(&msg->state);
  // previous_state
  rosidl_runtime_c__String__fini(&msg->previous_state);
  // state_entry_time
  builtin_interfaces__msg__Time__fini(&msg->state_entry_time);
  // state_duration
  // detection_duration
  // grasp_planning_duration
  // grasp_execution_duration
  // place_planning_duration
  // place_execution_duration
  // task_id
  rosidl_runtime_c__String__fini(&msg->task_id);
  // object_id
}

bool
dexbot_interfaces_tool__msg__TaskState__are_equal(const dexbot_interfaces_tool__msg__TaskState * lhs, const dexbot_interfaces_tool__msg__TaskState * rhs)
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
  // state
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->state), &(rhs->state)))
  {
    return false;
  }
  // previous_state
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->previous_state), &(rhs->previous_state)))
  {
    return false;
  }
  // state_entry_time
  if (!builtin_interfaces__msg__Time__are_equal(
      &(lhs->state_entry_time), &(rhs->state_entry_time)))
  {
    return false;
  }
  // state_duration
  if (lhs->state_duration != rhs->state_duration) {
    return false;
  }
  // detection_duration
  if (lhs->detection_duration != rhs->detection_duration) {
    return false;
  }
  // grasp_planning_duration
  if (lhs->grasp_planning_duration != rhs->grasp_planning_duration) {
    return false;
  }
  // grasp_execution_duration
  if (lhs->grasp_execution_duration != rhs->grasp_execution_duration) {
    return false;
  }
  // place_planning_duration
  if (lhs->place_planning_duration != rhs->place_planning_duration) {
    return false;
  }
  // place_execution_duration
  if (lhs->place_execution_duration != rhs->place_execution_duration) {
    return false;
  }
  // task_id
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->task_id), &(rhs->task_id)))
  {
    return false;
  }
  // object_id
  if (lhs->object_id != rhs->object_id) {
    return false;
  }
  return true;
}

bool
dexbot_interfaces_tool__msg__TaskState__copy(
  const dexbot_interfaces_tool__msg__TaskState * input,
  dexbot_interfaces_tool__msg__TaskState * output)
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
  // state
  if (!rosidl_runtime_c__String__copy(
      &(input->state), &(output->state)))
  {
    return false;
  }
  // previous_state
  if (!rosidl_runtime_c__String__copy(
      &(input->previous_state), &(output->previous_state)))
  {
    return false;
  }
  // state_entry_time
  if (!builtin_interfaces__msg__Time__copy(
      &(input->state_entry_time), &(output->state_entry_time)))
  {
    return false;
  }
  // state_duration
  output->state_duration = input->state_duration;
  // detection_duration
  output->detection_duration = input->detection_duration;
  // grasp_planning_duration
  output->grasp_planning_duration = input->grasp_planning_duration;
  // grasp_execution_duration
  output->grasp_execution_duration = input->grasp_execution_duration;
  // place_planning_duration
  output->place_planning_duration = input->place_planning_duration;
  // place_execution_duration
  output->place_execution_duration = input->place_execution_duration;
  // task_id
  if (!rosidl_runtime_c__String__copy(
      &(input->task_id), &(output->task_id)))
  {
    return false;
  }
  // object_id
  output->object_id = input->object_id;
  return true;
}

dexbot_interfaces_tool__msg__TaskState *
dexbot_interfaces_tool__msg__TaskState__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_tool__msg__TaskState * msg = (dexbot_interfaces_tool__msg__TaskState *)allocator.allocate(sizeof(dexbot_interfaces_tool__msg__TaskState), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_tool__msg__TaskState));
  bool success = dexbot_interfaces_tool__msg__TaskState__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_tool__msg__TaskState__destroy(dexbot_interfaces_tool__msg__TaskState * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_tool__msg__TaskState__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_tool__msg__TaskState__Sequence__init(dexbot_interfaces_tool__msg__TaskState__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_tool__msg__TaskState * data = NULL;

  if (size) {
    data = (dexbot_interfaces_tool__msg__TaskState *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_tool__msg__TaskState), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_tool__msg__TaskState__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_tool__msg__TaskState__fini(&data[i - 1]);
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
dexbot_interfaces_tool__msg__TaskState__Sequence__fini(dexbot_interfaces_tool__msg__TaskState__Sequence * array)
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
      dexbot_interfaces_tool__msg__TaskState__fini(&array->data[i]);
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

dexbot_interfaces_tool__msg__TaskState__Sequence *
dexbot_interfaces_tool__msg__TaskState__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_tool__msg__TaskState__Sequence * array = (dexbot_interfaces_tool__msg__TaskState__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_tool__msg__TaskState__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_tool__msg__TaskState__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_tool__msg__TaskState__Sequence__destroy(dexbot_interfaces_tool__msg__TaskState__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_tool__msg__TaskState__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_tool__msg__TaskState__Sequence__are_equal(const dexbot_interfaces_tool__msg__TaskState__Sequence * lhs, const dexbot_interfaces_tool__msg__TaskState__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_tool__msg__TaskState__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_tool__msg__TaskState__Sequence__copy(
  const dexbot_interfaces_tool__msg__TaskState__Sequence * input,
  dexbot_interfaces_tool__msg__TaskState__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_tool__msg__TaskState);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_tool__msg__TaskState * data =
      (dexbot_interfaces_tool__msg__TaskState *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_tool__msg__TaskState__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_tool__msg__TaskState__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_tool__msg__TaskState__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
