// generated from rosidl_generator_c/resource/idl__functions.h.em
// with input from cuttofo_lbot_interfaces:msg/TofuState.idl
// generated code does not contain a copyright notice

#ifndef CUTTOFO_LBOT_INTERFACES__MSG__DETAIL__TOFU_STATE__FUNCTIONS_H_
#define CUTTOFO_LBOT_INTERFACES__MSG__DETAIL__TOFU_STATE__FUNCTIONS_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stdlib.h>

#include "rosidl_runtime_c/visibility_control.h"
#include "cuttofo_lbot_interfaces/msg/rosidl_generator_c__visibility_control.h"

#include "cuttofo_lbot_interfaces/msg/detail/tofu_state__struct.h"

/// Initialize msg/TofuState message.
/**
 * If the init function is called twice for the same message without
 * calling fini inbetween previously allocated memory will be leaked.
 * \param[in,out] msg The previously allocated message pointer.
 * Fields without a default value will not be initialized by this function.
 * You might want to call memset(msg, 0, sizeof(
 * cuttofo_lbot_interfaces__msg__TofuState
 * )) before or use
 * cuttofo_lbot_interfaces__msg__TofuState__create()
 * to allocate and initialize the message.
 * \return true if initialization was successful, otherwise false
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__msg__TofuState__init(cuttofo_lbot_interfaces__msg__TofuState * msg);

/// Finalize msg/TofuState message.
/**
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__msg__TofuState__fini(cuttofo_lbot_interfaces__msg__TofuState * msg);

/// Create msg/TofuState message.
/**
 * It allocates the memory for the message, sets the memory to zero, and
 * calls
 * cuttofo_lbot_interfaces__msg__TofuState__init().
 * \return The pointer to the initialized message if successful,
 * otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
cuttofo_lbot_interfaces__msg__TofuState *
cuttofo_lbot_interfaces__msg__TofuState__create();

/// Destroy msg/TofuState message.
/**
 * It calls
 * cuttofo_lbot_interfaces__msg__TofuState__fini()
 * and frees the memory of the message.
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__msg__TofuState__destroy(cuttofo_lbot_interfaces__msg__TofuState * msg);

/// Check for msg/TofuState message equality.
/**
 * \param[in] lhs The message on the left hand size of the equality operator.
 * \param[in] rhs The message on the right hand size of the equality operator.
 * \return true if messages are equal, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__msg__TofuState__are_equal(const cuttofo_lbot_interfaces__msg__TofuState * lhs, const cuttofo_lbot_interfaces__msg__TofuState * rhs);

/// Copy a msg/TofuState message.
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
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__msg__TofuState__copy(
  const cuttofo_lbot_interfaces__msg__TofuState * input,
  cuttofo_lbot_interfaces__msg__TofuState * output);

/// Initialize array of msg/TofuState messages.
/**
 * It allocates the memory for the number of elements and calls
 * cuttofo_lbot_interfaces__msg__TofuState__init()
 * for each element of the array.
 * \param[in,out] array The allocated array pointer.
 * \param[in] size The size / capacity of the array.
 * \return true if initialization was successful, otherwise false
 * If the array pointer is valid and the size is zero it is guaranteed
 # to return true.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__msg__TofuState__Sequence__init(cuttofo_lbot_interfaces__msg__TofuState__Sequence * array, size_t size);

/// Finalize array of msg/TofuState messages.
/**
 * It calls
 * cuttofo_lbot_interfaces__msg__TofuState__fini()
 * for each element of the array and frees the memory for the number of
 * elements.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__msg__TofuState__Sequence__fini(cuttofo_lbot_interfaces__msg__TofuState__Sequence * array);

/// Create array of msg/TofuState messages.
/**
 * It allocates the memory for the array and calls
 * cuttofo_lbot_interfaces__msg__TofuState__Sequence__init().
 * \param[in] size The size / capacity of the array.
 * \return The pointer to the initialized array if successful, otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
cuttofo_lbot_interfaces__msg__TofuState__Sequence *
cuttofo_lbot_interfaces__msg__TofuState__Sequence__create(size_t size);

/// Destroy array of msg/TofuState messages.
/**
 * It calls
 * cuttofo_lbot_interfaces__msg__TofuState__Sequence__fini()
 * on the array,
 * and frees the memory of the array.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__msg__TofuState__Sequence__destroy(cuttofo_lbot_interfaces__msg__TofuState__Sequence * array);

/// Check for msg/TofuState message array equality.
/**
 * \param[in] lhs The message array on the left hand size of the equality operator.
 * \param[in] rhs The message array on the right hand size of the equality operator.
 * \return true if message arrays are equal in size and content, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__msg__TofuState__Sequence__are_equal(const cuttofo_lbot_interfaces__msg__TofuState__Sequence * lhs, const cuttofo_lbot_interfaces__msg__TofuState__Sequence * rhs);

/// Copy an array of msg/TofuState messages.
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
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__msg__TofuState__Sequence__copy(
  const cuttofo_lbot_interfaces__msg__TofuState__Sequence * input,
  cuttofo_lbot_interfaces__msg__TofuState__Sequence * output);

#ifdef __cplusplus
}
#endif

#endif  // CUTTOFO_LBOT_INTERFACES__MSG__DETAIL__TOFU_STATE__FUNCTIONS_H_
