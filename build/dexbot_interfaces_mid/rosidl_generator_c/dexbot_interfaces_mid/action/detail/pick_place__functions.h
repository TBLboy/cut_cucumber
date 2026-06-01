// generated from rosidl_generator_c/resource/idl__functions.h.em
// with input from dexbot_interfaces_mid:action/PickPlace.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_MID__ACTION__DETAIL__PICK_PLACE__FUNCTIONS_H_
#define DEXBOT_INTERFACES_MID__ACTION__DETAIL__PICK_PLACE__FUNCTIONS_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stdlib.h>

#include "rosidl_runtime_c/visibility_control.h"
#include "dexbot_interfaces_mid/msg/rosidl_generator_c__visibility_control.h"

#include "dexbot_interfaces_mid/action/detail/pick_place__struct.h"

/// Initialize action/PickPlace message.
/**
 * If the init function is called twice for the same message without
 * calling fini inbetween previously allocated memory will be leaked.
 * \param[in,out] msg The previously allocated message pointer.
 * Fields without a default value will not be initialized by this function.
 * You might want to call memset(msg, 0, sizeof(
 * dexbot_interfaces_mid__action__PickPlace_Goal
 * )) before or use
 * dexbot_interfaces_mid__action__PickPlace_Goal__create()
 * to allocate and initialize the message.
 * \return true if initialization was successful, otherwise false
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__action__PickPlace_Goal__init(dexbot_interfaces_mid__action__PickPlace_Goal * msg);

/// Finalize action/PickPlace message.
/**
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__action__PickPlace_Goal__fini(dexbot_interfaces_mid__action__PickPlace_Goal * msg);

/// Create action/PickPlace message.
/**
 * It allocates the memory for the message, sets the memory to zero, and
 * calls
 * dexbot_interfaces_mid__action__PickPlace_Goal__init().
 * \return The pointer to the initialized message if successful,
 * otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
dexbot_interfaces_mid__action__PickPlace_Goal *
dexbot_interfaces_mid__action__PickPlace_Goal__create();

/// Destroy action/PickPlace message.
/**
 * It calls
 * dexbot_interfaces_mid__action__PickPlace_Goal__fini()
 * and frees the memory of the message.
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__action__PickPlace_Goal__destroy(dexbot_interfaces_mid__action__PickPlace_Goal * msg);

/// Check for action/PickPlace message equality.
/**
 * \param[in] lhs The message on the left hand size of the equality operator.
 * \param[in] rhs The message on the right hand size of the equality operator.
 * \return true if messages are equal, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__action__PickPlace_Goal__are_equal(const dexbot_interfaces_mid__action__PickPlace_Goal * lhs, const dexbot_interfaces_mid__action__PickPlace_Goal * rhs);

/// Copy a action/PickPlace message.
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
dexbot_interfaces_mid__action__PickPlace_Goal__copy(
  const dexbot_interfaces_mid__action__PickPlace_Goal * input,
  dexbot_interfaces_mid__action__PickPlace_Goal * output);

/// Initialize array of action/PickPlace messages.
/**
 * It allocates the memory for the number of elements and calls
 * dexbot_interfaces_mid__action__PickPlace_Goal__init()
 * for each element of the array.
 * \param[in,out] array The allocated array pointer.
 * \param[in] size The size / capacity of the array.
 * \return true if initialization was successful, otherwise false
 * If the array pointer is valid and the size is zero it is guaranteed
 # to return true.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__action__PickPlace_Goal__Sequence__init(dexbot_interfaces_mid__action__PickPlace_Goal__Sequence * array, size_t size);

/// Finalize array of action/PickPlace messages.
/**
 * It calls
 * dexbot_interfaces_mid__action__PickPlace_Goal__fini()
 * for each element of the array and frees the memory for the number of
 * elements.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__action__PickPlace_Goal__Sequence__fini(dexbot_interfaces_mid__action__PickPlace_Goal__Sequence * array);

/// Create array of action/PickPlace messages.
/**
 * It allocates the memory for the array and calls
 * dexbot_interfaces_mid__action__PickPlace_Goal__Sequence__init().
 * \param[in] size The size / capacity of the array.
 * \return The pointer to the initialized array if successful, otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
dexbot_interfaces_mid__action__PickPlace_Goal__Sequence *
dexbot_interfaces_mid__action__PickPlace_Goal__Sequence__create(size_t size);

/// Destroy array of action/PickPlace messages.
/**
 * It calls
 * dexbot_interfaces_mid__action__PickPlace_Goal__Sequence__fini()
 * on the array,
 * and frees the memory of the array.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__action__PickPlace_Goal__Sequence__destroy(dexbot_interfaces_mid__action__PickPlace_Goal__Sequence * array);

/// Check for action/PickPlace message array equality.
/**
 * \param[in] lhs The message array on the left hand size of the equality operator.
 * \param[in] rhs The message array on the right hand size of the equality operator.
 * \return true if message arrays are equal in size and content, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__action__PickPlace_Goal__Sequence__are_equal(const dexbot_interfaces_mid__action__PickPlace_Goal__Sequence * lhs, const dexbot_interfaces_mid__action__PickPlace_Goal__Sequence * rhs);

/// Copy an array of action/PickPlace messages.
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
dexbot_interfaces_mid__action__PickPlace_Goal__Sequence__copy(
  const dexbot_interfaces_mid__action__PickPlace_Goal__Sequence * input,
  dexbot_interfaces_mid__action__PickPlace_Goal__Sequence * output);

/// Initialize action/PickPlace message.
/**
 * If the init function is called twice for the same message without
 * calling fini inbetween previously allocated memory will be leaked.
 * \param[in,out] msg The previously allocated message pointer.
 * Fields without a default value will not be initialized by this function.
 * You might want to call memset(msg, 0, sizeof(
 * dexbot_interfaces_mid__action__PickPlace_Result
 * )) before or use
 * dexbot_interfaces_mid__action__PickPlace_Result__create()
 * to allocate and initialize the message.
 * \return true if initialization was successful, otherwise false
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__action__PickPlace_Result__init(dexbot_interfaces_mid__action__PickPlace_Result * msg);

/// Finalize action/PickPlace message.
/**
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__action__PickPlace_Result__fini(dexbot_interfaces_mid__action__PickPlace_Result * msg);

/// Create action/PickPlace message.
/**
 * It allocates the memory for the message, sets the memory to zero, and
 * calls
 * dexbot_interfaces_mid__action__PickPlace_Result__init().
 * \return The pointer to the initialized message if successful,
 * otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
dexbot_interfaces_mid__action__PickPlace_Result *
dexbot_interfaces_mid__action__PickPlace_Result__create();

/// Destroy action/PickPlace message.
/**
 * It calls
 * dexbot_interfaces_mid__action__PickPlace_Result__fini()
 * and frees the memory of the message.
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__action__PickPlace_Result__destroy(dexbot_interfaces_mid__action__PickPlace_Result * msg);

/// Check for action/PickPlace message equality.
/**
 * \param[in] lhs The message on the left hand size of the equality operator.
 * \param[in] rhs The message on the right hand size of the equality operator.
 * \return true if messages are equal, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__action__PickPlace_Result__are_equal(const dexbot_interfaces_mid__action__PickPlace_Result * lhs, const dexbot_interfaces_mid__action__PickPlace_Result * rhs);

/// Copy a action/PickPlace message.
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
dexbot_interfaces_mid__action__PickPlace_Result__copy(
  const dexbot_interfaces_mid__action__PickPlace_Result * input,
  dexbot_interfaces_mid__action__PickPlace_Result * output);

/// Initialize array of action/PickPlace messages.
/**
 * It allocates the memory for the number of elements and calls
 * dexbot_interfaces_mid__action__PickPlace_Result__init()
 * for each element of the array.
 * \param[in,out] array The allocated array pointer.
 * \param[in] size The size / capacity of the array.
 * \return true if initialization was successful, otherwise false
 * If the array pointer is valid and the size is zero it is guaranteed
 # to return true.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__action__PickPlace_Result__Sequence__init(dexbot_interfaces_mid__action__PickPlace_Result__Sequence * array, size_t size);

/// Finalize array of action/PickPlace messages.
/**
 * It calls
 * dexbot_interfaces_mid__action__PickPlace_Result__fini()
 * for each element of the array and frees the memory for the number of
 * elements.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__action__PickPlace_Result__Sequence__fini(dexbot_interfaces_mid__action__PickPlace_Result__Sequence * array);

/// Create array of action/PickPlace messages.
/**
 * It allocates the memory for the array and calls
 * dexbot_interfaces_mid__action__PickPlace_Result__Sequence__init().
 * \param[in] size The size / capacity of the array.
 * \return The pointer to the initialized array if successful, otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
dexbot_interfaces_mid__action__PickPlace_Result__Sequence *
dexbot_interfaces_mid__action__PickPlace_Result__Sequence__create(size_t size);

/// Destroy array of action/PickPlace messages.
/**
 * It calls
 * dexbot_interfaces_mid__action__PickPlace_Result__Sequence__fini()
 * on the array,
 * and frees the memory of the array.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__action__PickPlace_Result__Sequence__destroy(dexbot_interfaces_mid__action__PickPlace_Result__Sequence * array);

/// Check for action/PickPlace message array equality.
/**
 * \param[in] lhs The message array on the left hand size of the equality operator.
 * \param[in] rhs The message array on the right hand size of the equality operator.
 * \return true if message arrays are equal in size and content, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__action__PickPlace_Result__Sequence__are_equal(const dexbot_interfaces_mid__action__PickPlace_Result__Sequence * lhs, const dexbot_interfaces_mid__action__PickPlace_Result__Sequence * rhs);

/// Copy an array of action/PickPlace messages.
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
dexbot_interfaces_mid__action__PickPlace_Result__Sequence__copy(
  const dexbot_interfaces_mid__action__PickPlace_Result__Sequence * input,
  dexbot_interfaces_mid__action__PickPlace_Result__Sequence * output);

/// Initialize action/PickPlace message.
/**
 * If the init function is called twice for the same message without
 * calling fini inbetween previously allocated memory will be leaked.
 * \param[in,out] msg The previously allocated message pointer.
 * Fields without a default value will not be initialized by this function.
 * You might want to call memset(msg, 0, sizeof(
 * dexbot_interfaces_mid__action__PickPlace_Feedback
 * )) before or use
 * dexbot_interfaces_mid__action__PickPlace_Feedback__create()
 * to allocate and initialize the message.
 * \return true if initialization was successful, otherwise false
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__action__PickPlace_Feedback__init(dexbot_interfaces_mid__action__PickPlace_Feedback * msg);

/// Finalize action/PickPlace message.
/**
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__action__PickPlace_Feedback__fini(dexbot_interfaces_mid__action__PickPlace_Feedback * msg);

/// Create action/PickPlace message.
/**
 * It allocates the memory for the message, sets the memory to zero, and
 * calls
 * dexbot_interfaces_mid__action__PickPlace_Feedback__init().
 * \return The pointer to the initialized message if successful,
 * otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
dexbot_interfaces_mid__action__PickPlace_Feedback *
dexbot_interfaces_mid__action__PickPlace_Feedback__create();

/// Destroy action/PickPlace message.
/**
 * It calls
 * dexbot_interfaces_mid__action__PickPlace_Feedback__fini()
 * and frees the memory of the message.
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__action__PickPlace_Feedback__destroy(dexbot_interfaces_mid__action__PickPlace_Feedback * msg);

/// Check for action/PickPlace message equality.
/**
 * \param[in] lhs The message on the left hand size of the equality operator.
 * \param[in] rhs The message on the right hand size of the equality operator.
 * \return true if messages are equal, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__action__PickPlace_Feedback__are_equal(const dexbot_interfaces_mid__action__PickPlace_Feedback * lhs, const dexbot_interfaces_mid__action__PickPlace_Feedback * rhs);

/// Copy a action/PickPlace message.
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
dexbot_interfaces_mid__action__PickPlace_Feedback__copy(
  const dexbot_interfaces_mid__action__PickPlace_Feedback * input,
  dexbot_interfaces_mid__action__PickPlace_Feedback * output);

/// Initialize array of action/PickPlace messages.
/**
 * It allocates the memory for the number of elements and calls
 * dexbot_interfaces_mid__action__PickPlace_Feedback__init()
 * for each element of the array.
 * \param[in,out] array The allocated array pointer.
 * \param[in] size The size / capacity of the array.
 * \return true if initialization was successful, otherwise false
 * If the array pointer is valid and the size is zero it is guaranteed
 # to return true.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence__init(dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence * array, size_t size);

/// Finalize array of action/PickPlace messages.
/**
 * It calls
 * dexbot_interfaces_mid__action__PickPlace_Feedback__fini()
 * for each element of the array and frees the memory for the number of
 * elements.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence__fini(dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence * array);

/// Create array of action/PickPlace messages.
/**
 * It allocates the memory for the array and calls
 * dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence__init().
 * \param[in] size The size / capacity of the array.
 * \return The pointer to the initialized array if successful, otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence *
dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence__create(size_t size);

/// Destroy array of action/PickPlace messages.
/**
 * It calls
 * dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence__fini()
 * on the array,
 * and frees the memory of the array.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence__destroy(dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence * array);

/// Check for action/PickPlace message array equality.
/**
 * \param[in] lhs The message array on the left hand size of the equality operator.
 * \param[in] rhs The message array on the right hand size of the equality operator.
 * \return true if message arrays are equal in size and content, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence__are_equal(const dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence * lhs, const dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence * rhs);

/// Copy an array of action/PickPlace messages.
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
dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence__copy(
  const dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence * input,
  dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence * output);

/// Initialize action/PickPlace message.
/**
 * If the init function is called twice for the same message without
 * calling fini inbetween previously allocated memory will be leaked.
 * \param[in,out] msg The previously allocated message pointer.
 * Fields without a default value will not be initialized by this function.
 * You might want to call memset(msg, 0, sizeof(
 * dexbot_interfaces_mid__action__PickPlace_SendGoal_Request
 * )) before or use
 * dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__create()
 * to allocate and initialize the message.
 * \return true if initialization was successful, otherwise false
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__init(dexbot_interfaces_mid__action__PickPlace_SendGoal_Request * msg);

/// Finalize action/PickPlace message.
/**
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__fini(dexbot_interfaces_mid__action__PickPlace_SendGoal_Request * msg);

/// Create action/PickPlace message.
/**
 * It allocates the memory for the message, sets the memory to zero, and
 * calls
 * dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__init().
 * \return The pointer to the initialized message if successful,
 * otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
dexbot_interfaces_mid__action__PickPlace_SendGoal_Request *
dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__create();

/// Destroy action/PickPlace message.
/**
 * It calls
 * dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__fini()
 * and frees the memory of the message.
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__destroy(dexbot_interfaces_mid__action__PickPlace_SendGoal_Request * msg);

/// Check for action/PickPlace message equality.
/**
 * \param[in] lhs The message on the left hand size of the equality operator.
 * \param[in] rhs The message on the right hand size of the equality operator.
 * \return true if messages are equal, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__are_equal(const dexbot_interfaces_mid__action__PickPlace_SendGoal_Request * lhs, const dexbot_interfaces_mid__action__PickPlace_SendGoal_Request * rhs);

/// Copy a action/PickPlace message.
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
dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__copy(
  const dexbot_interfaces_mid__action__PickPlace_SendGoal_Request * input,
  dexbot_interfaces_mid__action__PickPlace_SendGoal_Request * output);

/// Initialize array of action/PickPlace messages.
/**
 * It allocates the memory for the number of elements and calls
 * dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__init()
 * for each element of the array.
 * \param[in,out] array The allocated array pointer.
 * \param[in] size The size / capacity of the array.
 * \return true if initialization was successful, otherwise false
 * If the array pointer is valid and the size is zero it is guaranteed
 # to return true.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence__init(dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence * array, size_t size);

/// Finalize array of action/PickPlace messages.
/**
 * It calls
 * dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__fini()
 * for each element of the array and frees the memory for the number of
 * elements.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence__fini(dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence * array);

/// Create array of action/PickPlace messages.
/**
 * It allocates the memory for the array and calls
 * dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence__init().
 * \param[in] size The size / capacity of the array.
 * \return The pointer to the initialized array if successful, otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence *
dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence__create(size_t size);

/// Destroy array of action/PickPlace messages.
/**
 * It calls
 * dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence__fini()
 * on the array,
 * and frees the memory of the array.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence__destroy(dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence * array);

/// Check for action/PickPlace message array equality.
/**
 * \param[in] lhs The message array on the left hand size of the equality operator.
 * \param[in] rhs The message array on the right hand size of the equality operator.
 * \return true if message arrays are equal in size and content, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence__are_equal(const dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence * lhs, const dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence * rhs);

/// Copy an array of action/PickPlace messages.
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
dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence__copy(
  const dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence * input,
  dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence * output);

/// Initialize action/PickPlace message.
/**
 * If the init function is called twice for the same message without
 * calling fini inbetween previously allocated memory will be leaked.
 * \param[in,out] msg The previously allocated message pointer.
 * Fields without a default value will not be initialized by this function.
 * You might want to call memset(msg, 0, sizeof(
 * dexbot_interfaces_mid__action__PickPlace_SendGoal_Response
 * )) before or use
 * dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__create()
 * to allocate and initialize the message.
 * \return true if initialization was successful, otherwise false
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__init(dexbot_interfaces_mid__action__PickPlace_SendGoal_Response * msg);

/// Finalize action/PickPlace message.
/**
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__fini(dexbot_interfaces_mid__action__PickPlace_SendGoal_Response * msg);

/// Create action/PickPlace message.
/**
 * It allocates the memory for the message, sets the memory to zero, and
 * calls
 * dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__init().
 * \return The pointer to the initialized message if successful,
 * otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
dexbot_interfaces_mid__action__PickPlace_SendGoal_Response *
dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__create();

/// Destroy action/PickPlace message.
/**
 * It calls
 * dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__fini()
 * and frees the memory of the message.
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__destroy(dexbot_interfaces_mid__action__PickPlace_SendGoal_Response * msg);

/// Check for action/PickPlace message equality.
/**
 * \param[in] lhs The message on the left hand size of the equality operator.
 * \param[in] rhs The message on the right hand size of the equality operator.
 * \return true if messages are equal, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__are_equal(const dexbot_interfaces_mid__action__PickPlace_SendGoal_Response * lhs, const dexbot_interfaces_mid__action__PickPlace_SendGoal_Response * rhs);

/// Copy a action/PickPlace message.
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
dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__copy(
  const dexbot_interfaces_mid__action__PickPlace_SendGoal_Response * input,
  dexbot_interfaces_mid__action__PickPlace_SendGoal_Response * output);

/// Initialize array of action/PickPlace messages.
/**
 * It allocates the memory for the number of elements and calls
 * dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__init()
 * for each element of the array.
 * \param[in,out] array The allocated array pointer.
 * \param[in] size The size / capacity of the array.
 * \return true if initialization was successful, otherwise false
 * If the array pointer is valid and the size is zero it is guaranteed
 # to return true.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence__init(dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence * array, size_t size);

/// Finalize array of action/PickPlace messages.
/**
 * It calls
 * dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__fini()
 * for each element of the array and frees the memory for the number of
 * elements.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence__fini(dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence * array);

/// Create array of action/PickPlace messages.
/**
 * It allocates the memory for the array and calls
 * dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence__init().
 * \param[in] size The size / capacity of the array.
 * \return The pointer to the initialized array if successful, otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence *
dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence__create(size_t size);

/// Destroy array of action/PickPlace messages.
/**
 * It calls
 * dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence__fini()
 * on the array,
 * and frees the memory of the array.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence__destroy(dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence * array);

/// Check for action/PickPlace message array equality.
/**
 * \param[in] lhs The message array on the left hand size of the equality operator.
 * \param[in] rhs The message array on the right hand size of the equality operator.
 * \return true if message arrays are equal in size and content, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence__are_equal(const dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence * lhs, const dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence * rhs);

/// Copy an array of action/PickPlace messages.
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
dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence__copy(
  const dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence * input,
  dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence * output);

/// Initialize action/PickPlace message.
/**
 * If the init function is called twice for the same message without
 * calling fini inbetween previously allocated memory will be leaked.
 * \param[in,out] msg The previously allocated message pointer.
 * Fields without a default value will not be initialized by this function.
 * You might want to call memset(msg, 0, sizeof(
 * dexbot_interfaces_mid__action__PickPlace_GetResult_Request
 * )) before or use
 * dexbot_interfaces_mid__action__PickPlace_GetResult_Request__create()
 * to allocate and initialize the message.
 * \return true if initialization was successful, otherwise false
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__action__PickPlace_GetResult_Request__init(dexbot_interfaces_mid__action__PickPlace_GetResult_Request * msg);

/// Finalize action/PickPlace message.
/**
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__action__PickPlace_GetResult_Request__fini(dexbot_interfaces_mid__action__PickPlace_GetResult_Request * msg);

/// Create action/PickPlace message.
/**
 * It allocates the memory for the message, sets the memory to zero, and
 * calls
 * dexbot_interfaces_mid__action__PickPlace_GetResult_Request__init().
 * \return The pointer to the initialized message if successful,
 * otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
dexbot_interfaces_mid__action__PickPlace_GetResult_Request *
dexbot_interfaces_mid__action__PickPlace_GetResult_Request__create();

/// Destroy action/PickPlace message.
/**
 * It calls
 * dexbot_interfaces_mid__action__PickPlace_GetResult_Request__fini()
 * and frees the memory of the message.
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__action__PickPlace_GetResult_Request__destroy(dexbot_interfaces_mid__action__PickPlace_GetResult_Request * msg);

/// Check for action/PickPlace message equality.
/**
 * \param[in] lhs The message on the left hand size of the equality operator.
 * \param[in] rhs The message on the right hand size of the equality operator.
 * \return true if messages are equal, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__action__PickPlace_GetResult_Request__are_equal(const dexbot_interfaces_mid__action__PickPlace_GetResult_Request * lhs, const dexbot_interfaces_mid__action__PickPlace_GetResult_Request * rhs);

/// Copy a action/PickPlace message.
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
dexbot_interfaces_mid__action__PickPlace_GetResult_Request__copy(
  const dexbot_interfaces_mid__action__PickPlace_GetResult_Request * input,
  dexbot_interfaces_mid__action__PickPlace_GetResult_Request * output);

/// Initialize array of action/PickPlace messages.
/**
 * It allocates the memory for the number of elements and calls
 * dexbot_interfaces_mid__action__PickPlace_GetResult_Request__init()
 * for each element of the array.
 * \param[in,out] array The allocated array pointer.
 * \param[in] size The size / capacity of the array.
 * \return true if initialization was successful, otherwise false
 * If the array pointer is valid and the size is zero it is guaranteed
 # to return true.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence__init(dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence * array, size_t size);

/// Finalize array of action/PickPlace messages.
/**
 * It calls
 * dexbot_interfaces_mid__action__PickPlace_GetResult_Request__fini()
 * for each element of the array and frees the memory for the number of
 * elements.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence__fini(dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence * array);

/// Create array of action/PickPlace messages.
/**
 * It allocates the memory for the array and calls
 * dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence__init().
 * \param[in] size The size / capacity of the array.
 * \return The pointer to the initialized array if successful, otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence *
dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence__create(size_t size);

/// Destroy array of action/PickPlace messages.
/**
 * It calls
 * dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence__fini()
 * on the array,
 * and frees the memory of the array.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence__destroy(dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence * array);

/// Check for action/PickPlace message array equality.
/**
 * \param[in] lhs The message array on the left hand size of the equality operator.
 * \param[in] rhs The message array on the right hand size of the equality operator.
 * \return true if message arrays are equal in size and content, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence__are_equal(const dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence * lhs, const dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence * rhs);

/// Copy an array of action/PickPlace messages.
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
dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence__copy(
  const dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence * input,
  dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence * output);

/// Initialize action/PickPlace message.
/**
 * If the init function is called twice for the same message without
 * calling fini inbetween previously allocated memory will be leaked.
 * \param[in,out] msg The previously allocated message pointer.
 * Fields without a default value will not be initialized by this function.
 * You might want to call memset(msg, 0, sizeof(
 * dexbot_interfaces_mid__action__PickPlace_GetResult_Response
 * )) before or use
 * dexbot_interfaces_mid__action__PickPlace_GetResult_Response__create()
 * to allocate and initialize the message.
 * \return true if initialization was successful, otherwise false
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__action__PickPlace_GetResult_Response__init(dexbot_interfaces_mid__action__PickPlace_GetResult_Response * msg);

/// Finalize action/PickPlace message.
/**
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__action__PickPlace_GetResult_Response__fini(dexbot_interfaces_mid__action__PickPlace_GetResult_Response * msg);

/// Create action/PickPlace message.
/**
 * It allocates the memory for the message, sets the memory to zero, and
 * calls
 * dexbot_interfaces_mid__action__PickPlace_GetResult_Response__init().
 * \return The pointer to the initialized message if successful,
 * otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
dexbot_interfaces_mid__action__PickPlace_GetResult_Response *
dexbot_interfaces_mid__action__PickPlace_GetResult_Response__create();

/// Destroy action/PickPlace message.
/**
 * It calls
 * dexbot_interfaces_mid__action__PickPlace_GetResult_Response__fini()
 * and frees the memory of the message.
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__action__PickPlace_GetResult_Response__destroy(dexbot_interfaces_mid__action__PickPlace_GetResult_Response * msg);

/// Check for action/PickPlace message equality.
/**
 * \param[in] lhs The message on the left hand size of the equality operator.
 * \param[in] rhs The message on the right hand size of the equality operator.
 * \return true if messages are equal, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__action__PickPlace_GetResult_Response__are_equal(const dexbot_interfaces_mid__action__PickPlace_GetResult_Response * lhs, const dexbot_interfaces_mid__action__PickPlace_GetResult_Response * rhs);

/// Copy a action/PickPlace message.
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
dexbot_interfaces_mid__action__PickPlace_GetResult_Response__copy(
  const dexbot_interfaces_mid__action__PickPlace_GetResult_Response * input,
  dexbot_interfaces_mid__action__PickPlace_GetResult_Response * output);

/// Initialize array of action/PickPlace messages.
/**
 * It allocates the memory for the number of elements and calls
 * dexbot_interfaces_mid__action__PickPlace_GetResult_Response__init()
 * for each element of the array.
 * \param[in,out] array The allocated array pointer.
 * \param[in] size The size / capacity of the array.
 * \return true if initialization was successful, otherwise false
 * If the array pointer is valid and the size is zero it is guaranteed
 # to return true.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence__init(dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence * array, size_t size);

/// Finalize array of action/PickPlace messages.
/**
 * It calls
 * dexbot_interfaces_mid__action__PickPlace_GetResult_Response__fini()
 * for each element of the array and frees the memory for the number of
 * elements.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence__fini(dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence * array);

/// Create array of action/PickPlace messages.
/**
 * It allocates the memory for the array and calls
 * dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence__init().
 * \param[in] size The size / capacity of the array.
 * \return The pointer to the initialized array if successful, otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence *
dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence__create(size_t size);

/// Destroy array of action/PickPlace messages.
/**
 * It calls
 * dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence__fini()
 * on the array,
 * and frees the memory of the array.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence__destroy(dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence * array);

/// Check for action/PickPlace message array equality.
/**
 * \param[in] lhs The message array on the left hand size of the equality operator.
 * \param[in] rhs The message array on the right hand size of the equality operator.
 * \return true if message arrays are equal in size and content, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence__are_equal(const dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence * lhs, const dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence * rhs);

/// Copy an array of action/PickPlace messages.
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
dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence__copy(
  const dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence * input,
  dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence * output);

/// Initialize action/PickPlace message.
/**
 * If the init function is called twice for the same message without
 * calling fini inbetween previously allocated memory will be leaked.
 * \param[in,out] msg The previously allocated message pointer.
 * Fields without a default value will not be initialized by this function.
 * You might want to call memset(msg, 0, sizeof(
 * dexbot_interfaces_mid__action__PickPlace_FeedbackMessage
 * )) before or use
 * dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__create()
 * to allocate and initialize the message.
 * \return true if initialization was successful, otherwise false
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__init(dexbot_interfaces_mid__action__PickPlace_FeedbackMessage * msg);

/// Finalize action/PickPlace message.
/**
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__fini(dexbot_interfaces_mid__action__PickPlace_FeedbackMessage * msg);

/// Create action/PickPlace message.
/**
 * It allocates the memory for the message, sets the memory to zero, and
 * calls
 * dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__init().
 * \return The pointer to the initialized message if successful,
 * otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
dexbot_interfaces_mid__action__PickPlace_FeedbackMessage *
dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__create();

/// Destroy action/PickPlace message.
/**
 * It calls
 * dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__fini()
 * and frees the memory of the message.
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__destroy(dexbot_interfaces_mid__action__PickPlace_FeedbackMessage * msg);

/// Check for action/PickPlace message equality.
/**
 * \param[in] lhs The message on the left hand size of the equality operator.
 * \param[in] rhs The message on the right hand size of the equality operator.
 * \return true if messages are equal, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__are_equal(const dexbot_interfaces_mid__action__PickPlace_FeedbackMessage * lhs, const dexbot_interfaces_mid__action__PickPlace_FeedbackMessage * rhs);

/// Copy a action/PickPlace message.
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
dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__copy(
  const dexbot_interfaces_mid__action__PickPlace_FeedbackMessage * input,
  dexbot_interfaces_mid__action__PickPlace_FeedbackMessage * output);

/// Initialize array of action/PickPlace messages.
/**
 * It allocates the memory for the number of elements and calls
 * dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__init()
 * for each element of the array.
 * \param[in,out] array The allocated array pointer.
 * \param[in] size The size / capacity of the array.
 * \return true if initialization was successful, otherwise false
 * If the array pointer is valid and the size is zero it is guaranteed
 # to return true.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence__init(dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence * array, size_t size);

/// Finalize array of action/PickPlace messages.
/**
 * It calls
 * dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__fini()
 * for each element of the array and frees the memory for the number of
 * elements.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence__fini(dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence * array);

/// Create array of action/PickPlace messages.
/**
 * It allocates the memory for the array and calls
 * dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence__init().
 * \param[in] size The size / capacity of the array.
 * \return The pointer to the initialized array if successful, otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence *
dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence__create(size_t size);

/// Destroy array of action/PickPlace messages.
/**
 * It calls
 * dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence__fini()
 * on the array,
 * and frees the memory of the array.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
void
dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence__destroy(dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence * array);

/// Check for action/PickPlace message array equality.
/**
 * \param[in] lhs The message array on the left hand size of the equality operator.
 * \param[in] rhs The message array on the right hand size of the equality operator.
 * \return true if message arrays are equal in size and content, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_dexbot_interfaces_mid
bool
dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence__are_equal(const dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence * lhs, const dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence * rhs);

/// Copy an array of action/PickPlace messages.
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
dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence__copy(
  const dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence * input,
  dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence * output);

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_MID__ACTION__DETAIL__PICK_PLACE__FUNCTIONS_H_
