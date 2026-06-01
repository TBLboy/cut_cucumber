// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from dexbot_interfaces_tool:msg/PerceptionLatency.idl
// generated code does not contain a copyright notice
#include "dexbot_interfaces_tool/msg/detail/perception_latency__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/detail/header__functions.h"
// Member `frame_id`
#include "rosidl_runtime_c/string_functions.h"

bool
dexbot_interfaces_tool__msg__PerceptionLatency__init(dexbot_interfaces_tool__msg__PerceptionLatency * msg)
{
  if (!msg) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__init(&msg->header)) {
    dexbot_interfaces_tool__msg__PerceptionLatency__fini(msg);
    return false;
  }
  // image_capture_time_ns
  // perception_output_time_ns
  // latency_ms
  // num_objects
  // frame_id
  if (!rosidl_runtime_c__String__init(&msg->frame_id)) {
    dexbot_interfaces_tool__msg__PerceptionLatency__fini(msg);
    return false;
  }
  return true;
}

void
dexbot_interfaces_tool__msg__PerceptionLatency__fini(dexbot_interfaces_tool__msg__PerceptionLatency * msg)
{
  if (!msg) {
    return;
  }
  // header
  std_msgs__msg__Header__fini(&msg->header);
  // image_capture_time_ns
  // perception_output_time_ns
  // latency_ms
  // num_objects
  // frame_id
  rosidl_runtime_c__String__fini(&msg->frame_id);
}

bool
dexbot_interfaces_tool__msg__PerceptionLatency__are_equal(const dexbot_interfaces_tool__msg__PerceptionLatency * lhs, const dexbot_interfaces_tool__msg__PerceptionLatency * rhs)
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
  // image_capture_time_ns
  if (lhs->image_capture_time_ns != rhs->image_capture_time_ns) {
    return false;
  }
  // perception_output_time_ns
  if (lhs->perception_output_time_ns != rhs->perception_output_time_ns) {
    return false;
  }
  // latency_ms
  if (lhs->latency_ms != rhs->latency_ms) {
    return false;
  }
  // num_objects
  if (lhs->num_objects != rhs->num_objects) {
    return false;
  }
  // frame_id
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->frame_id), &(rhs->frame_id)))
  {
    return false;
  }
  return true;
}

bool
dexbot_interfaces_tool__msg__PerceptionLatency__copy(
  const dexbot_interfaces_tool__msg__PerceptionLatency * input,
  dexbot_interfaces_tool__msg__PerceptionLatency * output)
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
  // image_capture_time_ns
  output->image_capture_time_ns = input->image_capture_time_ns;
  // perception_output_time_ns
  output->perception_output_time_ns = input->perception_output_time_ns;
  // latency_ms
  output->latency_ms = input->latency_ms;
  // num_objects
  output->num_objects = input->num_objects;
  // frame_id
  if (!rosidl_runtime_c__String__copy(
      &(input->frame_id), &(output->frame_id)))
  {
    return false;
  }
  return true;
}

dexbot_interfaces_tool__msg__PerceptionLatency *
dexbot_interfaces_tool__msg__PerceptionLatency__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_tool__msg__PerceptionLatency * msg = (dexbot_interfaces_tool__msg__PerceptionLatency *)allocator.allocate(sizeof(dexbot_interfaces_tool__msg__PerceptionLatency), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_tool__msg__PerceptionLatency));
  bool success = dexbot_interfaces_tool__msg__PerceptionLatency__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_tool__msg__PerceptionLatency__destroy(dexbot_interfaces_tool__msg__PerceptionLatency * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_tool__msg__PerceptionLatency__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_tool__msg__PerceptionLatency__Sequence__init(dexbot_interfaces_tool__msg__PerceptionLatency__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_tool__msg__PerceptionLatency * data = NULL;

  if (size) {
    data = (dexbot_interfaces_tool__msg__PerceptionLatency *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_tool__msg__PerceptionLatency), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_tool__msg__PerceptionLatency__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_tool__msg__PerceptionLatency__fini(&data[i - 1]);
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
dexbot_interfaces_tool__msg__PerceptionLatency__Sequence__fini(dexbot_interfaces_tool__msg__PerceptionLatency__Sequence * array)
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
      dexbot_interfaces_tool__msg__PerceptionLatency__fini(&array->data[i]);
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

dexbot_interfaces_tool__msg__PerceptionLatency__Sequence *
dexbot_interfaces_tool__msg__PerceptionLatency__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_tool__msg__PerceptionLatency__Sequence * array = (dexbot_interfaces_tool__msg__PerceptionLatency__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_tool__msg__PerceptionLatency__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_tool__msg__PerceptionLatency__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_tool__msg__PerceptionLatency__Sequence__destroy(dexbot_interfaces_tool__msg__PerceptionLatency__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_tool__msg__PerceptionLatency__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_tool__msg__PerceptionLatency__Sequence__are_equal(const dexbot_interfaces_tool__msg__PerceptionLatency__Sequence * lhs, const dexbot_interfaces_tool__msg__PerceptionLatency__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_tool__msg__PerceptionLatency__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_tool__msg__PerceptionLatency__Sequence__copy(
  const dexbot_interfaces_tool__msg__PerceptionLatency__Sequence * input,
  dexbot_interfaces_tool__msg__PerceptionLatency__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_tool__msg__PerceptionLatency);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_tool__msg__PerceptionLatency * data =
      (dexbot_interfaces_tool__msg__PerceptionLatency *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_tool__msg__PerceptionLatency__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_tool__msg__PerceptionLatency__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_tool__msg__PerceptionLatency__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
