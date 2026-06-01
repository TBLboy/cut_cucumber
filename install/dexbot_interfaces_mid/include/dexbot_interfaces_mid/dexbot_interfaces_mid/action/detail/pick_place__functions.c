// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from dexbot_interfaces_mid:action/PickPlace.idl
// generated code does not contain a copyright notice
#include "dexbot_interfaces_mid/action/detail/pick_place__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/detail/header__functions.h"
// Member `grasp_candidate`
#include "dexbot_interfaces_mid/msg/detail/grasp_candidate__functions.h"
// Member `place_pose`
#include "geometry_msgs/msg/detail/pose__functions.h"
// Member `experiment_id`
#include "rosidl_runtime_c/string_functions.h"

bool
dexbot_interfaces_mid__action__PickPlace_Goal__init(dexbot_interfaces_mid__action__PickPlace_Goal * msg)
{
  if (!msg) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__init(&msg->header)) {
    dexbot_interfaces_mid__action__PickPlace_Goal__fini(msg);
    return false;
  }
  // grasp_candidate
  if (!dexbot_interfaces_mid__msg__GraspCandidate__init(&msg->grasp_candidate)) {
    dexbot_interfaces_mid__action__PickPlace_Goal__fini(msg);
    return false;
  }
  // place_pose
  if (!geometry_msgs__msg__Pose__init(&msg->place_pose)) {
    dexbot_interfaces_mid__action__PickPlace_Goal__fini(msg);
    return false;
  }
  // experiment_id
  if (!rosidl_runtime_c__String__init(&msg->experiment_id)) {
    dexbot_interfaces_mid__action__PickPlace_Goal__fini(msg);
    return false;
  }
  // speed_scaling
  return true;
}

void
dexbot_interfaces_mid__action__PickPlace_Goal__fini(dexbot_interfaces_mid__action__PickPlace_Goal * msg)
{
  if (!msg) {
    return;
  }
  // header
  std_msgs__msg__Header__fini(&msg->header);
  // grasp_candidate
  dexbot_interfaces_mid__msg__GraspCandidate__fini(&msg->grasp_candidate);
  // place_pose
  geometry_msgs__msg__Pose__fini(&msg->place_pose);
  // experiment_id
  rosidl_runtime_c__String__fini(&msg->experiment_id);
  // speed_scaling
}

bool
dexbot_interfaces_mid__action__PickPlace_Goal__are_equal(const dexbot_interfaces_mid__action__PickPlace_Goal * lhs, const dexbot_interfaces_mid__action__PickPlace_Goal * rhs)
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
  // grasp_candidate
  if (!dexbot_interfaces_mid__msg__GraspCandidate__are_equal(
      &(lhs->grasp_candidate), &(rhs->grasp_candidate)))
  {
    return false;
  }
  // place_pose
  if (!geometry_msgs__msg__Pose__are_equal(
      &(lhs->place_pose), &(rhs->place_pose)))
  {
    return false;
  }
  // experiment_id
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->experiment_id), &(rhs->experiment_id)))
  {
    return false;
  }
  // speed_scaling
  if (lhs->speed_scaling != rhs->speed_scaling) {
    return false;
  }
  return true;
}

bool
dexbot_interfaces_mid__action__PickPlace_Goal__copy(
  const dexbot_interfaces_mid__action__PickPlace_Goal * input,
  dexbot_interfaces_mid__action__PickPlace_Goal * output)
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
  // grasp_candidate
  if (!dexbot_interfaces_mid__msg__GraspCandidate__copy(
      &(input->grasp_candidate), &(output->grasp_candidate)))
  {
    return false;
  }
  // place_pose
  if (!geometry_msgs__msg__Pose__copy(
      &(input->place_pose), &(output->place_pose)))
  {
    return false;
  }
  // experiment_id
  if (!rosidl_runtime_c__String__copy(
      &(input->experiment_id), &(output->experiment_id)))
  {
    return false;
  }
  // speed_scaling
  output->speed_scaling = input->speed_scaling;
  return true;
}

