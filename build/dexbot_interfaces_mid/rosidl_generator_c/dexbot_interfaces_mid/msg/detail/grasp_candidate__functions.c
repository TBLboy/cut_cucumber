// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from dexbot_interfaces_mid:msg/GraspCandidate.idl
// generated code does not contain a copyright notice
#include "dexbot_interfaces_mid/msg/detail/grasp_candidate__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/detail/header__functions.h"
// Member `grasp_pose`
#include "geometry_msgs/msg/detail/pose__functions.h"
// Member `approach_vector`
// Member `retreat_vector`
#include "geometry_msgs/msg/detail/vector3__functions.h"
// Member `contact_points`
#include "geometry_msgs/msg/detail/point__functions.h"
// Member `template_id`
#include "rosidl_runtime_c/string_functions.h"

bool
dexbot_interfaces_mid__msg__GraspCandidate__init(dexbot_interfaces_mid__msg__GraspCandidate * msg)
{
  if (!msg) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__init(&msg->header)) {
    dexbot_interfaces_mid__msg__GraspCandidate__fini(msg);
    return false;
  }
  // grasp_pose
  if (!geometry_msgs__msg__Pose__init(&msg->grasp_pose)) {
    dexbot_interfaces_mid__msg__GraspCandidate__fini(msg);
    return false;
  }
  // approach_vector
  if (!geometry_msgs__msg__Vector3__init(&msg->approach_vector)) {
    dexbot_interfaces_mid__msg__GraspCandidate__fini(msg);
    return false;
  }
  // retreat_vector
  if (!geometry_msgs__msg__Vector3__init(&msg->retreat_vector)) {
    dexbot_interfaces_mid__msg__GraspCandidate__fini(msg);
    return false;
  }
  // force_threshold
  // gripper_width
  // stiffness
  // damping
  // contact_points
  if (!geometry_msgs__msg__Point__Sequence__init(&msg->contact_points, 0)) {
    dexbot_interfaces_mid__msg__GraspCandidate__fini(msg);
    return false;
  }
  // template_id
  if (!rosidl_runtime_c__String__init(&msg->template_id)) {
    dexbot_interfaces_mid__msg__GraspCandidate__fini(msg);
    return false;
  }
  // quality_score
  return true;
}

void
dexbot_interfaces_mid__msg__GraspCandidate__fini(dexbot_interfaces_mid__msg__GraspCandidate * msg)
{
  if (!msg) {
    return;
  }
  // header
  std_msgs__msg__Header__fini(&msg->header);
  // grasp_pose
  geometry_msgs__msg__Pose__fini(&msg->grasp_pose);
  // approach_vector
  geometry_msgs__msg__Vector3__fini(&msg->approach_vector);
  // retreat_vector
  geometry_msgs__msg__Vector3__fini(&msg->retreat_vector);
  // force_threshold
  // gripper_width
  // stiffness
  // damping
  // contact_points
  geometry_msgs__msg__Point__Sequence__fini(&msg->contact_points);
  // template_id
  rosidl_runtime_c__String__fini(&msg->template_id);
  // quality_score
}

bool
dexbot_interfaces_mid__msg__GraspCandidate__are_equal(const dexbot_interfaces_mid__msg__GraspCandidate * lhs, const dexbot_interfaces_mid__msg__GraspCandidate * rhs)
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
  // grasp_pose
  if (!geometry_msgs__msg__Pose__are_equal(
      &(lhs->grasp_pose), &(rhs->grasp_pose)))
  {
    return false;
  }
  // approach_vector
  if (!geometry_msgs__msg__Vector3__are_equal(
      &(lhs->approach_vector), &(rhs->approach_vector)))
  {
    return false;
  }
  // retreat_vector
  if (!geometry_msgs__msg__Vector3__are_equal(
      &(lhs->retreat_vector), &(rhs->retreat_vector)))
  {
    return false;
  }
  // force_threshold
  if (lhs->force_threshold != rhs->force_threshold) {
    return false;
  }
  // gripper_width
  if (lhs->gripper_width != rhs->gripper_width) {
    return false;
  }
  // stiffness
  if (lhs->stiffness != rhs->stiffness) {
    return false;
  }
  // damping
  if (lhs->damping != rhs->damping) {
    return false;
  }
  // contact_points
  if (!geometry_msgs__msg__Point__Sequence__are_equal(
      &(lhs->contact_points), &(rhs->contact_points)))
  {
    return false;
  }
  // template_id
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->template_id), &(rhs->template_id)))
  {
    return false;
  }
  // quality_score
  if (lhs->quality_score != rhs->quality_score) {
    return false;
  }
  return true;
}

