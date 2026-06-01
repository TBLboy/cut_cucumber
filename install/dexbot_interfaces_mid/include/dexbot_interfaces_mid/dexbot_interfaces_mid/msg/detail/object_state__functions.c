// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from dexbot_interfaces_mid:msg/ObjectState.idl
// generated code does not contain a copyright notice
#include "dexbot_interfaces_mid/msg/detail/object_state__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


// Include directives for member types
// Member `header`
#include "std_msgs/msg/detail/header__functions.h"
// Member `class_id`
// Member `algorithm_version`
#include "rosidl_runtime_c/string_functions.h"
// Member `pose`
#include "geometry_msgs/msg/detail/pose__functions.h"
// Member `principal_axis`
#include "geometry_msgs/msg/detail/vector3__functions.h"
// Member `mask_image`
#include "sensor_msgs/msg/detail/image__functions.h"
// Member `point_cloud_fragment`
#include "sensor_msgs/msg/detail/point_cloud2__functions.h"
// Member `geometric_features`
#include "rosidl_runtime_c/primitives_sequence_functions.h"
// Member `contact_points`
#include "geometry_msgs/msg/detail/point__functions.h"

bool
dexbot_interfaces_mid__msg__ObjectState__init(dexbot_interfaces_mid__msg__ObjectState * msg)
{
  if (!msg) {
    return false;
  }
  // header
  if (!std_msgs__msg__Header__init(&msg->header)) {
    dexbot_interfaces_mid__msg__ObjectState__fini(msg);
    return false;
  }
  // id
  // class_id
  if (!rosidl_runtime_c__String__init(&msg->class_id)) {
    dexbot_interfaces_mid__msg__ObjectState__fini(msg);
    return false;
  }
  // confidence
  // pose
  if (!geometry_msgs__msg__Pose__init(&msg->pose)) {
    dexbot_interfaces_mid__msg__ObjectState__fini(msg);
    return false;
  }
  // principal_axis
  if (!geometry_msgs__msg__Vector3__init(&msg->principal_axis)) {
    dexbot_interfaces_mid__msg__ObjectState__fini(msg);
    return false;
  }
  // mask_image
  if (!sensor_msgs__msg__Image__init(&msg->mask_image)) {
    dexbot_interfaces_mid__msg__ObjectState__fini(msg);
    return false;
  }
  // point_cloud_fragment
  if (!sensor_msgs__msg__PointCloud2__init(&msg->point_cloud_fragment)) {
    dexbot_interfaces_mid__msg__ObjectState__fini(msg);
    return false;
  }
  // geometric_features
  if (!rosidl_runtime_c__float__Sequence__init(&msg->geometric_features, 0)) {
    dexbot_interfaces_mid__msg__ObjectState__fini(msg);
    return false;
  }
  // contact_points
  if (!geometry_msgs__msg__Point__Sequence__init(&msg->contact_points, 0)) {
    dexbot_interfaces_mid__msg__ObjectState__fini(msg);
    return false;
  }
  // algorithm_version
  if (!rosidl_runtime_c__String__init(&msg->algorithm_version)) {
    dexbot_interfaces_mid__msg__ObjectState__fini(msg);
    return false;
  }
  // processing_time_ms
  return true;
}

void
dexbot_interfaces_mid__msg__ObjectState__fini(dexbot_interfaces_mid__msg__ObjectState * msg)
{
  if (!msg) {
    return;
  }
  // header
  std_msgs__msg__Header__fini(&msg->header);
  // id
  // class_id
  rosidl_runtime_c__String__fini(&msg->class_id);
  // confidence
  // pose
  geometry_msgs__msg__Pose__fini(&msg->pose);
  // principal_axis
  geometry_msgs__msg__Vector3__fini(&msg->principal_axis);
  // mask_image
  sensor_msgs__msg__Image__fini(&msg->mask_image);
  // point_cloud_fragment
  sensor_msgs__msg__PointCloud2__fini(&msg->point_cloud_fragment);
  // geometric_features
  rosidl_runtime_c__float__Sequence__fini(&msg->geometric_features);
  // contact_points
  geometry_msgs__msg__Point__Sequence__fini(&msg->contact_points);
  // algorithm_version
  rosidl_runtime_c__String__fini(&msg->algorithm_version);
  // processing_time_ms
}

bool
dexbot_interfaces_mid__msg__ObjectState__are_equal(const dexbot_interfaces_mid__msg__ObjectState * lhs, const dexbot_interfaces_mid__msg__ObjectState * rhs)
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
  // id
  if (lhs->id != rhs->id) {
    return false;
  }
  // class_id
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->class_id), &(rhs->class_id)))
  {
    return false;
  }
  // confidence
  if (lhs->confidence != rhs->confidence) {
    return false;
  }
  // pose
  if (!geometry_msgs__msg__Pose__are_equal(
      &(lhs->pose), &(rhs->pose)))
  {
    return false;
  }
  // principal_axis
  if (!geometry_msgs__msg__Vector3__are_equal(
      &(lhs->principal_axis), &(rhs->principal_axis)))
  {
    return false;
  }
  // mask_image
  if (!sensor_msgs__msg__Image__are_equal(
      &(lhs->mask_image), &(rhs->mask_image)))
  {
    return false;
  }
  // point_cloud_fragment
  if (!sensor_msgs__msg__PointCloud2__are_equal(
      &(lhs->point_cloud_fragment), &(rhs->point_cloud_fragment)))
  {
    return false;
  }
  // geometric_features
  if (!rosidl_runtime_c__float__Sequence__are_equal(
      &(lhs->geometric_features), &(rhs->geometric_features)))
  {
    return false;
  }
  // contact_points
  if (!geometry_msgs__msg__Point__Sequence__are_equal(
      &(lhs->contact_points), &(rhs->contact_points)))
  {
    return false;
  }
  // algorithm_version
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->algorithm_version), &(rhs->algorithm_version)))
  {
    return false;
  }
  // processing_time_ms
  if (lhs->processing_time_ms != rhs->processing_time_ms) {
    return false;
  }
  return true;
}