dexbot_interfaces_mid__action__PickPlace_Goal *
dexbot_interfaces_mid__action__PickPlace_Goal__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__action__PickPlace_Goal * msg = (dexbot_interfaces_mid__action__PickPlace_Goal *)allocator.allocate(sizeof(dexbot_interfaces_mid__action__PickPlace_Goal), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_mid__action__PickPlace_Goal));
  bool success = dexbot_interfaces_mid__action__PickPlace_Goal__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_mid__action__PickPlace_Goal__destroy(dexbot_interfaces_mid__action__PickPlace_Goal * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_mid__action__PickPlace_Goal__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_mid__action__PickPlace_Goal__Sequence__init(dexbot_interfaces_mid__action__PickPlace_Goal__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__action__PickPlace_Goal * data = NULL;

  if (size) {
    data = (dexbot_interfaces_mid__action__PickPlace_Goal *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_mid__action__PickPlace_Goal), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_mid__action__PickPlace_Goal__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_mid__action__PickPlace_Goal__fini(&data[i - 1]);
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
dexbot_interfaces_mid__action__PickPlace_Goal__Sequence__fini(dexbot_interfaces_mid__action__PickPlace_Goal__Sequence * array)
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
      dexbot_interfaces_mid__action__PickPlace_Goal__fini(&array->data[i]);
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

dexbot_interfaces_mid__action__PickPlace_Goal__Sequence *
dexbot_interfaces_mid__action__PickPlace_Goal__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__action__PickPlace_Goal__Sequence * array = (dexbot_interfaces_mid__action__PickPlace_Goal__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_mid__action__PickPlace_Goal__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_mid__action__PickPlace_Goal__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_mid__action__PickPlace_Goal__Sequence__destroy(dexbot_interfaces_mid__action__PickPlace_Goal__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_mid__action__PickPlace_Goal__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_mid__action__PickPlace_Goal__Sequence__are_equal(const dexbot_interfaces_mid__action__PickPlace_Goal__Sequence * lhs, const dexbot_interfaces_mid__action__PickPlace_Goal__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_mid__action__PickPlace_Goal__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_mid__action__PickPlace_Goal__Sequence__copy(
  const dexbot_interfaces_mid__action__PickPlace_Goal__Sequence * input,
  dexbot_interfaces_mid__action__PickPlace_Goal__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_mid__action__PickPlace_Goal);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_mid__action__PickPlace_Goal * data =
      (dexbot_interfaces_mid__action__PickPlace_Goal *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_mid__action__PickPlace_Goal__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_mid__action__PickPlace_Goal__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_mid__action__PickPlace_Goal__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}


// Include directives for member types
// Member `metrics`
#include "dexbot_interfaces_mid/msg/detail/episode_metrics__functions.h"
// Member `message`
// already included above
// #include "rosidl_runtime_c/string_functions.h"

bool
dexbot_interfaces_mid__action__PickPlace_Result__init(dexbot_interfaces_mid__action__PickPlace_Result * msg)
{
  if (!msg) {
    return false;
  }
  // success
  // metrics
  if (!dexbot_interfaces_mid__msg__EpisodeMetrics__init(&msg->metrics)) {
    dexbot_interfaces_mid__action__PickPlace_Result__fini(msg);
    return false;
  }
  // message
  if (!rosidl_runtime_c__String__init(&msg->message)) {
    dexbot_interfaces_mid__action__PickPlace_Result__fini(msg);
    return false;
  }
  return true;
}

void
dexbot_interfaces_mid__action__PickPlace_Result__fini(dexbot_interfaces_mid__action__PickPlace_Result * msg)
{
  if (!msg) {
    return;
  }
  // success
  // metrics
  dexbot_interfaces_mid__msg__EpisodeMetrics__fini(&msg->metrics);
  // message
  rosidl_runtime_c__String__fini(&msg->message);
}

bool
dexbot_interfaces_mid__action__PickPlace_Result__are_equal(const dexbot_interfaces_mid__action__PickPlace_Result * lhs, const dexbot_interfaces_mid__action__PickPlace_Result * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // success
  if (lhs->success != rhs->success) {
    return false;
  }
  // metrics
  if (!dexbot_interfaces_mid__msg__EpisodeMetrics__are_equal(
      &(lhs->metrics), &(rhs->metrics)))
  {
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
dexbot_interfaces_mid__action__PickPlace_Result__copy(
  const dexbot_interfaces_mid__action__PickPlace_Result * input,
  dexbot_interfaces_mid__action__PickPlace_Result * output)
{
  if (!input || !output) {
    return false;
  }
  // success
  output->success = input->success;
  // metrics
  if (!dexbot_interfaces_mid__msg__EpisodeMetrics__copy(
      &(input->metrics), &(output->metrics)))
  {
    return false;
  }
  // message
  if (!rosidl_runtime_c__String__copy(
      &(input->message), &(output->message)))
  {
    return false;
  }
  return true;
}

dexbot_interfaces_mid__action__PickPlace_Result *
dexbot_interfaces_mid__action__PickPlace_Result__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__action__PickPlace_Result * msg = (dexbot_interfaces_mid__action__PickPlace_Result *)allocator.allocate(sizeof(dexbot_interfaces_mid__action__PickPlace_Result), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_mid__action__PickPlace_Result));
  bool success = dexbot_interfaces_mid__action__PickPlace_Result__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_mid__action__PickPlace_Result__destroy(dexbot_interfaces_mid__action__PickPlace_Result * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_mid__action__PickPlace_Result__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_mid__action__PickPlace_Result__Sequence__init(dexbot_interfaces_mid__action__PickPlace_Result__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__action__PickPlace_Result * data = NULL;

  if (size) {
    data = (dexbot_interfaces_mid__action__PickPlace_Result *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_mid__action__PickPlace_Result), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_mid__action__PickPlace_Result__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_mid__action__PickPlace_Result__fini(&data[i - 1]);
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
dexbot_interfaces_mid__action__PickPlace_Result__Sequence__fini(dexbot_interfaces_mid__action__PickPlace_Result__Sequence * array)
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
      dexbot_interfaces_mid__action__PickPlace_Result__fini(&array->data[i]);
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

dexbot_interfaces_mid__action__PickPlace_Result__Sequence *
dexbot_interfaces_mid__action__PickPlace_Result__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__action__PickPlace_Result__Sequence * array = (dexbot_interfaces_mid__action__PickPlace_Result__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_mid__action__PickPlace_Result__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_mid__action__PickPlace_Result__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_mid__action__PickPlace_Result__Sequence__destroy(dexbot_interfaces_mid__action__PickPlace_Result__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_mid__action__PickPlace_Result__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_mid__action__PickPlace_Result__Sequence__are_equal(const dexbot_interfaces_mid__action__PickPlace_Result__Sequence * lhs, const dexbot_interfaces_mid__action__PickPlace_Result__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_mid__action__PickPlace_Result__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_mid__action__PickPlace_Result__Sequence__copy(
  const dexbot_interfaces_mid__action__PickPlace_Result__Sequence * input,
  dexbot_interfaces_mid__action__PickPlace_Result__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_mid__action__PickPlace_Result);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_mid__action__PickPlace_Result * data =
      (dexbot_interfaces_mid__action__PickPlace_Result *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_mid__action__PickPlace_Result__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_mid__action__PickPlace_Result__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_mid__action__PickPlace_Result__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}


// Include directives for member types
// Member `current_phase`
// already included above
// #include "rosidl_runtime_c/string_functions.h"

bool
dexbot_interfaces_mid__action__PickPlace_Feedback__init(dexbot_interfaces_mid__action__PickPlace_Feedback * msg)
{
  if (!msg) {
    return false;
  }
  // current_phase
  if (!rosidl_runtime_c__String__init(&msg->current_phase)) {
    dexbot_interfaces_mid__action__PickPlace_Feedback__fini(msg);
    return false;
  }
  // progress
  // current_force
  return true;
}

void
dexbot_interfaces_mid__action__PickPlace_Feedback__fini(dexbot_interfaces_mid__action__PickPlace_Feedback * msg)
{
  if (!msg) {
    return;
  }
  // current_phase
  rosidl_runtime_c__String__fini(&msg->current_phase);
  // progress
  // current_force
}

bool
dexbot_interfaces_mid__action__PickPlace_Feedback__are_equal(const dexbot_interfaces_mid__action__PickPlace_Feedback * lhs, const dexbot_interfaces_mid__action__PickPlace_Feedback * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // current_phase
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->current_phase), &(rhs->current_phase)))
  {
    return false;
  }
  // progress
  if (lhs->progress != rhs->progress) {
    return false;
  }
  // current_force
  if (lhs->current_force != rhs->current_force) {
    return false;
  }
  return true;
}

bool
dexbot_interfaces_mid__action__PickPlace_Feedback__copy(
  const dexbot_interfaces_mid__action__PickPlace_Feedback * input,
  dexbot_interfaces_mid__action__PickPlace_Feedback * output)
{
  if (!input || !output) {
    return false;
  }
  // current_phase
  if (!rosidl_runtime_c__String__copy(
      &(input->current_phase), &(output->current_phase)))
  {
    return false;
  }
  // progress
  output->progress = input->progress;
  // current_force
  output->current_force = input->current_force;
  return true;
}

dexbot_interfaces_mid__action__PickPlace_Feedback *
dexbot_interfaces_mid__action__PickPlace_Feedback__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__action__PickPlace_Feedback * msg = (dexbot_interfaces_mid__action__PickPlace_Feedback *)allocator.allocate(sizeof(dexbot_interfaces_mid__action__PickPlace_Feedback), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_mid__action__PickPlace_Feedback));
  bool success = dexbot_interfaces_mid__action__PickPlace_Feedback__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_mid__action__PickPlace_Feedback__destroy(dexbot_interfaces_mid__action__PickPlace_Feedback * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_mid__action__PickPlace_Feedback__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence__init(dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__action__PickPlace_Feedback * data = NULL;

  if (size) {
    data = (dexbot_interfaces_mid__action__PickPlace_Feedback *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_mid__action__PickPlace_Feedback), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_mid__action__PickPlace_Feedback__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_mid__action__PickPlace_Feedback__fini(&data[i - 1]);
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
dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence__fini(dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence * array)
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
      dexbot_interfaces_mid__action__PickPlace_Feedback__fini(&array->data[i]);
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

dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence *
dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence * array = (dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence__destroy(dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence__are_equal(const dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence * lhs, const dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_mid__action__PickPlace_Feedback__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence__copy(
  const dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence * input,
  dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_mid__action__PickPlace_Feedback);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_mid__action__PickPlace_Feedback * data =
      (dexbot_interfaces_mid__action__PickPlace_Feedback *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_mid__action__PickPlace_Feedback__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_mid__action__PickPlace_Feedback__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_mid__action__PickPlace_Feedback__copy(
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
// #include "dexbot_interfaces_mid/action/detail/pick_place__functions.h"

bool
dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__init(dexbot_interfaces_mid__action__PickPlace_SendGoal_Request * msg)
{
  if (!msg) {
    return false;
  }
  // goal_id
  if (!unique_identifier_msgs__msg__UUID__init(&msg->goal_id)) {
    dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__fini(msg);
    return false;
  }
  // goal
  if (!dexbot_interfaces_mid__action__PickPlace_Goal__init(&msg->goal)) {
    dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__fini(msg);
    return false;
  }
  return true;
}

void
dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__fini(dexbot_interfaces_mid__action__PickPlace_SendGoal_Request * msg)
{
  if (!msg) {
    return;
  }
  // goal_id
  unique_identifier_msgs__msg__UUID__fini(&msg->goal_id);
  // goal
  dexbot_interfaces_mid__action__PickPlace_Goal__fini(&msg->goal);
}

bool
dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__are_equal(const dexbot_interfaces_mid__action__PickPlace_SendGoal_Request * lhs, const dexbot_interfaces_mid__action__PickPlace_SendGoal_Request * rhs)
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
  if (!dexbot_interfaces_mid__action__PickPlace_Goal__are_equal(
      &(lhs->goal), &(rhs->goal)))
  {
    return false;
  }
  return true;
}

bool
dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__copy(
  const dexbot_interfaces_mid__action__PickPlace_SendGoal_Request * input,
  dexbot_interfaces_mid__action__PickPlace_SendGoal_Request * output)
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
  if (!dexbot_interfaces_mid__action__PickPlace_Goal__copy(
      &(input->goal), &(output->goal)))
  {
    return false;
  }
  return true;
}

dexbot_interfaces_mid__action__PickPlace_SendGoal_Request *
dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__action__PickPlace_SendGoal_Request * msg = (dexbot_interfaces_mid__action__PickPlace_SendGoal_Request *)allocator.allocate(sizeof(dexbot_interfaces_mid__action__PickPlace_SendGoal_Request), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_mid__action__PickPlace_SendGoal_Request));
  bool success = dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__destroy(dexbot_interfaces_mid__action__PickPlace_SendGoal_Request * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence__init(dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__action__PickPlace_SendGoal_Request * data = NULL;

  if (size) {
    data = (dexbot_interfaces_mid__action__PickPlace_SendGoal_Request *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_mid__action__PickPlace_SendGoal_Request), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__fini(&data[i - 1]);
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
dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence__fini(dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence * array)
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
      dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__fini(&array->data[i]);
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

dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence *
dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence * array = (dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence__destroy(dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence__are_equal(const dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence * lhs, const dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence__copy(
  const dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence * input,
  dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_mid__action__PickPlace_SendGoal_Request);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_mid__action__PickPlace_SendGoal_Request * data =
      (dexbot_interfaces_mid__action__PickPlace_SendGoal_Request *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__copy(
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
dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__init(dexbot_interfaces_mid__action__PickPlace_SendGoal_Response * msg)
{
  if (!msg) {
    return false;
  }
  // accepted
  // stamp
  if (!builtin_interfaces__msg__Time__init(&msg->stamp)) {
    dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__fini(msg);
    return false;
  }
  return true;
}

void
dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__fini(dexbot_interfaces_mid__action__PickPlace_SendGoal_Response * msg)
{
  if (!msg) {
    return;
  }
  // accepted
  // stamp
  builtin_interfaces__msg__Time__fini(&msg->stamp);
}

bool
dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__are_equal(const dexbot_interfaces_mid__action__PickPlace_SendGoal_Response * lhs, const dexbot_interfaces_mid__action__PickPlace_SendGoal_Response * rhs)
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
dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__copy(
  const dexbot_interfaces_mid__action__PickPlace_SendGoal_Response * input,
  dexbot_interfaces_mid__action__PickPlace_SendGoal_Response * output)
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

dexbot_interfaces_mid__action__PickPlace_SendGoal_Response *
dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__action__PickPlace_SendGoal_Response * msg = (dexbot_interfaces_mid__action__PickPlace_SendGoal_Response *)allocator.allocate(sizeof(dexbot_interfaces_mid__action__PickPlace_SendGoal_Response), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_mid__action__PickPlace_SendGoal_Response));
  bool success = dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__destroy(dexbot_interfaces_mid__action__PickPlace_SendGoal_Response * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence__init(dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__action__PickPlace_SendGoal_Response * data = NULL;

  if (size) {
    data = (dexbot_interfaces_mid__action__PickPlace_SendGoal_Response *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_mid__action__PickPlace_SendGoal_Response), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__fini(&data[i - 1]);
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
dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence__fini(dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence * array)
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
      dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__fini(&array->data[i]);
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

dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence *
dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence * array = (dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence__destroy(dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence__are_equal(const dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence * lhs, const dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence__copy(
  const dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence * input,
  dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_mid__action__PickPlace_SendGoal_Response);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_mid__action__PickPlace_SendGoal_Response * data =
      (dexbot_interfaces_mid__action__PickPlace_SendGoal_Response *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__copy(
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
dexbot_interfaces_mid__action__PickPlace_GetResult_Request__init(dexbot_interfaces_mid__action__PickPlace_GetResult_Request * msg)
{
  if (!msg) {
    return false;
  }
  // goal_id
  if (!unique_identifier_msgs__msg__UUID__init(&msg->goal_id)) {
    dexbot_interfaces_mid__action__PickPlace_GetResult_Request__fini(msg);
    return false;
  }
  return true;
}

void
dexbot_interfaces_mid__action__PickPlace_GetResult_Request__fini(dexbot_interfaces_mid__action__PickPlace_GetResult_Request * msg)
{
  if (!msg) {
    return;
  }
  // goal_id
  unique_identifier_msgs__msg__UUID__fini(&msg->goal_id);
}

bool
dexbot_interfaces_mid__action__PickPlace_GetResult_Request__are_equal(const dexbot_interfaces_mid__action__PickPlace_GetResult_Request * lhs, const dexbot_interfaces_mid__action__PickPlace_GetResult_Request * rhs)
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
dexbot_interfaces_mid__action__PickPlace_GetResult_Request__copy(
  const dexbot_interfaces_mid__action__PickPlace_GetResult_Request * input,
  dexbot_interfaces_mid__action__PickPlace_GetResult_Request * output)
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

dexbot_interfaces_mid__action__PickPlace_GetResult_Request *
dexbot_interfaces_mid__action__PickPlace_GetResult_Request__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__action__PickPlace_GetResult_Request * msg = (dexbot_interfaces_mid__action__PickPlace_GetResult_Request *)allocator.allocate(sizeof(dexbot_interfaces_mid__action__PickPlace_GetResult_Request), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_mid__action__PickPlace_GetResult_Request));
  bool success = dexbot_interfaces_mid__action__PickPlace_GetResult_Request__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_mid__action__PickPlace_GetResult_Request__destroy(dexbot_interfaces_mid__action__PickPlace_GetResult_Request * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_mid__action__PickPlace_GetResult_Request__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence__init(dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__action__PickPlace_GetResult_Request * data = NULL;

  if (size) {
    data = (dexbot_interfaces_mid__action__PickPlace_GetResult_Request *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_mid__action__PickPlace_GetResult_Request), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_mid__action__PickPlace_GetResult_Request__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_mid__action__PickPlace_GetResult_Request__fini(&data[i - 1]);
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
dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence__fini(dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence * array)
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
      dexbot_interfaces_mid__action__PickPlace_GetResult_Request__fini(&array->data[i]);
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

dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence *
dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence * array = (dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence__destroy(dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence__are_equal(const dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence * lhs, const dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_mid__action__PickPlace_GetResult_Request__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence__copy(
  const dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence * input,
  dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_mid__action__PickPlace_GetResult_Request);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_mid__action__PickPlace_GetResult_Request * data =
      (dexbot_interfaces_mid__action__PickPlace_GetResult_Request *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_mid__action__PickPlace_GetResult_Request__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_mid__action__PickPlace_GetResult_Request__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_mid__action__PickPlace_GetResult_Request__copy(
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
// #include "dexbot_interfaces_mid/action/detail/pick_place__functions.h"

bool
dexbot_interfaces_mid__action__PickPlace_GetResult_Response__init(dexbot_interfaces_mid__action__PickPlace_GetResult_Response * msg)
{
  if (!msg) {
    return false;
  }
  // status
  // result
  if (!dexbot_interfaces_mid__action__PickPlace_Result__init(&msg->result)) {
    dexbot_interfaces_mid__action__PickPlace_GetResult_Response__fini(msg);
    return false;
  }
  return true;
}

void
dexbot_interfaces_mid__action__PickPlace_GetResult_Response__fini(dexbot_interfaces_mid__action__PickPlace_GetResult_Response * msg)
{
  if (!msg) {
    return;
  }
  // status
  // result
  dexbot_interfaces_mid__action__PickPlace_Result__fini(&msg->result);
}

bool
dexbot_interfaces_mid__action__PickPlace_GetResult_Response__are_equal(const dexbot_interfaces_mid__action__PickPlace_GetResult_Response * lhs, const dexbot_interfaces_mid__action__PickPlace_GetResult_Response * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // status
  if (lhs->status != rhs->status) {
    return false;
  }
  // result
  if (!dexbot_interfaces_mid__action__PickPlace_Result__are_equal(
      &(lhs->result), &(rhs->result)))
  {
    return false;
  }
  return true;
}

bool
dexbot_interfaces_mid__action__PickPlace_GetResult_Response__copy(
  const dexbot_interfaces_mid__action__PickPlace_GetResult_Response * input,
  dexbot_interfaces_mid__action__PickPlace_GetResult_Response * output)
{
  if (!input || !output) {
    return false;
  }
  // status
  output->status = input->status;
  // result
  if (!dexbot_interfaces_mid__action__PickPlace_Result__copy(
      &(input->result), &(output->result)))
  {
    return false;
  }
  return true;
}

dexbot_interfaces_mid__action__PickPlace_GetResult_Response *
dexbot_interfaces_mid__action__PickPlace_GetResult_Response__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__action__PickPlace_GetResult_Response * msg = (dexbot_interfaces_mid__action__PickPlace_GetResult_Response *)allocator.allocate(sizeof(dexbot_interfaces_mid__action__PickPlace_GetResult_Response), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_mid__action__PickPlace_GetResult_Response));
  bool success = dexbot_interfaces_mid__action__PickPlace_GetResult_Response__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_mid__action__PickPlace_GetResult_Response__destroy(dexbot_interfaces_mid__action__PickPlace_GetResult_Response * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_mid__action__PickPlace_GetResult_Response__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence__init(dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__action__PickPlace_GetResult_Response * data = NULL;

  if (size) {
    data = (dexbot_interfaces_mid__action__PickPlace_GetResult_Response *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_mid__action__PickPlace_GetResult_Response), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_mid__action__PickPlace_GetResult_Response__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_mid__action__PickPlace_GetResult_Response__fini(&data[i - 1]);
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
dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence__fini(dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence * array)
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
      dexbot_interfaces_mid__action__PickPlace_GetResult_Response__fini(&array->data[i]);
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

dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence *
dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence * array = (dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence__destroy(dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence__are_equal(const dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence * lhs, const dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_mid__action__PickPlace_GetResult_Response__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence__copy(
  const dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence * input,
  dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_mid__action__PickPlace_GetResult_Response);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_mid__action__PickPlace_GetResult_Response * data =
      (dexbot_interfaces_mid__action__PickPlace_GetResult_Response *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_mid__action__PickPlace_GetResult_Response__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_mid__action__PickPlace_GetResult_Response__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_mid__action__PickPlace_GetResult_Response__copy(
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
// #include "dexbot_interfaces_mid/action/detail/pick_place__functions.h"

bool
dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__init(dexbot_interfaces_mid__action__PickPlace_FeedbackMessage * msg)
{
  if (!msg) {
    return false;
  }
  // goal_id
  if (!unique_identifier_msgs__msg__UUID__init(&msg->goal_id)) {
    dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__fini(msg);
    return false;
  }
  // feedback
  if (!dexbot_interfaces_mid__action__PickPlace_Feedback__init(&msg->feedback)) {
    dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__fini(msg);
    return false;
  }
  return true;
}

void
dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__fini(dexbot_interfaces_mid__action__PickPlace_FeedbackMessage * msg)
{
  if (!msg) {
    return;
  }
  // goal_id
  unique_identifier_msgs__msg__UUID__fini(&msg->goal_id);
  // feedback
  dexbot_interfaces_mid__action__PickPlace_Feedback__fini(&msg->feedback);
}

bool
dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__are_equal(const dexbot_interfaces_mid__action__PickPlace_FeedbackMessage * lhs, const dexbot_interfaces_mid__action__PickPlace_FeedbackMessage * rhs)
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
  if (!dexbot_interfaces_mid__action__PickPlace_Feedback__are_equal(
      &(lhs->feedback), &(rhs->feedback)))
  {
    return false;
  }
  return true;
}

bool
dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__copy(
  const dexbot_interfaces_mid__action__PickPlace_FeedbackMessage * input,
  dexbot_interfaces_mid__action__PickPlace_FeedbackMessage * output)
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
  if (!dexbot_interfaces_mid__action__PickPlace_Feedback__copy(
      &(input->feedback), &(output->feedback)))
  {
    return false;
  }
  return true;
}

dexbot_interfaces_mid__action__PickPlace_FeedbackMessage *
dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__action__PickPlace_FeedbackMessage * msg = (dexbot_interfaces_mid__action__PickPlace_FeedbackMessage *)allocator.allocate(sizeof(dexbot_interfaces_mid__action__PickPlace_FeedbackMessage), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_mid__action__PickPlace_FeedbackMessage));
  bool success = dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__destroy(dexbot_interfaces_mid__action__PickPlace_FeedbackMessage * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence__init(dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__action__PickPlace_FeedbackMessage * data = NULL;

  if (size) {
    data = (dexbot_interfaces_mid__action__PickPlace_FeedbackMessage *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_mid__action__PickPlace_FeedbackMessage), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__fini(&data[i - 1]);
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
dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence__fini(dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence * array)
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
      dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__fini(&array->data[i]);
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

dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence *
dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence * array = (dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence__destroy(dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence__are_equal(const dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence * lhs, const dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence__copy(
  const dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence * input,
  dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_mid__action__PickPlace_FeedbackMessage);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_mid__action__PickPlace_FeedbackMessage * data =
      (dexbot_interfaces_mid__action__PickPlace_FeedbackMessage *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
