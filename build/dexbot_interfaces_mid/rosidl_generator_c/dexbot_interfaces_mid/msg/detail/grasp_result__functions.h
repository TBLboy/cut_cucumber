// generated from rosidl_generator_c/resource/idl__functions.h.em
// with input from dexbot_interfaces_mid:msg/GraspResult.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_MID__MSG__DETAIL__GRASP_RESULT__FUNCTIONS_H_
#define DEXBOT_INTERFACES_MID__MSG__DETAIL__GRASP_RESULT__FUNCTIONS_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stdlib.h>

#include "rosidl_runtime_c/visibility_control.h"
#include "dexbot_interfaces_mid/msg/rosidl_generator_c__visibility_control.h"

#include "dexbot_interfaces_mid/msg/detail/grasp_result__struct.h"

/// Initialize msg/GraspResult message.
/**
 * If the init function is called twice for the same message without
 * calling fini inbetween previously allocated memory will be leaked.
 * \param[in,out] msg The previously allocated message pointer.
 * Fields without a default value will not be initialized by this function.
 * You might want to call memset(msg, 0, sizeof(
 * dexbot_interfaces_mid__msg__GraspResult
 * )) before or use
 * dexbot_interfaces_mid__msg__GraspResult__create()
 * to allocate and initialize the message.
 * \return true if initialization was successful, otherwise false
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__msg__GraspResult__init(dexbot_interfaces_mid__msg__GraspResult * msg);

/// Finalize msg/GraspResult message.
/**
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__msg__GraspResult__fini(dexbot_interfaces_mid__msg__GraspResult * msg);

/// Create msg/GraspResult message.
/**
 * It allocates the memory for the message, sets the memory to zero, and
 * calls
 * dexbot_interfaces_mid__msg__GraspResult__init().
 * \return The pointer to the initialized message if successful,
 * otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
dexbot_interfaces_mid__msg__GraspResult *
dexbot_interfaces_mid__msg__GraspResult__create();

/// Destroy msg/GraspResult message.
/**
 * It calls
 * dexbot_interfaces_mid__msg__GraspResult__fini()
 * and frees the memory of the message.
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__msg__GraspResult__destroy(dexbot_interfaces_mid__msg__GraspResult * msg);

/// Check for msg/GraspResult message equality.
/**
 * \param[in] lhs The message on the left hand size of the equality operator.
 * \param[in] rhs The message on the right hand size of the equality operator.
 * \return true if messages are equal, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__msg__GraspResult__are_equal(const dexbot_interfaces_mid__msg__GraspResult * lhs, const dexbot_interfaces_mid__msg__GraspResult * rhs);

/// Copy a msg/GraspResult message.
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
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__msg__GraspResult__copy(
  const dexbot_interfaces_mid__msg__GraspResult * input,
  dexbot_interfaces_mid__msg__GraspResult * output);

/// Initialize array of msg/GraspResult messages.
/**
 * It allocates the memory for the number of elements and calls
 * dexbot_interfaces_mid__msg__GraspResult__init()
 * for each element of the array.
 * \param[in,out] array The allocated array pointer.
 * \param[in] size The size / capacity of the array.
 * \return true if initialization was successful, otherwise false
 * If the array pointer is valid and the size is zero it is guaranteed
 # to return true.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__msg__GraspResult__Sequence__init(dexbot_interfaces_mid__msg__GraspResult__Sequence * array, size_t size);

/// Finalize array of msg/GraspResult messages.
/**
 * It calls
 * dexbot_interfaces_mid__msg__GraspResult__fini()
 * for each element of the array and frees the memory for the number of
 * elements.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__msg__GraspResult__Sequence__fini(dexbot_interfaces_mid__msg__GraspResult__Sequence * array);

/// Create array of msg/GraspResult messages.
/**
 * It allocates the memory for the array and calls
 * dexbot_interfaces_mid__msg__GraspResult__Sequence__init().
 * \param[in] size The size / capacity of the array.
 * \return The pointer to the initialized array if successful, otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
dexbot_interfaces_mid__msg__GraspResult__Sequence *
dexbot_interfaces_mid__msg__GraspResult__Sequence__create(size_t size);

/// Destroy array of msg/GraspResult messages.
/**
 * It calls
 * dexbot_interfaces_mid__msg__GraspResult__Sequence__fini()
 * on the array,
 * and frees the memory of the array.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__msg__GraspResult__Sequence__destroy(dexbot_interfaces_mid__msg__GraspResult__Sequence * array);

/// Check for msg/GraspResult message array equality.
/**
 * \param[in] lhs The message array on the left hand size of the equality operator.
 * \param[in] rhs The message array on the right hand size of the equality operator.
 * \return true if message arrays are equal in size and content, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__msg__GraspResult__Sequence__are_equal(const dexbot_interfaces_mid__msg__GraspResult__Sequence * lhs, const dexbot_interfaces_mid__msg__GraspResult__Sequence * rhs);

/// Copy an array of msg/GraspResult messages.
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
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__msg__GraspResult__Sequence__copy(
  const dexbot_interfaces_mid__msg__GraspResult__Sequence * input,
  dexbot_interfaces_mid__msg__GraspResult__Sequence * output);

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_MID__MSG__DETAIL__GRASP_RESULT__FUNCTIONS_H_