bool
dexbot_interfaces_mid__msg__ObjectState__copy(
  const dexbot_interfaces_mid__msg__ObjectState * input,
  dexbot_interfaces_mid__msg__ObjectState * output)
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
  // id
  output->id = input->id;
  // class_id
  if (!rosidl_runtime_c__String__copy(
      &(input->class_id), &(output->class_id)))
  {
    return false;
  }
  // confidence
  output->confidence = input->confidence;
  // pose
  if (!geometry_msgs__msg__Pose__copy(
      &(input->pose), &(output->pose)))
  {
    return false;
  }
  // principal_axis
  if (!geometry_msgs__msg__Vector3__copy(
      &(input->principal_axis), &(output->principal_axis)))
  {
    return false;
  }
  // mask_image
  if (!sensor_msgs__msg__Image__copy(
      &(input->mask_image), &(output->mask_image)))
  {
    return false;
  }
  // point_cloud_fragment
  if (!sensor_msgs__msg__PointCloud2__copy(
      &(input->point_cloud_fragment), &(output->point_cloud_fragment)))
  {
    return false;
  }
  // geometric_features
  if (!rosidl_runtime_c__float__Sequence__copy(
      &(input->geometric_features), &(output->geometric_features)))
  {
    return false;
  }
  // contact_points
  if (!geometry_msgs__msg__Point__Sequence__copy(
      &(input->contact_points), &(output->contact_points)))
  {
    return false;
  }
  // algorithm_version
  if (!rosidl_runtime_c__String__copy(
      &(input->algorithm_version), &(output->algorithm_version)))
  {
    return false;
  }
  // processing_time_ms
  output->processing_time_ms = input->processing_time_ms;
  return true;
}

dexbot_interfaces_mid__msg__ObjectState *
dexbot_interfaces_mid__msg__ObjectState__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__msg__ObjectState * msg = (dexbot_interfaces_mid__msg__ObjectState *)allocator.allocate(sizeof(dexbot_interfaces_mid__msg__ObjectState), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(dexbot_interfaces_mid__msg__ObjectState));
  bool success = dexbot_interfaces_mid__msg__ObjectState__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
dexbot_interfaces_mid__msg__ObjectState__destroy(dexbot_interfaces_mid__msg__ObjectState * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    dexbot_interfaces_mid__msg__ObjectState__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
dexbot_interfaces_mid__msg__ObjectState__Sequence__init(dexbot_interfaces_mid__msg__ObjectState__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__msg__ObjectState * data = NULL;

  if (size) {
    data = (dexbot_interfaces_mid__msg__ObjectState *)allocator.zero_allocate(size, sizeof(dexbot_interfaces_mid__msg__ObjectState), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = dexbot_interfaces_mid__msg__ObjectState__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        dexbot_interfaces_mid__msg__ObjectState__fini(&data[i - 1]);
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
dexbot_interfaces_mid__msg__ObjectState__Sequence__fini(dexbot_interfaces_mid__msg__ObjectState__Sequence * array)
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
      dexbot_interfaces_mid__msg__ObjectState__fini(&array->data[i]);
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

dexbot_interfaces_mid__msg__ObjectState__Sequence *
dexbot_interfaces_mid__msg__ObjectState__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  dexbot_interfaces_mid__msg__ObjectState__Sequence * array = (dexbot_interfaces_mid__msg__ObjectState__Sequence *)allocator.allocate(sizeof(dexbot_interfaces_mid__msg__ObjectState__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = dexbot_interfaces_mid__msg__ObjectState__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
dexbot_interfaces_mid__msg__ObjectState__Sequence__destroy(dexbot_interfaces_mid__msg__ObjectState__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    dexbot_interfaces_mid__msg__ObjectState__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
dexbot_interfaces_mid__msg__ObjectState__Sequence__are_equal(const dexbot_interfaces_mid__msg__ObjectState__Sequence * lhs, const dexbot_interfaces_mid__msg__ObjectState__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!dexbot_interfaces_mid__msg__ObjectState__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
dexbot_interfaces_mid__msg__ObjectState__Sequence__copy(
  const dexbot_interfaces_mid__msg__ObjectState__Sequence * input,
  dexbot_interfaces_mid__msg__ObjectState__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(dexbot_interfaces_mid__msg__ObjectState);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    dexbot_interfaces_mid__msg__ObjectState * data =
      (dexbot_interfaces_mid__msg__ObjectState *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!dexbot_interfaces_mid__msg__ObjectState__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          dexbot_interfaces_mid__msg__ObjectState__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!dexbot_interfaces_mid__msg__ObjectState__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