bool
dexbot_interfaces_mid__msg__GraspCandidate__copy(
  const dexbot_interfaces_mid__msg__GraspCandidate * input,
  dexbot_interfaces_mid__msg__GraspCandidate * output)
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
  // grasp_pose
  if (!geometry_msgs__msg__Pose__copy(
      &(input->grasp_pose), &(output->grasp_pose)))
  {
    return false;
  }
  // approach_vector
  if (!geometry_msgs__msg__Vector3__copy(
      &(input->approach_vector), &(output->approach_vector)))
  {
    return false;
  }
  // retreat_vector
  if (!geometry_msgs__msg__Vector3__copy(
      &(input->retreat_vector), &(output->retreat_vector)))
  {
    return false;
  }
  // force_threshold
  output->force_threshold = input->force_threshold;
  // gripper_width
  output->gripper_width = input->gripper_width;
  // stiffness
  output->stiffness = input->stiffness;
  // damping
  output->damping = input->damping;
  // contact_points
  if (!geometry_msgs__msg__Point__Sequence__copy(
      &(input->contact_points), &(output->contact_points)))
  {
    return false;
  }
  // template_id
  if (!rosidl_runtime_c__String__copy(
      &(input->template_id), &(output->template_id)))
  {
    return false;
  }
  // quality_score
  output->quality_score = input->quality_score;
  return true;
}

dexbot_interfaces_mid__msg__GraspCandidate *
dexbot_interfaces_mid__msg__GraspCandidate__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__msg__GraspCandidate * msg = (dexbot_interfaces_mid__msg__GraspCandidate *)allocator.allocate(sizeof(dexbot_interfaces_mid__msg__GraspCandidate), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_mid__msg__GraspCandidate));
  bool success = dexbot_interfaces_mid__msg__GraspCandidate__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_mid__msg__GraspCandidate__destroy(dexbot_interfaces_mid__msg__GraspCandidate * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_mid__msg__GraspCandidate__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_mid__msg__GraspCandidate__Sequence__init(dexbot_interfaces_mid__msg__GraspCandidate__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__msg__GraspCandidate * data = NULL;

  if (size) {
    data = (dexbot_interfaces_mid__msg__GraspCandidate *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_mid__msg__GraspCandidate), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_mid__msg__GraspCandidate__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_mid__msg__GraspCandidate__fini(&data[i - 1]);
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
dexbot_interfaces_mid__msg__GraspCandidate__Sequence__fini(dexbot_interfaces_mid__msg__GraspCandidate__Sequence * array)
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
      dexbot_interfaces_mid__msg__GraspCandidate__fini(&array->data[i]);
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

dexbot_interfaces_mid__msg__GraspCandidate__Sequence *
dexbot_interfaces_mid__msg__GraspCandidate__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__msg__GraspCandidate__Sequence * array = (dexbot_interfaces_mid__msg__GraspCandidate__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_mid__msg__GraspCandidate__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_mid__msg__GraspCandidate__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_mid__msg__GraspCandidate__Sequence__destroy(dexbot_interfaces_mid__msg__GraspCandidate__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_mid__msg__GraspCandidate__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_mid__msg__GraspCandidate__Sequence__are_equal(const dexbot_interfaces_mid__msg__GraspCandidate__Sequence * lhs, const dexbot_interfaces_mid__msg__GraspCandidate__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_mid__msg__GraspCandidate__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_mid__msg__GraspCandidate__Sequence__copy(
  const dexbot_interfaces_mid__msg__GraspCandidate__Sequence * input,
  dexbot_interfaces_mid__msg__GraspCandidate__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_mid__msg__GraspCandidate);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_mid__msg__GraspCandidate * data =
      (dexbot_interfaces_mid__msg__GraspCandidate *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_mid__msg__GraspCandidate__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_mid__msg__GraspCandidate__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_mid__msg__GraspCandidate__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
