// generated from rosidl_generator_c/resource/idl__functions.h.em
// with input from dexbot_interfaces_tool:msg/PerceptionOrientationError.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_ORIENTATION_ERROR__FUNCTIONS_H_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_ORIENTATION_ERROR__FUNCTIONS_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stdlib.h>

#include "rosidl_runtime_c/visibility_control.h"
#include "dexbot_interfaces_tool/msg/rosidl_generator_c__visibility_control.h"

#include "dexbot_interfaces_tool/msg/detail/perception_orientation_error__struct.h"

/// Initialize msg/PerceptionOrientationError message.
/**
 * If the init function is called twice for the same message without
 * calling fini inbetween previously allocated memory will be leaked.
 * \param[in,out] msg The previously allocated message pointer.
 * Fields without a default value will not be initialized by this function.
 * You might want to call memset(msg, 0, sizeof(
 * dexbot_interfaces_tool__msg__PerceptionOrientationError
 * )) before or use
 * dexbot_interfaces_tool__msg__PerceptionOrientationError__create()
 * to allocate and initialize the message.
 * \return true if initialization was successful, otherwise false
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_tool
bool
dexbot_interfaces_tool__msg__PerceptionOrientationError__init(dexbot_interfaces_tool__msg__PerceptionOrientationError * msg);

/// Finalize msg/PerceptionOrientationError message.
/**
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_tool
void
dexbot_interfaces_tool__msg__PerceptionOrientationError__fini(dexbot_interfaces_tool__msg__PerceptionOrientationError * msg);

/// Create msg/PerceptionOrientationError message.
/**
 * It allocates the memory for the message, sets the memory to zero, and
 * calls
 * dexbot_interfaces_tool__msg__PerceptionOrientationError__init().
 * \return The pointer to the initialized message if successful,
 * otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_tool
dexbot_interfaces_tool__msg__PerceptionOrientationError *
dexbot_interfaces_tool__msg__PerceptionOrientationError__create();

/// Destroy msg/PerceptionOrientationError message.
/**
 * It calls
 * dexbot_interfaces_tool__msg__PerceptionOrientationError__fini()
 * and frees the memory of the message.
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_tool
void
dexbot_interfaces_tool__msg__PerceptionOrientationError__destroy(dexbot_interfaces_tool__msg__PerceptionOrientationError * msg);

/// Check for msg/PerceptionOrientationError message equality.
/**
 * \param[in] lhs The message on the left hand size of the equality operator.
 * \param[in] rhs The message on the right hand size of the equality operator.
 * \return true if messages are equal, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_tool
bool
dexbot_interfaces_tool__msg__PerceptionOrientationError__are_equal(const dexbot_interfaces_tool__msg__PerceptionOrientationError * lhs, const dexbot_interfaces_tool__msg__PerceptionOrientationError * rhs);

/// Copy a msg/PerceptionOrientationError message.
/**
 * This functions performs a deep copy, as opposed to the shallow copy that
 * plain assignment yields.
 *
 * \param[in] input The source message pointer.
 * \param[out] output The target message pointer, which must
 *   have been initialized before calling this function.
 * \return true if successful, or false if either pointer is null
 *   or memory allocation fails.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_tool
bool
dexbot_interfaces_tool__msg__PerceptionOrientationError__copy(
  const dexbot_interfaces_tool__msg__PerceptionOrientationError * input,
  dexbot_interfaces_tool__msg__PerceptionOrientationError * output);

/// Initialize array of msg/PerceptionOrientationError messages.
/**
 * It allocates the memory for the number of elements and calls
 * dexbot_interfaces_tool__msg__PerceptionOrientationError__init()
 * for each element of the array.
 * \param[in,out] array The allocated array pointer.
 * \param[in] size The size / capacity of the array.
 * \return true if initialization was successful, otherwise false
 * If the array pointer is valid and the size is zero it is guaranteed
 # to return true.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_tool
bool
dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence__init(dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence * array, size_t size);

/// Finalize array of msg/PerceptionOrientationError messages.
/**
 * It calls
 * dexbot_interfaces_tool__msg__PerceptionOrientationError__fini()
 * for each element of the array and frees the memory for the number of
 * elements.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_tool
void
dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence__fini(dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence * array);

/// Create array of msg/PerceptionOrientationError messages.
/**
 * It allocates the memory for the array and calls
 * dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence__init().
 * \param[in] size The size / capacity of the array.
 * \return The pointer to the initialized array if successful, otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_tool
dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence *
dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence__create(size_t size);

/// Destroy array of msg/PerceptionOrientationError messages.
/**
 * It calls
 * dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence__fini()
 * on the array,
 * and frees the memory of the array.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_tool
void
dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence__destroy(dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence * array);

/// Check for msg/PerceptionOrientationError message array equality.
/**
 * \param[in] lhs The message array on the left hand size of the equality operator.
 * \param[in] rhs The message array on the right hand size of the equality operator.
 * \return true if message arrays are equal in size and content, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_tool
bool
dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence__are_equal(const dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence * lhs, const dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence * rhs);

/// Copy an array of msg/PerceptionOrientationError messages.
/**
 * This functions performs a deep copy, as opposed to the shallow copy that
 * plain assignment yields.
 *
 * \param[in] input The source array pointer.
 * \param[out] output The target array pointer, which must
 *   have been initialized before calling this function.
 * \return true if successful, or false if either pointer
 *   is null or memory allocation fails.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_tool
bool
dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence__copy(
  const dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence * input,
  dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence * output);

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_ORIENTATION_ERROR__FUNCTIONS_H_
