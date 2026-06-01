// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from dexbot_interfaces_tool:msg/EndToEndTime.idl
// generated code does not contain a copyright notice
#include "dexbot_interfaces_tool/msg/detail/end_to_end_time__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/detail/header__functions.h"
// Member `task_id`
#include "rosidl_runtime_c/string_functions.h"

bool
dexbot_interfaces_tool__msg__EndToEndTime__init(dexbot_interfaces_tool__msg__EndToEndTime * msg)
{
  if (!msg) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__init(&msg->header)) {
    dexbot_interfaces_tool__msg__EndToEndTime__fini(msg);
    return false;
  }
  // command_received_time_ns
  // ready_for_next_time_ns
  // execution_time_s
  // task_id
  if (!rosidl_runtime_c__String__init(&msg->task_id)) {
    dexbot_interfaces_tool__msg__EndToEndTime__fini(msg);
    return false;
  }
  // perception_time_s
  // planning_time_s
  // execution_time_s_detail
  // placement_time_s
  return true;
}

void
dexbot_interfaces_tool__msg__EndToEndTime__fini(dexbot_interfaces_tool__msg__EndToEndTime * msg)
{
  if (!msg) {
    return;
  }
  // header
  std_msgs__msg__Header__fini(&msg->header);
  // command_received_time_ns
  // ready_for_next_time_ns
  // execution_time_s
  // task_id
  rosidl_runtime_c__String__fini(&msg->task_id);
  // perception_time_s
  // planning_time_s
  // execution_time_s_detail
  // placement_time_s
}

bool
dexbot_interfaces_tool__msg__EndToEndTime__are_equal(const dexbot_interfaces_tool__msg__EndToEndTime * lhs, const dexbot_interfaces_tool__msg__EndToEndTime * rhs)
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
  // command_received_time_ns
  if (lhs->command_received_time_ns != rhs->command_received_time_ns) {
    return false;
  }
  // ready_for_next_time_ns
  if (lhs->ready_for_next_time_ns != rhs->ready_for_next_time_ns) {
    return false;
  }
  // execution_time_s
  if (lhs->execution_time_s != rhs->execution_time_s) {
    return false;
  }
  // task_id
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->task_id), &(rhs->task_id)))
  {
    return false;
  }
  // perception_time_s
  if (lhs->perception_time_s != rhs->perception_time_s) {
    return false;
  }
  // planning_time_s
  if (lhs->planning_time_s != rhs->planning_time_s) {
    return false;
  }
  // execution_time_s_detail
  if (lhs->execution_time_s_detail != rhs->execution_time_s_detail) {
    return false;
  }
  // placement_time_s
  if (lhs->placement_time_s != rhs->placement_time_s) {
    return false;
  }
  return true;
}

bool
dexbot_interfaces_tool__msg__EndToEndTime__copy(
  const dexbot_interfaces_tool__msg__EndToEndTime * input,
  dexbot_interfaces_tool__msg__EndToEndTime * output)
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
  // command_received_time_ns
  output->command_received_time_ns = input->command_received_time_ns;
  // ready_for_next_time_ns
  output->ready_for_next_time_ns = input->ready_for_next_time_ns;
  // execution_time_s
  output->execution_time_s = input->execution_time_s;
  // task_id
  if (!rosidl_runtime_c__String__copy(
      &(input->task_id), &(output->task_id)))
  {
    return false;
  }
  // perception_time_s
  output->perception_time_s = input->perception_time_s;
  // planning_time_s
  output->planning_time_s = input->planning_time_s;
  // execution_time_s_detail
  output->execution_time_s_detail = input->execution_time_s_detail;
  // placement_time_s
  output->placement_time_s = input->placement_time_s;
  return true;
}

dexbot_interfaces_tool__msg__EndToEndTime *
dexbot_interfaces_tool__msg__EndToEndTime__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_tool__msg__EndToEndTime * msg = (dexbot_interfaces_tool__msg__EndToEndTime *)allocator.allocate(sizeof(dexbot_interfaces_tool__msg__EndToEndTime), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_tool__msg__EndToEndTime));
  bool success = dexbot_interfaces_tool__msg__EndToEndTime__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_tool__msg__EndToEndTime__destroy(dexbot_interfaces_tool__msg__EndToEndTime * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_tool__msg__EndToEndTime__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_tool__msg__EndToEndTime__Sequence__init(dexbot_interfaces_tool__msg__EndToEndTime__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_tool__msg__EndToEndTime * data = NULL;

  if (size) {
    data = (dexbot_interfaces_tool__msg__EndToEndTime *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_tool__msg__EndToEndTime), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_tool__msg__EndToEndTime__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_tool__msg__EndToEndTime__fini(&data[i - 1]);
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
dexbot_interfaces_tool__msg__EndToEndTime__Sequence__fini(dexbot_interfaces_tool__msg__EndToEndTime__Sequence * array)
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
      dexbot_interfaces_tool__msg__EndToEndTime__fini(&array->data[i]);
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

dexbot_interfaces_tool__msg__EndToEndTime__Sequence *
dexbot_interfaces_tool__msg__EndToEndTime__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_tool__msg__EndToEndTime__Sequence * array = (dexbot_interfaces_tool__msg__EndToEndTime__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_tool__msg__EndToEndTime__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_tool__msg__EndToEndTime__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_tool__msg__EndToEndTime__Sequence__destroy(dexbot_interfaces_tool__msg__EndToEndTime__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_tool__msg__EndToEndTime__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_tool__msg__EndToEndTime__Sequence__are_equal(const dexbot_interfaces_tool__msg__EndToEndTime__Sequence * lhs, const dexbot_interfaces_tool__msg__EndToEndTime__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_tool__msg__EndToEndTime__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_tool__msg__EndToEndTime__Sequence__copy(
  const dexbot_interfaces_tool__msg__EndToEndTime__Sequence * input,
  dexbot_interfaces_tool__msg__EndToEndTime__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_tool__msg__EndToEndTime);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_tool__msg__EndToEndTime * data =
      (dexbot_interfaces_tool__msg__EndToEndTime *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_tool__msg__EndToEndTime__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_tool__msg__EndToEndTime__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_tool__msg__EndToEndTime__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
